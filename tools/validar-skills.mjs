#!/usr/bin/env node
/**
 * Valida las skills del repositorio separando dos niveles:
 *
 *   ERROR   lo que rompe el catalogo o el plugin (falta SKILL.md, sin
 *           frontmatter, name distinto de la carpeta, BOM, sin secciones).
 *   AVISO   el contrato de las skills nuevas (claves y orden, categoria
 *           declarada, longitud de la descripcion, tags, secciones de
 *           cierre, puntuacion espanola). Las skills antiguas del catalogo
 *           financiero no lo cumplen y no pasa nada: son avisos.
 *
 * Uso:
 *   node tools/validar-skills.mjs                # todas las carpetas de skills/
 *   node tools/validar-skills.mjs a b c          # solo esas
 *   node tools/validar-skills.mjs --nuevas       # las que estan en disco y no en catalog.json
 *   node tools/validar-skills.mjs --solo-errores # silencia los avisos
 *
 * Sale con codigo 1 si hay algun error.
 *
 * Necesita js-yaml: se busca en el proyecto y, si no esta, en el node_modules
 * del perfil de DSH (variable DSH_PROFILE_NODE_MODULES o la ruta por defecto).
 */
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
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
const CATALOGO = JSON.parse(readFileSync(join(ROOT, 'catalog.json'), 'utf8'));

const CATEGORIAS_OK = new Set(CATALOGO.categories.map((c) => c.id).concat(CATALOGO.skills.map((s) => s.category)));
const ID_OK = /^[a-z0-9][a-z0-9-]{0,63}$/;
const CLAVES = ['name', 'description', 'category', 'tags'];

const args = process.argv.slice(2);
const soloErrores = args.includes('--solo-errores');
const resto = args.filter((a) => !a.startsWith('--'));

let ids;
if (args.includes('--nuevas')) {
  const enCatalogo = new Set(CATALOGO.skills.map((s) => s.id));
  ids = readdirSync(SKILLS).filter((d) => statSync(join(SKILLS, d)).isDirectory() && !enCatalogo.has(d));
} else if (resto.length) {
  ids = resto;
} else {
  ids = readdirSync(SKILLS).filter((d) => statSync(join(SKILLS, d)).isDirectory());
}

let conError = 0;
let conAviso = 0;
let lineasTotal = 0;

for (const id of ids) {
  const ruta = join(SKILLS, id, 'SKILL.md');
  const errores = [];
  const avisos = [];
  if (!existsSync(ruta)) {
    console.log(`ERROR   ${id}: no existe SKILL.md`);
    conError += 1;
    continue;
  }

  const bytes = readFileSync(ruta);
  if (bytes[0] === 0xef) errores.push('tiene BOM UTF-8');
  const txt = bytes.toString('utf8');
  const m = txt.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  let fm = null;
  let categoria = '?';

  if (!m) {
    errores.push('sin frontmatter delimitado por ---');
  } else {
    try {
      fm = yaml.load(m[1]);
    } catch (e) {
      // Las skills antiguas traen valores sin comillas con ": " dentro
      // (por ejemplo "author: Mindrally (traduccion: Program13CU)"), que el
      // YAML estricto rechaza. Se avisa y se sigue leyendo la categoria.
      avisos.push(`YAML no estricto (${e.reason || String(e.message).split('\n')[0]}); cita los valores con ": " dentro`);
      const c = m[1].match(/^category:\s*(.+)$/m);
      if (c) categoria = c[1].trim().replace(/^["']|["']$/g, '');
    }
    if (fm && typeof fm === 'object') {
      const claves = Object.keys(fm);
      if (claves.slice(0, 4).join(',') !== CLAVES.join(',')) avisos.push(`claves u orden: ${claves.join(',')}`);
      if (fm.name !== id) errores.push(`name (${fm.name}) != carpeta (${id})`);
      if (!ID_OK.test(String(fm.name || ''))) avisos.push('name no cumple ^[a-z0-9][a-z0-9-]{0,63}$');
      if (!CATEGORIAS_OK.has(fm.category)) avisos.push(`categoria no declarada: ${fm.category}`);
      if (typeof fm.description !== 'string' || fm.description.length < 150) avisos.push('description corta (<150)');
      if (typeof fm.description === 'string' && fm.description.length > 900) avisos.push('description larga (>900)');
      if (typeof fm.description === 'string' && fm.description.includes('\n')) avisos.push('description con salto de linea');
      if (!Array.isArray(fm.tags) || fm.tags.length < 5) avisos.push(`tags: ${(fm.tags || []).length} (<5)`);
      if (Array.isArray(fm.tags) && fm.tags.length > 12) avisos.push(`tags: ${fm.tags.length} (>12)`);
      categoria = String(fm.category || '?');
    }
  }

  const lineas = txt.split('\n').length;
  lineasTotal += lineas;
  if (lineas < 40) errores.push(`demasiado corta: ${lineas} lineas`);
  else if (lineas < 70 || lineas > 350) avisos.push(`longitud fuera de 70-350: ${lineas}`);

  const secciones = (txt.match(/^## .*/gm) || []).map((s) => s.replace(/^##\s*/, ''));
  if (secciones.length < 3) errores.push(`sin estructura de secciones (${secciones.length} encabezados ##)`);
  else if (secciones.length < 5) avisos.push(`pocas secciones: ${secciones.length}`);
  for (const exigida of [/errores/i, /checklist|comprobaci/i, /continuar/i]) {
    if (!secciones.some((s) => exigida.test(s))) avisos.push(`sin seccion ${exigida}`);
  }

  // Una skill escrita a mano en espanol lleva acentos en la prosa.
  const prosa = txt.split(/^```/m).filter((_, i) => i % 2 === 0).join('');
  const acentos = (prosa.match(/[áéíóúñÁÉÍÓÚÑ¿¡]/g) || []).length;
  if (acentos < 30) avisos.push(`poca puntuacion espanola en la prosa (${acentos})`);

  // Referencias entre skills: candidatos con pinta de id que no existen.
  const candidatos = [...new Set((txt.match(/[a-z][a-z0-9]+(?:-[a-z0-9]+){1,3}/g) || []))];
  const nombradas = candidatos.filter(
    (c) => txt.includes('**' + c + '**') || txt.includes('`' + c + '`') || txt.includes('skills/' + c),
  );
  const rotas = nombradas.filter((c) => !existsSync(join(SKILLS, c)) && !/^(skill|skills|node-modules|use-)/.test(c));

  if (errores.length) conError += 1;
  if (avisos.length) conAviso += 1;

  const estado = errores.length ? 'ERROR  ' : avisos.length ? 'aviso  ' : 'OK     ';
  console.log(`${estado} ${id.padEnd(34)} ${String(lineas).padStart(4)} lin  cat=${categoria.padEnd(20)} secc=${secciones.length}`);
  for (const e of errores) console.log(`         ! ${e}`);
  if (!soloErrores) for (const a of avisos) console.log(`         - ${a}`);
  if (rotas.length) console.log(`         · referencias a skills ausentes (pueden ser legitimas): ${rotas.slice(0, 6).join(', ')}`);
}

console.log('---');
console.log(`${ids.length} skills revisadas | ${conError} con errores | ${conAviso} con avisos | ${lineasTotal} lineas`);
process.exitCode = conError ? 1 : 0;
