#!/usr/bin/env node
/**
 * Prueba de humo del servidor MCP `appinventor-offline`.
 *
 * Arranca el servidor compilado sobre stdio, habla JSON-RPC 2.0 y comprueba que
 * el servidor responde, que declara herramientas y que una lectura real de un
 * `.aia` devuelve datos coherentes. No necesita internet ni AI2Offline en marcha.
 *
 * Uso:
 *   AI2_PROJECTS_DIR=<carpeta con .aia> node test/smoke.mjs
 *
 * Variables opcionales:
 *   AI2_PROJECT   nombre del .aia a inspeccionar (por defecto, el primero que se encuentre)
 *   AI2_INSTALL_DIR  ruta de instalación de AI2Offline (para `ai2_server_status`)
 */
import { spawn } from 'node:child_process';
import { existsSync, readdirSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const serverEntry = resolve(here, '..', 'dist', 'index.js');

const projectsDir = process.env.AI2_PROJECTS_DIR;
if (!projectsDir) {
  console.error('Falta AI2_PROJECTS_DIR.');
  process.exit(2);
}
if (!existsSync(serverEntry)) {
  console.error(`No existe ${serverEntry}. Ejecuta "npm run build" antes.`);
  process.exit(2);
}

const aiaFiles = readdirSync(projectsDir).filter((name) => name.toLowerCase().endsWith('.aia'));
const target = process.env.AI2_PROJECT ?? aiaFiles[0];
if (!target) {
  console.error(`No hay ningún .aia en ${projectsDir}; la prueba necesita al menos uno.`);
  process.exit(2);
}

const child = spawn(process.execPath, [serverEntry], {
  env: { ...process.env, AI2_PROJECTS_DIR: projectsDir },
  stdio: ['pipe', 'pipe', 'pipe'],
});

let stderr = '';
child.stderr.on('data', (chunk) => {
  stderr += String(chunk);
});

let buffer = '';
const pending = new Map();
child.stdout.on('data', (chunk) => {
  buffer += String(chunk);
  let index;
  while ((index = buffer.indexOf('\n')) >= 0) {
    const line = buffer.slice(0, index).trim();
    buffer = buffer.slice(index + 1);
    if (!line) continue;
    let message;
    try {
      message = JSON.parse(line);
    } catch {
      console.error('Respuesta no JSON del servidor:', line.slice(0, 200));
      continue;
    }
    if (message.id !== undefined && pending.has(message.id)) {
      pending.get(message.id)(message);
      pending.delete(message.id);
    }
  }
});

let nextId = 1;
function request(method, params, timeoutMs = 20_000) {
  const id = nextId++;
  const payload = JSON.stringify({ jsonrpc: '2.0', id, method, params });
  return new Promise((resolvePromise, rejectPromise) => {
    const timer = setTimeout(() => {
      pending.delete(id);
      rejectPromise(new Error(`Timeout esperando ${method}`));
    }, timeoutMs);
    pending.set(id, (message) => {
      clearTimeout(timer);
      if (message.error) rejectPromise(new Error(`${method}: ${JSON.stringify(message.error)}`));
      else resolvePromise(message.result);
    });
    child.stdin.write(`${payload}\n`);
  });
}

function notify(method, params) {
  child.stdin.write(`${JSON.stringify({ jsonrpc: '2.0', method, params })}\n`);
}

let failures = 0;
function check(label, condition, detail = '') {
  if (condition) {
    console.log(`  ok   ${label}`);
  } else {
    failures += 1;
    console.log(`  FAIL ${label}${detail ? ` — ${detail}` : ''}`);
  }
}

try {
  console.log(`Servidor: ${serverEntry}`);
  console.log(`Proyectos: ${projectsDir} (objetivo: ${target})\n`);

  const init = await request('initialize', {
    protocolVersion: '2025-06-18',
    capabilities: {},
    clientInfo: { name: 'smoke-test', version: '0.0.1' },
  });
  check('initialize responde', Boolean(init?.serverInfo?.name), JSON.stringify(init)?.slice(0, 200));
  check('el servidor se identifica', init?.serverInfo?.name === 'appinventor-offline', String(init?.serverInfo?.name));
  notify('notifications/initialized', {});

  const tools = await request('tools/list', {});
  const names = (tools.tools ?? []).map((tool) => tool.name);
  check('declara herramientas', names.length >= 10, `solo ${names.length}`);
  for (const required of [
    'ai2_list_projects',
    'ai2_project_info',
    'ai2_read_screen',
    'ai2_validate_aia',
    'ai2_list_extensions',
    'ai2_add_component',
    'ai2_add_blocks',
    'ai2_create_project',
    'ai2_server_status',
  ]) {
    check(`herramienta ${required}`, names.includes(required));
  }
  const addComponent = (tools.tools ?? []).find((tool) => tool.name === 'ai2_add_component');
  check('ai2_add_component tiene inputSchema', Boolean(addComponent?.inputSchema?.properties?.type));

  const prompts = await request('prompts/list', {});
  check('declara prompts', (prompts.prompts ?? []).length >= 1);

  const resources = await request('resources/list', {});
  check('declara recursos estáticos', (resources.resources ?? []).some((r) => r.uri === 'ai2://projects'));
  const templates = await request('resources/templates/list', {});
  check('declara plantillas de recurso', (templates.resourceTemplates ?? []).length >= 2);

  const listing = await request('tools/call', { name: 'ai2_list_projects', arguments: { recursive: true } });
  const listingText = listing.content?.[0]?.text ?? '';
  check('ai2_list_projects encuentra el proyecto', listingText.includes(target), listingText.slice(0, 200));
  check('ai2_list_projects no es error', listing.isError !== true, listingText.slice(0, 200));

  const info = await request('tools/call', { name: 'ai2_project_info', arguments: { project: target } });
  const infoText = info.content?.[0]?.text ?? '';
  check('ai2_project_info devuelve una ficha', infoText.includes('Paquete Java'), infoText.slice(0, 200));

  const validation = await request('tools/call', { name: 'ai2_validate_aia', arguments: { project: target } });
  const validationText = validation.content?.[0]?.text ?? '';
  check('ai2_validate_aia responde', validationText.includes('ZIP válido'), validationText.slice(0, 300));

  const screen = await request('tools/call', { name: 'ai2_read_screen', arguments: { project: target, screen: 'Screen1' } });
  const screenText = screen.content?.[0]?.text ?? '';
  check('ai2_read_screen devuelve componentes o lo dice claro', screenText.includes('## Componentes'), screenText.slice(0, 300));

  const extensions = await request('tools/call', { name: 'ai2_list_extensions', arguments: { project: target } });
  check('ai2_list_extensions responde', (extensions.content?.[0]?.text ?? '').length > 20);

  const status = await request('tools/call', { name: 'ai2_server_status', arguments: {} });
  check('ai2_server_status responde', (status.content?.[0]?.text ?? '').includes('Estado de AI2Offline'));

  const missing = await request('tools/call', { name: 'ai2_project_info', arguments: { project: 'no-existe-este-proyecto' } });
  check('un proyecto inexistente devuelve isError', missing.isError === true);

  if (process.env.AI2_ALLOW_WRITE !== '1') {
    const blocked = await request('tools/call', {
      name: 'ai2_create_project',
      arguments: { projectName: 'SmokeTestProject' },
    });
    check('la escritura está bloqueada sin AI2_ALLOW_WRITE', blocked.isError === true, (blocked.content?.[0]?.text ?? '').slice(0, 200));
  }
} catch (error) {
  failures += 1;
  console.error('\nExcepción durante la prueba:', error instanceof Error ? error.message : error);
} finally {
  child.stdin.end();
  child.kill();
}

if (stderr.trim()) {
  console.log('\n--- stderr del servidor ---');
  console.log(stderr.trim().split('\n').slice(0, 20).join('\n'));
}

console.log(`\n${failures === 0 ? 'TODO CORRECTO' : `${failures} comprobación(es) fallida(s)`}`);
process.exit(failures === 0 ? 0 : 1);