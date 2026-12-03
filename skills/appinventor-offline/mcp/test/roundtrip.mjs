#!/usr/bin/env node
/**
 * Prueba de ida y vuelta con escritura.
 *
 * Crea un proyecto desde cero, le añade un WebViewer, le inserta bloques,
 * cambia project.properties y valida el resultado. Todo contra la carpeta
 * temporal que se le indique, sin tocar AI2Offline ni el .aia original.
 *
 * Uso:
 *   AI2_PROJECTS_DIR=<carpeta temporal> AI2_ALLOW_WRITE=1 node test/roundtrip.mjs
 */
import { spawn } from 'node:child_process';
import { existsSync, mkdirSync, readdirSync, rmSync } from 'node:fs';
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
if (process.env.AI2_ALLOW_WRITE !== '1') {
  console.error('Esta prueba escribe ficheros: exporta AI2_ALLOW_WRITE=1.');
  process.exit(2);
}
mkdirSync(projectsDir, { recursive: true });

const child = spawn(process.execPath, [serverEntry], {
  env: { ...process.env, AI2_PROJECTS_DIR: projectsDir, AI2_ALLOW_WRITE: '1' },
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
      continue;
    }
    if (message.id !== undefined && pending.has(message.id)) {
      pending.get(message.id)(message);
      pending.delete(message.id);
    }
  }
});

let nextId = 1;
function request(method, params, timeoutMs = 30_000) {
  const id = nextId++;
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
    child.stdin.write(`${JSON.stringify({ jsonrpc: '2.0', id, method, params })}\n`);
  });
}

const notify = (method, params) => child.stdin.write(`${JSON.stringify({ jsonrpc: '2.0', method, params })}\n`);

async function call(name, args) {
  const result = await request('tools/call', { name, arguments: args });
  return { text: result.content?.[0]?.text ?? '', isError: result.isError === true };
}

let failures = 0;
function check(label, condition, detail = '') {
  if (condition) console.log(`  ok   ${label}`);
  else {
    failures += 1;
    console.log(`  FAIL ${label}${detail ? ` — ${detail}` : ''}`);
  }
}

// XML de bloques mínimo y estructuralmente válido: evento + booleano.
const BLOCKS = `<block type="component_event" id="evtSmoke1" x="40" y="40"><mutation xmlns="http://www.w3.org/1999/xhtml" component_type="WebViewer" is_generic="false" instance_name="WebViewer1" event_name="WebViewStringChange"></mutation><field name="COMPONENT_SELECTOR">WebViewer1</field><statement name="DO"><block type="logic_boolean" id="boolSmoke1"><field name="BOOL">TRUE</field></block></statement></block>`;

try {
  await request('initialize', {
    protocolVersion: '2025-06-18',
    capabilities: {},
    clientInfo: { name: 'roundtrip-test', version: '0.0.1' },
  });
  notify('notifications/initialized', {});

  const clean = join(projectsDir, 'McpDemo.aia');
  for (const name of readdirSync(projectsDir)) {
    if (/^McpDemo/i.test(name)) rmSync(join(projectsDir, name), { force: true });
  }

  const created = await call('ai2_create_project', { projectName: 'McpDemo' });
  check('ai2_create_project crea el .aia', !created.isError && existsSync(clean), created.text.slice(0, 200));

  const added = await call('ai2_add_component', {
    project: 'McpDemo.aia',
    type: 'WebViewer',
    name: 'WebViewer1',
    properties: { HomeUrl: 'http://localhost/index.html', Width: '-2', Height: '-2' },
    output: 'McpDemo.2.aia',
  });
  check('ai2_add_component añade el WebViewer', !added.isError, added.text.slice(0, 300));

  const withBlocks = await call('ai2_add_blocks', {
    project: 'McpDemo.2.aia',
    blocksXml: BLOCKS,
    output: 'McpDemo.3.aia',
  });
  check('ai2_add_blocks inserta los bloques', !withBlocks.isError, withBlocks.text.slice(0, 300));

  const props = await call('ai2_update_project_properties', {
    project: 'McpDemo.3.aia',
    properties: { versionname: '9.9', showlistsasjson: 'False' },
    output: 'McpDemo.4.aia',
  });
  check('ai2_update_project_properties cambia claves', !props.isError, props.text.slice(0, 300));

  const final = 'McpDemo.4.aia';
  const validation = await call('ai2_validate_aia', { project: final });
  check('el .aia final valida sin errores', !validation.isError, validation.text.slice(0, 400));

  const screen = await call('ai2_read_screen', { project: final, screen: 'Screen1' });
  check('el WebViewer está en el diseño', screen.text.includes('WebViewer1'));
  check('el WebViewer conserva HomeUrl', screen.text.includes('localhost/index.html'));
  check('el bloque de evento aparece en el resumen', screen.text.includes('WebViewStringChange'));

  const info = await call('ai2_project_info', { project: final });
  check('project.properties refleja los cambios', info.text.includes('9.9'), info.text.slice(0, 400));

  const overwrite = await call('ai2_add_component', {
    project: final,
    type: 'Label',
    name: 'WebViewer1',
    output: 'McpDemo.5.aia',
  });
  check('rechaza nombres de componente duplicados', overwrite.isError === true);

  const escape = await call('ai2_create_project', { projectName: 'Evil', directory: '..\\' });
  check('rechaza rutas fuera del directorio permitido', escape.isError === true);

  const sameFile = await call('ai2_add_component', {
    project: final,
    type: 'Label',
    name: 'Label1',
    output: final,
  });
  check('rechaza sobrescribir el .aia de entrada', sameFile.isError === true);
} catch (error) {
  failures += 1;
  console.error('\nExcepción durante la prueba:', error instanceof Error ? error.message : error);
} finally {
  child.stdin.end();
  child.kill();
}

if (stderr.trim()) {
  console.log('\n--- stderr del servidor ---');
  console.log(stderr.trim().split('\n').slice(0, 10).join('\n'));
}

console.log(`\n${failures === 0 ? 'TODO CORRECTO' : `${failures} comprobación(es) fallida(s)`}`);
process.exit(failures === 0 ? 0 : 1);