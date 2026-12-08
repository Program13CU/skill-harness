#!/usr/bin/env node
/**
 * Mantiene en sincronía los dos catálogos de servidores MCP del proyecto.
 *
 * Por qué existe: el catálogo vive en este repositorio (`mcp-catalog.json`) y el
 * plugin lleva **su propia copia empaquetada** para funcionar sin red. Al añadir
 * o corregir un servidor en un sitio y no en el otro, las dos copias se separan
 * en silencio: pasó con `fukidashi` (faltaba en el plugin) y con `voice-forge`
 * (una clave que dejó de declararse como opcional en una de las dos).
 *
 * Cómo lo hace: trabaja **sobre el texto**, no reescribiendo el JSON entero, así
 * que el diff son solo las líneas que cambian de verdad y el archivo conserva su
 * indentación y sus saltos de línea.
 *
 * Uso:
 *   node tools/sincronizar-mcp.mjs --destino <ruta al mcp-catalog.json del plugin>
 *   node tools/sincronizar-mcp.mjs --destino <ruta> --escribir
 *   node tools/sincronizar-mcp.mjs --destino <ruta> --anadir nuevo-servidor.json --escribir
 *   node tools/sincronizar-mcp.mjs --destino <ruta> --fecha 2026-12-08 --escribir
 *
 * Sin `--escribir` solo informa (y sale con 1 si hay diferencias). La ruta del
 * destino se puede dejar en la variable de entorno `PANEL_CENTRAL_DIR`, apuntando
 * a la raíz del plugin; así no hay rutas de una máquina concreta dentro del
 * repositorio.
 */
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

function arg(nombre, porDefecto) {
  const i = process.argv.indexOf(`--${nombre}`);
  return i > 0 && process.argv[i + 1] && !process.argv[i + 1].startsWith('--') ? process.argv[i + 1] : porDefecto;
}

const ORIGEN = arg('origen', 'mcp-catalog.json');
let DESTINO = arg('destino');
if (!DESTINO && process.env.PANEL_CENTRAL_DIR) {
  DESTINO = join(process.env.PANEL_CENTRAL_DIR, 'mcp-catalog.json');
}
if (!DESTINO) {
  console.error('Falta --destino <ruta al mcp-catalog.json del plugin> (o define PANEL_CENTRAL_DIR).');
  process.exit(1);
}
const ESCRIBIR = process.argv.includes('--escribir');
const FECHA = arg('fecha');
const ANADIR = arg('anadir');

if (!existsSync(ORIGEN)) {
  console.error('No existe el origen:', ORIGEN);
  process.exit(1);
}
if (!existsSync(DESTINO)) {
  console.error('No existe el destino:', DESTINO);
  process.exit(1);
}

/** Bloque de texto de una entrada, con su sangría original. */
function bloque(texto, id) {
  const marca = `"id": "${id}"`;
  const i = texto.indexOf(marca);
  if (i < 0) return null;
  const inicio = texto.lastIndexOf('    {', i);
  const siguiente = texto.indexOf('\n    {', i);
  const fin = siguiente > 0 ? siguiente : texto.indexOf('\n  ]', i);
  return { inicio, fin, texto: texto.slice(inicio, fin) };
}

/** Inserta una entrada nueva antes del cierre del array de servidores. */
function insertar(texto, bloqueNuevo) {
  const cierre = texto.lastIndexOf('\n  ]');
  const cola = texto.slice(0, cierre);
  const ultimo = cola.lastIndexOf('    }');
  return cola.slice(0, ultimo + 5) + ',\r\n' + bloqueNuevo + texto.slice(cierre);
}

const origen = readFileSync(ORIGEN, 'utf8');
const destinoOriginal = readFileSync(DESTINO, 'utf8');
const jOrigen = JSON.parse(origen);
const jDestino = JSON.parse(destinoOriginal);
let destino = destinoOriginal;
const cambios = [];

// 0. Entrada nueva desde un fichero (antes de sincronizar).
if (ANADIR) {
  if (!existsSync(ANADIR)) {
    console.error('No existe el fichero a añadir:', ANADIR);
    process.exit(1);
  }
  const entrada = JSON.parse(readFileSync(ANADIR, 'utf8'));
  if (!entrada.id) {
    console.error('La entrada a añadir no tiene id');
    process.exit(1);
  }
  if (jDestino.servers.some((s) => s.id === entrada.id)) {
    console.log(`aviso: ${entrada.id} ya está en el destino; se sincronizará su contenido`);
  } else {
    const cuerpo = JSON.stringify(entrada, null, 2).split('\n').map((l) => '    ' + l).join('\r\n');
    destino = insertar(destino, cuerpo);
    cambios.push(`añadida: ${entrada.id}`);
  }
}

// 1. Entradas que faltan o cuyo contenido difiere.
for (const s of jOrigen.servers) {
  const bOrigen = bloque(origen, s.id);
  if (!bOrigen) {
    console.log('aviso: no encuentro el bloque de', s.id, 'en el origen');
    continue;
  }
  if (!jDestino.servers.some((x) => x.id === s.id)) {
    if (cambios.some((c) => c === `añadida: ${s.id}`)) continue;
    destino = insertar(destino, bOrigen.texto);
    cambios.push(`añadida: ${s.id}`);
    continue;
  }
  const actual = JSON.parse(destino).servers.find((x) => x.id === s.id);
  if (JSON.stringify(actual) !== JSON.stringify(s)) {
    const bDestino = bloque(destino, s.id);
    if (!bDestino) continue;
    destino = destino.slice(0, bDestino.inicio) + bOrigen.texto.replace(/\r?\n/g, '\r\n') + destino.slice(bDestino.fin);
    cambios.push(`actualizada: ${s.id}`);
  }
}

// 2. Fecha del catálogo.
if (FECHA) {
  destino = destino.replace(/"updated":\s*"[^"]*"/, `"updated": "${FECHA}"`);
}

// 3. Comprobaciones antes de escribir.
const jFinal = JSON.parse(destino);
const faltan = jOrigen.servers.filter((s) => !jFinal.servers.some((x) => x.id === s.id)).map((s) => s.id);
const distintos = jOrigen.servers
  .filter((s) => {
    const o = jFinal.servers.find((x) => x.id === s.id);
    return o && JSON.stringify(o) !== JSON.stringify(s);
  })
  .map((s) => s.id);

console.log('cambios:', cambios.length ? cambios.join(', ') : 'ninguno');
console.log(`servidores: ${jDestino.servers.length} -> ${jFinal.servers.length}`);
console.log('faltan respecto al origen:', faltan.length ? faltan.join(', ') : 'ninguno');
console.log('con contenido distinto:', distintos.length ? distintos.join(', ') : 'ninguno');

if (!ESCRIBIR) {
  console.log('(previsualización; añade --escribir para aplicar)');
  process.exit(faltan.length || distintos.length ? 1 : 0);
}
if (faltan.length || distintos.length) {
  console.error('quedan diferencias; no se escribe');
  process.exit(1);
}
writeFileSync(DESTINO, destino, 'utf8');
console.log('destino actualizado:', DESTINO);
