# STP y automatización — Ejemplo resuelto

## Ejemplo 1: Diseño de un marco de STP para las operaciones de procesamiento de operaciones de un bróker-dealer

**Escenario.** Un bróker-dealer de tamaño medio procesa aproximadamente 15.000 operaciones de renta variable y 3.000 operaciones de renta fija al día. Actualmente, la tasa de STP de renta variable es del 72 % y la de renta fija del 45 %. El equipo de operaciones, de 28 personas, dedica la mayor parte de su tiempo al tratamiento manual de excepciones. El COO ha fijado un objetivo del 90 % de STP en renta variable y del 70 % en renta fija en 12 meses.

**Consideraciones de diseño:**
- La firma utiliza un sistema de gestión de órdenes (OMS) heredado que genera operaciones en un formato propietario, un sistema de middle office que gestiona la asignación y la confirmación, y un sistema de back office que gestiona la liquidación y el registro.
- Los tres sistemas se comunican mediante archivos por lotes intercambiados cada 30 minutos durante la jornada de negociación y cada hora durante la noche.
- Las excepciones de renta variable más frecuentes son los descuadres de SSI de contraparte (28 % de las excepciones), las discrepancias de asignación (22 %) y el reporte tardío de operaciones por parte de la mesa de negociación (18 %).
- Las excepciones de renta fija más frecuentes son los descuadres de identificadores de valores (31 %), las condiciones de liquidación no estándar (24 %) y los requisitos de enriquecimiento manual de productos estructurados (19 %).

**Análisis:**

Fase 1 — Remediación de la calidad de datos (meses 1-3). La mejora del STP de mayor impacto proviene de arreglar los datos, no de cambiar la lógica de procesamiento.

Para los descuadres de SSI de contraparte en renta variable (28 % de las excepciones de renta variable): auditar la base de datos de SSI frente a las 50 principales contrapartes por volumen. Es probable que esas 50 contrapartes representen más del 80 % de las roturas relacionadas con SSI. Actualizar los SSI obsoletos o incorrectos, establecer un proceso para que las contrapartes confirmen los cambios de SSI de forma proactiva e implantar una validación automatizada de SSI frente a la base de datos ALERT de DTCC.

Para los descuadres de identificadores de valores en renta fija (31 % de las excepciones de renta fija): la causa raíz suele ser que el OMS usa un identificador (p. ej., CUSIP) mientras que la contraparte usa otro (p. ej., ISIN). Implantar un servicio de referencia cruzada del maestro de valores que mapee entre tipos de identificador. Cuando un mensaje entrante use un tipo de identificador no almacenado en el sistema, el servicio de referencia cruzada lo traduce automáticamente.

Para las discrepancias de asignación (22 % de las excepciones de renta variable): estandarizar las instrucciones de asignación. Exigir a la mesa de negociación que envíe las instrucciones de asignación junto con la operación en bloque, en lugar de a posteriori. Implantar una validación de que las cantidades asignadas suman la cantidad del bloque y de que todas las cuentas de asignación son válidas y están activas.

Mejora esperada del STP con la fase 1: renta variable del 72 % al 82 %, renta fija del 45 % al 58 %.

Fase 2 — Actualización de la integración (meses 3-8). Sustituir el intercambio de archivos por lotes cada 30 minutos entre el OMS y el sistema de middle office por una cola de mensajes (p. ej., Kafka). Esto aporta varias ventajas:

- Las operaciones llegan al middle office en segundos desde su ejecución, en lugar de esperar hasta 30 minutos al siguiente lote. Esto elimina la categoría de excepción por reporte tardío para todas las operaciones reportadas al OMS en tiempo real.
- Los mensajes fallidos se conservan en la cola y pueden reintentarse automáticamente, lo que elimina los procedimientos manuales de reprocesamiento de archivos.
- La cola de mensajes admite procesamiento orientado a eventos: cuando llega un mensaje de operación, desencadena inmediatamente los flujos de asignación, enriquecimiento y confirmación, en lugar de esperar a un planificador de lotes.

Implantar una integración por API en tiempo real con DTCC para la casación de confirmaciones de operaciones, sustituyendo la actual casación por lotes de fin de día. Esto permite la casación de confirmaciones el mismo día y la identificación más temprana de descuadres.

Mejora esperada del STP con la fase 2: renta variable del 82 % al 88 %, renta fija del 58 % al 65 %.

Fase 3 — Resolución automática y mejora de reglas (meses 8-12). Una vez abordados los principales problemas de calidad de datos e integración, las excepciones restantes son de menor volumen, más variadas y exigen una resolución más matizada. Implantar reglas de resolución automática para los tipos de excepción restantes más frecuentes:

- Para diferencias menores en campos de SSI (p. ej., nombre de contraparte abreviado frente a completo), implantar casación difusa (fuzzy matching) con un umbral de confianza. Las coincidencias con más del 95 % de confianza se resuelven automáticamente; por debajo del 95 % se encaminan a revisión manual.
- Para condiciones de liquidación no estándar en renta fija: construir una biblioteca de convenciones de liquidación que mapee tipo de valor, mercado y contraparte a las condiciones de liquidación esperadas. Aplicar automáticamente la convención correcta cuando la operación no especifique condiciones de forma explícita.
- Para el enriquecimiento de productos estructurados: precargar los datos del maestro de valores de los productos estructurados negociados activamente, de modo que el sistema no necesite enriquecimiento manual cuando llegue una operación sobre un valor conocido.

Implantar cuadros de mando de la tasa de STP con reporting diario a la dirección de operaciones. Establecer una reunión semanal de revisión de excepciones en la que se analicen las 5 principales categorías de excepciones de la semana anterior y se asignen acciones de remediación.

Mejora esperada del STP con la fase 3: renta variable del 88 % al 91 %, renta fija del 65 % al 72 %.

**Métricas clave de éxito del programa de 12 meses:**
- Tasa de STP de renta variable: del 72 % al 91 % (objetivo 90 % — alcanzado)
- Tasa de STP de renta fija: del 45 % al 72 % (objetivo 70 % — alcanzado)
- Excepciones manuales diarias: reducidas de aproximadamente 5.600 a aproximadamente 2.000
- Dotación de operaciones reasignada del tratamiento de excepciones a la mejora de procesos y los controles: 8 de 28 personas
