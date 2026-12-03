# Automatización de flujos de trabajo — Ejemplos resueltos

## Contenido

1. [Ejemplo 1: Diseño de un flujo de trabajo de aprobación para transferencias de cuentas de importe elevado](#ejemplo-1-diseño-de-un-flujo-de-trabajo-de-aprobación-para-transferencias-de-cuentas-de-importe-elevado) — matriz de aprobación por tipo de transferencia, valor y riesgo; máquina de estados; escalado por tiempo de espera
2. [Ejemplo 2: Construcción de la monitorización de SLA para solicitudes de mantenimiento de cuentas](#ejemplo-2-construcción-de-la-monitorización-de-sla-para-solicitudes-de-mantenimiento-de-cuentas) — objetivos de SLA por tipo de mantenimiento, umbrales de envejecimiento, visibilidad para el asesor
3. [Ejemplo 3: Implantación de reglas de escalado para elecciones sobre acciones societarias que envejecen](#ejemplo-3-implantación-de-reglas-de-escalado-para-elecciones-sobre-acciones-societarias-que-envejecen) — calendario de escalado del día -10 al día 0, alertas de tasa de respuesta, revisión posterior al evento

## Ejemplo 1: Diseño de un flujo de trabajo de aprobación para transferencias de cuentas de importe elevado

**Escenario:** Un bróker-dealer de tamaño medio tramita aproximadamente 300 transferencias de cuentas al mes. La dirección ha identificado que las transferencias de importe elevado (más de 500.000 $) carecen de un proceso de aprobación coherente: algunas reciben revisión de supervisión y otras no, en función del analista que las tramite. El departamento de cumplimiento ha señalado esto como una preocupación de supervisión conforme a la Regla 3110 de FINRA. La firma necesita un flujo de trabajo de aprobación estructurado para todas las transferencias de cuentas, con controles adicionales para las transferencias de importe elevado y alto riesgo.

**Consideraciones de diseño:**
- La Regla 11870 de FINRA impone plazos estrictos (3 días hábiles para la validación y 6 en total para la finalización), por lo que el flujo de trabajo de aprobación no puede añadir un retraso significativo.
- La firma tramita tres tipos de transferencia: ACAT total, ACAT parcial y no ACAT (traspasos internos o journals, transferencias bancarias y entregas DTC).
- El riesgo de la transferencia varía según el tipo, el valor en dólares y las circunstancias (por ejemplo, transferencias a cuentas de terceros, transferencias de clientes de edad avanzada, transferencias iniciadas poco después de un cambio de asesor).
- La firma tiene 12 analistas de operaciones, 3 jefes de equipo y un gerente de operaciones. Cumplimiento cuenta con un analista dedicado de vigilancia para las revisiones de operaciones.

**Análisis:**

Definir la matriz de aprobación:

| Tipo de transferencia | Valor / riesgo | Aprobaciones requeridas | Impacto en el SLA |
|---|---|---|---|
| ACAT total (estándar) | Menos de 500.000 $ | Analista de operaciones (autorrevisión) + registro de supervisión automatizado | Sin retraso añadido |
| ACAT total (importe elevado) | 500.000 $ - 2 M$ | Analista de operaciones + revisión del jefe de equipo | Añade 4 horas como máximo |
| ACAT total (importe muy elevado) | Más de 2 M$ | Analista de operaciones + jefe de equipo + gerente de operaciones | Añade 8 horas como máximo |
| Transferencia a cuenta de terceros | Cualquier valor | Analista de operaciones + jefe de equipo + revisión de cumplimiento | Añade 1 día hábil como máximo |
| Transferencia de un cliente de 65 años o más | Más de 100.000 $ | Analista de operaciones + jefe de equipo (revisión de protección del inversor sénior) | Añade 4 horas como máximo |
| Transferencia bancaria no ACAT | Más de 50.000 $ | Analista de operaciones + jefe de equipo + confirmación mediante llamada de vuelta verbal | Añade 2 horas como máximo |

Modelar el flujo de trabajo como una máquina de estados con los estados: Recibida, Validada, Aprobación pendiente (nivel 1), Aprobación pendiente (nivel 2), Aprobación pendiente (nivel 3), Aprobada, Enviada a ACATS/custodio, En curso, Completada, Rechazada. Las condiciones de guarda de cada transición aplican la matriz de aprobación: el sistema evalúa el valor de la transferencia, el tipo de transferencia, la edad del cliente y la titularidad de la cuenta de destino para determinar qué niveles de aprobación se requieren.

Implantar el escalado por tiempo de espera en cada nivel de aprobación. Si una aprobación de nivel 1 (jefe de equipo) no se atiende en 2 horas, enviar un recordatorio. Si no se atiende en 4 horas, escalar al gerente de operaciones para una aprobación directa o una reasignación. Estos tiempos de espera están calibrados para mantener el ciclo total de aprobación dentro de los plazos de la Regla 11870 de FINRA.

Para el nivel de revisión de cumplimiento (transferencias a cuentas de terceros), el analista de cumplimiento recibe un paquete de revisión estructurado: verificación de la identidad del cliente, relación entre el cliente y el destinatario tercero, origen de la instrucción de transferencia (iniciada por el cliente o por el asesor) y cualquier actividad reciente de la cuenta que pueda indicar explotación u operaciones no autorizadas. El SLA de la revisión de cumplimiento es de 1 día hábil, con escalado al director de cumplimiento (CCO) si se acerca la fecha límite.

El rastro de auditoría captura cada decisión de aprobación: identidad del aprobador, marca de tiempo, decisión (aprobar/rechazar/solicitar más información) y cualquier comentario o justificación. Este rastro de auditoría es la evidencia de la firma sobre la revisión de supervisión a efectos de los exámenes de la Regla 3110 de FINRA.

## Ejemplo 2: Construcción de la monitorización de SLA para solicitudes de mantenimiento de cuentas

**Escenario:** Un RIA con 6.000 millones de dólares bajo gestión tramita aproximadamente 800 solicitudes de mantenimiento de cuentas al mes, incluidas cambios de nombre, actualizaciones de dirección, cambios de beneficiarios, nuevos registros de cuentas y ajustes del cuadro de comisiones. La firma no tiene un seguimiento formal de SLA: las solicitudes se gestionan mediante un buzón de correo compartido y una hoja de cálculo. Los asesores se quejan con frecuencia de que las solicitudes «desaparecen» o tardan demasiado. El responsable de operaciones quiere implantar una monitorización de SLA con visibilidad en tiempo real tanto para el personal de operaciones como para los asesores.

**Consideraciones de diseño:**
- La firma usa Salesforce como CRM y quiere aprovechar las capacidades de flujo de trabajo de Salesforce en lugar de introducir una plataforma nueva.
- Los distintos tipos de mantenimiento tienen distinta complejidad y urgencia. Un simple cambio de dirección debería completarse en 1 día hábil. Un nuevo registro de un fideicomiso puede requerir de 5 a 7 días hábiles debido a la recopilación de documentación y al procesamiento del custodio.
- La firma custodia con dos custodios (Schwab y Fidelity), y cada custodio tiene tiempos de procesamiento y métodos de envío distintos para las solicitudes de mantenimiento.
- Los asesores necesitan visibilidad del estado de la solicitud sin llamar al equipo de operaciones.

**Análisis:**

Paso 1 — Definir los objetivos de SLA por tipo de mantenimiento:

| Tipo de mantenimiento | Objetivo de SLA | Justificación |
|---|---|---|
| Cambio de dirección | 1 día hábil | Sencillo, no requiere documentación más allá de la confirmación del cliente |
| Cambio de nombre (matrimonio, divorcio) | 3 días hábiles | Requiere documentos de respaldo (certificado de matrimonio, resolución judicial) y el procesamiento del custodio |
| Cambio de beneficiario | 2 días hábiles | Requiere un formulario firmado de designación de beneficiarios; se recomienda la revisión del asesor |
| Nuevo registro de cuenta (de persona física a fideicomiso) | 5 días hábiles | Requiere documentación del fideicomiso, el cambio de titularidad en el custodio y la verificación de la continuidad de la base de coste |
| Ajuste del cuadro de comisiones | 2 días hábiles | Requiere la aprobación del asesor, la actualización del sistema de facturación y una confirmación |
| Cierre de cuenta | 3 días hábiles | Requiere la disposición de los activos (transferencia o liquidación) y el cierre en el custodio |

Paso 2 — Construir el flujo de trabajo en Salesforce. Crear un objeto personalizado (o usar Salesforce Case) para las solicitudes de mantenimiento. Cada solicitud captura: tipo de solicitud, asesor solicitante, cuenta del cliente, fecha de recepción, fecha límite de SLA (calculada automáticamente a partir del tipo de solicitud), analista asignado, estado actual (Recibida, En curso, Documentación pendiente, Enviada al custodio, Completada, Cancelada) y custodio.

Implantar reglas de enrutamiento: las solicitudes se asignan automáticamente al siguiente analista disponible mediante asignación por carga de trabajo. Los tipos de solicitud complejos (nuevos registros, cierres) se enrutan a analistas sénior con la etiqueta de capacidad adecuada.

Paso 3 — Implantar la monitorización de SLA. Salesforce Process Builder (o Flow) evalúa cada solicitud abierta frente a su fecha límite de SLA de forma programada (cada hora durante el horario laboral). Los umbrales de envejecimiento:
- Verde: queda más del 50 % del SLA.
- Amarillo: queda entre el 20 % y el 50 % del SLA. El analista asignado ve un indicador amarillo en su panel.
- Rojo: queda menos del 20 % del SLA. El jefe de equipo recibe una notificación automatizada.
- Incumplido: SLA superado. El gerente de operaciones recibe una notificación de incumplimiento. La solicitud se marca para documentar la causa raíz.

Paso 4 — Visibilidad para el asesor. Construir un portal de Salesforce Experience Cloud (o un componente Lightning personalizado accesible para los asesores) que muestre: todas las solicitudes abiertas de los clientes del asesor, el estado actual y el analista asignado, la fecha límite de SLA y el indicador de envejecimiento con código de color, y un hilo de comentarios para la comunicación entre el asesor y operaciones. Esto elimina la necesidad de que los asesores escriban o llamen a operaciones para conocer el estado.

Paso 5 — Información de gestión. Un panel semanal de SLA muestra: total de solicitudes recibidas y completadas, tasa de cumplimiento de SLA por tipo de mantenimiento, tiempo de ciclo medio por tipo de mantenimiento, número de incumplimientos y sus causas raíz, y rendimiento a nivel de analista. El gerente de operaciones revisa el panel en la reunión semanal del equipo y asigna acciones de mejora del proceso para cualquier tipo de mantenimiento con un cumplimiento de SLA inferior al 90 %.

## Ejemplo 3: Implantación de reglas de escalado para elecciones sobre acciones societarias que envejecen

**Escenario:** Un bróker-dealer tramita elecciones sobre acciones societarias voluntarias de aproximadamente 4.000 cuentas de clientes. La firma ha sufrido dos incidentes en el último año en los que se incumplieron fechas límite de elección, lo que hizo que los clientes recibieran la elección predeterminada en ofertas públicas de adquisición (tender offers) en lugar de la elección que habían instruido. En ambos casos, la causa raíz fue una combinación de notificación tardía al cliente y un escalado insuficiente cuando las elecciones no se devolvieron a tiempo. El director de operaciones (COO) ha ordenado un marco de escalado formal para las elecciones sobre acciones societarias.

**Consideraciones de diseño:**
- La cadena de fechas límite de elección es: fecha límite de DTC (fecha límite firme), fecha límite del custodio (1 día hábil antes de DTC), fecha límite interna de la firma (2 días hábiles antes del custodio) y notificación al cliente (al menos 5 días hábiles antes de la fecha límite interna de la firma).
- Los tipos de elección varían en complejidad: ofertas públicas de adquisición simples (acudir o no acudir), obligatorias con opción (efectivo o acciones) y eventos complejos (subastas holandesas, ofertas de canje con múltiples alternativas).
- La firma tiene 8 analistas de acciones societarias, un gerente de acciones societarias y un vicepresidente sénior de operaciones que supervisa toda la tramitación.
- Algunos clientes (en particular las cuentas institucionales) requieren la aprobación de un comité interno antes de enviar las elecciones, lo que añade tiempo al ciclo de respuesta.

**Análisis:**

Definir el calendario de escalado trabajando hacia atrás desde la fecha límite de DTC. Supongamos una oferta pública de adquisición típica con fecha límite de DTC en el día 0 (expresado en días hábiles antes de la fecha límite de DTC):

| Día (antes de la fecha límite de DTC) | Acción | Responsable |
|---|---|---|
| Día -10 | Evento anunciado, validado y configurado en el sistema. Se genera la notificación al cliente. | Analista de acciones societarias |
| Día -9 | Notificación enviada a todos los clientes y asesores afectados por correo electrónico y portal. | Automatizado |
| Día -5 | Primer seguimiento a los clientes/asesores que no han respondido. Se asigna el estado amarillo. | Notificación automatizada, el analista monitoriza |
| Día -4 | Segundo seguimiento con llamada directa al asesor para las cuentas con más de 100.000 $ en la posición afectada. Se notifica al jefe de equipo de las no respuestas. | Analista (llamadas), automatizado (alerta al jefe de equipo) |
| Día -3 | Fecha límite interna de la firma. Todas las elecciones recibidas se agregan para su envío. Los que no responden reciben la elección predeterminada salvo que se apruebe una excepción. | Analista de acciones societarias + revisión del jefe de equipo |
| Día -2,5 | Escalado al gerente de acciones societarias para cualquier cuenta en la que el asesor impugne la elección predeterminada y solicite una elección tardía. El gerente decide si intenta un envío tardío. | Gerente de acciones societarias |
| Día -2 | Elecciones enviadas al custodio. | Analista de acciones societarias |
| Día -1 | Fecha límite del custodio. Confirmar que el custodio ha aceptado el envío de elecciones de la firma. Escalar al gerente de inmediato si el custodio rechaza o señala algún problema. | Analista de acciones societarias + gerente (si hay problemas) |
| Día 0 | Fecha límite de DTC. Verificar la liquidación final. Cualquier problema se escala al vicepresidente sénior. | Gerente de acciones societarias + vicepresidente sénior (si hay problemas) |

Implantar controles de monitorización:
- Un panel diario de acciones societarias muestra todos los eventos voluntarios abiertos, el número de cuentas que requieren elección, la tasa de respuesta y los días restantes hasta cada fecha límite.
- Se activan alertas automatizadas en cada hito de escalado. Si la tasa de respuesta es inferior al 70 % en el día -5, se alerta al jefe de equipo. Si es inferior al 85 % en el día -4, se alerta al gerente de acciones societarias. Si es inferior al 95 % en el día -3 (fecha límite interna de la firma), se alerta al gerente y al vicepresidente sénior.
- Para las cuentas institucionales que requieren aprobación de un comité, el calendario de escalado comienza antes —notificación en el día -12 en lugar del día -10— para dar cabida al proceso de aprobación.

Revisión posterior al evento: después de que se liquide cada acción societaria voluntaria, el equipo registra la tasa de respuesta, las elecciones que incumplieron la fecha límite interna, si se intentaron y aceptaron envíos tardíos y cualquier impacto en el cliente por las elecciones predeterminadas. Estos datos alimentan una revisión mensual que identifica patrones (asesores concretos que responden sistemáticamente tarde, tipos de evento que requieren plazos más largos, clientes que necesitan un contacto proactivo) e impulsa mejoras del proceso.

Requisitos del rastro de auditoría: cada notificación, seguimiento, escalado y envío de elección se registra con marcas de tiempo y partes responsables. Si un cliente impugna posteriormente haber recibido la elección predeterminada, la firma puede aportar el historial completo de comunicaciones y escalados que demuestra que se notificó, se recordó y se escaló al cliente a través del proceso definido. Este rastro de auditoría satisface las obligaciones de supervisión de la Regla 3110 de FINRA y proporciona documentación lista para un examen.
