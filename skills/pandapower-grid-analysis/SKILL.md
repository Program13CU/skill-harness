---
name: pandapower-grid-analysis
description: "Flujo de trabajo para estudiar redes eléctricas con pandapower: cargar o crear la red, inspeccionar barras, líneas, transformadores, generadores, cargas e interruptores, resolver el flujo de potencia en alterna del caso base y, solo después, cribar contingencias N-1 por violaciones de tensión o sobrecarga. Actívala con 'corre un flujo de carga', 'revisa este caso', '¿hay algo sobrecargado?', 'analiza case39.json' o 'pantalla N-1'."
category: energia
tags: ["pandapower", "flujo-de-potencia", "red-electrica", "contingencias", "python", "simulacion", "tension"]
---

# Análisis de red con pandapower

Toda la skill se apoya en un orden que no se salta: primero el modelo de red y un caso base que converge, y solo después el análisis de contingencias. Un N-1 montado sobre un caso base que no cuadra produce una lista de violaciones que nadie puede interpretar.

## Cuándo usar
- Hay que cargar, construir o inspeccionar una red de pandapower.
- Toca resolver un flujo de potencia en alterna y leer tensiones de barra o cargas de línea y transformador.
- Se quiere una primera criba de contingencias N-1.
- El usuario dice «flujo de carga», «revisa este caso», «¿hay algo sobrecargado?» o nombra un archivo como `case39.json`.
- Hay que decidir si el problema detectado merece un estudio de mitigación.

Si el problema ya está acotado a una sobrecarga térmica, una violación de tensión o un fallo de convergencia, pasa directo al manual de mitigación correspondiente en vez de repetir el caso base.

## Escalera de herramientas
1. `load_network(file_path)` para una red existente, o `create_empty_network()` si hay que armarla.
2. `get_network_info()` para ver barras, líneas, transformadores, generadores, cargas e interruptores.
3. `run_power_flow(...)` para fijar el punto de operación base.
4. `run_contingency_analysis(...)` solo cuando el caso base converge y los límites de monitorización están claros.

```text
load_network("case39.json")   -> 39 buses, 34 lines, 12 transformers, 10 generators
get_network_info()            -> slack bus, switch states, rating fields
run_power_flow()              -> converged; report min/max res_bus.vm_pu and worst loading_percent
run_contingency_analysis()    -> ranks N-1 outages by the violations each one causes
```

Con `case39.json` el arranque devuelve 39 barras, 34 líneas, 12 transformadores y 10 generadores. Antes de lanzar contingencias, lee los números del caso base: tensión mínima y máxima en `res_bus.vm_pu` y el peor `loading_percent` de la red.

## Reglas de trabajo
- No se lanzan contingencias antes de revisar tensiones y cargas del caso base.
- pandapower sirve para viabilidad en alterna y criba rápida; se escala a otro estudio solo cuando la pregunta lo exige.
- Cita siempre el número que dispara la alarma: barra y `vm_pu`, o elemento y `loading_percent`. «Hay violaciones» no es un hallazgo.
- `get_network_info()` antes de tocar nada: confirma barra slack, estado de interruptores y campos de capacidad. Sin eso, los resultados se leen mal.

## Cuándo escalar
El resultado del caso base se traduce en un estudio posterior concreto. Conviene decir qué observación lo dispara y con qué valor.

| Observación | Estudio que lo resuelve |
|---|---|
| `res_bus.vm_pu` por debajo de 0.95 o por encima de 1.05 | mitigación de violación de tensión |
| `loading_percent` de `res_line` o `res_trafo` por encima de 100 | mitigación de sobrecarga térmica |
| El análisis N-1 marca alguna violación o isla la red | mitigación de contingencias |
| `run_power_flow` no converge | mitigación de fallo de convergencia |
| El estudio es integración de recursos distribuidos (fotovoltaica, almacenamiento) en distribución | capacidad de acogida de recursos distribuidos |

## Recursos de la skill
- `case39.json`: red de prueba lista para usar.
- `scripts/network_analysis.py`: revisión estructurada del caso base.
- `scripts/contingency_analysis.py`: criba N-1 local.

## Entregable
- La red cargada y si el caso base convergió.
- Los hallazgos clave de tensión o de carga, con sus números.
- Si el trabajo de contingencia o de mitigación queda justificado o no.

## Errores típicos
- Lanzar el análisis N-1 antes de comprobar que el caso base converge.
- Leer tensiones sin haber confirmado antes la barra slack y los interruptores.
- Reportar «hay violaciones» sin barra, valor ni contingencia.
- Confundir el flujo de potencia en alterna con un estudio de estabilidad o de cortocircuito.
- Estudiar contingencias cuando el problema real es de convergencia.
- Dar por bueno un caso base sin revisar el peor `loading_percent`.
- Aplicar un umbral de tensión o de carga distinto del que exige la normativa del operador.
- Escalar a un estudio de mitigación sin citar el número que lo justifica.
- Tratar un caso de distribución con recursos distribuidos como si fuera transporte.
- Reutilizar conclusiones de otro caso porque «la red es parecida».

## Checklist antes de entregar
1. ¿Se cargó la red correcta y se confirmó su contenido con `get_network_info()`?
2. ¿El caso base converge?
3. ¿Se registró el mínimo y el máximo de `res_bus.vm_pu`?
4. ¿Se registró el peor `loading_percent` de líneas y transformadores?
5. ¿Los límites de monitorización están definidos antes de las contingencias?
6. ¿El N-1 se lanzó solo después del caso base?
7. ¿Cada hallazgo va con barra o elemento y valor numérico?
8. ¿Está identificado el estudio de mitigación que corresponde a cada observación?
9. ¿Se distinguió un problema de convergencia de uno de violación?
10. ¿Se comprobó si el caso es de transporte o de distribución con recursos distribuidos?
11. ¿Se indica si hace falta contingencia o mitigación, o si el caso está limpio?
12. ¿Se anotó qué habría que recalcular si cambian los supuestos?

## Continuar el trabajo
- `power-grid-interconnection-analysis`: si la red va a recibir generación o almacenamiento nuevo.
- `energy-auditor`: cuando el estudio de red acompaña a una auditoría energética de planta.
- `energia-solar-fotovoltaica`: para modelar correctamente la parte fotovoltaica.
- `baterias-y-bms`: si el caso incluye almacenamiento y su control.
- `electricidad-instalaciones`: para el lado de instalación y protecciones del punto analizado.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `pandapower-grid-analysis` del repositorio
**power-agent/powerskills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/power-agent/powerskills/HEAD/powerskills-tool/skills/pandapower/SKILL.md
