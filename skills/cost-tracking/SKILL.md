---
name: cost-tracking
description: "Lee el registro local de métricas del agente y convierte el histórico de sesiones en cifras de gasto: total del día, acumulado, desglose por modelo y conteo de sesiones. Úsala cuando pregunten 'cuánto he gastado', 'qué costó esta sesión', 'cuál es mi uso de tokens', o pidan presupuestos, límites de gasto, desgloses por fecha o una exportación CSV."
category: datos
tags: ["costes", "tokens", "presupuesto", "metricas", "jsonl", "monitorizacion"]
---

# Seguimiento de costes

Analiza el gasto y el consumo del agente a partir del registro de métricas que escribe el hook `stop:cost-tracker` al cerrar cada sesión.

## Cuándo usar
- Preguntan cuánto se ha gastado en total, hoy o en una sesión concreta.
- Piden el uso de tokens, el desglose por modelo o una exportación CSV.
- Hay que vigilar presupuestos, límites de gasto o desviaciones.
- Se quiere saber si una sesión larga salió cara antes de repetirla.

Si el objetivo es reducir el gasto recortando contexto, no es esta skill: pasa a `llm-desarrollo`. Si hace falta un panel con gráficas, deriva a `dashboard-builder`.

## Dónde vive el dato
El rastreador añade un objeto JSON por cada parada de sesión en `~/.claude/metrics/costs.jsonl`. Cada línea es una **foto acumulada de esa sesión**, no un incremento.

- Para el total real se toma la **última línea de cada `session_id`** y se suman entre sí.
- Sumar todas las líneas multiplica el gasto tantas veces como se haya parado la sesión.

## Esquema de cada línea
| Campo | Significado |
| --- | --- |
| `timestamp` | Marca ISO de la foto |
| `session_id` | Identificador de la sesión |
| `transcript_path` | Ruta a la transcripción |
| `model` | Modelo usado |
| `input_tokens` / `output_tokens` | Tokens de entrada y salida |
| `cache_write_tokens` / `cache_read_tokens` | Tokens de caché de prompt |
| `estimated_cost_usd` | Coste acumulado de la sesión en USD, ya calculado |

Usa siempre `estimated_cost_usd` antes que recalcular a mano: los precios de modelo y de caché cambian y el rastreador es la fuente de verdad.

## Caché interna de instantáneas
Además del JSONL, hay ficheros por sesión en `~/.claude/metrics/cost-snapshots/`. Son una caché reconstruible para que los hooks lean el total actual sin recorrer todo el histórico.

- Cada instantánea guarda un cursor de bytes: solo se leen las líneas nuevas.
- Lectura estable O(1); actualización O(bytes nuevos).
- Las entradas se podan a los 30 días o cuando el directorio supera las 512 sesiones.
- La puesta al día por invocación de hook está limitada a 16 MiB.
- Las líneas malformadas o sin terminar de más de 1 MiB se descartan dejando un cursor reanudable.
- Informes y exportaciones se hacen siempre sobre `costs.jsonl`, nunca sobre la caché.

## Verificar que el registro existe
Comprueba el fichero antes de calcular nada. Usa `node`, no `sqlite3`: el rastreador escribe JSONL y `node` es multiplataforma.

```bash
node -e 'const fs=require("fs"),os=require("os"),p=require("path");const f=p.join(os.homedir(),".claude","metrics","costs.jsonl");console.log(fs.existsSync(f)?"cost log found":"cost log not found: "+f)'
```

Si no existe, no inventes datos de uso: indica que el seguimiento se llena tras la primera sesión que termine con el hook `stop:cost-tracker` activo.

## Resumen y desglose por modelo
Este script reduce a la última línea por sesión y agrupa el gasto por modelo:

```bash
node -e '
const fs=require("fs"),os=require("os"),path=require("path");
const f=path.join(os.homedir(),".claude","metrics","costs.jsonl");
if(!fs.existsSync(f)){console.log("cost log not found: "+f);process.exit(0);}
const rows=fs.readFileSync(f,"utf8").split(/\r?\n/).filter(Boolean).map(l=>{try{return JSON.parse(l)}catch{return null}}).filter(Boolean);
const bySession=new Map();
for(const r of rows){const k=r.session_id||r.transcript_path||r.timestamp;const p=bySession.get(k);if(!p||String(r.timestamp)>String(p.timestamp))bySession.set(k,r);}
const latest=[...bySession.values()];
const cost=r=>Number(r.estimated_cost_usd)||0, day=r=>String(r.timestamp||"").slice(0,10), sum=a=>a.reduce((s,r)=>s+cost(r),0), f4=n=>"$"+n.toFixed(4);
const today=new Date().toISOString().slice(0,10), yest=new Date(Date.now()-864e5).toISOString().slice(0,10);
console.log("today: "+f4(sum(latest.filter(r=>day(r)===today)))+" | yesterday: "+f4(sum(latest.filter(r=>day(r)===yest)))+" | total: "+f4(sum(latest))+" ("+latest.length+" sessions)");
const m=new Map();for(const r of latest){const k=r.model||"(unknown)";m.set(k,(m.get(k)||0)+cost(r));}
console.log("by model:");[...m.entries()].sort((a,b)=>b[1]-a[1]).forEach(([k,v])=>console.log("  "+f4(v)+"  "+k));
'
```

Para el detalle de una sesión o una exportación CSV se recorre ese mismo conjunto `latest` (o las líneas crudas, si lo que se exporta es el histórico completo) y se imprimen los campos necesarios.

## Cómo presentar las cifras
- Incluye siempre gasto de hoy, comparación con ayer, total acumulado, desglose por modelo y número de sesiones.
- Importes por debajo de un dólar con cuatro decimales; importes mayores con dos.
- Cita el rango de fechas cubierto y avisa si el registro acaba de empezar y las cifras son parciales.
- No mezcles en el mismo total sesiones ya cerradas con una sesión en curso sin decirlo.

## Errores típicos
- Sumar todas las líneas del JSONL: son acumuladas por sesión.
- Recalcular el coste desde los tokens cuando existe `estimated_cost_usd`.
- Dar por hecho que el registro existe sin comprobarlo.
- Usar `sqlite3` sobre un fichero que es JSONL.
- Incrustar la tarifa actual de un modelo en la respuesta al usuario.
- Leer las instantáneas de `cost-snapshots/` como fuente de informes.
- Borrar la caché de instantáneas y perder el cursor de bytes.
- Presentar un total sin rango de fechas ni número de sesiones.
- Sugerir instalar hooks o plugins sin revisar que ejecutan código arbitrario.
- Mezclar el gasto de varias cuentas o máquinas como si fuera una sola.

## Checklist antes de entregar
1. ¿Se comprobó que `costs.jsonl` existe antes de calcular?
2. ¿Se redujo a la última línea por `session_id` antes de sumar?
3. ¿Los totales usan `estimated_cost_usd` y no un cálculo propio?
4. ¿Se indicó hoy, ayer y el acumulado?
5. ¿Hay desglose por modelo y conteo de sesiones?
6. ¿El formato de importes es coherente (cuatro o dos decimales)?
7. ¿Se declara el rango de fechas cubierto?
8. ¿Se avisó si el registro estaba vacío o recién creado?
9. ¿Los informes y exportaciones salen del JSONL, no de la caché?
10. ¿Ningún dato de uso inventado cuando faltaba el fichero?

## Continuar el trabajo
- `llm-desarrollo`: para recortar el gasto de tokens desde el diseño del contexto.
- `dashboard-builder`: si las cifras deben verse en un panel y no en texto.
- `data-quality`: para validar el JSONL y detectar líneas corruptas de forma sistemática.
- `performance-metrics`: para cruzar el gasto con otras métricas de rendimiento.
- `workflow-automation`: para programar el informe periódico en lugar de pedirlo a mano.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `cost-tracking` del repositorio
**affaan-m/everything-claude-code** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/everything-claude-code/HEAD/skills/cost-tracking/SKILL.md
