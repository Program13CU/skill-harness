# Cumplimiento posterior a la operación — Ejemplos resueltos

### Ejemplo 1: Construir un programa de vigilancia de operaciones para una casa de bolsa de tamaño medio

**Escenario:** Una casa de bolsa con 120 representantes registrados, 8.000 millones de dólares en activos de clientes y líneas de negocio que abarcan renta variable, renta fija y opciones cotizadas está construyendo un programa formal de vigilancia de operaciones. La firma se apoya actualmente en revisiones supervisoras ad hoc e informes de excepciones básicos (concentración, operaciones grandes), pero no tiene vigilancia sistemática para patrones de negociación manipulativa. El examen más reciente de FINRA identificó la ausencia de vigilancia estructurada como una deficiencia.

**Paso 1 — Alcance y evaluación de riesgos.**

El programa de vigilancia debe cubrir todo el negocio de la firma: negociación de renta variable (por cuenta de terceros y por cuenta propia), renta fija (bonos corporativos y municipales) y opciones cotizadas. Empieza con una evaluación de riesgos que asocie cada línea de negocio con los patrones de negociación manipulativa aplicables:

- Para renta variable: front-running, churning, wash trading, marking the close, layering/spoofing, uso de información privilegiada, negociación coordinada
- Para renta fija: sobreprecios y descuentos excesivos (markups/markdowns), interposición (interpositioning), negociación por delante de órdenes de clientes, desviaciones de la mejor ejecución
- Para opciones: front-running mediante opciones, manipulación de los valores subyacentes para afectar al valor de las opciones y negociación no autorizada de opciones más allá de los niveles de estrategia aprobados

**Paso 2 — Infraestructura de datos.**

Haz inventario de todas las fuentes de datos: el sistema de gestión de órdenes (marcas temporales de órdenes, identificadores de cuenta, identificadores de valores, condiciones de la orden), la plataforma de ejecución (precios de ejecución, cantidades, centros, contrapartes), el maestro de cuentas (perfiles de clientes, objetivos de inversión, tolerancia al riesgo, tipo de cuenta), los flujos de datos de mercado (precios, volúmenes, niveles de índices, tipos de referencia) y las listas de restricción y de seguimiento de la firma.

Identifica las lagunas: ¿Captura el OMS la hora de recepción de la orden con precisión suficiente para la detección de front-running? ¿Están mapeadas las relaciones entre cuentas (unidades familiares, titulares efectivos comunes) para el análisis de negociación coordinada? ¿Están disponibles los cálculos de sobreprecio de renta fija para la revisión posterior a la operación? Subsana las lagunas de datos antes de desplegar la analítica de vigilancia.

**Paso 3 — Diseño y calibración de alertas.**

Para cada patrón identificado en la evaluación de riesgos, diseña la lógica de alertas con umbrales cuantitativos:

- **Churning:** señala las cuentas en las que el ratio de rotación anualizado supere 4 o el ratio de coste sobre patrimonio supere el 12 % en una ventana móvil de 6 meses. Fija un umbral superior (rotación > 6, coste sobre patrimonio > 20 %) para el escalado inmediato. Excluye las cuentas con mandatos de negociación activa documentados.
- **Front-running:** correlaciona las operaciones de cuentas propias y de empleados con las órdenes bloque de clientes recibidas en los 60 minutos anteriores. Señala los supuestos en los que la dirección coincida, la orden del cliente sea lo bastante grande para mover el mercado (p. ej., más del 10 % del volumen diario medio) y la operación del empleado o de la cuenta propia preceda a la ejecución del cliente.
- **Marking the close:** señala las órdenes introducidas en los últimos 10 minutos de la sesión de negociación en valores en los que la firma o sus clientes mantienen posiciones sensibles al precio de cierre (p. ej., posiciones de opciones, cálculos de comisiones de éxito, determinaciones del NAV de fondos de inversión). Exige que la orden señalada supere el 5 % del volumen de los últimos 10 minutos del valor.
- **Wash trading:** identifica pares de compra y venta en el mismo valor, la misma cuenta (o cuentas relacionadas), dentro de una ventana de 5 minutos, sin cambio en la posición neta. Monitoriza también patrones de wash trading entre cuentas que comparten un titular efectivo o un asesor común.
- **Uso de información privilegiada:** correlaciona la negociación en valores que aparecen en la lista de seguimiento de la firma (valores sobre los que la firma puede poseer MNPI debido a relaciones de banca de inversión o de asesoramiento) con eventos corporativos materiales ocurridos en los 30 días posteriores a la operación. Señala las operaciones de empleados, de sus unidades familiares y de las cuentas sobre las que la firma ejerce discrecionalidad.

**Paso 4 — Flujo de trabajo de investigación y dotación de personal.**

Establece un flujo de trabajo de investigación escalonado. Asigna dos analistas de vigilancia a tiempo completo y un responsable de cumplimiento sénior para supervisar el programa. Define los SLA: alertas de alta prioridad (front-running, uso de información privilegiada) investigadas en un plazo de 3 días hábiles; prioridad media (churning, marking the close) en un plazo de 10 días hábiles; baja prioridad (desviaciones menores en la asignación) en un plazo de 20 días hábiles. Implanta un sistema de gestión de casos para hacer seguimiento de cada alerta desde su generación hasta su resolución, capturando las notas del investigador, la evidencia y la aprobación del supervisor.

**Paso 5 — Gobernanza y ajuste.**

Establece una revisión trimestral de la vigilancia en la que el equipo de cumplimiento presente a la alta dirección los volúmenes de alertas, las estadísticas de resolución, las tasas de falsos positivos y los hallazgos. Utiliza los datos de resolución para ajustar los umbrales: si el 95 % de las alertas de churning son falsos positivos, considera endurecer el umbral o añadir criterios de cualificación (p. ej., exigir además que la cuenta tenga un objetivo de inversión conservador). Documenta todas las decisiones de ajuste y su justificación. Anualmente, contrata a un tercero independiente (auditoría interna o consultor externo) para evaluar la eficacia del programa de vigilancia, en línea con lo que se espera conforme a la Regla 3120 de FINRA (pruebas del sistema de control supervisor).

**Paso 6 — Preparación regulatoria.**

Mantén documentación lista para examen, que incluya: el manual de políticas y procedimientos de vigilancia, la evaluación de riesgos, la metodología de calibración de alertas y el historial de ajustes, expedientes de casos de investigación de muestra que demuestren un análisis exhaustivo, estadísticas de resolución que evidencien una revisión oportuna y pruebas de la supervisión de la alta dirección. Durante los exámenes, FINRA y la SEC solicitarán un recorrido guiado por el programa de vigilancia, revisarán una muestra de alertas cerradas y evaluarán si la vigilancia de la firma es proporcionada a su perfil de riesgo de negocio.

### Ejemplo 2: Implantar la monitorización de la equidad en la asignación para un RIA que gestiona carteras modelo

**Escenario:** Un asesor de inversiones registrado gestiona 2.500 millones de dólares en 800 cuentas de clientes mediante un enfoque de carteras modelo. La firma ejecuta operaciones bloque y asigna las ejecuciones entre las cuentas mediante un método a prorrata. Una revisión de cumplimiento reciente identificó que los registros de asignación se mantienen en hojas de cálculo con una supervisión mínima y que no existe monitorización sistemática para verificar la equidad. El CCO quiere implantar un sistema de monitorización de la equidad en la asignación posterior a la operación.

**Paso 1 — Establecer la política de asignación.**

Para que la monitorización sea eficaz, la firma debe contar con una política de asignación clara y escrita. La política debe especificar:

- Las operaciones bloque se asignan a prorrata en función de la participación objetivo de cada cuenta en el momento de cursar la orden
- Las ejecuciones parciales se asignan a prorrata, con los ajustes de redondeo distribuidos según una metodología definida (p. ej., el método del resto mayor)
- Excepciones de minimis: pueden ajustarse las asignaciones que darían lugar a acciones fraccionarias o a lotes irregulares por debajo de un umbral
- Las asignaciones de OPV y de nuevas emisiones siguen las restricciones de las Reglas 5130 y 5131 de FINRA
- Cualquier desviación de la asignación a prorrata debe documentarse con su justificación y ser aprobada por el CCO

**Paso 2 — Infraestructura de datos.**

Construye un canal de datos que capture:

- El calendario de asignación previo a la operación (qué cuentas participan y con qué porcentaje objetivo)
- Los datos de ejecución (precios de ejecución, cantidades, marcas temporales, centros)
- El registro de asignación posterior a la operación (qué cuentas recibieron qué ejecuciones y a qué precios)
- Los metadatos de las cuentas (tipo de cuenta, estructura de comisiones, si la cuenta es una cuenta propia, una cuenta con comisión de éxito o una cuenta de un socio o empleado de la firma)

El calendario de asignación previo a la operación es crítico: sin él, la firma no puede verificar si las asignaciones posteriores a la operación coinciden con la distribución a prorrata prevista.

**Paso 3 — Verificación a prorrata.**

Para cada operación bloque, calcula la asignación esperada de cada cuenta (porcentaje objetivo multiplicado por el total de acciones ejecutadas) y compárala con la asignación real. Señala las desviaciones que superen una tolerancia definida (p. ej., más de un 1 % de desviación relativa o más de 100 acciones de desviación absoluta, la que sea menor). En las ejecuciones parciales, verifica que la asignación parcial preserve la distribución a prorrata.

Investiga las desviaciones señaladas: entre los motivos legítimos están los redondeos, la evitación de lotes irregulares, las restricciones a nivel de cuenta (p. ej., una cuenta que no puede mantener un valor concreto por las directrices del cliente) y los requisitos de lote mínimo.

**Paso 4 — Análisis de dispersión.**

Para cada operación bloque asignada entre varias cuentas, calcula la dispersión de los precios medios de ejecución entre las cuentas. En una asignación perfectamente equitativa, todas las cuentas reciben el mismo precio medio (el precio medio de ejecución del bloque). Calcula la desviación estándar de los precios medios a nivel de cuenta y señala las operaciones bloque en las que el precio medio de alguna cuenta se desvíe más de un umbral definido respecto a la media del bloque (p. ej., más de 5 puntos básicos).

Una dispersión elevada puede indicar una asignación secuencial en lugar de una asignación a precio medio, manipulación del momento de asignación o cherry-picking.

**Paso 5 — Detección de favoritismo sistemático.**

Con periodicidad mensual y trimestral, ejecuta un análisis longitudinal de todas las operaciones bloque. Para cada cuenta, calcula la calidad media de la asignación (medida como la diferencia entre el precio medio de ejecución de la cuenta y la referencia del bloque, agregada en todas las operaciones bloque del periodo). Ordena las cuentas por calidad de asignación y comprueba si hay patrones:

- Comprueba si las cuentas propias, las cuentas con comisión de éxito o las cuentas de socios de la firma reciben de forma consistente asignaciones mejores que la media
- Utiliza pruebas estadísticas (prueba t o prueba U de Mann-Whitney) para determinar si las diferencias observadas son estadísticamente significativas
- Si la firma gestiona tanto cuentas con comisión global (wrap fee) como cuentas basadas en comisiones por operación, comprueba si la calidad de la asignación difiere entre ambas: las cuentas basadas en comisiones generan ingresos por operación y pueden verse desfavorecidas en la asignación

**Paso 6 — Reporte y gobernanza.**

Elabora un informe mensual de equidad en la asignación para el CCO que resuma: el total de operaciones bloque, el número de desviaciones señaladas, las causas raíz de las desviaciones y los resultados del análisis de favoritismo sistemático. El CCO debe revisar y aprobar el informe.

Con periodicidad trimestral, presenta los hallazgos sobre equidad en la asignación al comité de inversiones o de cumplimiento de la firma. Anualmente, debe revisarse la eficacia del programa de monitorización de la equidad en la asignación y recalibrarse los umbrales estadísticos a partir de los datos del año anterior. Mantén todos los informes, expedientes de investigación y actas del comité como documentación lista para examen.
