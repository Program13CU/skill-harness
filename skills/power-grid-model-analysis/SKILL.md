---
name: power-grid-model-analysis
description: "Análisis estacionario de redes de distribución con la librería power_grid_model: flujo de potencia simétrico y trifásico, estimación de estado con sensores, cortocircuito según IEC 60909, simulaciones por lotes de series temporales y contingencias N-1 sobre arrays estructurados de numpy. Úsala cuando pidan 'calcula el flujo de potencia', 'estima el estado con estas medidas' o 'simula el cortocircuito de la red'."
category: energia
tags: ["energia", "red-electrica", "flujo-de-potencia", "python", "numpy", "cortocircuito", "estimacion-de-estado"]
---

# Análisis de redes con Power Grid Model

`power_grid_model` es una librería de cálculo en C++ con interfaz Python para análisis estacionario de redes de distribución. Trabaja sobre arrays estructurados de numpy con un modelo de datos en diccionario y cubre cálculo simétrico (equivalente monofásico) y asimétrico (trifásico completo). Referencia manejada aquí: v1.13.193, licencia MPL-2.0.

## Cuándo usar

- Flujo de potencia con Newton-Raphson o métodos iterativos sobre una red eléctrica.
- Estimación de estado a partir de medidas de sensores.
- Corrientes de cortocircuito según IEC 60909.
- Simulación por lotes: series temporales, barridos de parámetros o contingencias N-1.
- Construcción de modelos con los tipos de componente de la librería (nodo, línea, transformador, fuente, carga).

Para optimización y despacho de mercado usa `egret-power-optimization`; para interconexión de nueva generación, `power-grid-interconnection-analysis`; para sobrecargas y congestión, `power-system-thermal-overload-mitigation`. Si el estudio es de otra librería de simulación, `pandapower-grid-analysis`.

## Modelo de datos

- Formato de entrada: un diccionario `dict[str, np.ndarray]` de arrays estructurados creados con `initialize_array(tipo_de_dataset, tipo_de_componente, forma)`.
- Tipos de dataset: `input`, `update`, `sym_output`, `asym_output`, `sc_output`.
- Los identificadores deben ser **únicos en todo el escenario**, no solo dentro de su tipo de componente.
- `initialize_array` deja centinelas (NaN o mínimo entero) en los campos opcionales. Que un campo opcional quede así es normal; que quede así un campo obligatorio, no.

```python
from power_grid_model import PowerGridModel, LoadGenType, initialize_array

node = initialize_array('input', 'node', 2)
node['id'] = [1, 2]; node['u_rated'] = [10.5e3, 10.5e3]

line = initialize_array('input', 'line', 1)
line['id'] = [3]; line['from_node'] = [1]; line['to_node'] = [2]
line['from_status'] = [1]; line['to_status'] = [1]
line['r1'] = [0.25]; line['x1'] = [0.2]; line['c1'] = [10e-6]; line['tan1'] = [0.0]

sym_load = initialize_array('input', 'sym_load', 1)
sym_load['id'] = [4]; sym_load['node'] = [2]; sym_load['status'] = [1]
sym_load['type'] = [LoadGenType.const_power]
sym_load['p_specified'] = [2e6]; sym_load['q_specified'] = [0.5e6]

source = initialize_array('input', 'source', 1)
source['id'] = [5]; source['node'] = [1]; source['status'] = [1]; source['u_ref'] = [1.0]

input_data = {'node': node, 'line': line, 'sym_load': sym_load, 'source': source}

model = PowerGridModel(input_data, system_frequency=50.0)
result = model.calculate_power_flow()
# result['node'] trae id, energized, u_pu, u_angle, u, p, q
```

`system_frequency` importa: con 60 Hz el cálculo de impedancias cambia y los resultados no son comparables.

## Cálculos disponibles

| Cálculo | Método | Cuándo |
|---|---|---|
| Flujo de potencia | `calculate_power_flow()` | Estado de la red con cargas y generación dadas |
| Estimación de estado | `calculate_state_estimation()` | Hay medidas reales, no un caso base |
| Cortocircuito | `calculate_short_circuit()` | Dimensionar protecciones y verificar IEC 60909 |
| Lote | los tres con `update_data` | Series temporales, barridos y N-1 |

Symmetry se elige con `symmetric=True` (por defecto, equivalente monofásico) o `symmetric=False` (sistema abc completo, exige parámetros de secuencia cero).

## Lotes y contingencias

- Pasa `update_data` para ejecutar muchos escenarios en una sola llamada: array denso bidimensional o diccionario CSR disperso.
- Pasa una `list[BatchDataset]` cuando necesites producto cartesiano de dimensiones, por ejemplo serie temporal por contingencia.
- Para series temporales usa lotes densos (escenarios independientes); para N-1, lotes dispersos (dependientes del caso base).
- Con lotes grandes, `threading=0` para usar todos los núcleos disponibles.

## Estimación de estado y cortocircuito

- La estimación exige observabilidad: al menos un sensor de tensión y `n_measurements >= 2 * n_nodes - 1`. Si falta, el cálculo lanza `NotObservableError` en ejecución.
- El cortocircuito devuelve siempre salida asimétrica, sea cual sea el tipo de falta. Una falta trifásica también produce arrays por fase.

## Reglas de modelado y cambios de versión

- **Valida antes de construir el modelo.** Muchos errores de datos (impedancias mal puestas, nodos aislados) no lanzan excepción: producen resultados silenciosamente falsos. Usa `assert_valid_input_data` o `validate_input_data` del módulo de validación.
- El cambiador de tomas no calcula la relación: `generic_branch.k` es la relación fuera de la nominal y hay que fijarla a mano.
- Los cálculos asimétricos requieren parámetros de secuencia cero (`r0`, `x0`, `c0`) en líneas y configuraciones de devanado adecuadas en transformadores. `generic_branch` no admite modo asimétrico.
- Los reguladores de tensión actúan sobre la potencia reactiva de las cargas conectadas y solo funcionan con Newton-Raphson. No conviven con reguladores de tomas en el mismo modelo. Desde v1.13.193 los límites `q_min` y `q_max` recortan la reactiva y conmutan el nodo de PV a PQ; la carga o generación regulada debe ser de tipo potencia constante.
- Las ramas con `from_node == to_node` son entrada válida desde v1.13.107 en línea, enlace, transformador, `generic_branch` y `asym_line`; un transformador de tres devanados sigue exigiendo tres nodos distintos.
- En `asym_line`, los términos mutuos admiten cero desde v1.13.107; los diagonales siguen siendo estrictamente positivos.
- Los enlaces son conexiones ideales desde v1.13.167 (los nodos enlazados se funden en nodos topológicos y los flujos se reconstruyen después), salvo que haya sensores de inyección en nodo.
- `sk`, `rx_ratio` y `z01_ratio` de la fuente son actualizables en lotes desde v1.13.54: sirven para barridos de impedancia de fuente.
- `MeasuredTerminalType.node` está obsoleto desde v1.13.65 y no representa un terminal físico. Las clases de error `InvalidBranch` y `InvalidBranch3` están obsoletas desde v1.13.87.
- La versión del núcleo C++ se lee en `power_grid_model.__version__` desde v1.13.70: úsala en las comprobaciones en tiempo de ejecución.

## Arranque de Newton-Raphson y diagnóstico

- `calculate_power_flow(calculation_initialization=...)` acepta `default` (0, que en NR equivale a `linear`), `flat` (1), `linear` (2) y `average_source` (3). Prueba `flat` cuando NR diverja en redes malladas con generación remota.
- El logger captura texto de depuración y tiempos por fase en `log.output`:

```python
import logging
from power_grid_model import Logger, LoggerType

with Logger(LoggerType.info, python_logger=None, python_logging_level=logging.INFO) as log:
    result = model.calculate_power_flow()
print(log.output)
```

Es opcional y sin coste cuando no se usa; `LoggerType.benchmark` da los tiempos.

## Errores típicos

- Construir el modelo sin validar y perseguir después resultados imposibles.
- Dejar campos obligatorios con el centinela de `initialize_array`.
- Repetir identificadores entre tipos de componente.
- Lanzar un cálculo asimétrico con un modelo sin parámetros de secuencia cero.
- Mezclar reguladores de tensión y reguladores de tomas en el mismo modelo.
- Esperar salida simétrica de un cálculo de cortocircuito.
- Estimar el estado con menos medidas de las que pide la observabilidad.
- Usar `generic_branch` en modo asimétrico.
- Ignorar `system_frequency` y comparar resultados de 50 y 60 Hz.
- Usar lotes densos para N-1, donde los escenarios dependen del caso base.
- Fijar la relación de transformación a partir de las tensiones de nodo en lugar de `k`.
- Suponer que un valor raro es un fallo del solver cuando es un error de datos.

## Checklist antes de entregar

1. ¿Está validada la entrada con la API de validación antes de calcular?
2. ¿Los identificadores son únicos en todo el escenario?
3. ¿Todos los campos obligatorios tienen valor y no centinela?
4. ¿El modo es simétrico o asimétrico, y el modelo tiene los parámetros que ese modo exige?
5. ¿La frecuencia del sistema coincide con la del estudio?
6. ¿Los cambiadores de tomas tienen `k` fijado explícitamente?
7. ¿El tipo de lote elegido corresponde al análisis (denso para series, disperso para N-1)?
8. ¿La estimación de estado cumple el mínimo de medidas?
9. ¿El cortocircuito se interpreta como salida asimétrica?
10. ¿Se revisó la versión de la librería frente a los cambios de comportamiento citados?
11. ¿Los resultados se contrastaron con un caso conocido antes de sacar conclusiones?

## Continuar el trabajo

- `pandapower-grid-analysis` para contrastar resultados con otra librería de simulación.
- `egret-power-optimization` si el estudio pasa de análisis a despacho y optimización.
- `power-system-thermal-overload-mitigation` para actuar sobre sobrecargas detectadas.
- `power-grid-interconnection-analysis` para estudios de conexión de nueva generación.
- `baterias-y-bms` si el escenario incluye almacenamiento.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `power-grid-model-analysis` del repositorio
**datathings/marketplace** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/datathings/marketplace/HEAD/plugins/powergridmodel/skills/powergridmodel/SKILL.md