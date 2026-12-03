---
name: workflow-automation
description: "Diseña la orquestación de flujos de trabajo con intervención humana ('human-in-the-loop') para operaciones de valores: enrutamiento de tareas, cadenas de aprobación y monitorización de SLA. Úsala cuando haya que construir cadenas de aprobación de varios niveles con umbrales en dólares y delegación de autoridad, aplicar controles de cuatro ojos ('four-eyes', 'maker-checker'), definir reglas de escalado para elementos de trabajo que envejecen y se acercan al incumplimiento del SLA, diseñar puertas con intervención humana ('human-in-the-loop gates'), seleccionar un motor de flujos de trabajo o una plataforma BPM (Camunda, Pega, ServiceNow), modelar un proceso como máquina de estados, añadir rastros de auditoría para la Regla 17a-3/17a-4 de la SEC o las obligaciones de supervisión de FINRA, o migrar desde el seguimiento por correo electrónico y hojas de cálculo ('email-and-spreadsheet tracking'). Para las tasas de automatización sin intervención y la medición de STP, véase stp-automation."
---

# Automatización de flujos de trabajo

## Conceptos fundamentales

### 1. Fundamentos de BPM para operaciones financieras

La gestión de procesos de negocio (BPM) es la disciplina de modelar, ejecutar, monitorizar y mejorar los procesos operativos. En las operaciones de valores, el BPM se aplica a todo proceso repetible que implique varios pasos, varios participantes o puntos de decisión: apertura de cuentas, solicitudes de mantenimiento de cuentas, tramitación de transferencias, elecciones sobre acciones societarias, resolución de descuadres de conciliación y tramitación de excepciones de facturación.

**Modelado de procesos.** Un flujo de trabajo comienza como un modelo de proceso — una representación formal de los pasos, los puntos de decisión, los roles y los flujos de datos de un proceso operativo. El modelo cumple tres propósitos: (1) documenta cómo funciona el proceso a efectos de formación, auditoría y exámenes; (2) proporciona el plano para la automatización; y (3) establece la línea base para la medición y la mejora.

**Notación de modelado de procesos.** BPMN 2.0 es el estándar del sector para el modelado de procesos; modela los procesos operativos con tareas, puertas de decisión (gateways), eventos de inicio/intermedios/fin, y carriles (swim lanes) por rol responsable, de modo que los traspasos entre operaciones, cumplimiento y sistemas externos sean explícitos y visibles.

**Descomposición de procesos.** Los flujos de trabajo operativos complejos se descomponen en subprocesos. Un flujo de trabajo de apertura de cuentas se descompone en: recopilación de datos, verificación KYC, revisión de documentación, envío al custodio, tramitación de la confirmación y activación de la cuenta. Cada subproceso puede modelarse, automatizarse y medirse de forma independiente mientras el proceso padre orquesta la secuencia.

**Máquinas de estados para flujos de trabajo financieros.** Muchos elementos operativos se modelan mejor como máquinas de estados: un elemento existe en uno de varios estados definidos y las transiciones entre estados se desencadenan por eventos o acciones. Una solicitud de transferencia podría tener los estados: Iniciada, Validada, Enviada a ACATS, En curso, Completada, Rechazada, Cancelada. Cada transición tiene una condición de guarda (por ejemplo, la transición de Validada a Enviada exige que se superen todas las comprobaciones de validación) y una acción (por ejemplo, enviar el mensaje ACATS). Las máquinas de estados garantizan que los elementos sigan rutas válidas e impiden transiciones inválidas (un elemento no puede pasar de Iniciada a Completada sin atravesar Validada y Enviada).

### 2. Enrutamiento y asignación de tareas

El enrutamiento de tareas determina qué persona o equipo recibe un elemento de trabajo cuando entra en el flujo de trabajo. Un enrutamiento eficaz minimiza el tiempo de espera en cola, equilibra la carga de trabajo y garantiza que los elementos lleguen a alguien con la cualificación y la autoridad adecuadas.

**Enrutamiento basado en roles.** La estrategia de enrutamiento más sencilla. Cada tipo de tarea se asigna a un rol (por ejemplo, «Analista de apertura de cuentas», «Especialista en transferencias», «Revisor sénior de operaciones») y cualquier persona que desempeñe ese rol puede tomar la tarea. El enrutamiento basado en roles es suficiente cuando todos los miembros de un rol tienen cualificaciones y autoridad equivalentes.

**Enrutamiento basado en capacidades.** Amplía el enrutamiento basado en roles al hacer coincidir los atributos de la tarea con los perfiles de capacidades individuales. La apertura de una cuenta de fideicomiso se enruta a analistas certificados en el procesamiento de cuentas de entidades. Una transferencia transfronteriza se enruta a analistas con experiencia en custodia internacional. El enrutamiento basado en capacidades reduce el retrabajo al garantizar que el primer responsable tenga la competencia necesaria para resolver el elemento.

**Asignación por turno rotatorio (round-robin).** Las tareas se distribuyen de manera uniforme entre los miembros del equipo por rotación. El turno rotatorio evita que una sola persona se sobrecargue, pero no tiene en cuenta la complejidad de la tarea ni la capacidad individual. Funciona bien cuando las tareas tienen un esfuerzo más o menos uniforme.

**Asignación por carga de trabajo.** Las tareas se asignan al miembro del equipo con la menor carga de trabajo actual, medida por el número de elementos abiertos, el esfuerzo total estimado de los elementos abiertos o una puntuación ponderada que considere ambos. La asignación por carga de trabajo se adapta a un rendimiento variable entre los miembros del equipo y gestiona mejor la complejidad desigual de las tareas que el turno rotatorio.

**Gestión de colas.** Cuando las tareas no pueden asignarse de inmediato (porque todos los miembros cualificados del equipo están al límite de su capacidad), entran en una cola. La gestión de colas incluye: el orden de prioridad dentro de la cola (fecha límite del SLA, valor en dólares, segmento del cliente), la visibilidad de la profundidad de la cola y del tiempo de espera para la dirección, y el reenrutamiento automático si una cola supera una profundidad o un umbral de tiempo de espera definidos.

**Planificación de capacidad.** Los datos históricos sobre volúmenes de tareas, tiempos de tramitación y objetivos de SLA alimentan modelos de capacidad que determinan cuánto personal se necesita para cada rol. Los sistemas de flujos de trabajo capturan los datos necesarios para la planificación de capacidad: tasa de llegada (tareas por hora/día), tasa de servicio (tiempo medio de tramitación por tarea) y tiempo de espera en cola.

### 3. Cadenas de aprobación y autorización

Muchas tareas operativas requieren una o varias aprobaciones antes de continuar. Las cadenas de aprobación imponen la segregación de funciones, limitan la autoridad según la antigüedad y el valor en dólares, y crean un rastro documentado de las decisiones.

**Flujos de trabajo de aprobación de varios niveles.** Una tarea sencilla puede requerir una única aprobación (por ejemplo, un mantenimiento de cuenta estándar revisado por un jefe de equipo). Una tarea de alto riesgo puede requerir dos o tres niveles (por ejemplo, una transferencia bancaria de importe elevado revisada por un analista de operaciones, luego por un gerente sénior y luego por un responsable de cumplimiento). El número de niveles de aprobación lo determina el perfil de riesgo de la tarea, definido en la matriz de delegación de autoridad de la firma.

**Matrices de aprobación por importe en dólares y nivel de riesgo.** Una matriz de delegación de autoridad asigna los tipos de tarea y los umbrales en dólares a los niveles de aprobación requeridos. Ejemplo de estructura:

| Tipo de tarea | Importe o riesgo | Aprobación requerida |
|---|---|---|
| Desembolso de efectivo | Menos de 25.000 $ | Analista de operaciones |
| Desembolso de efectivo | 25.000 $ - 100.000 $ | Analista de operaciones + jefe de equipo |
| Desembolso de efectivo | Más de 100.000 $ | Analista de operaciones + jefe de equipo + gerente de operaciones |
| Transferencia de cuenta (ACAT total) | Cualquiera | Analista de operaciones + revisión de supervisión |
| Asiento de diario (registro diferente) | Cualquiera | Analista de operaciones + revisión de cumplimiento |
| Exención o ajuste de comisiones | Menos de 500 $ | Jefe de equipo |
| Exención o ajuste de comisiones | Más de 500 $ | Gerente de operaciones |

**Principio de cuatro ojos.** Un control fundacional en los servicios financieros: ninguna persona individual debería poder iniciar y aprobar una operación. El patrón maker-checker exige que una persona prepare (maker) y otra distinta revise y apruebe (checker). Para elementos de alto valor o alto riesgo puede requerirse un tercer revisor (cuatro ojos plus). Los sistemas de flujos de trabajo aplican el principio de cuatro ojos impidiendo que el iniciador actúe también como aprobador del mismo elemento.

**Delegación de autoridad.** Cuando un aprobador no está disponible (fuera de la oficina, de baja), el flujo de trabajo debe admitir la delegación: el suplente designado hereda la autoridad de aprobación durante un periodo definido. La delegación debe ser: (1) configurada explícitamente de antemano por el aprobador principal o por un administrador del sistema; (2) limitada en el tiempo (caduca automáticamente al final del periodo de delegación); (3) registrada (el rastro de auditoría deja constancia de que el delegado aprobó en nombre del principal); y (4) restringida (el delegado no puede subdelegar).

**Tiempo de espera y escalado automático.** Si una aprobación permanece sin atender más allá de un umbral definido, el flujo de trabajo escala automáticamente. Un escalado de primer nivel envía un recordatorio al aprobador asignado. Un escalado de segundo nivel notifica al gerente del aprobador. Un escalado de tercer nivel reasigna el elemento a un aprobador alternativo. Los umbrales de tiempo de espera están vinculados al SLA del tipo de tarea: un desembolso para el mismo día no puede esperar 24 horas a una aprobación.

### 4. Reglas de escalado y monitorización de SLA

Los acuerdos de nivel de servicio definen el tiempo de finalización esperado para cada tipo de tarea. Las reglas de escalado aplican los SLA activando acciones progresivamente urgentes a medida que los elementos envejecen hacia sus fechas límite o más allá de ellas.

**Definición de SLA por tipo de tarea.** Cada tipo de tarea operativa tiene un SLA definido en función de los requisitos regulatorios, las expectativas del cliente y la capacidad operativa. Ejemplos:

| Tipo de tarea | Objetivo de SLA | Motivo regulatorio |
|---|---|---|
| Validación de transferencia ACAT | 3 días hábiles | Regla 11870 de FINRA |
| Finalización de transferencia ACAT | 6 días hábiles | Regla 11870 de FINRA |
| Mantenimiento de cuenta (cambio de nombre) | 2 días hábiles | Estándar de servicio interno |
| Desembolso de efectivo | Mismo día (si es antes de la hora de corte) | Expectativa del cliente |
| Envío de elección sobre acciones societarias | 1 día hábil antes de la fecha límite de DTC | Reglas PTOP/ATOP de DTC |
| Resolución de descuadres de conciliación | 5 días hábiles (estándar), 1 día hábil (alto valor) | Regla 15c3-3 de la SEC, obligación fiduciaria |
| Apertura de cuenta nueva | 3 días hábiles | Estándar de servicio interno |

Los SLA se miden desde el momento en que la tarea entra en el flujo de trabajo (no desde que se asigna a una persona) hasta el momento en que se completa o se resuelve.

**Umbrales de envejecimiento.** Los elementos de trabajo se clasifican por su antigüedad respecto a su SLA:
- **Verde** — dentro del primer 50 % de la ventana del SLA. No se necesita ninguna acción más allá del procesamiento normal.
- **Amarillo** — entre el 50 % y el 80 % de la ventana del SLA. El elemento aparece en la lista de prioridades y se insta al analista asignado a acelerar.
- **Rojo** — entre el 80 % y el 100 % de la ventana del SLA. Se notifica a la dirección. El elemento se escala al siguiente nivel si no se está trabajando activamente en él.
- **Incumplido** — SLA superado. Se registra un incumplimiento formal. El elemento se escala a la alta dirección y se incluye en el informe de incumplimientos de SLA.

**Niveles de escalado.** El escalado sigue una cadena definida:
- Nivel 1: notificación al analista asignado (recordatorio automatizado).
- Nivel 2: notificación al jefe de equipo con una solicitud de intervención o reasignación.
- Nivel 3: notificación al gerente de operaciones con un resumen del elemento bloqueado y el motivo del retraso.
- Nivel 4: notificación al responsable de operaciones o al director de operaciones (COO) para los elementos que representan riesgo regulatorio o un impacto significativo en el cliente.

Cada nivel incluye un intervalo de tiempo definido. Si el nivel 1 no resuelve el elemento dentro del intervalo, el nivel 2 se activa automáticamente.

**Cadencia de notificaciones.** Las notificaciones de escalado siguen un calendario de frecuencia: alerta inicial y después recordatorios periódicos a intervalos definidos (por ejemplo, cada 2 horas para SLA del mismo día, cada día hábil para SLA de varios días). La fatiga de notificaciones es un riesgo real: si los escalados se activan con demasiada frecuencia o para elementos de baja prioridad, los destinatarios aprenden a ignorarlos. Calibra los umbrales de notificación para que encajen con la urgencia y el volumen de cada tipo de tarea.

**Gestión de incumplimientos de SLA.** Cuando se incumple un SLA, el sistema de flujos de trabajo registra el incumplimiento con: el identificador de la tarea, el objetivo de SLA, el tiempo real de finalización (o el hecho de que el elemento sigue abierto), la causa raíz (si se determina) y la parte responsable. Los datos de incumplimientos alimentan la información de gestión, el análisis de tendencias y la priorización de la mejora de procesos.

**Información de gestión.** Los paneles de SLA ofrecen vistas en tiempo real e históricas:
- Profundidad actual de la cola por tipo de tarea y banda de antigüedad (verde/amarillo/rojo/incumplido)
- Tasa de cumplimiento de SLA por tipo de tarea (porcentaje completado dentro del SLA)
- Análisis de tendencias: cumplimiento de SLA a lo largo del tiempo, identificando procesos que mejoran o se degradan
- Principales causas de incumplimiento: causas raíz categorizadas de los incumplimientos de SLA más frecuentes
- Métricas a nivel de analista: rendimiento individual, tiempo medio de tramitación, cumplimiento de SLA

### 5. Patrones de orquestación de procesos

La orquestación define cómo se secuencian, se paralelizan y se condicionan las tareas individuales para formar un flujo de trabajo completo.

**Procesamiento secuencial.** Las tareas se ejecutan en un orden definido. Cada tarea debe completarse antes de que comience la siguiente. Ejemplo: se recibe la solicitud de mantenimiento de cuenta, luego se valida, luego se ejecuta y luego se confirma. El procesamiento secuencial es adecuado cuando cada paso depende del resultado del paso anterior.

**Procesamiento en paralelo.** Varias tareas se ejecutan simultáneamente. Ejemplo: durante la apertura de una cuenta, la verificación KYC, la revisión de documentación y la prevalidación del custodio se ejecutan en paralelo porque son independientes. Un punto de sincronización (puerta de unión o join gateway) espera a que finalicen todas las tareas paralelas antes de que el flujo de trabajo pase al paso siguiente. El procesamiento en paralelo reduce el tiempo de ciclo total.

**Ramificación condicional.** El flujo de trabajo toma rutas distintas según las condiciones de los datos. Ejemplo: si el tipo de cuenta es individual, se enruta a la ruta de apertura simple; si el tipo de cuenta es fideicomiso, se enruta a la ruta de revisión de entidades; si el tipo de cuenta es patrimonio, se enruta a la ruta de revisión de documentación legal. La ramificación condicional se implementa con puertas exclusivas (XOR).

**Invocación de subprocesos.** Un flujo de trabajo padre delega una parte de su trabajo en un subproceso autocontenido. El subproceso tiene sus propias tareas, puertas y gestión de errores. Ejemplo: el flujo de trabajo de apertura de cuentas invoca un subproceso de «verificación KYC» que gestiona la verificación de identidad, el cribado y la puntuación de riesgo. Los subprocesos favorecen la reutilización (el mismo subproceso KYC lo invocan los flujos de trabajo de apertura de cuentas, mantenimiento de cuentas y revisión periódica) y el mantenimiento (los cambios en la lógica KYC se hacen en un solo lugar).

**Disparadores basados en eventos.** El flujo de trabajo arranca o avanza en respuesta a un evento externo en lugar de a un temporizador o a una acción humana. Ejemplo: un custodio envía un mensaje de confirmación de liquidación, lo que activa el flujo de trabajo de conciliación de esa operación. Un anuncio de acción societaria procedente de un proveedor de datos activa el flujo de trabajo de configuración del evento. El procesamiento basado en eventos requiere un bus de mensajes o un intermediario de eventos (Kafka, RabbitMQ o un equivalente nativo de la nube) para desacoplar la fuente del evento del motor de flujos de trabajo.

**Disparadores basados en temporizador.** El flujo de trabajo arranca o avanza según un calendario o el tiempo transcurrido. Ejemplo: la conciliación diaria se ejecuta a las 7:00 después de que lleguen los ficheros del custodio. Una solicitud de mantenimiento de cuenta que lleva 30 días naturales en el estado «documentación pendiente» activa un flujo de trabajo de cierre automático. Los disparadores basados en temporizador son esenciales para los procesos guiados por fechas límite, como las elecciones sobre acciones societarias y las presentaciones regulatorias.

**Puertas con intervención humana.** En puntos definidos de un flujo de trabajo por lo demás automatizado, el proceso se detiene y espera una decisión humana. Ejemplo: una comprobación KYC automatizada devuelve un resultado de «revisión necesaria»; el flujo de trabajo asigna la revisión a un analista de cumplimiento y espera una decisión de aprobación o rechazo antes de continuar. Las puertas humanas deben ser la excepción y no la regla: cada puerta añade latencia y necesidades de personal. Diseña el flujo de trabajo para minimizar las puertas humanas tramitando automáticamente los casos más comunes y reservando la revisión humana para los elementos genuinamente ambiguos.

### 6. Motores de flujos de trabajo y herramientas para servicios financieros

Seleccionar una plataforma de flujos de trabajo para operaciones de valores exige evaluar tanto las capacidades técnicas como los requisitos específicos de los servicios financieros.

**Categorías de plataformas:**
- **Suites BPM empresariales (Pega, Appian).** Plataformas con todas las funciones, con diseñadores visuales de procesos, gestión de casos, analítica y enrutamiento asistido por IA. Sólidas en sectores regulados. Coste de licencia elevado, esfuerzo de implantación significativo y riesgo de dependencia del proveedor (vendor lock-in).
- **Motores de flujos de trabajo de código abierto (Camunda, Flowable, Temporal).** Motores orientados a desarrolladores que ofrecen la orquestación de flujos de trabajo como código. Camunda admite BPMN 2.0 de forma nativa, se integra mediante API REST y puede autoalojarse o usarse como SaaS. Menor coste de licencia y mayor flexibilidad, pero requiere personal de ingeniería para construirlo y mantenerlo.
- **Plataformas de gestión de servicios de TI (ServiceNow).** Diseñadas originalmente para operaciones de TI, pero cada vez más usadas para flujos de trabajo de procesos de negocio. Sólidas en tickets, gestión de SLA y escalado. Pueden requerir personalización para manejar la semántica de flujos de trabajo específica de los valores.
- **Motores de flujos de trabajo a medida.** Construidos internamente con bibliotecas de máquinas de estados, colas de mensajes y tablas de tareas respaldadas por base de datos. Máxima flexibilidad y coste de licencia nulo, pero alta carga de desarrollo y mantenimiento. Adecuados cuando los flujos de trabajo de la firma son muy especializados y las plataformas comerciales no pueden asumirlos sin una personalización excesiva.

**Criterios de evaluación para servicios financieros:**
- **Integridad del rastro de auditoría.** Todo cambio de estado, asignación, aprobación y escalado debe registrarse con marca de tiempo, actor y acción. El rastro de auditoría debe ser inmutable: las entradas no pueden modificarse ni eliminarse. Esto no es negociable para el cumplimiento de la Regla 17a-3/17a-4 de la SEC.
- **Capacidades de integración.** El motor debe integrarse con sistemas de custodios, plataformas de gestión de carteras, CRM, herramientas de cribado de cumplimiento y sistemas de gestión documental. Las API REST, los conectores de colas de mensajes y la integración basada en ficheros son requisitos mínimos.
- **Control de acceso basado en roles.** Permisos granulares que restrinjan quién puede ver, tramitar, aprobar y administrar cada tipo de flujo de trabajo. Las obligaciones de supervisión de FINRA (Regla 3110) exigen que los supervisores tengan visibilidad y control sobre los flujos de trabajo que supervisan.
- **Escalabilidad.** La plataforma debe soportar volúmenes punta (reequilibrios de cierre de trimestre, agrupaciones de acciones societarias, episodios de volatilidad de mercado) sin degradación del rendimiento ni incumplimientos de SLA.
- **Continuidad de negocio.** El motor de flujos de trabajo es un sistema operativo crítico. Debe admitir alta disponibilidad, recuperación ante desastres y procedimientos de conmutación por error documentados.

**Construir frente a comprar.** La decisión depende del tamaño de la firma, su capacidad de ingeniería y la complejidad de sus flujos de trabajo. Las firmas con menos de 50 personas en operaciones y flujos de trabajo estándar suelen beneficiarse de las plataformas comerciales. Las firmas con equipos de operaciones grandes y especializados y flujos de trabajo muy personalizados pueden descubrir que el coste de personalizar una plataforma comercial supera el coste de construir un motor hecho a medida.

### 7. Rastro de auditoría y cumplimiento normativo

En los servicios financieros regulados, cada acción de un flujo de trabajo es un posible artefacto de examen. El rastro de auditoría debe ser completo, inmutable y recuperable.

**Registro de cada acción.** El sistema de flujos de trabajo debe registrar: quién realizó la acción (identidad del usuario, no solo el rol), qué acción se realizó (cambio de estado, aprobación, rechazo, reasignación, modificación de datos), cuándo ocurrió la acción (marca de tiempo con zona horaria), por qué se tomó la acción (motivo de aprobación, motivo de rechazo, justificación de una excepción) y el estado de los datos antes y después de la acción.

**Registros inmutables.** Las entradas del registro de auditoría deben ser de escritura única. Ningún usuario —incluidos los administradores— debería poder modificar ni eliminar entradas de auditoría. Es un requisito directo de la Regla 17a-4 de la SEC, que exige conservar los registros en un formato no reescribible e imborrable. Los sistemas de flujos de trabajo que almacenan registros de auditoría en una base de datos relacional estándar deben implementar controles de inmutabilidad a nivel de aplicación o usar almacenamiento de solo anexado (append-only).

**Requisitos de libros y registros para flujos de trabajo automatizados.** La Regla 17a-3 de la SEC exige que los bróker-dealers creen y mantengan determinados registros, incluidos los registros de todas las órdenes, operaciones y comunicaciones. Cuando los flujos de trabajo automatizan la creación, el enrutamiento o la aprobación de estos registros, el propio flujo de trabajo pasa a formar parte de los libros y registros. Las reglas automatizadas, la lógica de decisión y la configuración que gobiernan el flujo de trabajo deben documentarse y conservarse junto con los registros de las operaciones. Si se cambia una regla del flujo de trabajo (por ejemplo, el umbral de aprobación de los desembolsos de efectivo se eleva de 25.000 $ a 50.000 $), el cambio debe documentarse con la fecha de entrada en vigor, la justificación de negocio y el aprobador.

**Regla 3110 de FINRA (supervisión).** FINRA exige a las firmas miembro establecer y mantener sistemas de supervisión, incluidos procedimientos de supervisión escritos, razonablemente diseñados para lograr el cumplimiento de las leyes y regulaciones de valores aplicables. Cuando los flujos de trabajo de operaciones aplican controles de supervisión (cadenas de aprobación, revisiones de excepciones, puertas de cumplimiento), la configuración del flujo de trabajo forma parte del sistema de supervisión. El diseño del flujo de trabajo debe ser revisado y aprobado por cumplimiento, y la firma debe poder demostrar que el flujo de trabajo aplica los procedimientos de supervisión tal como están escritos.

**Defendibilidad ante exámenes.** Durante un examen regulatorio (SEC, FINRA, reguladores estatales), los examinadores pueden solicitar: una descripción del flujo de trabajo de un proceso concreto, el rastro de auditoría de operaciones o periodos determinados, evidencia de que los controles de aprobación funcionaban según lo diseñado, documentación de cualquier cambio en las reglas del flujo de trabajo y datos de rendimiento de SLA. El sistema de flujos de trabajo debe permitir recuperar esta información con eficiencia.

### 8. Medición de la eficacia de los flujos de trabajo

La medición cuantitativa es esencial para identificar cuellos de botella, justificar inversiones y demostrar la mejora operativa.

**Tiempo de ciclo.** El tiempo transcurrido desde que un elemento de trabajo entra en el flujo de trabajo hasta que alcanza un estado terminal (completado, rechazado, cancelado). El tiempo de ciclo incluye tanto el tiempo de tramitación (tiempo en el que se trabaja activamente) como el tiempo de espera (tiempo en colas, a la espera de aprobación, esperando información externa). Medir el tiempo de ciclo por tipo de tarea y por paso del proceso revela dónde se acumulan los retrasos.

**Rendimiento.** El número de elementos de trabajo completados por unidad de tiempo (por hora, por día, por mes). El rendimiento por analista mide la productividad individual. El rendimiento por proceso mide la capacidad operativa. Un rendimiento decreciente con un volumen estable indica un problema de capacidad o de eficiencia.

**Profundidad de la cola.** El número de elementos de trabajo que esperan ser tramitados en un momento dado. Una profundidad de cola que crece de forma persistente indica que la tasa de llegada supera la capacidad de tramitación. La profundidad de cola por tipo de tarea identifica qué procesos están infradotados de recursos o poco automatizados.

**Tasa de cumplimiento de SLA.** El porcentaje de elementos de trabajo completados dentro de su SLA definido. Se calcula así: elementos completados dentro del SLA dividido por el total de elementos completados. Un cumplimiento de SLA por debajo del objetivo activa un análisis de causa raíz y una mejora del proceso.

**Tasa de retrabajo.** El porcentaje de elementos de trabajo que se devuelven a un paso anterior por errores, información faltante o aprobaciones rechazadas. El retrabajo consume capacidad sin producir rendimiento. Las tasas de retrabajo elevadas indican procedimientos poco claros, formación inadecuada o mala calidad de los datos de origen.

**Tasa de automatización.** El porcentaje de elementos de trabajo que se completan sin ninguna intervención humana (totalmente automatizados, o STP). La tasa de automatización es la inversa de la tasa de excepciones. Hacer un seguimiento de la tasa de automatización a lo largo del tiempo mide la eficacia de las iniciativas de STP y de las mejoras del procesamiento basado en reglas.

**Tasa de resolución en el primer contacto.** El porcentaje de elementos de trabajo resueltos por la primera persona que los toca, sin reasignación ni escalado. Una resolución baja en el primer contacto indica problemas de enrutamiento (los elementos llegan a la persona equivocada) o carencias de capacidades (la persona asignada no puede resolver el elemento).

## Ejemplos resueltos


Tres ejemplos resueltos —una matriz de aprobación de transferencias de cuentas de importe elevado (niveles de 500.000 $/2 M$, con disparadores de terceros e inversores sénior), la monitorización de SLA para solicitudes de mantenimiento de cuentas basada en Salesforce, y un calendario de escalado del día -10 al día 0 para elecciones sobre acciones societarias— están en [references/examples.md](references/examples.md); cárgalo cuando diseñes una cadena de aprobación, un programa de SLA o un marco de escalado concretos.

## Errores frecuentes

- **Diseñar el flujo de trabajo en torno al organigrama actual y no al proceso.** Las estructuras organizativas cambian. La lógica de enrutamiento y aprobación de los flujos de trabajo debe referirse a roles y niveles de autoridad, no a personas concretas. Cuando un jefe de equipo se marcha, el flujo de trabajo debería necesitar solo una reasignación de rol, no un rediseño.
- **Fijar objetivos de SLA sin medir la línea base.** Si el tiempo de ciclo medio actual de los nuevos registros de cuentas es de 8 días hábiles, fijar un SLA de 2 días sin cambios en el proceso garantiza incumplimientos crónicos y erosiona la confianza en el programa de SLA.
- **Construir cadenas de aprobación demasiado profundas.** Cada nivel de aprobación añade latencia. Una cadena de aprobación de cinco niveles para una solicitud rutinaria de mantenimiento de cuenta ralentiza la tramitación sin añadir una reducción de riesgo proporcional. Calibra el número de niveles de aprobación con el riesgo real de la tarea.
- **Ignorar el problema del tiempo de espera y la delegación.** Los flujos de trabajo de aprobación que no gestionan la ausencia del aprobador (vacaciones, enfermedad, rotación) crean cuellos de botella. Cada nivel de aprobación debe tener un delegado configurado y un escalado por tiempo de espera. Sin ellos, un solo aprobador ausente puede detener toda una cola de proceso.
- **Tratar la automatización de flujos de trabajo como un proyecto único.** Los flujos de trabajo requieren mantenimiento continuo: las reglas cambian a medida que evolucionan las regulaciones, los objetivos de SLA se ajustan según la experiencia operativa, surgen nuevos tipos de tareas y la lógica de enrutamiento necesita recalibrarse a medida que los equipos crecen o se reestructuran. Presupuesta la administración continua de los flujos de trabajo.
- **No registrar el «por qué» en el rastro de auditoría.** Registrar que un elemento fue aprobado es insuficiente. El rastro de auditoría debe capturar el motivo de la decisión, especialmente en las excepciones, los casos especiales y los rechazos. Un sello de aprobación o rechazo sin justificación no satisface los estándares de examen de la SEC ni de FINRA.
- **Enviar demasiadas notificaciones.** Los sistemas de escalado que activan alertas para cada elemento que envejece, sin importar su prioridad, enseñan a los destinatarios a ignorar las alertas. Usa alertas basadas en umbrales (avisa solo cuando un porcentaje significativo de la cola está en riesgo) y prioriza en las notificaciones los elementos de alto valor y alto riesgo.
- **No integrar el motor de flujos de trabajo con los sistemas posteriores.** Un flujo de trabajo que hace seguimiento del estado de las tareas pero exige introducir los datos manualmente en el portal del custodio, el CRM y el sistema de gestión de carteras no reduce el esfuerzo: añade una capa de seguimiento sobre el trabajo existente. El motor de flujos de trabajo debe desencadenar acciones en los sistemas posteriores, o la automatización es ilusoria.
- **Modelar todos los procesos como una secuencia lineal.** Los flujos de trabajo operativos reales tienen rutas paralelas, ramificaciones condicionales y bucles. Forzar un proceso naturalmente paralelo (por ejemplo, la revisión de documentación y la verificación KYC ejecutándose de forma concurrente durante la apertura de una cuenta) a un modelo secuencial alarga innecesariamente el tiempo de ciclo.
- **Descuidar la planificación de capacidad cuando aumentan los volúmenes.** La automatización de flujos de trabajo hace visible el trabajo, pero no lo elimina. Cuando los volúmenes aumentan, las colas crecen y los SLA se incumplen a menos que se ajusten el personal o la automatización. Usa las tendencias de profundidad de cola y los datos de tasa de llegada del sistema de flujos de trabajo para anticipar las necesidades de capacidad antes de que se degraden los SLA.
- **Automatizar sin documentar las reglas.** Si las reglas automatizadas de enrutamiento, aprobación y escalado están embebidas en código o configuración sin la documentación escrita correspondiente, la firma no puede demostrar a los examinadores cómo funciona su sistema de supervisión. Los procedimientos de supervisión escritos deben reflejar la lógica automatizada del flujo de trabajo.
- **Omitir las pruebas de aceptación por parte del usuario para los cambios en los flujos de trabajo.** Cambiar un umbral de aprobación, una regla de enrutamiento o un temporizador de escalado en producción sin probarlo puede hacer que los elementos se enruten incorrectamente, que se omitan aprobaciones o que los escalados se activen de forma inadecuada. Todos los cambios de configuración de los flujos de trabajo deberían seguir la misma disciplina de gestión de cambios que las entregas de software.

## Referencias cruzadas

- **stp-automation** (plugin client-operations del catálogo original, no incluida en esta biblioteca) — el STP es el objetivo final de la automatización de operaciones; la automatización de flujos de trabajo gestiona las excepciones y los pasos con intervención humana que el STP aún no puede cubrir.
- **Flujo de trabajo de apertura de cuentas** (skill account-opening-workflow, de esta biblioteca) — la apertura de cuentas es un dominio principal para la automatización de flujos de trabajo, con cadenas de aprobación de varios pasos, enrutamiento condicional por tipo de cuenta y orquestación del envío al custodio.
- **Mantenimiento de cuentas** (skill account-maintenance, de esta biblioteca) — las solicitudes de mantenimiento (cambios de nombre, actualizaciones de beneficiarios, nuevos registros) se enrutan, se siguen y se monitorizan por SLA a través de los sistemas de flujos de trabajo.
- **Transferencias de cuentas** (skill account-transfers, de esta biblioteca) — las transferencias requieren flujos de trabajo de aprobación de varios pasos con umbrales basados en dólares, plazos exigidos por FINRA y escalado para los elementos que envejecen.
- **Acciones societarias** (skill corporate-actions, de esta biblioteca) — las acciones societarias voluntarias tienen flujos de trabajo guiados por fechas límite para la notificación al cliente, la recogida de elecciones, el escalado y el envío a DTC.
- **Conciliación** (skill reconciliation, de esta biblioteca) — la resolución de descuadres de conciliación sigue flujos de trabajo de escalado con umbrales de envejecimiento, enrutamiento por prioridad e información de gestión.
- **Riesgo operacional** (skill operational-risk, de esta biblioteca) — los controles de los flujos de trabajo (cadenas de aprobación, principio de cuatro ojos, monitorización de SLA) son mitigaciones del riesgo operacional que reducen los errores de tramitación y las fechas límite incumplidas.
- **Libros y registros** (skill books-and-records, de esta biblioteca) — los rastros de auditoría de los flujos de trabajo son registros regulatorios sujetos a los requisitos de conservación de la Regla 17a-3/17a-4 de la SEC y a la revisión de exámenes de FINRA.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
