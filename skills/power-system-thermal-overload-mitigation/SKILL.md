---
name: power-system-thermal-overload-mitigation
description: "Secuencia de mitigación para líneas y transformadores sobrecargados: confirma que la sobrecarga es real, redespacha generación, reconfigura la topología y usa desfasadores o HVDC solo con evidencia de sensibilidad. Úsala con 'línea sobrecargada', 'transformador por encima de su rating', 'alivia la congestión' o 'redespacha para descargar', y cuando un estudio de flujo de potencia o de contingencia marque más del 100 % del rating. Entrega la acción correctiva y el riesgo residual."
category: energia
tags: ["red-electrica", "flujo-de-potencia", "congestion", "sobrecarga", "redespacho", "ptdf", "contingencias", "operacion"]
---

# Mitigación de sobrecarga térmica en redes eléctricas

Una sobrecarga no se resuelve señalándola. Se resuelve con una secuencia de acciones ordenada por coste operativo y con evidencia de sensibilidad para cada paso.

## Cuándo usar

- Un estudio de flujo de potencia o de contingencia muestra ramas o transformadores por encima del 100 % de su rating.
- Un servicio de simulación escala el caso porque la carga de una rama excede su límite.
- Piden aliviar congestión, descargar un corredor o bajar la carga de un equipo concreto.
- Hay que decidir entre redespacho, reconfiguración, control de flujo o refuerzo de red.

Si el problema es de planeamiento de la red y no de operación, ve a `power-grid-interconnection-analysis`; si es de eficiencia de procesos y consumo, a `energy-auditor`; si el análisis necesita simulación reproducible, a `pandapower-grid-analysis` cuando esté disponible en el repositorio.

## Punto de partida: elemento, rating y causa

Antes de proponer nada, fija tres datos:

1. El elemento vigilado: línea o transformador concreto, identificado por sus extremos.
2. El rating aplicable: normal o de emergencia, con su base declarada.
3. La condición que lo empuja: caso base, contingencia, punta de demanda o cambio de despacho.

Sin esos tres datos, cualquier recomendación es una conjetura.

## Confirmar que la sobrecarga es real

- Comprueba el conjunto de ratings usado: un rating mal cargado produce sobrecargas fantasma.
- Confirma el estado de indisponibilidad: qué equipos están fuera y desde cuándo.
- Verifica que el caso base o la contingencia esté resuelto de verdad, no a medias.
- Repite la solución si has cambiado datos a mitad del análisis.

Un caso mal resuelto o con ratings equivocados se corrige antes de tocar el despacho.

## Orden de acciones preferido

| Paso | Acción | Cuándo se aplica |
|---|---|---|
| 1 | Confirmar que la sobrecarga es real | Siempre, antes de todo |
| 2 | Redespachar generación o patrones de transferencia para descargar el corredor | Primera opción operativa |
| 3 | Reconfigurar topología o maniobras de interruptores | Si operación lo permite |
| 4 | Desfasadores, programas HVDC o controles de transformador | Solo con evidencia de sensibilidad |
| 5 | Reconductoreo, repotenciación o instalaciones nuevas | Si el problema es persistente |
| 6 | Volver a resolver y confirmar | Después de cada acción |

Después de cada acción se vuelve a resolver y se confirma que la sobrecarga desapareció. Si no desapareció, se pasa al paso siguiente. No se encadenan dos acciones a ciegas esperando que sumen.

## Sensibilidades PTDF y LODF

Cuando el software las ofrece, son la vía barata de dimensionar el redespacho antes de probarlo.

- PTDF: cuánto cambia el flujo de una rama por MW transferido entre dos nodos.
- LODF: cuánto cambia el flujo de una rama al perder otro elemento.

Reglas de uso:

- Usa la sensibilidad para estimar el MW que hay que mover y por qué nodos.
- Redondea después de mover, no antes: el PTDF es una aproximación lineal.
- No uses una sensibilidad calculada para otra topología o para otro despacho.
- Verifica con la solución completa, no solo con la estimación.

## Ejemplo resuelto

La línea A-B queda al 105 % de su rating normal tras la pérdida N-1 de la línea C-D.

- El PTDF de una transferencia de G3 a G5 sobre la línea A-B es -0,18 MW/MW.
- Mover 40 MW de G3 a G5 descarga A-B en unos 7 MW.
- La línea pasa al 94 % de su rating normal.
- Se resuelve el conjunto completo de contingencias vigiladas y se confirma que el redespacho no crea violaciones nuevas en otro punto.

El signo negativo indica que la transferencia descarga la rama. Con signo positivo, el mismo movimiento la cargaría más.

## Reglas de trabajo

- Separa los problemas de rating normal de los de rating de emergencia: el margen y la urgencia no son los mismos.
- Arregla el conjunto mínimo de elementos que alivia el grupo de sobrecargas vigilado. No rediseñes la red para una congestión localizada.
- Valida cada candidato contra todas las contingencias críticas vigiladas, no solo contra la peor.
- Si el alivio depende de un control de flujo, documenta la sensibilidad que lo respalda.
- Si la acción necesita autorización de operación, no la presentes como ejecutada.

## Cuando el problema es persistente

Si la sobrecarga reaparece en el caso base o en varias contingencias:

- Evalúa reconductoreo de la rama crítica.
- Evalúa repotenciación (uprating) con el rating objetivo declarado.
- Evalúa instalaciones nuevas o refuerzo del corredor.
- Cada alternativa se mide con la misma vara: alivio conseguido, coste y contingencias que siguen violando.

## Entregables

- Elementos sobrecargados y base de rating usada.
- Cambios de despacho o de topología que más ayudan, con su magnitud.
- Acción correctiva recomendada y el paso siguiente si no basta.
- Riesgo residual: qué contingencias siguen por encima del rating después de la acción.

## Errores típicos

- Recomendar redespacho sin haber verificado el conjunto de ratings.
- Resolver solo el caso peor y dar por bueno el resto de contingencias.
- Mover MW sin comprobar el signo del PTDF y empeorar la rama.
- Usar una sensibilidad calculada con otra topología.
- Proponer refuerzo de red para una congestión de dos horas.
- Encadenar tres acciones sin volver a resolver entre ellas.
- Mezclar ratings normales y de emergencia en la misma tabla de conclusiones.
- Presentar como ejecutada una maniobra que solo está propuesta.
- Ignorar que el redespacho crea una violación nueva en otra rama.
- Entregar la recomendación sin riesgo residual declarado.

## Checklist antes de entregar

1. ¿Está identificado el elemento vigilado y su rating concreto?
2. ¿He confirmado el estado de indisponibilidad del caso?
3. ¿El caso base o la contingencia está resuelto correctamente?
4. ¿He comprobado el signo y la magnitud de la sensibilidad antes de mover MW?
5. ¿La acción elegida es la de menor coste operativo que alivia la sobrecarga?
6. ¿He vuelto a resolver después de la acción?
7. ¿La he validado contra todas las contingencias críticas, no solo la peor?
8. ¿He descartado violaciones nuevas en otras ramas?
9. ¿Están separados los ratings normales de los de emergencia?
10. ¿He declarado el riesgo residual y las contingencias que siguen violando?
11. ¿Queda claro qué acciones están propuestas y cuáles ejecutadas?
12. ¿He indicado el paso siguiente si el alivio no es suficiente?

## Continuar el trabajo

- `power-grid-interconnection-analysis` para estudios de interconexión de nueva generación o almacenamiento.
- `energy-auditor` cuando la causa está en el consumo y no en la red.
- `electricidad-instalaciones` para la parte de instalación y protecciones.
- `energia-solar-fotovoltaica` si la generación que redespacha es fotovoltaica.
- `baterias-y-bms` cuando el alivio se apoya en almacenamiento.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `power-system-thermal-overload-mitigation` del repositorio
**power-agent/powerskills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/power-agent/powerskills/HEAD/powerskills-engineering/skills/thermal-overload-mitigation/SKILL.md