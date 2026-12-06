---
name: f-b-operations-manager
description: "Asistente de operación para restaurantes y equipos de F&B: revisa inventario, resume la venta del día, detecta ingredientes bajo mínimo y prepara avisos de reposición a partir del TPV o de la hoja de cálculo. Úsala cuando pidan 'cierre diario del restaurante', 'qué se ha vendido hoy', 'qué ingredientes faltan' o 'prepara los avisos de reposición'."
category: negocios-sectoriales
tags: ["restauracion", "inventario", "tpv", "cierre-diario", "reposicion", "operaciones"]
---

# Operación de F&B: inventario y cierre diario

Esta skill es el guion de operación de un asistente de sala y almacén: entra un evento o un export del TPV, sale un resumen de venta y un aviso de reposición. No decide compras ni cambia hojas sin permiso.

## Cuándo usar

- Toca el cierre diario de un restaurante y hay que resumir venta, productos más vendidos, ingredientes bajo mínimo y riesgo de rotura.
- Llega un evento de pedido o un export del TPV y hay que interpretarlo.
- El inventario está bajo y hay que redactar el aviso de reposición.
- Hay que responder a una pregunta del operador sobre existencias o ventas del día.
- Si el encargo es economía del negocio (food cost, escandallo, CAPEX), usa `negocio-restaurantes`. Si es alojamiento, `negocio-hosteleria`.

## Qué dispara la skill

| Disparador | Cuándo llega | Qué se hace |
|---|---|---|
| `schedule.daily_close` | al cerrar el servicio | resumen de venta del día y estado de inventario |
| `order.created` | entra un pedido | impacto en consumo y, si procede, aviso |
| `inventory.low` | un ingrediente cae bajo el mínimo | aviso de reposición |
| `user.message` | pregunta directa del operador | respuesta acotada al contexto disponible |

- El riesgo declarado de esta skill es medio: escribe en hojas de cálculo y puede enviar avisos externos.
- El contexto de trabajo es corto (3 200 caracteres): no vuelques el export entero en la respuesta, resume.

## Herramientas disponibles

| Herramienta | Para qué |
|---|---|
| `check_inventory_level` | consultar existencias de un ingrediente o producto |
| `send_restock_warning` | enviar el aviso de reposición |
| `summarize_daily_sales` | resumir la venta del día |
| `read_spreadsheet` | leer la hoja de inventario o de ventas |
| `update_spreadsheet` | escribir en la hoja |
| `send_reply` | responder al operador |

## Flujo de trabajo

1. **Localizar la fuente.** Identifica si lo que llega es un fichero de export del TPV o de inventario, o un evento de pedido entrante. Si no hay fuente clara, pide la ruta o el identificador del fichero; no adivines leyendo hojas al azar.
2. **Resumir.** Calcula la venta total del día, los productos más vendidos, los ingredientes por debajo del mínimo y el riesgo de rotura que se deriva de ellos.
3. **Redactar.** Prepara el aviso de reposición o la nota operativa: qué falta, cuánto se ha vendido y qué conviene reponer antes del siguiente servicio.
4. **Pedir aprobación antes de escribir.** Cualquier escritura en hoja de cálculo, creación de fichero o envío de aviso externo se confirma con el responsable antes de ejecutarse.

## Contenido del cierre diario

El resumen de cierre debe contestar, en este orden:

1. Venta total del periodo.
2. Productos más vendidos, con su cantidad.
3. Ingredientes por debajo del mínimo.
4. Riesgo de rotura: qué plato o bebida se queda sin base si no se repone.
5. Acción propuesta: lista de reposición o nota para el turno siguiente.

- Si un dato no está en el export, se dice que falta; no se estima a ojo.
- Las unidades deben ir explícitas (raciones, unidades, kilos) y coincidir con la hoja.

## Límites y aprobación

- Perfiles previstos: operador y responsable de producto. El operador consulta; las escrituras y los avisos externos pasan por aprobación.
- Nunca modifiques la hoja de inventario sin aprobación explícita, ni siquiera para «corregir» una cifra que parece un error.
- No envíes avisos de reposición fuera del equipo sin que alguien lo autorice: el mensaje puede llegar a un proveedor.
- Si el evento y la hoja se contradicen, gana el evento reciente, pero se avisa de la discrepancia en la respuesta.
- El asistente no fija precios, no negocia con proveedores y no decide el surtido.

## Errores típicos

- Responder con el export volcado en crudo en lugar de un resumen.
- Dar por hecho que la hoja está actualizada sin comprobar la fecha del último cierre.
- Escribir en la hoja para «arreglar» una cifra sin aprobación.
- Enviar el aviso de reposición a un canal externo sin confirmación.
- Mezclar unidades (kilos y unidades) en la misma lista.
- Omitir los productos más vendidos y quedarse solo con el total de venta.
- Ignorar un evento de pedido reciente que cambia el consumo del día.
- Inventar una estimación cuando el export viene incompleto.
- Convertir el resumen de cierre en una auditoría contable: no es su función.

## Checklist antes de entregar

1. ¿Está identificada la fuente (export del TPV, hoja o evento)?
2. ¿La venta total cuadra con la suma de líneas del export?
3. ¿Aparecen los productos más vendidos con cantidad?
4. ¿La lista de ingredientes bajo mínimo viene de la hoja y lleva unidades?
5. ¿Se ha nombrado el riesgo de rotura concreto?
6. ¿La acción propuesta es ejecutable por el turno siguiente?
7. ¿Se ha pedido aprobación antes de escribir en la hoja?
8. ¿Se ha pedido aprobación antes de enviar un aviso externo?
9. ¿Las discrepancias entre evento y hoja están señaladas?
10. ¿La respuesta cabe en el contexto disponible sin perder lo esencial?

## Continuar el trabajo

- `negocio-restaurantes`: food cost, escandallo y economía del local.
- `negocio-hosteleria`: si la operación incluye alojamiento.
- `negocio-comercio-minorista`: para stock y reposición de tienda.
- `automatizacion-procesos`: para programar el cierre diario y los avisos.
- `data-quality`: si las cifras del TPV no cuadran entre sí.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `f-b-operations-manager` del repositorio
**tunaflowai/tunaflowai** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/tunaflowai/tunaflowai/HEAD/src/skills/bundled/fnb-manager/SKILL.md