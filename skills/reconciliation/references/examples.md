# Conciliación — Ejemplos resueltos

## Contenido

1. [Ejemplo 1: Diseño de un proceso de conciliación diaria para un RIA multicustodio](#ejemplo-1-diseño-de-un-proceso-de-conciliación-diaria-para-un-ria-multicustodio) — calendario automatizado de ingesta y casación, revisión de excepciones, documentación SOC 2, objetivos de KPI
2. [Ejemplo 2: Investigación y resolución de un patrón de descuadres de posición relacionados con acciones societarias](#ejemplo-2-investigación-y-resolución-de-un-patrón-de-descuadres-de-posición-relacionados-con-acciones-societarias) — categorización de los descuadres por tipo de evento, causa raíz en el momento de entrega del proveedor, medidas correctivas
3. [Ejemplo 3: Construcción de una automatización de la conciliación con procesamiento basado en excepciones](#ejemplo-3-construcción-de-una-automatización-de-la-conciliación-con-procesamiento-basado-en-excepciones) — requisitos, selección de herramientas, mapeo de normalización, ejecución en paralelo, métricas en régimen estable

## Ejemplo 1: Diseño de un proceso de conciliación diaria para un RIA multicustodio

**Escenario:** Un RIA gestiona 1.200 millones de dólares en activos repartidos en 2.400 cuentas en dos custodios (Schwab y Fidelity, aproximadamente el 60% y el 40% de las cuentas respectivamente). La firma utiliza Orion como sistema de gestión de carteras. El proceso de conciliación actual es semimanual: un analista de operaciones descarga cada mañana los ficheros de posiciones de cada custodio, los carga en una hoja de cálculo y los compara con una exportación de posiciones de Orion. El proceso lleva aproximadamente 3.5 horas al día e identifica habitualmente entre 30 y 60 descuadres, de los cuales aproximadamente la mitad son diferencias temporales que se resuelven al día siguiente. La firma quiere diseñar un proceso de conciliación diaria automatizado que reduzca el esfuerzo manual, ofrezca un seguimiento coherente de los descuadres y satisfaga a los auditores SOC 2 de la firma.

**Consideraciones de diseño:**
- La firma necesita conciliar posiciones, efectivo y operaciones a diario frente a ambos custodios.
- Los ficheros de Schwab llegan a las 4:00 AM ET; los de Fidelity, a las 3:00 AM ET.
- Los datos de fin de día de posiciones y operaciones de Orion están disponibles a las 5:00 AM ET, una vez completado el proceso por lotes nocturno.
- La firma cuenta con un equipo de operaciones de dos personas que también se encarga de la negociación y del servicio al cliente, por lo que la conciliación no debe consumir más de 1 hora de tiempo de analista al día en condiciones normales.
- El auditor SOC 2 exige evidencia de conciliación diaria, seguimiento de los descuadres con su antigüedad y documentación de la resolución de cada descuadre.

**Análisis:**

Fase 1 — Ingesta y casación automatizadas de datos (previo a la apertura del mercado, sin intervención humana):

La firma configura el módulo de conciliación integrado de Orion (o una herramienta de conciliación de terceros, como Advent Geneva, IVP Reconciliation o una solución desarrollada a medida) para ingerir automáticamente los ficheros de los custodios. El sistema realiza los siguientes pasos sin intervención manual:
- 3:00-4:00 AM: recuperar los ficheros de posiciones, operaciones y efectivo de Fidelity y Schwab mediante SFTP.
- 5:00-5:30 AM: recuperar las extracciones de fin de día de posiciones y operaciones de Orion.
- 5:30-6:00 AM: normalizar los datos de los custodios a un formato común (mapear los identificadores de valores mediante una referencia cruzada de CUSIP, traducir los códigos de tipo de operación, estandarizar los formatos de fecha).
- 6:00-6:30 AM: ejecutar la casación automatizada: comparar posiciones (número de acciones por valor y por cuenta), saldos de efectivo (efectivo liquidado más liquidaciones pendientes) y operaciones (casadas por valor, cuenta, cantidad y fecha de negociación).
- 6:30-6:45 AM: aplicar las reglas de resolución automática: marcar las diferencias temporales que siguen el patrón conocido de desfase de un día por liquidación, aceptar automáticamente las diferencias de redondeo dentro de la tolerancia de efectivo de $1.00 y aceptar automáticamente las diferencias de precios dentro de la tolerancia de valor de mercado de 5 puntos básicos.
- 6:45-7:00 AM: generar el informe diario de excepciones con todos los elementos no casados y fuera de tolerancia.

Fase 2 — Revisión de excepciones (7:00-8:00 AM, un analista):

El analista de operaciones revisa el informe de excepciones. En régimen estable, el volumen esperado de excepciones tras la casación y la resolución automáticas es de 5 a 15 elementos al día (frente a los 30-60 del proceso manual actual). Para cada excepción, el analista sigue la secuencia de investigación descrita en la sección 4 de Conceptos básicos: comprobar las operaciones pendientes, revisar el calendario de acciones societarias, verificar los mapeos de identificadores de valores y buscar operaciones manuales. La mayoría de las excepciones deberían poder resolverse en 5-15 minutos cada una.

Fase 3 — Documentación y reporting:

Cada descuadre y su resolución se documentan en el sistema de conciliación con los campos exigidos para la auditoría SOC 2: fecha del descuadre, categoría, gravedad, causa raíz, acción correctiva, fecha de resolución e identidad del analista. El sistema genera un informe resumen diario de conciliación que muestra: total de registros comparados, registros casados automáticamente, registros resueltos automáticamente, excepciones que requieren revisión manual, excepciones resueltas el mismo día y excepciones arrastradas (con su antigüedad). Se genera un resumen semanal para la revisión de la dirección y se conserva un resumen mensual para el auditor SOC 2.

Fase 4 — Objetivos de rendimiento y monitorización:

La firma establece los siguientes KPI de conciliación:
- Tasa de casación automática de posiciones: objetivo del 98% (dejando un 2% para excepciones de acciones societarias y de flujos de datos).
- Tasa de casación automática de operaciones: objetivo del 92%.
- Resolución de excepciones el mismo día: objetivo del 85%.
- Antigüedad máxima de los descuadres: ningún descuadre de más de 5 días hábiles sin escalar al responsable de operaciones.
- Tiempo de analista dedicado a la conciliación: objetivo inferior a 1 hora al día.

Estos KPI se siguen mensualmente y se reportan al director de cumplimiento normativo. El deterioro de cualquier métrica activa una revisión de la causa raíz y un ajuste del proceso.

## Ejemplo 2: Investigación y resolución de un patrón de descuadres de posición relacionados con acciones societarias

**Escenario:** Durante el último trimestre, el equipo de operaciones de un RIA de 600 millones de dólares ha observado que los descuadres de posición relacionados con acciones societarias representan el 45% de todos los descuadres, frente a aproximadamente el 20% del año anterior. El aumento no se explica por un mayor volumen de acciones societarias en el mercado. La firma utiliza Black Diamond como PMS y custodia sus activos en Fidelity. El responsable de operaciones pide al equipo que investigue el patrón, identifique las causas raíz e implante medidas correctivas.

**Consideraciones de diseño:**
- La firma tramita aproximadamente 80-120 acciones societarias al mes (dividendos, splits, fusiones, escisiones, ofertas públicas de adquisición).
- El PMS Black Diamond recibe datos de acciones societarias del flujo de datos de Fidelity y también de un proveedor externo de acciones societarias integrado en la plataforma.
- El equipo de operaciones tiene dos analistas que dedican aproximadamente el 30% de su tiempo a la resolución de descuadres, frente al 15% de hace un año, debido al aumento de los descuadres por acciones societarias.

**Análisis:**

Paso 1 — Recopilación de datos y categorización de los descuadres:

El responsable de operaciones extrae los datos de descuadres de los dos últimos trimestres del sistema de conciliación y categoriza los descuadres por acciones societarias según su subtipo:

| Tipo de acción societaria | Número de descuadres (T1) | Número de descuadres (T2) | Variación |
|---|---|---|---|
| Dividendos en efectivo | 12 | 15 | +25% |
| Splits de acciones | 3 | 18 | +500% |
| Fusiones / adquisiciones | 5 | 22 | +340% |
| Escisiones | 2 | 8 | +300% |
| Reinversión de dividendos (DRIP) | 8 | 14 | +75% |
| Devolución de capital | 1 | 4 | +300% |
| **Total** | **31** | **81** | **+161%** |

Los datos revelan que el aumento se concentra en los splits, las fusiones y las escisiones: tipos de acción que exigen una tramitación en varios pasos y un ajuste de la base de coste. Los descuadres por dividendos en efectivo aumentaron de forma moderada y en su mayoría están relacionados con diferencias temporales.

Paso 2 — Investigación de la causa raíz de los splits y las fusiones:

El equipo examina en detalle una muestra de 15 descuadres de splits y fusiones. Conclusiones:
- En 11 de los 15 casos, el custodio (Fidelity) tramitó la acción en la fecha de efecto, pero el PMS Black Diamond no la tramitó hasta 1-3 días hábiles después.
- El retraso se remonta a un cambio en el calendario de entrega de datos del proveedor externo de acciones societarias. Hace seis meses, el proveedor cambió su hora de entrega de las 6:00 PM ET (el día anterior a la fecha de efecto) a las 10:00 PM ET (el día de la fecha de efecto). El proceso por lotes nocturno de Black Diamond se ejecuta a las 9:00 PM ET, de modo que las acciones entregadas a las 10:00 PM no se tramitan hasta la noche siguiente, lo que crea un retraso garantizado de un día respecto al custodio.
- En 4 de los 15 casos, la acción consistía en una fusión compleja con contraprestación mixta (efectivo más acciones) y efectivo sustitutivo por acciones fraccionarias. La tramitación automática aplicó correctamente la relación de canje, pero no generó la operación de efectivo sustitutivo de las acciones fraccionarias, lo que provocó a la vez un descuadre de posición (diferencia de acciones fraccionarias) y un descuadre de efectivo (pago de efectivo sustitutivo omitido).

Paso 3 — Investigación de la causa raíz de las escisiones:

El equipo examina los 8 descuadres por escisiones. Conclusiones:
- En 6 de los 8 casos, la base de coste de la sociedad matriz no se reasignó a la entidad escindida. El PMS creó la nueva posición con el número de acciones correcto pero le asignó una base de coste de cero, mientras que el custodio asignó la base de coste utilizando la metodología de asignación prescrita por el IRS (basada en los valores de mercado razonables en la fecha de distribución). Esto generó un descuadre de base de coste, pero no un descuadre de posición.
- En 2 de los 8 casos, el PMS no llegó a crear la posición del nuevo valor escindido porque el CUSIP del nuevo valor aún no estaba en el maestro de valores de Black Diamond en el momento de la tramitación.

Paso 4 — Medidas correctivas:

El responsable de operaciones implanta los siguientes cambios:

(a) Corrección del momento de entrega del proveedor: contactar con el proveedor de datos de acciones societarias y solicitar el retorno al calendario de entrega anterior, o configurar Black Diamond para ejecutar un segundo miniproceso por lotes a las 11:00 PM ET específicamente para la tramitación de acciones societarias. Se implanta la segunda opción porque el proveedor no puede cambiar su hora de entrega para un solo cliente.

(b) Regla de efectivo sustitutivo por acciones fraccionarias: crear una comprobación posterior a la tramitación para todas las acciones de fusión y adquisición: una vez aplicada la relación de canje, verificar que la posición resultante no tenga acciones fraccionarias. Si existen acciones fraccionarias y los términos de la acción especifican efectivo sustitutivo, generar automáticamente la operación de efectivo sustitutivo.

(c) Automatización de la base de coste de las escisiones: configurar el PMS para aplicar automáticamente la reasignación de la base de coste de las escisiones utilizando los porcentajes de asignación del custodio (obtenidos del flujo de datos del custodio o de un proveedor de datos de referencia). Exigir la revisión y aprobación del analista de operaciones antes de registrar la reasignación, para detectar errores en los porcentajes de asignación.

(d) Monitorización de los CUSIP de valores nuevos: implantar una comprobación diaria de las próximas acciones societarias frente al maestro de valores del PMS. Cualquier acción que haga referencia a un CUSIP que no esté en el maestro de valores genera una alerta al equipo de operaciones, que puede añadir el valor de forma proactiva antes de la fecha de efecto.

Paso 5 — Monitorización y fijación de objetivos:

El responsable de operaciones fija el objetivo de reducir los descuadres por acciones societarias a no más del 25% del total de descuadres (frente al 45% actual) en dos trimestres. El panel de conciliación se actualiza para incluir un subinforme de descuadres por acciones societarias con las categorías anteriores, lo que permite una monitorización continua sin extracción manual de datos.

## Ejemplo 3: Construcción de una automatización de la conciliación con procesamiento basado en excepciones

**Escenario:** Un RIA en rápido crecimiento ha duplicado su número de cuentas de 1.500 a 3.000 en los últimos 18 meses sin añadir personal de operaciones. El proceso de conciliación, que era adecuado con 1.500 cuentas, ahora está desbordado. Los dos analistas de operaciones dedican 4-5 horas al día a la conciliación (repartidas entre dos custodios), lo que les deja tiempo insuficiente para otras tareas de operaciones (negociación, servicio al cliente, mantenimiento de cuentas). La tasa de descuadres de conciliación de la firma ha subido del 1.5% al 4% de las cuentas, ya que los analistas recortan pasos para gestionar el volumen. El director de operaciones decide invertir en la automatización de la conciliación para recuperar la calidad y, al mismo tiempo, sostener el crecimiento continuado.

**Consideraciones de diseño:**
- La firma utiliza Tamarac como PMS y custodia en Schwab y Pershing.
- El proceso actual se basa en hojas de cálculo: los analistas descargan los ficheros manualmente, los pegan en plantillas de comparación y buscan visualmente las diferencias.
- El presupuesto de la firma permite una solución de conciliación de gama media (no una plataforma empresarial como Advent Geneva, pero más que una hoja de cálculo).
- El objetivo es reducir el tiempo de analista dedicado a la conciliación a menos de 1 hora al día y, a la vez, mejorar la tasa de descuadres hasta menos del 1% de las cuentas.

**Análisis:**

Fase 1 — Definición de requisitos y selección de la herramienta (semanas 1-3):

El COO define los requisitos funcionales de la solución de conciliación:
- Ingesta automatizada de los ficheros de datos de Schwab y Pershing (posiciones, operaciones, efectivo) mediante SFTP.
- Ingesta automatizada de los datos de fin de día de Tamarac mediante API o exportación de ficheros.
- Reglas de casación configurables: casación de posiciones por CUSIP + cuenta + número de acciones; casación de operaciones por CUSIP + cuenta + cantidad + fecha de negociación; casación de efectivo por cuenta + saldo liquidado con tolerancia.
- Reglas de resolución automática para diferencias temporales, redondeos y discrepancias de precios conocidas.
- Panel de excepciones con categorización de descuadres, gravedad, antigüedad y asignación a un analista.
- Flujo de documentación de resoluciones (causa raíz, acción correctiva, fecha de resolución).
- Informes diarios, semanales y mensuales para la dirección y los auditores SOC.
- Análisis de tendencias de descuadres y detección de patrones a lo largo del tiempo.

La firma evalúa tres opciones: (a) el módulo de conciliación integrado de Tamarac, que gestiona la casación de posiciones pero carece de resolución automática y reporting avanzados; (b) una plataforma de conciliación de gama media (como Arcesium, Duco o una oferta SaaS similar) que ofrece casación configurable, resolución automática y reporting; (c) una solución desarrollada a medida con la pila tecnológica existente de la firma. La firma elige la opción (b) por su equilibrio entre capacidades y coste.

Fase 2 — Implantación y configuración (semanas 3-8):

Conectividad de datos: configurar conexiones SFTP con Schwab y Pershing para la recuperación automatizada de ficheros. Configurar la extracción de datos de Tamarac mediante API o ficheros. Probar la ingesta de ficheros de las tres fuentes durante un periodo de dos semanas para identificar problemas de formato o lagunas en el momento de entrega.

Mapeo de normalización: construir las tablas de referencias cruzadas de identificadores de valores (mapeo de CUSIP entre Tamarac, Schwab y Pershing), de códigos de tipo de operación (traduciendo la taxonomía de cada fuente a un conjunto común) y de identificadores de cuenta (mapeo del número de cuenta del PMS al número de cuenta del custodio para las 3.000 cuentas).

Configuración de las reglas de casación: definir las reglas de casación de posiciones (coincidencia exacta por CUSIP + número de cuenta, tolerancia cero en el número de acciones). Definir las reglas de casación de operaciones (coincidencia por CUSIP + cuenta + cantidad + fecha de negociación, con una ventana de tolerancia de un día para el momento de liquidación). Definir las reglas de casación de efectivo (coincidencia por cuenta, tolerancia de $2.00 para el redondeo).

Configuración de las reglas de resolución automática: configurar la resolución automática para: (a) descuadres temporales en los que la operación de contrapartida aparece dentro de un día hábil; (b) diferencias de redondeo de efectivo dentro de $2.00; (c) diferencias de valor de mercado dentro de 5 puntos básicos atribuibles a una diferencia conocida de fuente de precios; (d) diferencias de acciones fraccionarias inferiores a 0.01 acciones (habituales con el DRIP).

Fase 3 — Ejecución en paralelo y validación (semanas 8-10):

Ejecutar el sistema de conciliación automatizado en paralelo con el proceso manual existente durante dos semanas completas. Comparar los resultados: todo descuadre identificado por el proceso manual debería identificarlo también el sistema automatizado. Cualquier descuadre detectado manualmente pero pasado por alto por el sistema automatizado indica una laguna en las reglas de casación que debe corregirse antes del cambio. A la inversa, el sistema automatizado puede identificar descuadres que el proceso manual pasó por alto (un resultado positivo que valida la inversión).

Fase 4 — Cambio y optimización (semanas 10-12):

Pasar al sistema automatizado como proceso principal de conciliación. Durante las dos primeras semanas posteriores al cambio, los analistas revisan todos los elementos resueltos automáticamente para validar que las reglas de resolución automática funcionan correctamente y no enmascaran descuadres reales. Ajustar las reglas según sea necesario a partir de esta revisión.

Fase 5 — Monitorización del rendimiento en régimen estable:

Tras la implantación, la firma sigue las siguientes métricas frente a sus objetivos:

| Métrica | Línea base previa a la automatización | Objetivo | Frecuencia de medición |
|---|---|---|---|
| Tiempo de analista al día | 4-5 horas | Menos de 1 hora | Mensual |
| Tasa de descuadres (% de cuentas) | 4.0% | Menos del 1.0% | Semanal |
| Tasa de casación automática (posiciones) | N/A (manual) | 97%+ | Diaria |
| Tasa de casación automática (operaciones) | N/A (manual) | 90%+ | Diaria |
| Tasa de resolución el mismo día | ~60% | 85%+ | Semanal |
| Descuadres con más de 5 días de antigüedad | ~8% de los descuadres | Menos del 2% | Semanal |

La capacidad ganada con la automatización (aproximadamente 3-4 horas de analista al día) se redirige a otras funciones de operaciones: apoyo a la negociación, servicio al cliente y mantenimiento de cuentas. La firma puede ahora sostener el crecimiento continuado de cuentas sin añadir personal de operaciones específicamente para la conciliación hasta que el volumen de cuentas alcance aproximadamente las 6.000-8.000 cuentas, en función de las tasas de descuadres.
