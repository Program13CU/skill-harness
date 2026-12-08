/**
 * Genera las ilustraciones de una pagina de manga con un servicio de imagenes,
 * con ritmo pausado y reintentos: las capas gratuitas devuelven 402 (limite) y
 * 503 (servicio ocupado) si se piden seguidas, y sin reintentos se pierden
 * paneles.
 *
 * Uso:
 *   node generar-ilustraciones.mjs --prompts prompts.json --out ilustraciones
 *   node generar-ilustraciones.mjs --prompts prompts.json --out ilustraciones --ancho 832 --alto 1216
 *
 * Formato de prompts.json: una lista de objetos con `id` y `prompt`.
 *   [{ "id": "P01", "prompt": "a vast stone hall at night, a queue of children" }]
 *
 * Al estilo comun se le anade siempre la coletilla que pide tinta y NIEGA el
 * texto: los generadores inventan letras y luego no hay quien las lea.
 *
 * Variables de entorno:
 *   POLLINATIONS_API_KEY  opcional; se lee tambien del almacen de credenciales.
 */
import { mkdirSync, writeFileSync, existsSync, statSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

function arg(nombre, porDefecto) {
  const i = process.argv.indexOf(`--${nombre}`);
  return i > 0 && process.argv[i + 1] && !process.argv[i + 1].startsWith('--') ? process.argv[i + 1] : porDefecto;
}

const RUTA_PROMPTS = arg('prompts');
const DESTINO = arg('out', 'ilustraciones');
const ANCHO = arg('ancho', '832');
const ALTO = arg('alto', '1216');
const MODELO = arg('modelo', 'flux');
const INTENTOS = Number(arg('intentos', '6'));
const PAUSA = Number(arg('pausa', '25000'));
const ESTILO = arg(
  'estilo',
  'black and white manga panel, inked lineart, screentone shading, high contrast, dramatic lighting, no text, no letters, no watermark',
);

if (!RUTA_PROMPTS || !existsSync(RUTA_PROMPTS)) {
  console.error('Falta --prompts <fichero.json> (lista de {id, prompt})');
  process.exit(1);
}

const CLAVE = (() => {
  if (process.env.POLLINATIONS_API_KEY) return process.env.POLLINATIONS_API_KEY;
  try {
    const y = readFileSync(join(process.env.USERPROFILE || '', '.dsh', '.credentials.yaml'), 'utf8');
    const m = y.match(/POLLINATIONS_API_KEY:\s*(\S+)/);
    return m ? m[1].trim().replace(/^["']|["']$/g, '') : '';
  } catch {
    return '';
  }
})();

const paginas = JSON.parse(readFileSync(RUTA_PROMPTS, 'utf8'));
mkdirSync(DESTINO, { recursive: true });

async function pedir(prompt, semilla) {
  const url = `https://image.pollinations.ai/prompt/${encodeURIComponent(prompt)}?width=${ANCHO}&height=${ALTO}&nologo=true&model=${MODELO}&seed=${semilla}${CLAVE ? `&token=${CLAVE}` : ''}`;
  for (let i = 1; i <= INTENTOS; i += 1) {
    try {
      const r = await fetch(url, { signal: AbortSignal.timeout(180000) });
      if (r.ok) {
        const b = Buffer.from(await r.arrayBuffer());
        if (b.length > 8000) return b;
        console.log(`    intento ${i}: imagen sospechosamente pequena (${b.length} B)`);
      } else {
        console.log(`    intento ${i}: HTTP ${r.status} ${(await r.text()).slice(0, 70)}`);
      }
    } catch (e) {
      console.log(`    intento ${i}: ${e.message}`);
    }
    await new Promise((res) => setTimeout(res, PAUSA + i * 10000));
  }
  return null;
}

let ok = 0;
for (const [i, p] of paginas.entries()) {
  if (!p.id || !p.prompt) {
    console.log('aviso: entrada sin id o sin prompt, se salta');
    continue;
  }
  const salida = join(DESTINO, `${p.id}.png`);
  if (existsSync(salida) && statSync(salida).size > 8000) {
    console.log(`${p.id}: ya existe`);
    ok += 1;
    continue;
  }
  console.log(`${p.id}: pidiendo...`);
  const b = await pedir(`${p.prompt}, ${ESTILO}`, 100 + i * 7);
  if (b) {
    writeFileSync(salida, b);
    console.log(`${p.id}: OK ${Math.round(b.length / 1024)} KB`);
    ok += 1;
  } else {
    console.log(`${p.id}: sin imagen (revisa la cuota o vuelve a intentarlo mas tarde)`);
  }
  await new Promise((res) => setTimeout(res, PAUSA));
}

console.log('');
console.log(`imagenes generadas: ${ok} de ${paginas.length}`);
process.exit(ok === paginas.length ? 0 : 1);
