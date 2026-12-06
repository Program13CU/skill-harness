---
name: renewable-energy-planning-logistics
description: "Planifica la cadena de suministro y la logística de proyectos renovables: abastecimiento de módulos e inversores, transporte de gran tonelaje de palas y nacelles, secuenciación de grúas con ventanas de viento, O&M preventiva y previsión de generación solar y eólica. Úsala cuando pidan 'planificar un parque solar', 'logística de aerogeneradores' o 'capacidad de una planta renovable'."
category: energia
tags: ["renovables", "solar", "eolica", "logistica", "suministro", "optimizacion", "o-m"]
---

# Planificación y logística de energía renovable

El trabajo es diseñar la cadena de suministro, la logística y la operación de instalaciones eólicas y solares equilibrando coste, fiabilidad, sostenibilidad y conexión a red.

## Cuándo usar

- Hay que planificar el suministro de módulos, inversores y estructura de un proyecto solar.
- Hay que mover palas, nacelles o secciones de torre y no está claro qué permisos ni qué ruta hacen falta.
- Se prepara el calendario de instalación con grúas y ventanas meteorológicas.
- Se define el plan de O&M o se quiere pasar de mantenimiento correctivo a predictivo.
- Se necesita una previsión de generación o evaluar el punto de conexión a la red.
- Para la operación eléctrica de la red una vez conectada, usa `power-grid-interconnection-analysis` o `energia-solar-fotovoltaica`.

## Evaluación inicial

Antes de modelar nada, fija estos cuatro bloques:

1. **Tecnología y escala**: solar PV, eólica, hidráulica, biomasa o geotermia; residencial, comercial o utility-scale; modelo de panel o de turbina; ubicaciones.
2. **Fase**: planificación, construcción u operación; hitos y plazos; si es greenfield o hay infraestructura; estado de la conexión a red.
3. **Alcance de la cadena**: fabricación y compra, transporte, instalación y puesta en marcha, O&M.
4. **Objetivos y restricciones**: coste, plazo o sostenibilidad como prioridad; presupuesto y financiación; requisitos regulatorios e incentivos; condicionantes ambientales o sociales.

## Cadena de suministro de punta a punta

| Tramo | Actividades | Riesgo típico |
|---|---|---|
| Aguas arriba (fabricación) | materias primas (silicio, tierras raras, acero), componentes, control de calidad, gestión de proveedores | escasez de componentes, aranceles |
| Intermedio (logística) | transporte marítimo (contenedor, carga pesada), transporte terrestre, almacén e intermediación, aduanas | congestión portuaria, permisos |
| Aguas abajo (instalación y operación) | preparación del sitio, montaje y puesta en marcha, conexión y pruebas, O&M | ventanas de viento, retrasos de interconexión |

## Solar: componentes y modelo de suministro

Componentes: módulos fotovoltaicos, inversores, estructura y rieles, cableado y conectores, monitorización.

Modelo de optimización de red proveedor → almacén → proyecto, con variables de flujo continuas:

```python
from pulp import LpProblem, LpVariable, LpMinimize, lpSum, LpStatus, value, PULP_CBC_CMD

prob = LpProblem("Solar_Supply_Chain", LpMinimize)
x = {(s, w): LpVariable(f"sup_{s}_wh_{w}", lowBound=0)
     for s in range(len(suppliers)) for w in range(len(warehouses))}
y = {(w, p): LpVariable(f"wh_{w}_prj_{p}", lowBound=0)
     for w in range(len(warehouses)) for p in range(len(projects))}

# coste = transporte proveedor-almacen + almacenaje + almacen-proyecto
prob += lpSum(costs["transport_supplier_warehouse"] * dist(s, w) * x[s, w]
              for (s, w) in x) \
      + lpSum(warehouses[w]["cost_per_mw"] * lpSum(x[s, w] for s in range(len(suppliers)))
              for w in range(len(warehouses))) \
      + lpSum(costs["transport_warehouse_project"] * dist(w, p) * y[w, p]
              for (w, p) in y)
```

Restricciones que no se pueden olvidar:

- capacidad de cada proveedor en MW;
- capacidad de cada almacén;
- balance de cada almacén: lo que entra es lo que sale;
- demanda de cada proyecto satisfecha.

- Costes de referencia del modelo original: 0.50 USD por MW y milla en el tramo proveedor-almacén, 2.00 USD en almacén-proyecto, y 1 000 USD por MW de almacenaje.
- La distancia se calcula con la aproximación euclídea × 69 para pasar grados a millas; sustituirla por distancia de ruta real cambia el resultado.
- Para programar la instalación, el modelo añade una variable binaria por proyecto, cuadrilla y día, y minimiza la suma de fechas de fin.

## Eólica: componentes y transporte de gran tonelaje

| Componente | Dimensiones típicas | Restricción de transporte |
|---|---|---|
| Torre | 3-4 secciones, 80-120 m en total | longitud máxima 40 m por sección, 80 t, ancho de vía 4.5 m |
| Nacelle | 50-100 t | 100 t, requiere grúa, pendiente máxima 8 %, puente de 150 t |
| Palas | 3 por turbina, 50-80 m cada una | 80 m, 25 t, remolque especial, gálibo, ancho de vía 5 m |

- Velocidad media de transporte pesado: 20 mph; coste base de 15 USD por milla.
- Permisos habituales: carga sobredimensionada (unos 5 000 USD) y liberación de servicios (unos 2 000 USD).
- La secuencia de entrega es just-in-time: cimentación 10 días antes del montaje, torre 2 días antes, nacelle 1 día antes, palas el mismo día. Cada turbina consume unos 3 días de instalación.
- No inventes el calendario: si no hay estudio de ruta, el plan es una hipótesis, no un compromiso.

### Grúas y ventanas meteorológicas

- Modela cada turbina, grúa y día como variable binaria, habilitada solo si la ventana meteorológica permite operar con grúa.
- Restricciones: cada turbina se instala exactamente una vez; una grúa hace como mucho una turbina al día; el makespan es la máxima fecha de fin.
- El viento es la restricción real: una ventana perdida desplaza la grúa y con ella toda la secuencia.

## O&M

- Mantenimiento preventivo: variable binaria por activo, plan y día; frecuencia exigida por tipo de activo; tope de cuadrillas por día (el modelo original usa 3); sin solapes en el mismo activo.
- El coste no es solo el del mantenimiento: incluye la producción perdida (capacidad MW × horas de parada × precio por MWh).
- Mantenimiento predictivo: clasificador de bosque aleatorio sobre vibración, temperatura, potencia, antigüedad y horas de operación, con etiqueta «fallo en los próximos 30 días». El umbral del ejemplo marca riesgo alto a partir de 0.7 de probabilidad.
- La precisión del modelo se reporta junto con la importancia de variables; sin eso no se puede defender la decisión.

## Previsión de generación

- Solar: regresión de gradiente boosting sobre irradiancia, nubosidad, temperatura, hora, mes y máximo teórico estacional. Reporta R² y importancia de variables, no solo la curva.
- Eólica: curva de potencia por turbina. En el ejemplo, arranque a 3 m/s, potencia nominal a 12 m/s y parada a 25 m/s, con relación cúbica entre arranque y nominal.
- El factor de capacidad sale de la media de generación entre la potencia nominal total; úsalo como contraste, no como promesa.

### Conexión a red

- Elige subestación minimizando coste de conexión más coste de línea; en el modelo original la línea se valora a 1 000 000 USD por milla.
- Solo son candidatas las subestaciones con capacidad disponible mayor o igual a la potencia del proyecto.
- La cola de interconexión es un riesgo de calendario: se ataca con estudios y solicitudes tempranas, no con optimización.

## Herramientas

- Optimización: PuLP, Pyomo, CVXPY.
- Solar y viento: pvlib, windpowerlib, solarpy.
- Previsión: scikit-learn, xgboost, lightgbm, prophet, statsmodels.
- Geoespacial: geopandas, rasterio, pyproj.
- Comercial: PVsyst, WindPRO, RETScreen, HOMER, Greenbyte, 3TIER, SCADA, SAP S/4HANA, Oracle Primavera.

## Desafíos y soluciones

| Desafío | Solución |
|---|---|
| Roturas de suministro | doble fuente, stock de seguridad, contratos largos, visibilidad de la cadena |
| Transporte sobredimensionado | estudio de ruta, mejora de infraestructura, diseño modular, entrega en secuencia |
| Instalación dependiente del clima | análisis de ventanas, colchones de calendario, previsión y monitorización |
| Retrasos de interconexión | estudios tempranos, almacenamiento asociado, PPA, planificación de transmisión |
| Acceso para mantenimiento | predictivo, unidades móviles, stock de repuestos, diagnóstico remoto |

### Entregable

- Resumen ejecutivo: tipo, capacidad, ubicación, coste total, calendario, estrategia de suministro y enfoque de riesgo.
- Tabla de suministro por componente: proveedor, plazo, coste y fecha de entrega.
- Tabla de logística: origen, modo, ruta, duración y coste.
- Calendario de instalación por fases, con fechas de inicio y fin y actividades clave.
- Matriz de riesgo con impacto, probabilidad y mitigación.

## Errores típicos

- Planificar sin fijar antes la tecnología, la escala y la fase del proyecto.
- Ignorar el plazo de entrega del proveedor y descubrirlo en la ruta crítica.
- Calcular distancias en línea recta y presentarlas como ruta de transporte.
- Olvidar el permiso de carga sobredimensionada o el gálibo de las palas.
- Programar grúas sin consultar la ventana de viento.
- Contar el coste de O&M sin la producción perdida durante la parada.
- Entrenar el modelo predictivo y no reportar su precisión.
- Prometer factor de capacidad con la curva teórica en vez de con datos del sitio.
- Elegir subestación sin comprobar capacidad disponible.
- Entregar tablas de coste sin fecha ni plazo asociado.

## Checklist antes de entregar

1. ¿Están declarados tecnología, escala, fase y ubicación?
2. ¿Cada componente crítico tiene proveedor, plazo y fecha?
3. ¿Las restricciones de capacidad y balance del modelo están escritas?
4. ¿La distancia usada es de ruta real o está etiquetada como aproximación?
5. ¿Los permisos de transporte están identificados y valorados?
6. ¿El calendario de grúas respeta las ventanas meteorológicas?
7. ¿El coste de O&M incluye producción perdida?
8. ¿La previsión reporta error o R² y no solo la curva?
9. ¿La subestación elegida tiene capacidad suficiente y coste de línea calculado?
10. ¿La matriz de riesgo tiene mitigación concreta por fila?
11. ¿El entregable permite decidir sin volver a abrir el modelo?

## Continuar el trabajo

- `energia-solar-fotovoltaica`: para el dimensionado eléctrico de la planta.
- `power-grid-interconnection-analysis`: para el estudio de interconexión y sus mitigaciones.
- `baterias-y-bms`: si el proyecto incluye almacenamiento.
- `negocio-transporte-logistica`: para la operativa de transporte y aduanas.
- `estudios-factibilidad-inversiones`: para la evaluación económica del proyecto.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `renewable-energy-planning-logistics` del repositorio
**kishorkukreja/awesome-supply-chain** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/kishorkukreja/awesome-supply-chain/HEAD/skills/renewable-energy-planning/SKILL.md