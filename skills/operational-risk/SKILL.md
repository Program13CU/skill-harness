---
name: operational-risk
description: "Guía la identificación, la medición y la gestión del riesgo operacional en operaciones de negociación y corretaje. Úsala al diseñar procedimientos de detección y corrección de errores de negociación ('trade errors'), investigar roturas de operaciones ('trade breaks') y fallos de conciliación, clasificar eventos de pérdida según la taxonomía de Basilea, desarrollar indicadores clave de riesgo ('key risk indicators', KRI) y cuadros de mando, responder a caídas de sistemas o fallos de los flujos de datos de mercado o errores de encaminamiento de órdenes ('order routing errors'), realizar análisis de causa raíz ('root cause analysis') tras un error de negociación o un incidente operacional, planificar la continuidad de negocio ('business continuity') y la recuperación ante desastres ('disaster recovery') para mesas de negociación, prepararse para las inspecciones de riesgo operacional de FINRA o la SEC, o evaluar el riesgo tecnológico en los sistemas OMS y de datos de mercado. También cubre los errores de 'dedo gordo' ('fat-finger errors'), el P&L de la cuenta de errores ('error account') y el seguimiento de acciones correctivas ('corrective action tracking')."
---

# Riesgo operacional

## Conceptos básicos

### Marco de riesgo operacional
El riesgo operacional es el riesgo de pérdida derivado de procesos internos inadecuados o fallidos, de las personas y de los sistemas, o de acontecimientos externos. Las siete categorías de tipos de evento del Comité de Basilea se corresponden con las operaciones de negociación del modo siguiente:

| Tipo de evento de Basilea | Ejemplos en operaciones de negociación |
|---|---|
| 1. Fraude interno | Negociación no autorizada, marcación incorrecta e intencionada de posiciones, registro de operaciones ficticias, front-running |
| 2. Fraude externo | Suplantación de cuenta, phishing para obtener credenciales de negociación, fraude en transferencias dentro de las instrucciones de liquidación, manipulación por la contraparte |
| 3. Prácticas de empleo y seguridad en el lugar de trabajo | Formación operativa inadecuada, dependencia de personas clave, carga de trabajo que induce errores |
| 4. Clientes, productos y prácticas empresariales | Fallos de idoneidad, ejecución indebida, incumplimientos de mejor ejecución, incumplimiento de las instrucciones del cliente |
| 5. Daños a activos físicos | Daños en el centro de datos o en el parqué por catástrofes naturales o disturbios civiles |
| 6. Interrupción del negocio y fallos de sistemas | Caídas del OMS, fallos de los flujos de datos de mercado, pérdida de conectividad, caídas del gateway de la bolsa y del sistema de compensación |
| 7. Ejecución, entrega y gestión de procesos | Errores de negociación, fallos de liquidación, roturas de conciliación, procesamiento fallido de acciones societarias, cálculos incorrectos de margen (típicamente la mayor categoría de pérdidas) |

**La identificación del riesgo** consiste en catalogar todas las exposiciones al riesgo operacional mediante el mapeo de procesos, las autoevaluaciones de riesgo y control (RCSA), el análisis de eventos de pérdida, el análisis de escenarios y los hallazgos de auditoría. **La evaluación del riesgo** puntúa cada riesgo en las dimensiones de probabilidad e impacto, normalmente con un mapa de calor 5x5. **La monitorización del riesgo** hace seguimiento de los KRI, los eventos de pérdida y la eficacia de los controles. **La mitigación del riesgo** aplica controles (preventivos y detectivos), rediseño de procesos, soluciones tecnológicas, seguros y planificación de la continuidad de negocio.

### Errores de negociación
Se produce un error de negociación cuando una transacción se ejecuta incorrectamente debido a un error humano, a un mal funcionamiento del sistema o a una falta de comunicación. Entre los tipos frecuentes de error de negociación figuran:

- **Valor incorrecto.** Se introduce el CUSIP, ISIN o ticker equivocado, lo que da lugar a la compra o venta de un valor no deseado. A menudo se debe a símbolos de ticker similares (p. ej., introducir "AAPL" en lugar de "APLE") o a seleccionar la línea equivocada en una lista desplegable.
- **Cantidad incorrecta.** El número de acciones, bonos o contratos es incorrecto. Una subcategoría frecuente es el error de "dedo gordo", en el que se introduce un dígito de más (p. ej., 10.000 acciones en lugar de 1.000).
- **Lado incorrecto.** Se introduce una compra como venta, o viceversa, lo que genera una posición opuesta a la deseada. El error de exposición neta es el doble del tamaño de la operación pretendida.
- **Cuenta incorrecta.** La operación se ejecuta en la cuenta de cliente equivocada o en la cuenta propia de la firma en lugar de en una cuenta de cliente. Esto genera problemas de idoneidad, de asignación y posibles conflictos de interés.
- **Órdenes duplicadas.** La misma orden se envía más de una vez debido a un timeout del sistema y a su reenvío, a un doble clic o a un fallo de la lógica de deduplicación. La firma acaba con el doble de la posición pretendida.
- **Tipo de precio o límite incorrecto.** Se coloca una orden a mercado en lugar de una orden limitada, o el precio límite se fija incorrectamente, lo que da lugar a una ejecución a un precio no deseado.
- **Ejecución de órdenes obsoletas o canceladas.** Se ejecuta una orden que debería haberse cancelado porque la cancelación no se procesó a tiempo o se perdió en tránsito.

**Métodos de detección de errores.** Los errores se detectan mediante: la monitorización de posiciones en tiempo real (los cambios inesperados de posición activan alertas), las reglas de validación previas a la negociación (límites de cantidad, restricciones de valores, comprobaciones de elegibilidad de la cuenta), la conciliación posterior a la negociación (comparación de posiciones esperadas frente a reales), las reclamaciones de clientes, los avisos de rechazo de la entidad de compensación o de la contraparte y la atribución del P&L (un P&L inexplicable suele señalar un error).

**Procedimientos de corrección de errores.** Una vez detectados, los errores deben corregirse con prontitud:

- **Cancelar y volver a registrar.** Se cancela la operación errónea y se registra la operación correcta. Si el error se detecta antes de la liquidación, la cancelación y el nuevo registro pueden realizarse en la misma fecha de operación. Si se detecta después de la liquidación, se utiliza una operación con fecha retroactiva (as-of) para ajustar la posición de forma retroactiva.
- **Cuenta de errores.** La mayoría de los bróker-dealers mantienen una o varias cuentas de errores (también llamadas cuentas de diferencias) a las que se transfieren las operaciones erróneas a la espera de resolución. La cuenta de errores aísla la posición incorrecta de las cuentas de clientes y hace seguimiento del P&L resultante. La actividad de la cuenta de errores está sujeta a revisión supervisora y debe documentarse.
- **Asignación del P&L de errores.** Las pérdidas por errores de negociación las asume la firma y no pueden trasladarse a los clientes. Las ganancias por errores de negociación presentan una situación más matizada: la orientación regulatoria y la política de la firma determinan si la ganancia revierte a la cuenta del cliente o permanece en la cuenta de errores. FINRA ha declarado que las firmas no deben beneficiarse sistemáticamente de los errores de negociación a costa de los clientes.
- **Análisis de causa raíz.** Todo error de negociación debe desencadenar un análisis de causa raíz para determinar si el error se debió a una deficiencia de proceso, a un problema tecnológico, a una formación inadecuada o al fallo de una persona. Los hallazgos de la causa raíz alimentan el ciclo de identificación y mitigación de riesgos del marco de riesgo operacional.

### Roturas de operaciones y conciliación
Se produce una rotura de operación cuando dos registros de la misma transacción no coinciden. Las roturas surgen en múltiples puntos del ciclo de vida de la operación:

- **Roturas de front a back.** El registro del sistema de gestión de órdenes (OMS) no coincide con la ejecución del sistema de gestión de ejecución (EMS), o el registro de la operación en el sistema de front office no coincide con el registro del middle office. Entre las causas figuran ejecuciones parciales que no se agregan correctamente, errores de registro manual y fallos de integración entre sistemas.
- **Roturas firma-contraparte.** El registro de la operación de la firma no coincide con el registro de la contraparte. Se detectan mediante los procesos de cotejo y confirmación de operaciones (p. ej., DTCC CTM, Omgeo, cotejo por SWIFT). Las causas habituales son discrepancias de cantidad, diferencias de precio (especialmente en operaciones OTC con precios negociados), desajustes en la fecha de liquidación y datos incorrectos en las instrucciones de liquidación (desajustes de SSI).
- **Roturas firma-depositario.** Los registros de posiciones de la firma no coinciden con los registros del depositario. Se detectan mediante la conciliación de posiciones diaria o intradía. Entre las causas figuran operaciones no registradas, diferencias en el procesamiento de acciones societarias, liquidaciones fallidas no reflejadas en uno de los sistemas y diferencias de criterio temporal entre la contabilidad por fecha de operación y por fecha de liquidación.
- **Roturas de efectivo.** El libro de efectivo de la firma no coincide con el extracto de efectivo del banco o del depositario. Entre las causas figuran movimientos de efectivo no registrados, deducciones de comisiones no contabilizadas, diferencias en el devengo de intereses y discrepancias de conversión de divisas.

**Proceso de conciliación.** Las firmas realizan tres tipos principales de conciliación:

1. **Conciliación de posiciones.** Compara las posiciones en valores de la firma con los registros del depositario, de la entidad de compensación o del depositario central. Se realiza a diario en las cuentas con negociación activa.
2. **Conciliación de transacciones.** Coteja transacciones individuales entre los registros de la firma y los registros externos (confirmaciones de contraparte, extractos de compensación, extractos del depositario). Garantiza que cada operación quede recogida en ambos sistemas.
3. **Conciliación de efectivo.** Compara los saldos y movimientos de efectivo de la firma con los extractos del banco y del depositario. Identifica cargos, abonos o comisiones no registrados.

**Flujo de resolución de roturas.** Un proceso típico de resolución de roturas incluye: (1) cotejo automatizado para cerrar las roturas que están dentro de los umbrales de tolerancia (p. ej., diferencias de precio inferiores a 0,01 $, diferencias de cantidad por redondeo); (2) asignación de las roturas no resueltas a los analistas de operaciones; (3) investigación para identificar la causa raíz; (4) corrección del registro erróneo en el sistema correspondiente; (5) confirmación con la contraparte o el depositario de que la rotura está resuelta; (6) documentación de la resolución y de la causa raíz.

**Antigüedad y escalado.** Las roturas no resueltas se siguen por antigüedad. Los estándares del sector y las expectativas regulatorias exigen un escalado basado en umbrales de antigüedad:

| Antigüedad | Estado | Acción |
|---|---|---|
| T+0 a T+1 | Normal | Investigar y resolver por el cauce ordinario |
| T+2 a T+3 | Atención | Escalar al personal sénior de operaciones; aumentar la prioridad |
| T+4 a T+5 | Advertencia | Escalar a la dirección de operaciones; contactar directamente con la contraparte |
| T+5+ | Crítico | Escalar al responsable de operaciones y a cumplimiento; evaluar la exposición financiera |

**Umbrales de tolerancia.** Las firmas establecen niveles de tolerancia por debajo de los cuales las roturas se resuelven automáticamente. Umbrales habituales: tolerancia de precio de +/- 0,01 $ por unidad para valores negociados en bolsa, tolerancia de cantidad de +/- 1 unidad para diferencias de redondeo y tolerancia de efectivo de +/- 1,00 $ para redondeos menores. Las tolerancias deben revisarse periódicamente y no deben fijarse tan amplias que oculten errores reales.

### Gestión de eventos de pérdida
Los eventos de pérdida son pérdidas reales derivadas de incidentes de riesgo operacional. Una gestión eficaz de los eventos de pérdida requiere:

**Identificación de eventos de pérdida.** Las fuentes incluyen el P&L de errores de negociación, los cargos por fallos de liquidación (costes de recompra forzosa, intereses de descubierto), las multas y sanciones regulatorias, los acuerdos de litigios, los costes de caídas de sistemas (operaciones perdidas, costes de procesamiento manual) y los pagos de compensación a clientes por fallos de servicio.

**Clasificación de eventos de pérdida.** Cada evento de pérdida se clasifica por:

- **Tipo de evento de Basilea** (una de las siete categorías anteriores)
- **Línea de negocio** (mesa de negociación, operaciones, tecnología, cumplimiento)
- **Categoría causal** (personas, proceso, sistema, externo)
- **Gravedad** (menor, moderada, significativa, grave, crítica — según los umbrales en dólares establecidos por la firma)

**Documentación de eventos de pérdida.** Cada registro de evento debe incluir: fecha de ocurrencia, fecha de descubrimiento, fecha de resolución, descripción del evento, causa raíz, categoría de Basilea, línea de negocio, importe bruto de la pérdida, recuperaciones (seguro, reembolso de la contraparte), importe neto de la pérdida, acciones correctivas adoptadas y responsable de la gestión.

**Seguimiento de cuasi-incidentes.** Los eventos que podrían haber provocado una pérdida pero no lo hicieron (debido a una detección oportuna o a un movimiento favorable del mercado) se registran como cuasi-incidentes ("near-misses"). Los cuasi-incidentes son indicadores adelantados de debilidades de control y se analizan junto con las pérdidas reales. Ejemplo: un error de dedo gordo que fue interceptado por un límite de cantidad previo a la negociación antes de la ejecución es un cuasi-incidente.

**Base de datos de eventos de pérdida.** Las firmas mantienen una base de datos interna de eventos de pérdida (a menudo parte de una plataforma GRC —Governance, Risk and Compliance—) que agrega todos los eventos de pérdida de la organización. La base de datos permite el análisis de tendencias, la identificación de patrones de causa raíz y la elaboración de informes a la alta dirección y al consejo.

**Notificación por umbrales.** Las firmas establecen umbrales de notificación:

| Umbral | Acción |
|---|---|
| > 10.000 $ | Notificar al responsable del departamento en un plazo de 24 horas |
| > 50.000 $ | Notificar al Director de Riesgos (CRO) en un plazo de 24 horas |
| > 100.000 $ | Notificar a la alta dirección y al Comité de Riesgos |
| > 500.000 $ | Notificación al consejo; evaluar las obligaciones de notificación regulatoria |

Estos umbrales son ilustrativos; cada firma los calibra según su tamaño, su complejidad y su apetito de riesgo.

**Notificación regulatoria.** Determinados eventos de pérdida activan obligaciones de notificación regulatoria. La Regla 4530 de FINRA exige que las firmas miembro notifiquen eventos especificados, incluidos los incidentes operacionales significativos. La Regla 17a-11 de la SEC exige que los bróker-dealers notifiquen a la SEC determinadas condiciones financieras y operativas. Las firmas deben mantener una matriz que relacione los tipos y umbrales de eventos de pérdida con los requisitos de notificación regulatoria aplicables.

### Indicadores clave de riesgo (KRI)
Los KRI son métricas que proporcionan una alerta temprana del aumento de la exposición al riesgo operacional. Se distinguen de los indicadores clave de desempeño (KPI) en que los KRI están diseñados específicamente para señalar riesgo en lugar de medir el desempeño, aunque algunas métricas sirven para ambos fines.

**Indicadores adelantados frente a retardados.** Los indicadores adelantados predicen eventos de riesgo futuros (p. ej., el aumento de la latencia del sistema puede predecir una caída). Los indicadores retardados miden eventos que ya se han producido (p. ej., el número de errores de negociación del mes pasado). Un programa de KRI eficaz incluye ambos tipos.

**KRI habituales en operaciones de negociación:**

| KRI | Definición | Adelantado/Retardado |
|---|---|---|
| Tasa NIGO | Tasa Not-In-Good-Order: porcentaje de instrucciones de operación recibidas con información ausente o incorrecta | Adelantado |
| Tasa de roturas de operaciones | Número de operaciones no cotejadas como porcentaje del total de operaciones | Retardado |
| Tasa de fallos de liquidación | Número de liquidaciones fallidas como porcentaje del total de liquidaciones | Retardado |
| Tasa de errores de negociación | Número de errores de negociación por cada 1.000 operaciones ejecutadas | Retardado |
| Saldo de la cuenta de errores | Valor agregado en dólares de las posiciones en cuentas de errores | Retardado |
| Tasa de STP | Tasa de procesamiento directo (Straight-Through Processing): porcentaje de operaciones procesadas sin intervención manual | Adelantado |
| Disponibilidad del sistema | Porcentaje de tiempo en funcionamiento (uptime) de los sistemas críticos de negociación y operaciones | Adelantado |
| Volumen de margin calls | Número e importe en dólares de los margin calls emitidos o recibidos | Adelantado |
| Recuento de roturas antiguas | Número de roturas de operaciones más antiguas que el umbral de escalado | Adelantado |
| Ratio de cancelación/corrección | Número de cancelaciones y correcciones de operaciones como porcentaje del total de operaciones | Retardado |
| Tasa de finalización de conciliaciones | Porcentaje de conciliaciones diarias completadas antes del plazo objetivo | Adelantado |
| Recuento de incidentes abiertos | Número de incidentes operacionales sin resolver | Adelantado |

**Umbrales de los KRI.** A cada KRI se le asignan niveles de umbral mediante un modelo de semáforo:

- **Verde.** Dentro del rango operativo normal. No se requiere ninguna acción más allá de la monitorización rutinaria.
- **Ámbar.** Se aproxima a la tolerancia al riesgo. Activa una monitorización reforzada, una investigación y puede requerir la atención de la dirección. Comienza el análisis de causa raíz.
- **Rojo.** Supera la tolerancia al riesgo. Requiere una acción inmediata de la dirección, un escalado a la alta dirección o al comité de riesgos y un plan de remediación documentado con fechas objetivo.

**Ejemplo de calibración de umbrales para la tasa de roturas de operaciones:**

| Nivel | Umbral | Acción |
|---|---|---|
| Verde | < 2 % del volumen diario de operaciones | Monitorización rutinaria |
| Ámbar | 2 % - 5 % del volumen diario de operaciones | Investigar la causa raíz; aumentar la frecuencia de conciliación |
| Rojo | > 5 % del volumen diario de operaciones | Escalar al responsable de operaciones; paralizar la actividad nueva si procede |

**Tendencias y reporting de KRI.** Los KRI se siguen a lo largo del tiempo para identificar tendencias. Un KRI que permanece en la zona verde pero tiende al alza hacia el ámbar aporta más información que una lectura puntual. Los informes mensuales de KRI a la dirección deben incluir los valores actuales, el estado respecto a los umbrales, la dirección de la tendencia y comentarios sobre cualquier indicador en ámbar o rojo.

### Gestión de incidentes
Los incidentes operacionales en las operaciones de negociación van desde pequeños fallos de sistema hasta caídas graves que afectan a la participación en el mercado. Un proceso estructurado de gestión de incidentes garantiza una respuesta y una resolución coherentes.

**Clasificación de incidentes (niveles de gravedad):**

| Gravedad | Definición | Ejemplos | Tiempo de respuesta |
|---|---|---|---|
| SEV-1 (Crítico) | Pérdida total de la capacidad de negociación o exposición financiera significativa | Sistema de gestión de órdenes caído; imposibilidad de encaminar órdenes a ninguna bolsa; fallo del sistema de compensación que impide la liquidación | Inmediato; respuesta de todos los equipos |
| SEV-2 (Grave) | Degradación significativa de la capacidad de negociación o riesgo financiero material | Fallo del flujo de datos de mercado de una bolsa importante; imposibilidad de procesar un tipo de orden concreto; pérdida parcial de conectividad | En un plazo de 15 minutos |
| SEV-3 (Moderado) | Impacto limitado en las operaciones de negociación; existe una solución alternativa | Rendimiento lento del sistema; fallo de una función de reporting no crítica; problema de conectividad con una sola contraparte | En un plazo de 1 hora |
| SEV-4 (Menor) | Impacto operativo mínimo; sin exposición financiera | Problemas estéticos de la interfaz; retrasos no urgentes en informes; problemas menores de calidad de datos sin impacto en las operaciones | En un plazo de 4 horas |

**Procedimientos de respuesta a incidentes.** Un ciclo de vida estándar de un incidente incluye:

1. **Detección y notificación.** Los incidentes se detectan mediante alertas de monitorización, informes de usuarios, notificaciones de contrapartes o comprobaciones automatizadas de estado.
2. **Triaje y clasificación.** Se evalúa el incidente en cuanto a gravedad, alcance e impacto financiero potencial. Se asigna un nivel de gravedad.
3. **Comunicación.** Se notifica a las partes interesadas según el protocolo de comunicación. Para SEV-1 y SEV-2, esto incluye a los responsables de las mesas de negociación, a la dirección de operaciones, a los responsables de tecnología, a cumplimiento y a la alta dirección. Un responsable de incidente designado coordina la respuesta.
4. **Contención.** Acciones inmediatas para evitar que el incidente se extienda. Puede incluir la paralización de la negociación automatizada, el cambio a la entrada manual de órdenes, la activación de sistemas de respaldo o la notificación a las bolsas y a las contrapartes.
5. **Resolución.** Los equipos técnicos trabajan para restablecer las operaciones normales. En el caso de caídas de sistemas, esto implica la conmutación por error a sistemas de respaldo, el reinicio de servicios o el despliegue de parches de emergencia.
6. **Recuperación.** Una vez abordada la causa raíz, se reanudan las operaciones normales. Se concilian las órdenes, las operaciones y las posiciones pendientes. Las operaciones perdidas durante la caída se evalúan por su impacto en los clientes.
7. **Revisión posterior al incidente.** Se realiza una revisión formal para documentar la causa raíz, la cronología, el impacto, la eficacia de la respuesta y las acciones correctivas.

**Matriz de escalado.** La ruta de escalado se define por nivel de gravedad:

- SEV-1: responsable de incidente, CTO/COO, responsable de negociación, Director de Riesgos (CRO), CEO (si hay impacto en todo el mercado)
- SEV-2: responsable de incidente, VP de Tecnología, responsable de operaciones de negociación, Director de Riesgos (CRO)
- SEV-3: responsable del equipo de tecnología, gerente de operaciones
- SEV-4: colaborador individual, supervisor

**Técnicas de análisis de causa raíz.** Dos métodos ampliamente utilizados:

- **Los 5 porqués.** Preguntar "por qué" de forma iterativa hasta identificar la causa raíz. Ejemplo: ¿Por qué se produjo el error de negociación? Porque se seleccionó la cuenta equivocada. ¿Por qué? Porque el desplegable de cuentas mostraba nombres similares. ¿Por qué? Porque la interfaz no muestra los números de cuenta junto a los nombres. ¿Por qué? Porque el formato de visualización de cuentas nunca se actualizó tras la adquisición de nuevos clientes por parte de la firma. Causa raíz: diseño inadecuado de la interfaz, agravado por lagunas de integración de sistemas posteriores a la adquisición.
- **Diagrama de espina de pescado (Ishikawa).** Clasifica las causas potenciales en seis ramas: Personas, Proceso, Tecnología, Datos, Entorno y Externos. Cada rama se explora para identificar factores contribuyentes.

**Seguimiento de acciones correctivas.** Todo análisis de causa raíz produce acciones correctivas. A cada acción se le asigna un responsable, una fecha objetivo de finalización y un estado (abierta, en curso, completada, verificada). Se mantiene un registro de acciones correctivas que se revisa en las reuniones periódicas de riesgo operacional. Las acciones correctivas no se consideran cerradas hasta que se han verificado de forma independiente como eficaces.

### Continuidad de negocio y recuperación ante desastres
Las operaciones de negociación deben mantener la capacidad de continuar las funciones críticas durante eventos disruptivos. Los requisitos regulatorios (incluida la Regla 4370 de FINRA) obligan a los bróker-dealers a planificar la continuidad de negocio.

**Regla 4370 de FINRA (Planes de continuidad de negocio e información de contacto de emergencia).** Todo miembro de FINRA debe crear y mantener un plan de continuidad de negocio (BCP) por escrito que aborde, como mínimo: la copia de seguridad y la recuperación de datos, todos los sistemas críticos para la misión, las evaluaciones financieras y operativas, las comunicaciones alternativas con clientes y reguladores, la ubicación física alternativa, el impacto en los constituyentes críticos del negocio, el reporting regulatorio y las comunicaciones con los reguladores. El plan debe actualizarse ante cualquier cambio material en las operaciones, la estructura, el negocio o la ubicación de la firma.

**Objetivo de tiempo de recuperación (RTO).** La duración máxima aceptable de una caída del sistema antes de que el impacto en el negocio resulte inaceptable. En las operaciones de negociación, los RTO se miden típicamente en minutos u horas:

| Sistema | RTO típico |
|---|---|
| Sistema de gestión de órdenes | < 30 minutos |
| Flujos de datos de mercado | < 15 minutos |
| Conectividad con las bolsas | < 15 minutos |
| Sistema de gestión de riesgos | < 1 hora |
| Interfaz de liquidación/compensación | < 2 horas |
| Sistemas de reporting a clientes | < 4 horas |

**Objetivo de punto de recuperación (RPO).** La cantidad máxima aceptable de pérdida de datos medida en tiempo. Un RPO de 5 minutos significa que la firma puede tolerar perder como máximo 5 minutos de datos de transacciones. En los sistemas de negociación, los RPO suelen ser cercanos a cero (replicación síncrona) para los datos de órdenes y ejecución, y de minutos para los datos menos críticos.

**Procedimientos de conmutación por error.** Los sistemas críticos deben disponer de una conmutación por error automatizada o semiautomatizada a entornos secundarios. Esto incluye: replicación de bases de datos activo-pasivo con promoción automática del sistema en espera, rutas de red redundantes hacia las bolsas y las entidades de compensación, centros de datos geográficamente separados y entornos de negociación de recuperación ante desastres preconfigurados.

**Capacidades de negociación remota.** Las firmas deben garantizar que los operadores y el personal de operaciones puedan trabajar desde ubicaciones alternativas. Esto incluye: acceso VPN a los sistemas de negociación, estaciones de trabajo de negociación remota preaprovisionadas, comunicación de voz probada (torretas de negociación, líneas telefónicas grabadas) desde ubicaciones remotas y procedimientos documentados para activar la negociación remota.

**Planes de comunicación.** Durante una interrupción, la firma debe comunicarse con: los clientes (sobre el estado de las órdenes, el acceso a la cuenta y los métodos de contacto alternativos), los reguladores (FINRA, SEC, bolsas), las contrapartes y las entidades de compensación, los empleados y los proveedores críticos. Los árboles de contacto y las plantillas de comunicación deben estar preestablecidos y probados.

**Requisitos de prueba.** La Regla 4370 de FINRA exige que los BCP se revisen y se prueben al menos una vez al año. Las mejores prácticas del sector incluyen: ejercicios de simulación en mesa (recorrido de escenarios), pruebas funcionales de los sistemas de respaldo y de la conmutación por error, ejercicios de simulación a gran escala y pruebas con terceros (bolsas y entidades de compensación). Los resultados de las pruebas deben documentarse y las deficiencias deben abordarse mediante acciones correctivas.

### Riesgo tecnológico
El riesgo tecnológico es un subconjunto del riesgo operacional que resulta especialmente agudo en las operaciones de negociación debido a la dependencia de sistemas automatizados para el encaminamiento de órdenes, la ejecución, la gestión de riesgos y el procesamiento de liquidaciones.

**Fiabilidad de los sistemas.** Los sistemas de negociación deben cumplir altos estándares de disponibilidad. Los objetivos habituales son un 99,95 % de uptime (aproximadamente 4,4 horas de indisponibilidad admisible al año) para los sistemas críticos para la misión. La fiabilidad se logra mediante una arquitectura redundante, una monitorización automatizada, una planificación de capacidad y pruebas de rendimiento periódicas.

**Gestión de cambios.** Los cambios de software y de configuración en los sistemas de negociación son una fuente principal de incidentes operacionales. Un proceso disciplinado de gestión de cambios incluye: documentación de la solicitud de cambio, evaluación del impacto, pruebas en entornos que no son de producción, ventanas de despliegue programadas (evitando el horario de mercado para los cambios de alto riesgo), procedimientos de reversión y verificación posterior al despliegue. Los cambios de emergencia durante el horario de mercado requieren una aprobación acelerada con una mayor concienciación del riesgo.

**Gestión del riesgo de proveedores.** Las operaciones de negociación dependen de numerosos proveedores externos para los datos de mercado, el encaminamiento de órdenes, la compensación, la liquidación y la infraestructura tecnológica. La gestión del riesgo de proveedores incluye: diligencia debida antes de la incorporación, acuerdos de nivel de servicio (SLA) con estándares de rendimiento medibles, monitorización continua del rendimiento y la salud financiera del proveedor, planes de contingencia ante el fallo del proveedor y evaluación del riesgo de concentración (evitar una dependencia excesiva de un único proveedor para funciones críticas).

**Ciberseguridad en los sistemas de negociación.** Los sistemas de negociación son objetivos de gran valor para los ciberataques. Los controles clave de ciberseguridad incluyen: segmentación de red para aislar los sistemas de negociación, autenticación multifactor para el acceso a los sistemas, cifrado de los datos en tránsito y en reposo, sistemas de detección y prevención de intrusiones, pruebas de penetración periódicas y planes de respuesta a incidentes específicos para eventos cibernéticos.

**Fallos de los sistemas de datos de mercado.** La pérdida de datos de mercado (precios, cotizaciones, datos de referencia) puede impedir el precio preciso de las órdenes, el cálculo de riesgos y las comprobaciones de cumplimiento. Las firmas deben mantener: flujos de datos de mercado redundantes de varios proveedores, mecanismos de precios de respaldo (último precio conocido, entrada manual de precios con controles) y alertas por datos obsoletos o ausentes. Los fallos de datos de mercado que afecten al encaminamiento de órdenes o a la calidad de ejecución deben clasificarse y gestionarse como incidentes operacionales.

**Fallos de los sistemas de encaminamiento de órdenes.** La imposibilidad de encaminar órdenes a las bolsas o a los centros de negociación es un incidente SEV-1 para una operación de negociación. Los controles incluyen: conexiones FIX redundantes con cada centro de ejecución, rutas alternativas de encaminamiento de órdenes, capacidades de entrada manual de órdenes en terminales de bolsa como último recurso y procedimientos preestablecidos para notificar a los clientes los retrasos de ejecución.

## Ejemplos resueltos

Hay tres ejemplos resueltos en [references/examples.md](references/examples.md): cárgalos para un escenario de principio a fin: (1) construir un marco de riesgo operacional para las mesas de negociación de un bróker-dealer, (2) diseñar un proceso estandarizado de tratamiento y corrección de errores de negociación y (3) implantar un cuadro de mando de KRI para la dirección de las operaciones de negociación.

## Errores frecuentes
- Tratar la gestión del riesgo operacional como un ejercicio de cumplimiento en lugar de como una disciplina de gestión empresarial: se rellenan formularios, pero los riesgos no se gestionan ni se mitigan activamente.
- No hacer seguimiento de los cuasi-incidentes junto con las pérdidas reales, perdiendo así señales de alerta temprana del deterioro de los controles.
- Fijar los umbrales de los KRI por aspiración y no con datos: los umbrales que están perpetuamente en rojo pierden credibilidad y la dirección los ignora.
- Permitir correcciones de errores de negociación sin documentación, lo que crea una exposición al riesgo invisible e impide el análisis de causa raíz.
- Invertir poco en los procesos de conciliación: las roturas antiguas son un indicador adelantado de fallos operacionales y de posibles pérdidas financieras, y sin embargo la resolución de roturas suele quedar despriorizada frente al procesamiento de operaciones nuevas.
- Depender únicamente de la conciliación de fin de día cuando la monitorización de posiciones intradía detectaría los errores horas antes y reduciría el impacto en el P&L.
- Realizar las pruebas del plan de continuidad de negocio como un trámite burocrático, sin escenarios realistas, y no identificar así las lagunas de recuperación reales.
- Ignorar la gestión del cambio tecnológico como fuente de riesgo operacional: una proporción desproporcionada de los incidentes graves se origina en despliegues de software y cambios de configuración.
- No establecer matrices de escalado claras, lo que da lugar a respuestas ad hoc a los incidentes que varían según quién esté de guardia.
- Clasificar todos los eventos de riesgo operacional en una única categoría en lugar de usar la taxonomía de Basilea, lo que impide un análisis de tendencias y un benchmarking significativos.
- Pasar por alto el riesgo de concentración de proveedores: el fallo de un único proveedor que afecte a los datos de mercado, al encaminamiento de órdenes o a la compensación puede ser un evento de riesgo operacional para toda la firma.
- No cerrar el círculo de las acciones correctivas: los análisis de causa raíz producen recomendaciones, pero sin seguimiento ni verificación los mismos fallos se repiten.

## Referencias cruzadas
- **Ciclo de vida de las órdenes** (order-lifecycle; en esta biblioteca, plugin trading-operations): el ciclo de vida de la orden, desde la entrada de la orden hasta la ejecución, es donde se originan muchos eventos de riesgo operacional; la detección y la prevención de errores están integradas en cada etapa.
- **Liquidación y compensación** (settlement-clearing; en esta biblioteca, plugin trading-operations): los fallos de liquidación y las roturas de compensación son una categoría principal de riesgo operacional; los procesos de gestión de fallos de liquidación están estrechamente vinculados al marco de riesgo operacional.
- **counterparty-risk** (plugin counterparty-risk del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): los fallos de las contrapartes (incumplimiento en la entrega de valores o en el pago de efectivo) son un riesgo operacional externo que se cruza con la gestión del riesgo de crédito.
- **Ejecución de operaciones** (trade-execution; en esta biblioteca, plugin trading-operations): los fallos de calidad de ejecución, los errores de encaminamiento y los incumplimientos de mejor ejecución son eventos de riesgo operacional con implicaciones regulatorias.
- **pre-trade-compliance** (plugin pre-trade-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): las comprobaciones previas a la negociación sirven como controles preventivos frente a errores de negociación, negociación no autorizada e incumplimiento de las restricciones de cuenta.
- **post-trade-compliance** (plugin post-trade-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): la vigilancia posterior a la negociación detecta errores y anomalías que eludieron los controles previos.
- **books-and-records** (plugin books-and-records del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): la documentación de eventos de pérdida, los registros de incidentes y la actividad de la cuenta de errores son libros y registros regulatorios sujetos a requisitos de conservación.
- **examination-readiness** (plugin examination-readiness del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): los marcos de riesgo operacional, los registros de incidentes y la documentación del BCP son temas habituales de inspección para los examinadores de FINRA y de la SEC.
- **privacy-data-security** (plugin privacy-data-security del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): los incidentes de ciberseguridad que afectan a los sistemas de negociación son eventos de riesgo operacional que también activan obligaciones de protección de datos y de notificación de brechas.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
