#!/usr/bin/env node
/**
 * Fusiona los fragmentos de `catalog-additions/<id>.json` (escritos por los
 * agentes de traducción) en `catalog.json`, completando los datos de origen con
 * `work/batch-all.json`.
 *
 * Uso: node tools/merge-catalog.mjs [--check]
 *   --check  valida sin escribir (informa de problemas)
 */
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('..', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
const checkOnly = process.argv.includes('--check');

const catalog = JSON.parse(readFileSync(join(root, 'catalog.json'), 'utf8'));
const batchPath = join(root, 'work/batch-all.json');
const batch = existsSync(batchPath) ? JSON.parse(readFileSync(batchPath, 'utf8')) : [];
const metaById = new Map(batch.map((entry) => [entry.id, entry]));

const additionsDir = join(root, 'catalog-additions');
const fragments = existsSync(additionsDir) ? readdirSync(additionsDir).filter((f) => f.endsWith('.json')) : [];
/** Skills traducidas que no llegaron a escribir su fragmento: metadatos derivados del SKILL.md. */
const translatedDirs = existsSync(join(root, 'skills'))
  ? readdirSync(join(root, 'skills'), { withFileTypes: true })
      .filter((entry) => entry.isDirectory() && existsSync(join(root, 'skills', entry.name, 'SKILL.md')))
      .map((entry) => entry.name)
  : [];
const derived = [];
for (const id of translatedDirs) {
  if (fragments.includes(`${id}.json`)) continue;
  if (catalog.skills.some((skill) => skill.id === id)) continue;
  const markdown = readFileSync(join(root, 'skills', id, 'SKILL.md'), 'utf8');
  const title = markdown.match(/^#\s+(.+)$/m)?.[1]?.trim() ?? id;
  const description = markdown.match(/^description:\s*"?([\s\S]*?)"?\s*$/m)?.[1]?.replace(/\\n/g, ' ').trim() ?? '';
  const summary = description.split(/(?<=\.)\s+/).slice(0, 2).join(' ').slice(0, 320) || title;
  const fragment = { id, name: { es: title }, summary: { es: summary }, tags: [], files: ['SKILL.md'] };
  writeFileSync(join(additionsDir, `${id}.json`), JSON.stringify(fragment, null, 2));
  fragments.push(`${id}.json`);
  derived.push(id);
}
if (derived.length) console.log(`fragmentos derivados del SKILL.md: ${derived.join(', ')}`);

const problems = [];
let merged = 0;
for (const file of fragments) {
  const id = file.replace(/\.json$/, '');
  let fragment;
  try {
    fragment = JSON.parse(readFileSync(join(additionsDir, file), 'utf8'));
  } catch (err) {
    problems.push(`${id}: JSON inválido (${err?.message ?? err})`);
    continue;
  }
  const meta = metaById.get(id) ?? {};
  const skillDir = join(root, 'skills', id);
  const filesOnDisk = [];
  // Directorios que nunca forman parte de una skill instalable: dependencias,
  // basura de herramientas y metadatos de control de versiones. Sin este filtro
  // un `node_modules/` colado en la carpeta de la skill infla `files` hasta
  // superar el límite del plugin Panel Central (200), que descarta la skill en
  // silencio.
  const SKIP_DIRS = new Set(['node_modules', '.git', '__pycache__', '.trash', '.dsh-reef']);
  const walk = (dir, prefix) => {
    if (!existsSync(dir)) return;
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      if (entry.isDirectory() && (SKIP_DIRS.has(entry.name) || entry.name.startsWith('.'))) continue;
      const full = join(dir, entry.name);
      const rel = prefix ? `${prefix}/${entry.name}` : entry.name;
      if (entry.isDirectory()) walk(full, rel);
      else filesOnDisk.push(rel);
    }
  };
  walk(skillDir, '');
  if (!filesOnDisk.includes('SKILL.md')) {
    problems.push(`${id}: falta skills/${id}/SKILL.md`);
    continue;
  }
  // Los archivos declarados deben existir realmente en disco.
  const declared = Array.isArray(fragment.files) ? fragment.files.filter((f) => filesOnDisk.includes(f)) : [];
  const files = [...new Set(['SKILL.md', ...declared, ...filesOnDisk])].sort((a, b) => (a === 'SKILL.md' ? -1 : b === 'SKILL.md' ? 1 : a.localeCompare(b)));
  const entry = {
    id,
    name: fragment.name?.es ? fragment.name : { es: fragment.name ?? id },
    summary: fragment.summary?.es ? fragment.summary : { es: fragment.summary ?? '' },
    category: fragment.category ?? meta.category ?? 'other',
    tags: Array.isArray(fragment.tags) ? fragment.tags.map(String) : [],
    version: fragment.version ?? '1.0.0',
    author: fragment.author ?? meta.author ?? '',
    license: fragment.license ?? meta.license ?? '',
    source: { type: 'harness', repo: 'Program13CU/skill-harness', path: `skills/${id}`, ref: 'main' },
    files,
  };
  const index = catalog.skills.findIndex((skill) => skill.id === id);
  if (index >= 0) catalog.skills[index] = entry;
  else catalog.skills.push(entry);
  merged += 1;
}

const categoryOrder = [
  'consumer-protection',
  'office-design',
  'data-tech',
  'research-analysis',
  'compliance-legal',
  'risk-management',
  'invest-trading',
  'product-business',
  'desarrollo-movil',
  'other',
];
catalog.skills.sort((a, b) => {
  const ca = categoryOrder.indexOf(a.category);
  const cb = categoryOrder.indexOf(b.category);
  if (ca !== cb) return ca - cb;
  return a.id.localeCompare(b.id);
});
catalog.updated = new Date().toISOString().slice(0, 10);

console.log(`fragmentos: ${fragments.length} · fusionados: ${merged} · total en catálogo: ${catalog.skills.length}`);
if (problems.length) {
  console.log(`problemas (${problems.length}):`);
  for (const problem of problems) console.log('  -', problem);
}
if (!checkOnly && merged > 0) {
  writeFileSync(join(root, 'catalog.json'), JSON.stringify(catalog, null, 2) + '\n');
  console.log('catalog.json escrito');
}
if (problems.length) process.exit(1);
