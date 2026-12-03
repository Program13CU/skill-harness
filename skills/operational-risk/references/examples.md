# Riesgo operacional — Ejemplos resueltos

## Contenido

1. Ejemplo 1: Construcción de un marco de riesgo operacional para la mesa de negociación de un bróker-dealer
2. Ejemplo 2: Diseño de un proceso de tratamiento y corrección de errores de negociación
3. Ejemplo 3: Implantación de un cuadro de mando de KRI para la dirección de las operaciones de negociación

### Ejemplo 1: Construcción de un marco de riesgo operacional para la mesa de negociación de un bróker-dealer

**Escenario.** Un bróker-dealer de tamaño medio ejecuta aproximadamente 15.000 operaciones de renta variable al día en cuatro mesas de negociación (agencia institucional, minorista, propia y creación de mercado electrónica). La firma ha experimentado un número creciente de errores de negociación y fallos de liquidación en los últimos seis meses. El Director de Riesgos (CRO) ha pedido al equipo de operaciones que diseñe un marco formal de riesgo operacional para las mesas de negociación.

**Paso 1 — Identificación del riesgo.** El equipo realiza una autoevaluación de riesgo y control (RCSA) para cada mesa. El proceso incluye entrevistas estructuradas con los responsables de las mesas, los gerentes de operaciones y los responsables de tecnología. También revisan los últimos 12 meses de errores de negociación, fallos de liquidación, incidentes de sistemas y reclamaciones de clientes. La RCSA identifica los siguientes riesgos principales:

- Errores de dedo gordo en la mesa propia (sin límites de cantidad previos a la negociación)
- Fallos de liquidación en operaciones institucionales por desajustes de SSI (clientes que facilitan instrucciones de liquidación incorrectas)
- Interrupciones del flujo de datos de mercado que provocan precios obsoletos en la mesa de creación de mercado electrónica
- Dependencia de personas clave en el equipo de operaciones (un único analista sénior gestiona todo el procesamiento de acciones societarias)
- Envíos duplicados de órdenes en la plataforma minorista durante los periodos de volumen máximo

**Paso 2 — Evaluación del riesgo.** Cada riesgo se puntúa en una matriz de probabilidad-impacto 5x5. Escala de probabilidad: 1 (raro) a 5 (casi seguro). Escala de impacto: 1 (insignificante, menos de 10.000 $) a 5 (grave, más de 500.000 $). El equipo sitúa los riesgos en un mapa de calor.

| Riesgo | Probabilidad | Impacto | Puntuación | Prioridad |
|---|---|---|---|---|
| Errores de dedo gordo | 4 | 4 | 16 | Alta |
| Fallos de liquidación por desajuste de SSI | 3 | 3 | 9 | Media |
| Interrupciones de datos de mercado | 2 | 5 | 10 | Alta |
| Dependencia de personas clave | 3 | 4 | 12 | Alta |
| Envíos duplicados de órdenes | 3 | 2 | 6 | Media |

**Paso 3 — Diseño de controles.** Para cada riesgo de alta prioridad, el equipo diseña controles preventivos y detectivos:

- **Errores de dedo gordo:** implantar límites de cantidad previos a la negociación (bloqueo duro a 10 veces el tamaño normal de la orden, aviso leve a 3 veces). Añadir un requisito de confirmación por cuatro ojos para órdenes que superen 1 millón de dólares de nominal.
- **Interrupciones de datos de mercado:** desplegar un flujo secundario de datos de mercado de un proveedor alternativo. Implantar la detección de datos obsoletos (alerta si una cotización no se ha actualizado en 5 segundos durante el horario de mercado). Definir procedimientos de precios de respaldo.
- **Dependencia de personas clave:** formar por rotación a dos analistas adicionales en el procesamiento de acciones societarias. Documentar todos los procedimientos de acciones societarias. Implantar un sistema de compañero (buddy system) para la cobertura durante las ausencias.

**Paso 4 — Cuadro de mando de KRI.** El equipo establece KRI con umbrales:

- Tasa de errores de negociación: verde < 0,5 por 1.000 operaciones; ámbar 0,5-1,0; rojo > 1,0
- Tasa de fallos de liquidación: verde < 1 %; ámbar 1-3 %; rojo > 3 %
- Disponibilidad del sistema (OMS): verde > 99,95 %; ámbar 99,9-99,95 %; rojo < 99,9 %
- Roturas antiguas (> T+3): verde < 10; ámbar 10-25; rojo > 25

**Paso 5 — Seguimiento de eventos de pérdida.** El equipo implanta un registro de eventos de pérdida en la plataforma GRC de la firma. Todos los errores de negociación con un impacto en el P&L superior a 1.000 $ se registran, se clasifican por categoría de Basilea y el comité de riesgo operacional los revisa mensualmente.

**Paso 6 — Gobernanza.** Se establece una reunión mensual del Comité de Riesgo Operacional, presidida por el CRO, con la asistencia de los responsables de negociación, operaciones, tecnología y cumplimiento. La reunión revisa el cuadro de mando de KRI, las tendencias de eventos de pérdida, los incidentes abiertos y el estado de las acciones correctivas.

**Resultado.** A lo largo de seis meses, el marco reduce los errores de negociación un 40 % (impulsado principalmente por los límites de cantidad previos a la negociación) y los fallos de liquidación un 25 % (impulsado por las mejoras en la validación de SSI). El cuadro de mando de KRI proporciona a la dirección una visión única del riesgo operacional de todas las mesas.

### Ejemplo 2: Diseño de un proceso de tratamiento y corrección de errores de negociación

**Escenario.** El equipo de cumplimiento de un bróker-dealer ha detectado que los errores de negociación se tratan de forma inconsistente entre las distintas mesas. Algunos operadores corrigen los errores de manera informal y sin documentación, mientras que otros escalan todos los errores independientemente de su materialidad. La firma necesita un proceso estandarizado de tratamiento de errores de negociación.

**Paso 1 — Detección de errores.** La firma implanta varias capas de detección:

- **Comprobaciones previas a la negociación.** El OMS valida cada orden contra reglas configurables: elegibilidad del valor (¿es negociable el valor en esta cuenta?), límites de cantidad (¿está el tamaño de la orden dentro de los límites?), restricciones de la cuenta (¿está la cuenta congelada o restringida?) y detección de órdenes duplicadas (¿se ha enviado una orden idéntica en los últimos 60 segundos?). Las órdenes que no superan las comprobaciones previas a la negociación se bloquean con un mensaje explicativo.
- **Monitorización de posiciones en tiempo real.** El equipo de operaciones vigila los cambios de posición intradía. Se disparan alertas cuando una posición se mueve por encima de un umbral configurable (p. ej., aparece una posición nueva en una cuenta, o una posición cambia más de un 50 % en una sola operación).
- **Conciliación posterior a la negociación.** La conciliación de fin de día entre el OMS y la entidad de compensación identifica cualquier discrepancia en las posiciones, los detalles de las operaciones o las instrucciones de liquidación.

**Paso 2 — Clasificación de errores.** Cuando se detecta un error, se clasifica por tipo y gravedad:

| Gravedad | Criterios | Ejemplos |
|---|---|---|
| Nivel 1 (Menor) | Impacto estimado en el P&L < 5.000 $; sin impacto en el cliente; fácilmente corregible | Sobreejecución de pequeña cantidad; mejora de precio menor por error |
| Nivel 2 (Moderado) | Impacto estimado en el P&L de 5.000-50.000 $; cliente notificado; corrección necesaria | Asignación a la cuenta equivocada; error de dedo gordo moderado |
| Nivel 3 (Grave) | Impacto estimado en el P&L > 50.000 $; impacto significativo en el cliente o en el mercado | Operación con el lado equivocado; posición no autorizada de gran tamaño; error que afecta a varios clientes |

**Paso 3 — Flujo de corrección de errores.**

1. **Contención inmediata.** El operador o el analista de operaciones evalúa de inmediato si es necesario neutralizar exposición adicional al mercado. En los errores de lado equivocado, la operación de compensación se ejecuta lo antes posible para limitar un mayor impacto en el P&L.
2. **Transferencia a la cuenta de errores.** La operación errónea se traslada a la cuenta de errores designada de la firma. La operación correcta (si la hay) se registra en la cuenta del cliente con las condiciones inicialmente pretendidas.
3. **Documentación.** Se crea un ticket de error en el sistema de flujo de trabajo de operaciones. El ticket registra: la fecha y la hora del error, la fecha y la hora de la detección, los detalles de la operación errónea, los detalles de la operación correcta, la causa raíz, el impacto estimado en el P&L y las acciones correctivas adoptadas.
4. **Revisión supervisora.** Todos los errores los revisa un supervisor. Los errores de nivel 2 y de nivel 3 requieren la revisión del responsable de la mesa y del departamento de cumplimiento. Los errores de nivel 3 se notifican al CRO.
5. **Comunicación al cliente.** Si el error afectó a la cuenta de un cliente (aunque fuera brevemente), se notifica al cliente el error y la corrección. La notificación incluye una descripción de lo ocurrido y la confirmación de que la cuenta del cliente se ha restablecido a la posición correcta.
6. **Resolución del P&L.** Las pérdidas por error las asume la firma en la cuenta de errores. Las ganancias por error se evalúan caso por caso; la política de la firma debe determinar si las ganancias se devuelven al cliente o se retienen. La mejor práctica es devolver las ganancias que habrían correspondido al cliente de no haberse producido el error.

**Paso 4 — Análisis de causa raíz y acciones correctivas.** Todo error se somete a un análisis de causa raíz proporcional a su gravedad. Los errores de nivel 1 reciben una breve explicación por escrito. Los errores de nivel 2 y de nivel 3 reciben un análisis de causa raíz formal con el método de los 5 porqués. Las acciones correctivas se siguen en el registro de riesgo operacional. Las causas raíz recurrentes desencadenan cambios de proceso o de sistema.

**Paso 5 — Reporting.** Se elabora un informe mensual de errores para la dirección que resume: el total de errores por mesa, la tasa de errores por cada 1.000 operaciones, el P&L total por errores (pérdida bruta, recuperación, neto), el desglose por causa raíz (personas, proceso, sistema, externo) y el análisis de tendencias. El informe destaca las causas raíz recurrentes y el estado de las acciones correctivas.

**Resultado.** El proceso estandarizado garantiza que todos los errores se capturen, se documenten y se analicen. La dirección obtiene visibilidad sobre las tendencias de errores y puede asignar recursos a las acciones correctivas de mayor impacto.

### Ejemplo 3: Implantación de un cuadro de mando de KRI para la dirección de las operaciones de negociación

**Escenario.** El responsable de operaciones de un bróker-dealer quiere un cuadro de mando consolidado que ofrezca una visión diaria del riesgo operacional de las operaciones de negociación de la firma. El cuadro de mando debe ser accionable: debe destacar las áreas que requieren atención inmediata y permitir el desglose hasta los datos subyacentes.

**Paso 1 — Selección de KRI.** El equipo selecciona 10 KRI del conjunto estándar de KRI de operaciones de negociación de la tabla de Conceptos básicos de la skill (tasa de errores de negociación, tasa de fallos de liquidación, tasa de roturas de operaciones, roturas antiguas, saldo de la cuenta de errores, tasa de STP, disponibilidad del OMS, excepciones de margin call, ratio de cancelación/corrección, tasa NIGO) en función de su relevancia, su medibilidad y su alineación con el apetito de riesgo de la firma.

**Paso 2 — Calibración de umbrales.** Para cada KRI se fijan umbrales verde/ámbar/rojo combinando el rendimiento histórico (línea de base de los 12 meses anteriores), las referencias del sector (encuestas sectoriales y datos de entidades de compensación) y el apetito de riesgo (aprobado por el Comité de Riesgos), siguiendo el modelo de semáforo de Conceptos básicos. Las calibraciones son específicas de cada firma; por ejemplo, esta firma fija el saldo de la cuenta de errores en ámbar a 50.000 $ y en rojo a 200.000 $, y la disponibilidad del OMS en ámbar por debajo del 99,95 %.

**Paso 3 — Obtención de datos y automatización.** Cada KRI se asigna a una fuente de datos:

- Tasa de errores de negociación: procedente del sistema de tickets de errores
- Tasa de fallos de liquidación: procedente del informe diario de liquidación de la entidad de compensación
- Tasa de roturas de operaciones: procedente de la plataforma de conciliación
- Disponibilidad del OMS: procedente del sistema de monitorización tecnológica
- Tasa de STP: calculada a partir del OMS (operaciones que requieren intervención manual marcadas por código de excepción)

Los flujos de datos se automatizan siempre que es posible. La entrada manual de datos se limita a los KRI para los que aún no hay una fuente automatizada (p. ej., la tasa NIGO puede requerir inicialmente una clasificación manual).

**Paso 4 — Diseño del cuadro de mando.** El cuadro de mando muestra:

- Un panel de resumen con los 10 KRI y su estado actual (verde/ámbar/rojo) y flechas de tendencia (mejorando, estable, deteriorándose)
- Un gráfico de series temporales para cada KRI con los valores de los últimos 30 días y las bandas de umbral
- Una capacidad de desglose: al hacer clic en un KRI rojo o ámbar se muestran los datos subyacentes (las roturas, los errores o los incidentes individuales que contribuyen a la métrica)
- Una sección de comentarios donde el equipo de operaciones registra explicaciones de cualquier indicador en ámbar o rojo

**Paso 5 — Gobernanza y protocolo de respuesta.** El cuadro de mando lo revisa a diario el responsable de operaciones y semanalmente el Comité de Riesgo Operacional. Protocolo de respuesta:

- Cualquier KRI que pase de verde a ámbar activa una investigación por parte del equipo responsable en un plazo de 24 horas. Los hallazgos se documentan en la sección de comentarios.
- Cualquier KRI en rojo activa un escalado inmediato al CRO y un plan de acción correctiva obligatorio en un plazo de 48 horas.
- Los KRI que permanecen en ámbar más de 5 días hábiles consecutivos se escalan automáticamente a estado rojo.
- Los informes mensuales de tendencias se presentan al Comité de Riesgos con un análisis de los patrones sistémicos.

**Resultado.** El cuadro de mando proporciona una única fuente de verdad para el estado del riesgo operacional. La detección temprana mediante indicadores adelantados (tasa de STP, tasa NIGO, roturas antiguas) permite al equipo de operaciones intervenir antes de que los problemas menores se conviertan en pérdidas materiales. Tras tres meses de uso, el tiempo medio para detectar y resolver problemas operacionales disminuye un 35 %.
