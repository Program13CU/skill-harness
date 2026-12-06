---
name: egret-power-optimization
description: "Optimización y despacho de mercado eléctrico con Egret a través de PowerMCP: empieza por DC-OPF para cribar viabilidad y congestión, sube a AC-OPF cuando importan tensión y reactiva, y llega a unit commitment solo con horizonte, reservas y compromiso de unidades ya definidos. Traduce el resultado a restricciones activas y siguiente paso. Úsala con 'cuál es el despacho más barato', 'compromete las unidades', 'comprueba la congestión' o 'es factible este programa'."
category: energia
tags: ["energia", "red-electrica", "optimizacion", "despacho", "unit-commitment", "congestion", "egret", "powermcp"]
---

# Optimización de despacho con Egret

Regla de entrada: el modelo más barato que responda a la pregunta. No se arranca
un unit commitment cuando basta un OPF de una sola instantánea.

## Cuándo usar

- Hay que resolver un despacho económico sobre un caso de red y no se sabe qué
  formulación usar.
- Se pregunta si un programa es factible, cuánto cuesta o dónde está la congestión.
- Toca comprometer unidades con horizonte temporal y reservas.
- Hay que decidir si el resultado necesita validación AC antes de darlo por bueno.
- Frases que la activan: "cuál es el despacho más barato", "compromete las
  unidades", "revisa la congestión", "es factible este programa".

Para la mitigación posterior de la restricción que salga, esta skill escala a
`power-grid-interconnection-analysis` o a `energy-auditor` según el caso; para el
modelo de red en sí, a `power-grid-interconnection-analysis`.

## La escalera de modelos

| Paso | Herramienta | Para qué | Coste |
|---|---|---|---|
| 1 | `solve_dc_opf(case_file, solver, return_results)` | Cribado rápido de viabilidad y congestión; lineal, sin tensión ni reactiva | Bajo |
| 2 | `solve_ac_opf(case_file, solver, return_results)` | Cuando importan tensiones y reactiva de verdad | Medio |
| 3 | `solve_unit_commitment_problem(case_file, solver, mipgap, timelimit)` | Compromiso de unidades en un horizonte, con binarias y reservas | Alto |

- **DC-OPF** es la aproximación lineal: da flujos activos, precios nodales y
  restricciones activas con rapidez. Es el punto de partida por defecto.
- **AC-OPF** es no lineal: añade magnitudes de tensión y potencia reactiva. Se
  paga en tiempo de solver y en fragilidad de convergencia.
- **Unit commitment** es un problema entero mixto sobre un horizonte: arranques,
  paradas, mínimos técnicos y reservas. El `mipgap` y el `timelimit` son parte del
  contrato, no un detalle de ejecución.

## Contrato del estudio antes de resolver

Antes de lanzar nada, deja fijado y por escrito:

1. **Formato y nombre del caso** que se va a resolver.
2. **Solver** concreto y versión.
3. **Horizonte temporal** del estudio y su resolución (instantánea, hora, día).
4. **Lógica de reservas** si el estudio es de compromiso.
5. **Supuestos de compromiso**: mínimos técnicos, rampas, costes de arranque.

Sin esos cinco puntos, el resultado no es interpretable y la comparación entre
corridas no significa nada.

## Reglas de trabajo

- Confirma formato, solver y horizonte antes de resolver.
- Usa DC-OPF primero salvo que la pregunta dependa explícitamente de viabilidad AC.
- Trata el unit commitment como un estudio caro: exige un objetivo operativo claro.
- Valida en AC cualquier arreglo de despacho prometedor cuando haya límites de
  tensión en juego.
- Cita siempre la restricción activa o la causa de infactibilidad; "falló" no es
  un resultado.

## Disparadores de escalada

| Observación | Escalar a |
|---|---|
| OPF o UC infactible, corto de reservas o implausiblemente caro | `operations-planning-mitigation` |
| Tensión de barra en AC-OPF fuera de [0.95, 1.05] pu | `voltage-violation-mitigation` |
| Un límite de rama se activa de forma persistente en todo el horizonte | `thermal-overload-mitigation` |

## Cómo leer el resultado

- **Restricciones activas**: qué límite está mordiendo (rama, generación, rampa,
  reserva). Es la información que se lleva a la conversación, no el coste total.
- **Precios nodales**: si un nodo se desacopla del resto, hay congestión; si el
  precio se pega al coste marginal, el sistema va holgado.
- **Infactibilidad**: no se reporta "no converge". Se identifica el conjunto de
  restricciones que se contradicen y se nombra.
- **Calidad del óptimo**: en unit commitment, el `mipgap` alcanzado decide si el
  número sirve para decidir o solo para orientar.
- **Comparación entre corridas**: solo es válida si caso, solver y horizonte son
  idénticos.

## Entregable

- El caso, el solver y el tipo de estudio.
- Las restricciones limitantes o los compromisos entre variables.
- Si el siguiente paso es validación AC, escalada a UC o mitigación.

## Errores típicos

- Lanzar unit commitment para una pregunta de una sola hora.
- Resolver sin declarar horizonte y comparar después resultados incomparables.
- Aceptar un resultado DC-OPF cuando la pregunta real era de tensión.
- Reportar "infactible" sin decir qué restricción se contradice.
- Dar por bueno un UC con `mipgap` enorme y llamarlo óptimo.
- Ignorar la reserva y descubrir el problema en la operación real.
- Cambiar de solver entre corridas y atribuir la diferencia al despacho.
- Validar el arreglo en DC y no en AC cuando había límites de tensión.
- Entregar el coste total sin nombrar la restricción activa.
- Presentar el despacho sin declarar supuestos de compromiso.

## Checklist antes de entregar

1. ¿Están declarados caso, solver y formato?
2. ¿El horizonte y su resolución son explícitos?
3. ¿La formulación elegida es la mínima que responde a la pregunta?
4. ¿Se justifica por qué no se usó AC-OPF, o por qué sí?
5. ¿Si hubo unit commitment, se declararon `mipgap`, `timelimit` y reservas?
6. ¿Se nombró la restricción activa o la causa de infactibilidad?
7. ¿Las tensiones AC están dentro de [0.95, 1.05] pu o se reportó la violación?
8. ¿El siguiente paso propuesto es AC, UC o mitigación, y por qué?
9. ¿Las corridas comparadas comparten caso, solver y horizonte?
10. ¿El entregable sirve a quien decide, sin jerga de solver?

## Continuar el trabajo

- `power-grid-interconnection-analysis` para estudios de red y mitigación de impacto.
- `energy-auditor` si el análisis deriva en eficiencia de proceso.
- `energy-procurement-strategy` cuando el resultado alimenta una compra de energía.
- `baterias-y-bms` si el despacho incluye almacenamiento.
- `python-profesional` para automatizar las corridas desde scripts.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `egret-power-optimization` del repositorio
**power-agent/powerskills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/power-agent/powerskills/HEAD/powerskills-tool/skills/egret/SKILL.md