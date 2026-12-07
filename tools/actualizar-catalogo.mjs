#!/usr/bin/env node
/**
 * Anade al catalogo las skills que estan en disco y todavia no estan declaradas.
 *
 * Lee el frontmatter y el titulo H1 de cada SKILL.md, construye la entrada con
 * el mismo formato que las existentes y la inserta al final de `skills[]` sin
 * reformatear el resto del archivo. Tambien declara las categorias nuevas.
 *
 * Uso:
 *   node tools/actualizar-catalogo.mjs            # previsualiza
 *   node tools/actualizar-catalogo.mjs --escribir # aplica los cambios
 *
 * Necesita js-yaml: se busca en el proyecto y, si no esta, en el node_modules
 * del perfil de DSH (variable DSH_PROFILE_NODE_MODULES o la ruta por defecto).
 */
import { existsSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';

/** Carga js-yaml desde el proyecto o, como respaldo, desde el perfil de DSH. */
function cargarYaml() {
  const candidatos = [
    import.meta.url,
    process.env.DSH_PROFILE_NODE_MODULES
      ? 'file:///' + process.env.DSH_PROFILE_NODE_MODULES.replace(/\\/g, '/') + '/'
      : null,
    'file:///C:/Users/Ksa/.dsh/profiles/web/node_modules/',
  ].filter(Boolean);
  for (const base of candidatos) {
    try {
      return createRequire(base)('js-yaml');
    } catch {
      /* se prueba el siguiente candidato */
    }
  }
  throw new Error('Falta js-yaml. Instalalo con "npm i js-yaml" o define DSH_PROFILE_NODE_MODULES.');
}

const yaml = cargarYaml();

const ROOT = new URL('..', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
const SKILLS = join(ROOT, 'skills');
const CATALOGO_PATH = join(ROOT, 'catalog.json');
const ESCRIBIR = process.argv.includes('--escribir');

const REPO = 'Program13CU/skill-harness';
const REF = 'main';

/** Categorias nuevas que hay que declarar con nombre y descripcion propios. */
const CATEGORIAS_NUEVAS = [
  {
    id: 'energia',
    title: { es: 'Energía y electricidad' },
    description: { es: 'Instalaciones eléctricas, fotovoltaica, almacenamiento y sistemas aislados de la red.' },
  },
  {
    id: 'negocios-sectoriales',
    title: { es: 'Negocios por sector' },
    description: { es: 'Operación y economía de cada tipo de negocio: gastronomía, comercio, servicios, industria y agro.' },
  },
  {
    id: 'idiomas',
    title: { es: 'Idiomas y traducción' },
    description: { es: 'Traducción e interpretación entre idiomas, criterio de estilo y control de calidad.' },
  },
];

/**
 * Autor y licencia por defecto; se puede afinar por id.
 *
 * Las skills traducidas del mercado conservan la autoria y la licencia de su
 * repositorio de origen, que `work/lotes.json` deja anotadas por id. Si ese
 * archivo no existe (no hay traduccion en curso), todo es autoria propia.
 */
const META = {};
try {
  const lotes = JSON.parse(readFileSync(join(ROOT, 'work', 'lotes.json'), 'utf8'));
  for (const lote of lotes.lotes ?? []) {
    for (const it of lote.items ?? []) {
      if (!it?.id) continue;
      META[it.id] = {
        author: `${String(it.repo ?? 'desconocido').split('/')[0]} (traducción: Program13CU)`,
        license: it.licencia || 'MIT',
      };
    }
  }
  if (Object.keys(META).length) {
    console.log(`atribucion de origen cargada para ${Object.keys(META).length} skills traducidas`);
  }
} catch {
  /* sin trabajo de traduccion en curso */
}
const porDefecto = { author: 'Program13CU', license: 'MIT' };

const txt = readFileSync(CATALOGO_PATH, 'utf8');
const EOL = txt.includes('\r\n') ? '\r\n' : '\n';
const catalogo = JSON.parse(txt);
const declaradas = new Set(catalogo.skills.map((s) => s.id));

const nuevas = readdirSync(SKILLS)
  .filter((d) => statSync(join(SKILLS, d)).isDirectory())
  .filter((d) => !declaradas.has(d))
  .sort();

if (!nuevas.length && CATEGORIAS_NUEVAS.every((c) => catalogo.categories.some((x) => x.id === c.id))) {
  console.log('Nada que hacer: no hay skills nuevas ni categorias pendientes.');
  process.exit(0);
}

const entradas = [];
for (const id of nuevas) {
  const dir = join(SKILLS, id);
  const skillPath = join(dir, 'SKILL.md');
  if (!existsSync(skillPath)) {
    console.log(`  SALTA ${id}: sin SKILL.md`);
    continue;
  }
  const cuerpo = readFileSync(skillPath, 'utf8');
  const m = cuerpo.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  if (!m) {
    console.log(`  SALTA ${id}: sin frontmatter`);
    continue;
  }
  const fm = yaml.load(m[1]);
  const titulo = (cuerpo.match(/^#\s+(.+)$/m) || [, id])[1].trim();
  const archivos = [];
  const recorrer = (base, prefijo) => {
    for (const nombre of readdirSync(base).sort()) {
      const completo = join(base, nombre);
      const rel = (prefijo ? prefijo + '/' : '') + nombre;
      if (statSync(completo).isDirectory()) {
        if (nombre === '__pycache__' || nombre.startsWith('.')) continue;
        recorrer(completo, rel);
      } else if (!nombre.startsWith('.') && !nombre.endsWith('.pyc')) {
        archivos.push(rel);
      }
    }
  };
  recorrer(dir, '');
  const meta = { ...porDefecto, ...(META[id] || {}) };
  entradas.push({
    id,
    name: { es: titulo },
    summary: { es: fm.description },
    category: fm.category,
    tags: fm.tags,
    version: '1.0.0',
    author: meta.author,
    license: meta.license,
    source: { type: 'harness', repo: REPO, path: `skills/${id}`, ref: REF },
    files: archivos,
  });
}

console.log(`skills nuevas detectadas: ${nuevas.length}`);
for (const e of entradas) {
  console.log(`  ${e.id.padEnd(34)} cat=${String(e.category).padEnd(20)} files=${e.files.join(', ')}`);
}

// Insertar categorias nuevas
let salida = txt;
const catsPendientes = CATEGORIAS_NUEVAS.filter((c) => !catalogo.categories.some((x) => x.id === c.id));
if (catsPendientes.length) {
  const bloqueCats = catsPendientes
    .map((c) => '    ' + JSON.stringify(c, null, 2).split('\n').join('\n    '))
    .join(',\n')
    .split('\n')
    .join(EOL);
  const antes = salida;
  const reemplazo = [',', bloqueCats, '  ],', '  "skills": ['].join(EOL);
  salida = salida.replace(/\r?\n  \],\r?\n  "skills": \[/, reemplazo);
  if (salida === antes) throw new Error('No encuentro el cierre del array categories[]');
  for (const c of catsPendientes) console.log(`  + categoria ${c.id}`);
}

// Insertar entradas de skills al final de skills[]
if (entradas.length) {
  const bloque = entradas
    .map((e) => '    ' + JSON.stringify(e, null, 2).split('\n').join('\n    '))
    .join(',\n')
    .split('\n')
    .join(EOL);
  const cierre = salida.lastIndexOf(EOL + '  ]' + EOL + '}');
  if (cierre < 0) throw new Error('No encuentro el cierre del array skills[]');
  salida = salida.slice(0, cierre) + ',' + EOL + bloque + salida.slice(cierre);
}

// Validar antes de escribir
const comprobado = JSON.parse(salida);
if (comprobado.skills.length !== catalogo.skills.length + entradas.length) {
  throw new Error('El numero de skills no cuadra tras la insercion');
}
console.log(`catalogo resultante: ${comprobado.skills.length} skills, ${comprobado.categories.length} categorias`);

if (ESCRIBIR) {
  writeFileSync(CATALOGO_PATH, salida, 'utf8');
  console.log('catalog.json actualizado.');
} else {
  console.log('(previsualizacion; usa --escribir para aplicar)');
}
