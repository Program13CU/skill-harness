#!/usr/bin/env node
/**
 * Inventario de skills para traducir y publicar.
 *
 * Fuentes:
 *   1. El catálogo del plugin financiero (snapshot JSON): 171 entradas, cada una
 *      con su categoría y sus coordenadas de origen (GitHub o SkillHub).
 *   2. Las skills que otros plugins instalados aportan como SKILL.md sueltos.
 *
 * Uso:
 *   node tools/inventory.mjs --financial <catalog.snapshot.json> [--plugins <dir>]
 *   node tools/inventory.mjs --financial <...> --pending        # escribe PENDING.md
 *   node tools/inventory.mjs --financial <...> --fetch <id>     # descarga una skill
 *
 * `--fetch` baja los archivos de la skill a `sources/<id>/` (texto original, en
 * inglés) para poder traducirla sin depender de la red. No toca `skills/`.
 */
import { mkdirSync, readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';

const root = new URL('..', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
const args = process.argv.slice(2);
const arg = (name) => {
  const index = args.indexOf(name);
  return index >= 0 ? args[index + 1] : undefined;
};
const flag = (name) => args.includes(name);

const catalogPath = join(root, 'catalog.json');
const catalog = JSON.parse(readFileSync(catalogPath, 'utf8'));
const translated = new Set((catalog.skills ?? []).map((skill) => skill.id));

const financialPath = arg('--financial');
const pluginsDir = arg('--plugins');

/** Entradas del catálogo financiero con su categoría y origen. */
function financialEntries() {
  if (!financialPath || !existsSync(financialPath)) return [];
  const raw = JSON.parse(readFileSync(financialPath, 'utf8'));
  return (raw.skills ?? []).map((skill) => ({
    id: skill.id,
    name: skill.name?.es ?? skill.name?.en ?? skill.id,
    category: skill.category ?? 'other',
    source: skill.source ?? {},
    license: skill.license ?? '',
    author: skill.author ?? '',
  }));
}

/** SKILL.md sueltos que aportan otros plugins instalados. */
function pluginSkills() {
  if (!pluginsDir || !existsSync(pluginsDir)) return [];
  const out = [];
  const walk = (dir) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      const full = join(dir, entry.name);
      if (entry.isDirectory()) {
        if (entry.name.startsWith('.') || entry.name === 'node_modules') continue;
        walk(full);
      } else if (entry.name === 'SKILL.md') {
        const id = dirname(full).split(/[\\/]/).pop();
        out.push({ id, path: relative(pluginsDir, full), bytes: readFileSync(full).length });
      }
    }
  };
  walk(pluginsDir);
  return out;
}

const financial = financialEntries();
const plugins = pluginSkills();

const report = {
  translated: [...translated].sort(),
  financial: {
    total: financial.length,
    done: financial.filter((entry) => translated.has(entry.id)).length,
    pending: financial.filter((entry) => !translated.has(entry.id)),
    byCategory: financial.reduce((acc, entry) => {
      acc[entry.category] = (acc[entry.category] ?? 0) + 1;
      return acc;
    }, {}),
    github: financial.filter((entry) => entry.source?.type === 'github' && !translated.has(entry.id)),
    other: financial.filter((entry) => entry.source?.type !== 'github' && !translated.has(entry.id)),
  },
  plugins: {
    total: plugins.length,
    pending: plugins.filter((entry) => !translated.has(entry.id)),
  },
};

if (flag('--json')) {
  console.log(JSON.stringify(report, null, 2));
} else {
  console.log(`Traducidas: ${translated.size}`);
  console.log(`Catálogo financiero: ${report.financial.done}/${report.financial.total} (${report.financial.pending.length} pendientes)`);
  console.log(`  Con cuerpo en GitHub: ${report.financial.github.length} · solo coordenadas: ${report.financial.other.length}`);
  console.log('  Por categoría:', JSON.stringify(report.financial.byCategory));
  console.log(`Skills de otros plugins: ${plugins.length} (${report.plugins.pending.length} pendientes)`);
}

/** Descarga una skill del catálogo financiero a sources/<id>/. */
async function fetchOne(id) {
  const entry = financial.find((item) => item.id === id);
  if (!entry) throw new Error(`no está en el catálogo financiero: ${id}`);
  const source = entry.source ?? {};
  if (source.type !== 'github' || !source.repo) {
    throw new Error(`"${id}" no tiene origen GitHub (source.type=${source.type}); no se puede descargar aquí`);
  }
  const ref = source.ref ?? 'main';
  const base = source.path ?? '';
  const dir = join(root, 'sources', id);
  mkdirSync(dir, { recursive: true });
  const files = [];
  /** Recorre una carpeta del repositorio y guarda los archivos con su ruta relativa. */
  async function walk(relPath) {
    const api = `https://api.github.com/repos/${source.repo}/contents/${relPath}?ref=${ref}`;
    const response = await fetch(api, { headers: { accept: 'application/vnd.github+json', 'user-agent': 'skill-harness' } });
    if (!response.ok) throw new Error(`GitHub API HTTP ${response.status} para ${api}`);
    const list = await response.json();
    for (const item of list) {
      if (item.type === 'dir') {
        await walk(item.path);
        continue;
      }
      if (item.type !== 'file') continue;
      const fileResponse = await fetch(item.download_url);
      if (!fileResponse.ok) continue;
      const relative = item.path.slice(base ? base.length + 1 : 0);
      const target = join(dir, relative);
      mkdirSync(dirname(target), { recursive: true });
      writeFileSync(target, await fileResponse.text());
      files.push(relative);
    }
  }
  await walk(base);
  console.log(`descargada ${id}: ${files.join(', ')} -> sources/${id}/`);
}

/** Escribe PENDING.md con el trabajo restante, agrupado por categoría. */
function writePending() {
  const lines = [
    '# Estado de la traducción',
    '',
    `Actualizado por \`tools/inventory.mjs\`. Traducidas y publicadas: **${translated.size}**.`,
    '',
    `## Catálogo financiero (${report.financial.done}/${report.financial.total})`,
    '',
    '| Categoría | Total | Pendientes |',
    '|---|---:|---:|',
  ];
  const pendingByCategory = report.financial.pending.reduce((acc, entry) => {
    acc[entry.category] = (acc[entry.category] ?? 0) + 1;
    return acc;
  }, {});
  for (const [category, total] of Object.entries(report.financial.byCategory).sort()) {
    lines.push(`| ${category} | ${total} | ${pendingByCategory[category] ?? 0} |`);
  }
  lines.push('', '## Skills de otros plugins', '');
  if (!plugins.length) lines.push('_(no se pasó --plugins)_');
  else {
    lines.push('| Skill | Origen | Estado |', '|---|---|---|');
    for (const entry of plugins.sort((a, b) => a.id.localeCompare(b.id))) {
      lines.push(`| \`${entry.id}\` | ${entry.path} | ${translated.has(entry.id) ? 'traducida' : 'pendiente'} |`);
    }
  }
  lines.push('');
  writeFileSync(join(root, 'PENDING.md'), lines.join('\n'));
  console.log(`PENDING.md escrito (${report.financial.pending.length} pendientes del catálogo financiero, ${report.plugins.pending.length} de plugins)`);
}

const fetchId = arg('--fetch');
if (fetchId) await fetchOne(fetchId);
if (flag('--pending')) writePending();