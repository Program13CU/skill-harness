---
name: stp-automation
description: "Mide y eleva las tasas de procesamiento directo (STP, 'straight-through processing') en las operaciones de valores mediante un procesamiento sin intervención manual y basado en excepciones. Úsala al medir tasas de STP y analizar puntos de contacto manuales ('manual touchpoints') en un proceso existente, al sustituir flujos de revisión total ('review-all') por un procesamiento basado en excepciones ('exception-based processing'), al evaluar RPA frente a automatización basada en API ('API-based') o híbrida ('hybrid') para sistemas heredados, al construir colas de excepciones ('exception queuing'), su categorización ('categorization') y flujos de resolución automática ('auto-resolution'), al realizar minería de procesos ('process mining') o análisis de causa raíz ('root cause analysis') sobre volúmenes de excepciones, o al fijar objetivos de tasa de STP ('STP rate targets') y programas de mejora continua ('continuous improvement'). Para cadenas de aprobación ('approval chains'), controles de doble firma ('four-eyes controls') y monitorización de SLA ('SLA monitoring'), véase workflow-automation (plugin workflow-automation del catálogo original, no incluida en esta biblioteca)."
---

# STP y automatización

## Conceptos básicos

### 1. Fundamentos del STP

El procesamiento directo (straight-through processing) es la finalización automatizada de extremo a extremo de un proceso de negocio sin intervención manual: una operación entra en el sistema por un extremo y sale por el otro como un evento completado, registrado y confirmado, sin que ninguna persona la toque por el camino. El STP auténtico implica cero intervención manual en el camino feliz; un proceso con una revisión o una aprobación humana en un punto intermedio está parcialmente automatizado, no es STP.

**Cálculo de la tasa de STP.** La métrica fundamental es:

```
Tasa de STP = Finalizaciones automatizadas / Volumen total * 100
```

Una «finalización automatizada» es una operación o una instancia de flujo de trabajo que atravesó todos los pasos sin intervención manual. Si una operación exige que una persona confirme un identificador de contraparte antes de poder liquidarse, esa operación no es STP, aunque todos los demás pasos estuvieran automatizados. El denominador es el volumen total, incluidos tanto los elementos automatizados como las excepciones.

**Referencias del sector por tipo de proceso.** Las tasas de STP varían significativamente según el dominio y la madurez de la firma:
- Procesamiento de operaciones de renta variable (cotizadas, nacionales): 90-98 % en firmas maduras
- Procesamiento de operaciones de renta fija: 70-85 % (inferior debido a identificadores y convenciones de liquidación menos estandarizados)
- Apertura de cuentas (cuentas individuales/mancomunadas simples): 60-80 %
- Apertura de cuentas (cuentas complejas de entidades/fideicomisos): 20-40 %
- Acciones societarias (eventos obligatorios): 80-90 %
- Acciones societarias (eventos voluntarios): 30-50 %
- Conciliación (posiciones y efectivo): tasas de casación automática del 85-95 %
- Casación de instrucciones de liquidación: 75-90 %

Estos rangos reflejan el espectro que va desde los brókeres-dealers de tamaño medio hasta los grandes bancos depositarios. La posición de una firma dentro del rango depende de la calidad de los datos, la madurez de la integración de sistemas y la complejidad de su combinación de productos.

**El caso de negocio del STP** se acumula en cuatro dimensiones: reducción de costes (el coste laboral por operación se convierte en coste fijo de infraestructura), velocidad (segundos en lugar de colas y retrasos por traspasos, lo que reduce directamente el riesgo de liquidación), reducción de errores (reglas consistentes en lugar de retecleo y variabilidad de criterio) y escalabilidad (los picos de volumen a fin de trimestre o los racimos de acciones societarias no exigen una dotación de personal proporcional).

### 2. Arquitectura del STP

Construir capacidad de STP requiere cinco capas arquitectónicas que funcionan de forma concertada. Una debilidad en cualquiera de las capas rompe la cadena y obliga a la intervención manual.

**Estandarización de datos.** Es el fundamento. El STP falla cuando los sistemas no coinciden en cómo representar la misma entidad. La estandarización abarca:
- **Identificadores.** Identificadores de valores (CUSIP, ISIN, SEDOL, ticker), identificadores de contraparte (LEI, número de participante de DTCC, código BIC/SWIFT), identificadores de cuenta (número de cuenta del custodio, ID de cuenta interna). Todos los sistemas de la cadena deben resolver al mismo identificador para la misma entidad.
- **Formatos.** Formatos de fecha (ISO 8601), códigos de divisa (ISO 4217), códigos de país (ISO 3166), representaciones de cantidades (acciones enteras frente a fraccionarias, con signo frente a sin signo), formatos de precio (decimal frente a fracción para renta fija).
- **Datos de referencia.** Una fuente única de verdad (golden source) para los datos maestros de valores, los datos de contrapartes y los datos de cuentas que consumen todos los sistemas. Las discrepancias en los datos de referencia son la mayor fuente individual de roturas del STP.
- **Estándares de mensajería.** Protocolo FIX para mensajes de operaciones, SWIFT para instrucciones de liquidación, ISO 20022 para pagos y acciones societarias. La adopción de mensajería estándar del sector reduce los errores de traducción.

**Reglas de validación.** En cada paso del proceso, el sistema aplica comprobaciones automatizadas para confirmar que los datos son completos, consistentes y están dentro de los parámetros esperados:
- **Comprobaciones de integridad.** Todos los campos obligatorios cumplimentados (p. ej., una instrucción de liquidación debe tener fecha de liquidación, identificador del valor, cantidad, contraparte y lugar de liquidación).
- **Comprobaciones de formato.** Los valores se ajustan a los formatos esperados (las fechas son válidas, los importes son numéricos, los identificadores coinciden con los patrones esperados).
- **Comprobaciones entre campos.** Consistencia lógica entre campos (la fecha de liquidación es posterior a la fecha de operación, la cantidad y el sentido concuerdan con el cálculo del efectivo neto, la divisa coincide con la denominación del valor).
- **Comprobaciones de rango.** Los valores caen dentro de rangos aceptables (el precio está dentro de una tolerancia respecto al último precio conocido, la cantidad no supera la posición, la fecha de liquidación está dentro del ciclo de liquidación estándar).
- **Comprobaciones referenciales.** Las entidades referenciadas existen en el sistema (el valor está en el maestro de valores, la contraparte está en la base de datos de contrapartes, la cuenta está activa).

**Reglas de encaminamiento.** Toma de decisiones automatizada que dirige una operación por la ruta de procesamiento correcta sin juicio humano:
- **Encaminamiento por producto.** La renta variable va a liquidación de renta variable, la renta fija a liquidación de renta fija, los derivados a procesamiento de derivados.
- **Encaminamiento por mercado.** Las operaciones nacionales van a los sistemas de liquidación nacionales, las operaciones internacionales a custodia global.
- **Encaminamiento por contraparte.** Las operaciones con determinadas contrapartes van a colas o sistemas especializados (p. ej., operaciones de prime brokerage, DVP frente a entrega libre).
- **Encaminamiento por umbral.** Las operaciones por encima de un umbral de importe o de cantidad van a una cola de revisión sénior. Las operaciones por debajo del umbral se procesan automáticamente.
- **Encaminamiento regulatorio.** Las operaciones sujetas a requisitos regulatorios específicos (ERISA, cribado OFAC, localización de la Regla SHO) pasan por la comprobación de cumplimiento correspondiente.

**Tratamiento de excepciones.** Cuando una operación no supera la validación o no puede encaminarse automáticamente, el sistema debe identificar la excepción, categorizarla y encaminarla a la cola de resolución adecuada. Esta es la frontera entre el STP y el procesamiento manual. El objetivo es hacer que la frontera de excepciones sea lo más estrecha posible, tratando automáticamente tantos casos límite como permita la tolerancia al riesgo.

**Seguimiento de estados.** Monitorización automatizada del avance de cada operación por el proceso. Cada paso del flujo de trabajo actualiza un registro de estado. El seguimiento de estados permite cuadros de mando en tiempo real, escalado automatizado cuando los elementos envejecen más allá de los umbrales e informes de integridad de fin de día.

### 3. Procesamiento basado en excepciones

El cambio fundacional en la eficiencia operativa es pasar de un modelo de revisión total (una persona revisa todas las operaciones) a un modelo de revisión de excepciones (una persona revisa únicamente las operaciones que no superan la validación automatizada).

**Categorización de excepciones.** Una gestión eficaz de excepciones requiere una taxonomía de tipos de excepción:
- **Excepciones de calidad de datos.** Datos faltantes, formatos inválidos, identificadores no reconocidos. Son evitables con una mejor gestión de datos en origen y son los objetivos de máxima prioridad para la mejora del STP.
- **Excepciones por fallo de validación.** Operaciones que no superan las comprobaciones entre campos, de rango o referenciales. Ejemplos: incumplimiento de la tolerancia de precio, instrucciones de liquidación no casadas, cantidad que supera la posición.
- **Excepciones por incumplimiento de reglas.** Operaciones que infringen reglas de negocio o normas de cumplimiento. Ejemplos: incumplimiento de un límite de concentración, operación sobre un valor restringido, contraparte no aprobada.
- **Excepciones por error de sistema.** Fallos técnicos: tiempo de espera agotado, pérdida de conectividad, error de análisis sintáctico de mensajes. Son problemas de infraestructura, no de lógica de negocio.
- **Excepciones de timing.** Operaciones que llegan demasiado tarde para el procesamiento del mismo día, que pierden un horario límite o que referencian un evento con fecha futura que aún no puede procesarse.

**Colas y priorización de excepciones.** Las excepciones se encaminan a colas de trabajo organizadas por tipo, gravedad y urgencia. Los factores de priorización incluyen:
- Proximidad de la fecha de liquidación (los elementos que liquidan hoy o mañana tienen la máxima prioridad)
- Importe monetario (las operaciones más grandes conllevan más riesgo financiero si no se resuelven)
- Requisitos de SLA de la contraparte (algunas contrapartes tienen plazos contractuales de resolución)
- Plazos regulatorios (p. ej., cumplimiento de la liquidación T+1, plazos de elección en acciones societarias)
- Antigüedad (los elementos que llevan más tiempo en la cola reciben una prioridad creciente)

**Flujos de resolución de excepciones.** Cada categoría de excepción tiene un procedimiento de resolución definido:
1. El resolutor abre la excepción y revisa los detalles.
2. El sistema presenta la causa raíz probable según la categoría de la excepción y los patrones históricos.
3. El resolutor adopta la acción correctiva (subsana los datos, contacta con la contraparte, aplica una anulación con documentación, cancela y vuelve a registrar).
4. La operación corregida vuelve a entrar en el flujo automatizado desde el punto de fallo.
5. La resolución se registra con la acción adoptada, la identidad del resolutor y la marca temporal.

**Reglas de resolución automática.** Para categorías de excepciones bien entendidas y de bajo riesgo, el sistema puede aplicar una resolución automatizada sin intervención humana. Ejemplos:
- Si falta un identificador de valor pero puede derivarse de otros campos (p. ej., ticker + mercado identifican de forma única un CUSIP), rellenarlo automáticamente y reprocesar.
- Si un descuadre de instrucciones de liquidación está dentro de una tolerancia definida (p. ej., diferencia de intereses devengados inferior a $1.00), casar automáticamente.
- Si un incumplimiento de la tolerancia de precio se debe a un precio de referencia obsoleto, actualizar automáticamente el precio de referencia desde el flujo de datos de mercado y revalidar.

Las reglas de resolución automática exigen una gobernanza cuidadosa. Cada regla debe documentarse con su justificación, su evaluación de riesgo, la autoridad de aprobación y un calendario de revisión periódica.

**Métricas de excepciones.** Mediciones clave para la gestión de excepciones:
- **Volumen de excepciones.** Total de excepciones por periodo, desglosado por categoría. El análisis de tendencias revela si el STP mejora o se degrada.
- **Tasa de excepciones.** Excepciones como porcentaje del volumen total. Es el inverso de la tasa de STP.
- **Distribución por antigüedad.** Cuánto tiempo permanecen sin resolver las excepciones. Una cola saludable resuelve la mayoría de los elementos el mismo día. Los elementos que superan un día exigen escalado.
- **Tiempo de resolución.** Tiempo medio y mediano desde la creación de la excepción hasta su resolución. Desglosado por categoría para identificar qué tipos tardan más en resolverse.
- **Excepciones repetidas.** Operaciones o contrapartes que generan la misma excepción de forma reiterada. Son los objetivos de mayor valor para la remediación de la causa raíz.
- **Tasa de resolución automática.** El porcentaje de excepciones resueltas por reglas de resolución automática sin intervención humana. Una métrica sub-STP que mide la eficacia de la capa de resolución automática.

### 4. Patrones de automatización de procesos

Distintos contextos operativos exigen distintos enfoques de automatización. Los patrones siguientes se enumeran de menor a mayor sofisticación.

**Automatización basada en reglas.** Lógica si-entonces aplicada a datos estructurados. La forma de automatización más común y más fiable. Ejemplos: si la operación es una acción cotizada con una contraparte reconocida y condiciones de liquidación estándar, encaminarla directamente a liquidación. Si la solicitud de apertura de cuenta tiene cumplimentados todos los campos obligatorios y la verificación KYC es satisfactoria, enviarla al custodio. La automatización basada en reglas es determinista, auditable y fácil de explicar a los reguladores.

**Automatización basada en plantillas.** Generación de salidas estandarizadas a partir de entradas variables. Ejemplos: generar instrucciones de liquidación a partir de datos de operaciones usando una plantilla específica de la contraparte, producir informes de cliente rellenando una plantilla con datos de la cuenta, crear presentaciones regulatorias mapeando datos internos al formato requerido. Las plantillas reducen errores al eliminar la composición de forma libre.

**Automatización de flujos de trabajo.** Procesos orquestados de varios pasos en los que la finalización de un paso desencadena el siguiente. Un motor de flujos de trabajo gestiona la secuencia, maneja la lógica de ramificación (si el paso 3 falla, encaminar al tratamiento de excepciones; si el paso 3 tiene éxito, continuar al paso 4) y hace seguimiento del estado. La automatización de flujos de trabajo es la columna vertebral del STP: conecta pasos automatizados individuales en una cadena de extremo a extremo.

**Automatización robótica de procesos (RPA).** Bots de software que interactúan con las interfaces de usuario de las aplicaciones igual que lo haría una persona: pulsando botones, introduciendo datos en campos, leyendo valores de pantalla, navegando por menús. La RPA es el patrón de automatización de último recurso, usado cuando:
- El sistema de destino no tiene API ni opción de integración basada en archivos
- El sistema es una aplicación heredada que no puede modificarse
- La integración es temporal (como puente hasta que se construya una API adecuada)
- El volumen no justifica el coste de construir una integración nativa

La RPA es frágil —los cambios de interfaz rompen el bot— y exige mantenimiento continuo. Es una solución pragmática, no arquitectónica.

**Automatización basada en API.** Comunicación sistema a sistema a través de interfaces definidas. El estándar de oro para la integración porque es estructurada, versionada, documentada y testeable. Las API REST, los servicios web SOAP y las conexiones por protocolo FIX entran en esta categoría. La automatización basada en API permite procesamiento síncrono en tiempo real (petición-respuesta) o procesamiento asíncrono (envío sin espera con callback o sondeo).

**Automatización asistida por aprendizaje automático.** Clasificación, detección de anomalías y reconocimiento de patrones aplicados a datos operativos. Ejemplos: clasificar los avisos de acciones societarias entrantes por tipo de evento, detectar fallos de liquidación anómalos que puedan indicar un problema con una contraparte, predecir qué elementos de excepción es probable que se resuelvan automáticamente frente a los que requieren atención humana. La automatización asistida por ML complementa el procesamiento basado en reglas al manejar casos en los que las reglas son demasiado complejas de enumerar o en los que los patrones evolucionan con el tiempo.

### 5. STP por dominio operativo

Cada dominio operativo tiene características de STP, retos y factores de éxito distintos.

**STP de apertura de cuentas.** Desde la recepción de la solicitud hasta la cuenta financiada y activa. La taxonomía NIGO, la validación previa al envío, las matrices de requisitos de documentación y el diseño del envío al custodio se tratan en account-opening-workflow (Flujo de trabajo de apertura de cuentas, de esta biblioteca); aplica el marco de medición y gestión de excepciones de esta skill a los objetivos allí definidos (60-80 % de STP para cuentas individuales/mancomunadas simples, 20-40 % para cuentas complejas de entidades/fideicomisos).

**STP de procesamiento de operaciones.** Desde la ejecución de la operación hasta la asignación, la confirmación y el registro. Retos clave de STP: complejidad de la asignación de operaciones en bloque, casación de confirmaciones con contrapartes, condiciones de liquidación no estándar, reporte tardío de operaciones, enriquecimiento manual de detalles de operaciones. Factores de éxito: reglas de asignación estandarizadas, casación automatizada de confirmaciones (CTM, ALERT), calidad de los datos de referencia de valores y contrapartes, validación en tiempo real de las operaciones frente a las normas de cumplimiento.

**STP de liquidación.** Desde el registro de la operación hasta la entrega/recepción de valores y fondos. Retos clave de STP: descuadres de instrucciones de liquidación, fallos por valores o fondos insuficientes, complejidad de la liquidación transfronteriza (zonas horarias, prácticas de mercado locales, requisitos de los CSD), decisiones de liquidación parcial. Factores de éxito: bases de datos de SSI (instrucciones permanentes de liquidación), motores de casación automatizados, comprobaciones de posiciones previas a la liquidación, gestión proactiva de fallos.

**STP de acciones societarias.** Desde la notificación del evento hasta el cálculo de derechos y el registro. Retos clave de STP: notificaciones de eventos no estructuradas (anuncios en formato narrativo), tipos de eventos complejos (fusiones con elecciones, ampliaciones de capital, escisiones con acciones fraccionarias), plazos de elección ajustados, conciliación de derechos multicustodio. Factores de éxito: mensajería de eventos ISO 20022, depuración automatizada de los datos del evento, cálculo de derechos basado en reglas para eventos obligatorios, seguimiento automatizado de plazos.

**STP de conciliación.** Casación automatizada de los registros internos frente a los registros del custodio y de las contrapartes. Las referencias de tasa de casación automática, el diseño de reglas de casación, la categorización de descuadres y los umbrales de tolerancia se tratan en reconciliation (Conciliación, de esta biblioteca); esa skill es la titular del contenido sobre casación automática, y la conciliación sirve además como control detectivesco principal sobre todos los demás dominios de STP.

**STP de reporting.** Generación y entrega automatizadas de informes regulatorios, informes de clientes e informes de gestión. Retos clave de STP: agregación de datos de múltiples fuentes, requisitos de formato que cambian con las actualizaciones regulatorias, tratamiento de excepciones por datos faltantes o inconsistentes, fallos de entrega (rebote de correo, error de carga en el portal). Factores de éxito: almacén de datos con datos validados y conciliados, generación de informes basada en plantillas, entrega automatizada con seguimiento de confirmaciones, revisión basada en excepciones (revisar solo los informes que no superan la validación).

**STP de facturación.** Cálculo automatizado de comisiones, generación de instrucciones de adeudo y registro de ingresos. Retos clave de STP: estructuras complejas de tarifas (por tramos, con puntos de ruptura, negociadas), eventos de cuenta a mitad de periodo que exigen prorrateo, valoración de activos mantenidos fuera, variaciones en el formato de los archivos de adeudo de los custodios. Factores de éxito: repositorio centralizado de tarifas, obtención automatizada de valoraciones, prorrateo basado en reglas, generación de archivos específicos por custodio, conciliación automatizada de las confirmaciones de adeudo.

### 6. Patrones de integración para operaciones

Los sistemas operativos no funcionan de forma aislada. La arquitectura de integración determina cómo fluyen los datos entre sistemas e impacta directamente en las tasas de STP.

**Integración por API en tiempo real.** Comunicación síncrona de petición-respuesta. Mejor para: ejecución de operaciones, comprobaciones de cumplimiento, verificación KYC, consultas de posiciones, consultas de precios. Características: retroalimentación inmediata, acoplamiento estrecho entre sistemas, exige que ambos sistemas estén disponibles simultáneamente, sensible a la latencia.

**Cola de mensajes / procesamiento orientado a eventos.** Comunicación asíncrona a través de un bróker de mensajes (p. ej., Kafka, RabbitMQ, MQ Series). Mejor para: notificaciones de operaciones, actualizaciones de estado, anuncios de acciones societarias, confirmaciones de liquidación. Características: acoplamiento débil, entrega garantizada, almacenamiento en búfer natural durante picos de volumen, admite patrones de publicación-suscripción en los que varios consumidores procesan el mismo evento.

**Procesamiento de archivos por lotes.** Intercambio periódico de archivos (CSV, ancho fijo, XML) según un calendario. Mejor para: archivos de posiciones de fin de día, archivos de conciliación del custodio, archivos de facturación, archivos de informes regulatorios. Características: sencillo de implementar, bien entendido por los equipos de operaciones, introduce latencia (los datos solo están tan actualizados como el último lote), exige monitorización de archivos y tratamiento de errores para archivos ausentes o corruptos.

**Integración base de datos a base de datos.** Lectura o escritura directa en la base de datos de otro sistema. Mejor para: sistemas estrechamente integrados dentro de la misma pila tecnológica. Características: rápida y flexible, pero crea acoplamiento estrecho, elude la capa de lógica de la aplicación (arriesgado si las reglas de negocio se aplican en la capa de aplicación), complica las actualizaciones (los cambios de esquema rompen las integraciones).

**Extracción de pantalla / RPA.** Interacción automatizada con la interfaz de usuario de otro sistema. Mejor para: sistemas heredados sin API, soluciones puente temporales, procesos de bajo volumen en los que no se justifica el coste de construir una integración adecuada. Características: frágil (los cambios de interfaz rompen la integración), lenta (procesa a velocidad humana), difícil de escalar, pero a veces la única opción.

**Patrones híbridos.** La mayoría de los entornos operativos reales usan una combinación de patrones. Una arquitectura común: API en tiempo real para la ejecución de operaciones y las comprobaciones de cumplimiento, colas de mensajes para notificaciones de eventos entre sistemas, archivos por lotes para la conciliación de fin de día y los flujos de datos de custodios, RPA para las interacciones con sistemas heredados que no pueden sustituirse de inmediato.

**Tratamiento de errores.** Toda integración debe contemplar el fallo usando patrones estándar de resiliencia del software: reintentos con retroceso exponencial para errores transitorios, encaminamiento a cola de mensajes muertos para los mensajes que agotan los reintentos, interruptores de circuito (circuit breakers) para sistemas descendentes que fallan y procesamiento idempotente de mensajes para que los reintentos no puedan crear operaciones duplicadas. El requisito específico de las operaciones es que ningún mensaje fallido puede descartarse en silencio: todo fallo debe aflorar en una cola de excepciones con un responsable asignado.

### 7. Medición y mejora de las tasas de STP

**Cuadros de mando de la tasa de STP.** Una visión en tiempo real o casi real del rendimiento del STP en todos los dominios operativos. El cuadro de mando debe mostrar:
- Tasa de STP del periodo actual por dominio (apertura de cuentas, procesamiento de operaciones, liquidación, etc.)
- Tendencia de la tasa de STP a lo largo del tiempo (diaria, semanal, mensual)
- Desglose del volumen de excepciones por categoría
- Principales generadores de excepciones (contrapartes, tipos de valores, tipos de cuenta que causan más excepciones)
- Distribución por antigüedad de las excepciones abiertas

**Minería de procesos.** Análisis de los datos reales de ejecución del proceso (registros del sistema, marcas temporales, acciones de los usuarios) para reconstruir cómo fluye realmente el trabajo por la organización. La minería de procesos revela:
- Qué pasos están automatizados y cuáles son manuales en la práctica (no solo en teoría)
- Dónde se producen los cuellos de botella (pasos con el mayor tiempo medio de procesamiento)
- Bucles de retrabajo (elementos que vuelven a un paso anterior)
- Desviaciones respecto al proceso previsto (soluciones improvisadas y procedimientos ad hoc)

**Identificación de cuellos de botella.** Uso de la minería de procesos y de los datos de excepciones para localizar los pasos, las reglas o los problemas de calidad de datos concretos que causan la mayoría de las roturas del STP. Normalmente se aplica el principio de Pareto: el 20 % de las causas raíz explica el 80 % de las excepciones. Atacar las principales causas raíz aporta una mejora desproporcionada del STP.

**Análisis de causa raíz de las excepciones.** Para cada categoría de excepción de alto volumen, una investigación estructurada:
1. ¿Qué es la excepción? (Definición precisa y ejemplo)
2. ¿Cuándo ocurre? (En qué paso del proceso, a qué hora del día, en qué condiciones de mercado)
3. ¿Por qué ocurre? (Problema de calidad de datos, datos de referencia ausentes, regla demasiado estricta, limitación del sistema)
4. ¿Cómo se resuelve hoy? (Solución manual improvisada, corrección de datos, anulación)
5. ¿Puede eliminarse la causa raíz? (Corregir los datos en origen, ajustar la regla, mejorar el sistema)
6. Si no puede eliminarse, ¿puede encargarse la resolución automática? (Solución automatizada con los controles adecuados)

**Ciclos de mejora continua.** La mejora del STP es iterativa, no un proyecto puntual. Un ciclo estándar:
1. **Medir.** Establecer las tasas de STP y los perfiles de excepciones actuales.
2. **Analizar.** Identificar las 3-5 principales categorías de excepciones por volumen.
3. **Priorizar.** Ordenar por impacto (volumen multiplicado por el coste por excepción) y viabilidad.
4. **Implantar.** Desplegar la corrección (mejora de la calidad de los datos, ajuste de reglas, nueva resolución automática, mejora del sistema).
5. **Verificar.** Confirmar que el volumen de excepciones disminuye según lo esperado.
6. **Repetir.** Pasar al siguiente conjunto de categorías de excepciones.

**Objetivos de tasa de STP por proceso.** Fijar objetivos realistas exige entender el rendimiento actual y las referencias del sector. Un ritmo de mejora razonable es de 3-5 puntos porcentuales por trimestre para procesos por debajo del 80 % de STP, y de 1-2 puntos porcentuales por trimestre para procesos por encima del 80 % (las ganancias marginales se vuelven más difíciles). Los objetivos por encima del 95 % exigen una inversión significativa en calidad de datos e integración de sistemas y solo deberían perseguirse cuando el volumen justifique el coste.

### 8. Controles operativos en entornos automatizados

La automatización no elimina la necesidad de controles: cambia la naturaleza de los controles, que pasan de comprobaciones manuales a monitorización automatizada y gobernanza de la propia automatización.

**Separación de funciones en flujos de trabajo automatizados.** La persona que configura las reglas de automatización no debería ser la misma que las aprueba para producción. Los cambios de reglas deberían seguir un ciclo de desarrollo-pruebas-aprobación-despliegue análogo a la gestión de versiones de software.

**Pistas de auditoría.** Toda acción automatizada debe registrarse con detalle suficiente para reconstruir qué ocurrió, cuándo, por qué y en virtud de qué regla. La pista de auditoría debe capturar: los datos de entrada, la regla o lógica aplicada, la decisión tomada, la acción adoptada y la marca temporal. Esto no es negociable para estar preparado ante una inspección regulatoria.

**Monitorización y alertas automatizadas.** Sustituir la revisión supervisora manual por monitorización automatizada:
- **Monitorización de volumen.** Alertar cuando los volúmenes de operaciones se desvíen significativamente de los rangos esperados (puede indicar un problema de sistema o un evento de mercado).
- **Monitorización de la tasa de STP.** Alertar cuando la tasa de STP caiga por debajo de un umbral (puede indicar un problema de calidad de datos o un cambio de sistema).
- **Alertas de antigüedad.** Escalar los elementos de excepción que superen los umbrales de tiempo de resolución.
- **Alertas de descuadres de conciliación.** Escalar los descuadres de conciliación que superen los umbrales de tolerancia.
- **Monitorización de la salud del sistema.** Monitorizar la conectividad de las integraciones, la profundidad de las colas de mensajes y las horas de llegada de los archivos por lotes.

**Conciliación automatizada como control.** En un entorno de STP, la conciliación actúa como control detectivesco principal. Si el procesamiento automatizado produce resultados correctos, la conciliación lo confirmará. Si algo ha ido mal (un error de regla, un problema con un flujo de datos, un defecto del sistema), la conciliación aflorará la discrepancia. La conciliación automatizada —con casación automatizada, categorización automatizada de descuadres y escalado por antigüedad— es el marco de control que hace fiable el STP.

**Gestión de cambios de las reglas de automatización.** Los cambios de reglas son la actividad de mayor riesgo en un entorno automatizado, porque un error de regla puede afectar a todas las operaciones que pasan por ella. La gestión de cambios debe incluir:
- Justificación de negocio documentada del cambio
- Análisis de impacto (qué operaciones y volúmenes se ven afectados)
- Pruebas en un entorno no productivo con datos representativos
- Aprobación tanto de la dirección de operaciones como de cumplimiento
- Despliegue con capacidad de reversión
- Monitorización posterior al despliegue para detectar consecuencias no previstas

**Pruebas de los cambios de automatización.** Antes de que cualquier cambio de regla entre en producción, debe probarse con datos históricos para confirmar que (a) produce el resultado correcto para la categoría de excepción objetivo y (b) no rompe el STP de los elementos previamente automatizados. Las pruebas de regresión son esenciales.

**Expectativas regulatorias sobre los controles automatizados.** Los reguladores (SEC, FINRA, OCC, Reserva Federal) esperan que las firmas demuestren que sus procesos automatizados están sujetos a gobernanza, monitorización y pruebas. Entre las expectativas concretas figuran:
- Políticas y procedimientos documentados para la gobernanza de la automatización
- Validación periódica de que las reglas automatizadas funcionan según lo previsto
- Procedimientos de escalado cuando los controles automatizados detectan anomalías
- Planificación de la continuidad de negocio ante fallos de la automatización (procedimientos manuales de respaldo)
- Evidencia de supervisión por la dirección de los procesos automatizados (revisiones de cuadros de mando, informes de excepciones, debates sobre la tasa de STP en los comités de operaciones)

## Ejemplos resueltos

Un ejemplo resuelto —un programa de mejora del STP a 12 meses para el procesamiento de operaciones de renta variable y renta fija de un bróker-dealer (remediación de la calidad de datos, actualización de la integración, reglas de resolución automática)— está en [references/examples.md](references/examples.md); cárgalo cuando diseñes una hoja de ruta concreta de mejora del STP.

### Ejemplos de apertura de cuentas y conciliación

Para un ejemplo resuelto de procesamiento de apertura de cuentas basado en excepciones (revisión por niveles, validación previa al envío, reducción de NIGO), véase account-opening-workflow (Flujo de trabajo de apertura de cuentas, de esta biblioteca). Para ejemplos resueltos de casación automática en conciliación y de programas de reducción de descuadres, véase reconciliation (Conciliación, de esta biblioteca).

## Errores comunes

- **Automatizar un proceso defectuoso.** Automatizar pasos manuales sin rediseñar antes el flujo de trabajo incorpora la ineficiencia de forma permanente. Antes de automatizar, pregúntate si el paso es siquiera necesario.
- **Medir la tasa de STP sin una definición precisa.** Si no se define rigurosamente qué es una «finalización STP», la métrica pierde sentido. Cada dominio necesita una definición clara de qué cuenta como automatizado y qué como manual.
- **Descuidar la calidad de los datos como causa raíz.** La mayoría de las roturas del STP se remontan a problemas de calidad de datos: identificadores ausentes, datos de referencia obsoletos, formatos inconsistentes. Invertir en mejoras del sistema sin arreglar la calidad de los datos da resultados decepcionantes.
- **Sobreingeniería de las reglas de resolución automática.** Las reglas de resolución automática demasiado agresivas (casación con tolerancias laxas, autocorrección de datos sin validación suficiente) introducen errores silenciosos. Cada regla necesita una evaluación de riesgo documentada.
- **Tratar la RPA como solución permanente.** La RPA es un puente táctico, no una arquitectura estratégica. Las firmas que construyen grandes parques de RPA sin un plan para sustituir los bots por integraciones de API acumulan automatizaciones frágiles y de alto mantenimiento.
- **Ignorar la dimensión humana de la automatización.** El personal de operaciones puede resistirse a las iniciativas de STP si percibe que su puesto está amenazado. Los programas exitosos reorientan al personal desde el procesamiento manual hacia el análisis de excepciones, la mejora de procesos y el servicio al cliente.
- **Desplegar cambios de reglas sin pruebas de regresión.** Una regla nueva que corrige una categoría de excepción puede romper el STP de otra. Todo cambio de regla debe probarse con la gama completa de tipos de operaciones.
- **Fijar objetivos de STP poco realistas.** Aspirar a un 99 % de STP en un proceso que maneja operaciones complejas y variables (p. ej., acciones societarias voluntarias, aperturas de cuentas de entidades) desperdicia recursos. Fija objetivos que reflejen la complejidad inherente del proceso.
- **No monitorizar los procesos automatizados.** Una vez que un proceso está automatizado, existe la tentación de dar por hecho que funciona correctamente. Sin monitorización continua, conciliación y alertas, los errores de los procesos automatizados pueden persistir sin detectarse y acumularse.
- **Omitir la medición de la línea base.** Lanzar iniciativas de mejora sin conocer la tasa de STP actual hace imposible demostrar valor o priorizar correctamente.

## Referencias cruzadas

- **Automatización de flujos de trabajo** (plugin workflow-automation del catálogo original, no incluida en esta biblioteca): patrones detallados de orquestación de flujos de trabajo de varios pasos, máquinas de estados y encaminamiento de tareas que sustentan las implementaciones de STP.
- **Flujo de trabajo de apertura de cuentas** (skill account-opening-workflow, de esta biblioteca): diseño del proceso de apertura de cuentas de extremo a extremo, incluidos los retos específicos de STP y los requisitos de integración con custodios para cuentas nuevas.
- **Conciliación** (skill reconciliation, de esta biblioteca): lógica de casación automatizada, categorización de descuadres y flujos de resolución que sirven tanto de dominio de STP como de control sobre otros procesos de STP.
- **Liquidación y compensación** (skill settlement-clearing, de esta biblioteca): casación de instrucciones de liquidación, gestión de fallos y patrones de integración con CSD/DTC para el STP de liquidación de operaciones.
- **Acciones societarias** (skill corporate-actions, de esta biblioteca): procesamiento de eventos, cálculo de derechos y flujos de gestión de elecciones con sus retos de STP característicos.
- **Riesgo operacional** (skill operational-risk, de esta biblioteca): marco de riesgo para operaciones automatizadas, incluidos el diseño de controles, la gestión de incidentes y las expectativas regulatorias de resiliencia operativa.
- **Sistemas de gestión de carteras** (skill portfolio-management-systems, de esta biblioteca): arquitectura de PMS, flujos de datos y patrones de integración que actúan como eje de muchos flujos de trabajo de STP de operaciones.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
