---
name: order-lifecycle
description: "Guía el diseño y la implementación de la gestión del ciclo de vida de las órdenes en sistemas de negociación. Es responsable de los flujos de mensajes FIX de capa de aplicación (NewOrderSingle, ExecutionReport, cancel/replace) y del estado de la orden. Úsala al construir una máquina de estados de órdenes para un OMS o un EMS ('order state machine', 'OMS', 'EMS'), al gestionar condiciones de carrera de cancelación y reemplazo ('cancel/replace race conditions'), al definir reglas de validación previas al envío ('pre-submission validation': buying power, position limits, restricted lists), al seleccionar tipos de orden e instrucciones de vigencia temporal ('order types', 'time-in-force'), al diseñar órdenes multi-pata, OCO o bracket ('multi-leg', 'OCO', 'bracket orders'), al construir pistas de auditoría conformes con el CAT ('CAT-compliant audit trails'), al diagnosticar rechazos de órdenes o transiciones de estado inesperadas ('order rejections', 'unexpected state transitions'), al reforzar un OMS frente a casos límite ('hardening an OMS against edge cases'), o al implementar la persistencia y recuperación de órdenes para la conmutación por error ('order persistence and recovery for failover'). También cubre el tratamiento de informes de ejecución ('execution-report handling'), el encadenamiento de ClOrdID ('ClOrdID chaining') y la agregación de ejecuciones parciales ('partial fill aggregation'). Para la gestión de sesiones FIX (logon, huecos de secuencia, desconexiones), véase la skill Conectividad con los mercados (exchange-connectivity).
---

# Ciclo de vida de las órdenes

## Conceptos fundamentales

### Máquina de estados de la orden
La máquina de estados de la orden es la abstracción central de cualquier sistema de gestión de órdenes. Define todos los estados que puede ocupar una orden y todas las transiciones válidas entre estados. Una máquina de estados correctamente implementada evita transiciones imposibles (como ejecutar una orden cancelada), garantiza la exhaustividad de la pista de auditoría y constituye la base para informar del estado de las órdenes a clientes, contrapartes y reguladores.

**Estados canónicos de una orden:**

- **Nueva (New):** La orden se ha creado internamente pero aún no se ha transmitido a un centro de ejecución. Es el estado inicial en el OMS tras la introducción y la validación de la orden.
- **Pendiente de alta (Pending New):** La orden se ha transmitido al centro de ejecución pero no se ha recibido ningún acuse de recibo. La orden está en vuelo. Este estado existe porque la latencia de red y el tiempo de procesamiento del centro crean una ventana entre el envío y la aceptación.
- **Aceptada (New on venue):** El centro de ejecución ha acusado recibo de la orden y la ha situado en el libro de órdenes. Se ha recibido el acuse de recibo FIX ExecType=New / OrdStatus=New.
- **Parcialmente ejecutada (Partially Filled):** La orden ha recibido una o más ejecuciones, pero aún no se ha ejecutado la cantidad total. La cantidad ejecutada acumulada es mayor que cero pero menor que la cantidad de la orden.
- **Ejecutada (Filled):** La orden se ha ejecutado por completo. La cantidad ejecutada acumulada es igual a la cantidad de la orden. Es un estado terminal.
- **Pendiente de cancelación (Pending Cancel):** Se ha enviado una solicitud de cancelación de la orden, pero el centro aún no ha confirmado la cancelación. La orden original todavía puede recibir ejecuciones durante esta ventana — es una condición de carrera crítica.
- **Cancelada (Canceled):** El centro ha cancelado la orden correctamente. Cualquier cantidad no ejecutada ya no es elegible para ejecución. Es un estado terminal. Si se produjeron ejecuciones parciales antes de la cancelación, a la orden se la describe a veces como "parcialmente ejecutada y cancelada": las ejecuciones se mantienen y la cantidad restante queda cancelada.
- **Pendiente de reemplazo (Pending Replace):** Se ha enviado una solicitud de cancelación/reemplazo (modificación), pero aún no se ha confirmado. Al igual que en Pendiente de cancelación, durante esta ventana todavía pueden llegar ejecuciones.
- **Reemplazada (Replaced):** La orden original ha sido reemplazada por una orden nueva con parámetros modificados (precio, cantidad u otros campos). La orden original pasa a Reemplazada (terminal) y se crea una orden nueva con las condiciones modificadas. En FIX, el reemplazo crea una cadena enlazada por ClOrdID y OrigClOrdID.
- **Rechazada (Rejected):** El centro de ejecución ha rechazado la orden. Entre los motivos habituales de rechazo figuran un símbolo no válido, un tipo de orden no válido para el centro, un precio fuera del rango aceptable, permisos insuficientes o mercado cerrado. Es un estado terminal.
- **Expirada (Expired):** La instrucción de vigencia temporal de la orden ha provocado su expiración sin ejecutarse por completo. Una orden DAY expira al cierre del mercado; una orden GTD expira en la fecha especificada. Es un estado terminal.
- **Suspendida (Suspended):** El centro ha suspendido temporalmente la orden, normalmente debido a una suspensión de negociación del valor, a la activación de un interruptor automático o a una suspensión regulatoria. La orden permanece en el libro, pero no es elegible para casación hasta que se levante la suspensión.
- **Finalizada por el día (Done for Day):** La orden no es elegible para más ejecuciones en la jornada de negociación actual, pero puede reanudarse en la siguiente jornada. Se aplica a órdenes de varios días (GTC) que aún no se han ejecutado por completo.

**Estados terminales frente a no terminales:** Los estados terminales (Ejecutada, Cancelada, Reemplazada, Rechazada, Expirada) representan el final del ciclo de vida de una orden: no son posibles más transiciones. Los estados no terminales (Nueva, Pendiente de alta, Aceptada, Parcialmente ejecutada, Pendiente de cancelación, Pendiente de reemplazo, Suspendida, Finalizada por el día) pueden transicionar a otros estados. La máquina de estados debe hacer cumplir la invariante de que nunca se permite ninguna transición desde un estado terminal.

**Transiciones de estado válidas (representativas, no exhaustivas):**

- Nueva -> Pendiente de alta (orden enviada al centro)
- Pendiente de alta -> Aceptada (el centro acusa recibo)
- Pendiente de alta -> Rechazada (el centro rechaza)
- Aceptada -> Parcialmente ejecutada (primera ejecución parcial)
- Aceptada -> Ejecutada (una única ejecución completa)
- Aceptada -> Pendiente de cancelación (solicitud de cancelación enviada)
- Aceptada -> Pendiente de reemplazo (solicitud de reemplazo enviada)
- Aceptada -> Expirada (expiración de la vigencia temporal)
- Aceptada -> Suspendida (suspensión de negociación)
- Parcialmente ejecutada -> Parcialmente ejecutada (ejecución parcial adicional)
- Parcialmente ejecutada -> Ejecutada (la ejecución final completa la orden)
- Parcialmente ejecutada -> Pendiente de cancelación (cancelar la cantidad restante)
- Parcialmente ejecutada -> Pendiente de reemplazo (modificar la cantidad o el precio restantes)
- Pendiente de cancelación -> Cancelada (cancelación confirmada)
- Pendiente de cancelación -> Ejecutada (la ejecución llegó antes de que se procesara la cancelación — condición de carrera)
- Pendiente de cancelación -> Parcialmente ejecutada (ejecución parcial durante el procesamiento de la cancelación)
- Pendiente de reemplazo -> Reemplazada (reemplazo confirmado, orden nueva creada)
- Pendiente de reemplazo -> Ejecutada (la ejecución llegó antes de que se procesara el reemplazo)
- Pendiente de reemplazo -> Parcialmente ejecutada (ejecución parcial durante el procesamiento del reemplazo)
- Pendiente de reemplazo -> Cancelada (el centro canceló en lugar de reemplazar, a veces por cantidad insuficiente tras una ejecución)
- Suspendida -> Aceptada (suspensión levantada, orden reactivada)
- Suspendida -> Expirada (la orden expira durante la suspensión)
- Finalizada por el día -> Aceptada (siguiente jornada de negociación, orden reactivada)
- Finalizada por el día -> Expirada (se alcanza la expiración de la GTC)

**Persistencia y recuperación del estado:** El estado de la orden debe persistirse de forma duradera —normalmente en una base de datos o en un registro de escritura anticipada (write-ahead log)— antes de enviar cualquier acuse de recibo al originador de la orden o de emprender cualquier acción sobre ella. Si el OMS se reinicia tras un fallo, debe poder reconstruir el estado actual de cada orden activa a partir del estado persistido más los mensajes recibidos de los centros de ejecución durante la recuperación. Esto exige un procesamiento idempotente de mensajes (tratar informes de ejecución duplicados sin contar dos veces las ejecuciones) y una reconciliación del estado con consultas de estado de órdenes al centro.

### Tipos de orden
Los tipos de orden definen las instrucciones de ejecución que rigen cómo interactúa una orden con el mercado.

- **Orden de mercado (market order):** Se ejecuta de inmediato al mejor precio disponible. Garantiza la ejecución (en mercados líquidos), pero no el precio. Adecuada para necesidades de ejecución urgentes. Riesgo: deslizamiento (slippage) en mercados volátiles o ilíquidos; el precio de ejecución puede diferir sustancialmente del último precio cotizado.
- **Orden limitada (limit order):** Se ejecuta al precio especificado o mejor (comprar al límite o por debajo; vender al límite o por encima). Garantiza el precio, pero no la ejecución. Adecuada cuando el control del precio importa más que la certeza de ejecución. Riesgo: la orden puede no ejecutarse si el mercado no alcanza el precio límite; las ejecuciones parciales pueden dejar una posición residual.
- **Orden stop (stop-loss):** Se convierte en una orden de mercado cuando se alcanza el precio stop (o se negocia a través de él). Se usa para limitar pérdidas o proteger beneficios de posiciones existentes. Riesgo: una vez activada, la orden se ejecuta como orden de mercado y puede ejecutarse a un precio significativamente peor que el precio stop en un mercado con huecos o volátil.
- **Orden stop-limitada (stop-limit order):** Se convierte en una orden limitada (no en una orden de mercado) cuando se alcanza el precio stop. El precio stop activa la orden; el precio límite controla la ejecución. Ofrece más protección de precio que una orden stop. Riesgo: la orden puede activarse pero no ejecutarse si el mercado salta a través del precio límite.
- **Stop móvil (trailing stop):** Una orden stop cuyo precio stop se ajusta automáticamente a medida que el mercado se mueve a favor de la orden. El stop se fija como un importe o porcentaje fijo por debajo (para ventas) o por encima (para compras) del precio de mercado. A medida que el mercado se mueve de forma favorable, el stop sigue al mercado; cuando el mercado se gira en el importe del trailing, se activa el stop. Riesgo: el mismo que el de las órdenes stop una vez activadas; además, el importe del trailing debe calibrarse para evitar activaciones con el ruido normal del mercado.
- **Mercado al cierre (market-on-close, MOC):** Se ejecuta al precio de la subasta de cierre. Se usa para estrategias de seguimiento de índices de referencia y ajustes de cartera a fin de día. Los mercados imponen horas límite para las órdenes MOC (NYSE: 3:50 PM, hora del Este). Riesgo: sin control de precio; los precios de la subasta de cierre pueden ser volátiles.
- **Limitada al cierre (limit-on-close, LOC):** Se ejecuta al precio de la subasta de cierre solo si el precio de cierre es igual o mejor que el límite especificado. Proporciona protección de precio para ejecuciones dirigidas al cierre. Riesgo: la orden puede no ejecutarse si el precio de cierre supera el límite.
- **Órdenes referenciadas (pegged orders):** El precio de la orden se referencia a un precio de referencia (normalmente el punto medio del NBBO, el mejor bid o el mejor offer) y se ajusta automáticamente a medida que se mueve el precio de referencia. Se usan en negociación algorítmica e institucional para seguir pasivamente al mercado. El comportamiento depende de cada centro de negociación.
- **Órdenes iceberg (reserva):** Solo se muestra en el libro de órdenes una parte de la cantidad total de la orden; el resto queda oculto (la cantidad "de reserva"). A medida que se ejecuta la cantidad mostrada, se reponen en el libro nuevas acciones procedentes de la reserva. Se usan para minimizar el impacto de mercado de órdenes grandes ocultando su tamaño total. Riesgo: los participantes sofisticados pueden detectar patrones iceberg; no todos los centros soportan órdenes de reserva.

### Instrucciones de vigencia temporal (time-in-force)
Las instrucciones de vigencia temporal (TIF) especifican cuánto tiempo permanece activa una orden antes de cancelarse o expirar automáticamente.

- **DAY:** La orden es válida solo para la jornada de negociación actual. Si no se ejecuta al cierre del mercado, se cancela. Es el TIF predeterminado en la mayoría de los centros y sistemas de gestión de órdenes. Riesgo nocturno: las órdenes DAY no se trasladan al día siguiente; si el asesor pretende mantener la orden, debe reenviarla en la siguiente jornada de negociación.
- **GTC (Good Til Canceled):** La orden permanece activa hasta que el originador la cancele explícitamente o hasta que se alcance la duración máxima de GTC del centro (habitualmente 60 a 90 días naturales, según el centro). Las órdenes GTC sobreviven al cierre del mercado y se reactivan cada jornada de negociación. Riesgo: las órdenes GTC obsoletas pueden ejecutarse a precios que ya no reflejan la tesis de inversión vigente; las firmas deben implantar procesos de revisión de órdenes GTC para reevaluar periódicamente las órdenes GTC abiertas.
- **IOC (Immediate or Cancel):** La orden debe ejecutarse de inmediato, en todo o en parte. Cualquier porción que no se ejecute de inmediato se cancela. Las órdenes IOC nunca permanecen en el libro de órdenes. Adecuadas para estrategias de toma de liquidez en las que el operador quiere interactuar con la liquidez disponible en ese momento sin publicar una orden pasiva.
- **FOK (Fill or Kill):** La orden debe ejecutarse en su totalidad de inmediato o cancelarse por completo. No se aceptan ejecuciones parciales. Es más restrictiva que IOC. Adecuada cuando una ejecución parcial es inaceptable — por ejemplo, una operación de cobertura que debe compensar íntegramente una posición de riesgo.
- **GTD (Good Til Date):** La orden permanece activa hasta una fecha especificada o hasta su cancelación. Se comporta como una GTC, pero con una fecha de expiración definida. Útil para órdenes vinculadas a un evento o a un plazo concreto.
- **OPG (At the Open):** La orden participa únicamente en la subasta de apertura. Si no se ejecuta durante el proceso de apertura, se cancela. Se usa cuando el precio de apertura es el índice de referencia de ejecución deseado.
- **CLO (At the Close):** La orden participa en la subasta de cierre. Funcionalmente similar a MOC, pero expresada como instrucción de vigencia temporal en lugar de como tipo de orden. Las implementaciones varían según el centro.

**Comportamiento al cierre del mercado:** Las órdenes DAY se cancelan. Las órdenes GTC y GTD pasan a Finalizada por el día y se reactivan en la siguiente jornada de negociación. Las órdenes IOC y FOK, por definición, ya se habrán ejecutado o cancelado antes del cierre. Las órdenes MOC y LOC se ejecutan durante la subasta de cierre. El OMS debe tratar correctamente cada TIF en la transición de fin de día, incluida la generación de las confirmaciones de cancelación adecuadas para las órdenes DAY expiradas y la actualización del estado de las órdenes de varios días.

**Tratamiento nocturno:** Las órdenes GTC que están Finalizadas por el día deben reenviarse o reactivarse en el centro en la siguiente jornada de negociación. Algunos centros mantienen las órdenes GTC de forma nativa; otros exigen que el OMS las reenvíe cada mañana. El OMS debe llevar un seguimiento de qué órdenes GTC requieren reenvío y tratar el proceso de reenvío como parte del flujo de trabajo de inicio de día.

### Fundamentos del protocolo FIX
El protocolo Financial Information eXchange (FIX) es el estándar dominante para la comunicación electrónica de negociación. Entender FIX es esencial para construir o integrarse con cualquier centro de ejecución, bróker o contraparte.

**Tipos de mensaje FIX para el flujo de órdenes:**

- **NewOrderSingle (MsgType=D):** Envía una orden nueva al centro. Contiene todos los parámetros de la orden: símbolo, lado, cantidad, tipo de orden, precio, vigencia temporal y cuenta.
- **ExecutionReport (MsgType=8):** El mensaje de respuesta principal del centro. Se usa para acusar recibo de órdenes nuevas (ExecType=New), informar de ejecuciones (ExecType=Trade o ExecType=Fill), informar de ejecuciones parciales (ExecType=Trade con cantidad restante > 0), confirmar cancelaciones (ExecType=Canceled), confirmar reemplazos (ExecType=Replaced), informar de rechazos (ExecType=Rejected) e informar de expiraciones (ExecType=Expired). El ExecutionReport es el mensaje más importante del flujo de órdenes FIX: impulsa todas las transiciones de estado en el OMS.
- **OrderCancelRequest (MsgType=F):** Solicita la cancelación de una orden enviada previamente. Incluye el OrigClOrdID (el ClOrdID de la orden que se va a cancelar) y un ClOrdID nuevo para la propia solicitud de cancelación.
- **OrderCancelReplaceRequest (MsgType=G):** Solicita la modificación de una orden enviada previamente (precio, cantidad u otros parámetros). Incluye el OrigClOrdID y un ClOrdID nuevo. El centro lo trata como una cancelación de la orden original y la aceptación de una orden nueva con las condiciones modificadas — de forma atómica, si es posible.
- **OrderCancelReject (MsgType=9):** La respuesta del centro cuando no se puede atender una solicitud de cancelación o reemplazo. Motivos habituales: la orden ya se ha ejecutado, la orden ya se ha cancelado o la orden está en un estado que no permite la cancelación (p. ej., suspendida durante una interrupción de negociación).

**Etiquetas FIX clave:** Las etiquetas que impulsan el estado del OMS son ClOrdID (11) / OrderID (37) / OrigClOrdID (41) para la identificación y el encadenamiento de órdenes, OrdStatus (39) y ExecType (150) para las transiciones de estado, y CumQty (14) / LeavesQty (151) / AvgPx (6) para la contabilidad de ejecuciones. Confía en el LeavesQty del centro en lugar de calcular la cantidad restante de forma independiente: ambos pueden divergir tras ejecuciones parciales y reemplazos.

**Sesión FIX frente a capa de aplicación:** FIX opera en dos capas: la capa de sesión (gestión de la conexión, heartbeats, números de secuencia, recuperación de huecos) y la capa de aplicación (órdenes, ejecuciones, cancelaciones — el objeto de esta skill). La gestión de la capa de sesión es responsabilidad de la skill Conectividad con los mercados (exchange-connectivity, plugin trading-operations); una sesión perdida exige reconexión y reconciliación de números de secuencia en esa skill antes de que pueda reanudarse la mensajería de nivel de aplicación.

**Versiones de FIX:** FIX 4.2 sigue ampliamente desplegada y es la base para muchos centros. FIX 4.4 añadió mejoras, como un mejor soporte para órdenes multi-pata y mensajería de asignaciones. FIX 5.0 introdujo la capa de transporte FIXT (que separa la sesión del protocolo de aplicación) y añadió soporte para datos de mercado y mensajería posterior a la negociación. Al conectarse a un centro nuevo, confirma qué versión de FIX y qué extensiones de mensaje (si las hay) soporta el centro.

### Flujos de cancelación y reemplazo
Los flujos de cancelación y reemplazo se encuentran entre las partes más sensibles desde el punto de vista operativo de la gestión del ciclo de vida de las órdenes. Implican cambios de estado concurrentes, condiciones de carrera y la posibilidad de resultados inesperados.

**Flujo de solicitud de cancelación:**
1. El OMS envía un OrderCancelRequest (MsgType=F) al centro, referenciando el OrigClOrdID de la orden que se va a cancelar y asignando un ClOrdID nuevo a la solicitud de cancelación.
2. La orden pasa a Pendiente de cancelación en el OMS.
3. El centro responde con un ExecutionReport (ExecType=Canceled, OrdStatus=Canceled) que confirma la cancelación, o con un OrderCancelReject (MsgType=9) que rechaza la solicitud de cancelación.
4. Si se cancela, la orden pasa a Cancelada (terminal). Si se rechaza, la orden vuelve a su estado anterior (Aceptada o Parcialmente ejecutada).

**Flujo de solicitud de reemplazo (modificación):**
1. El OMS envía un OrderCancelReplaceRequest (MsgType=G) al centro, referenciando el OrigClOrdID y proporcionando los parámetros modificados de la orden (nuevo precio, nueva cantidad o ambos) con un ClOrdID nuevo.
2. La orden pasa a Pendiente de reemplazo.
3. El centro responde con un ExecutionReport (ExecType=Replaced, OrdStatus=Replaced) que confirma el reemplazo, o con un OrderCancelReject que rechaza la solicitud.
4. Si se reemplaza, la orden original pasa a Reemplazada (terminal) y se crea una orden nueva en el OMS con los parámetros modificados y el ClOrdID nuevo. Si se rechaza, la orden original vuelve a su estado anterior.

**Condiciones de carrera — cancelación frente a ejecución:** La condición de carrera más crítica se produce cuando una solicitud de cancelación y una ejecución se cruzan en vuelo. El OMS envía una solicitud de cancelación, pero antes de que el centro la procese, la orden se ejecuta (total o parcialmente). El centro puede responder con un ExecutionReport de ejecución seguido de un OrderCancelReject (porque la orden ya está ejecutada y no puede cancelarse), o con una ejecución y una confirmación de cancelación (si solo se produjo una ejecución parcial y se canceló la cantidad restante). El OMS debe manejar todos los órdenes de mensajes posibles:
- La ejecución llega primero y después el CancelReject: la orden está Ejecutada. La solicitud de cancelación es irrelevante.
- El CancelReject llega primero y después la ejecución: el OMS no debe revertir de Pendiente de cancelación al estado anterior hasta que procese la ejecución. El orden importa.
- Ejecución parcial y confirmación de cancelación: la orden se ejecutó parcialmente antes de que la cancelación surtiera efecto. La ejecución parcial se mantiene; la cantidad restante se cancela.

**Encadenamiento de órdenes (enlace de ClOrdID a OrigClOrdID):** Cada cancelación o reemplazo crea un nuevo eslabón en la cadena de la orden. La orden original tiene ClOrdID=A. Una solicitud de reemplazo referencia OrigClOrdID=A y asigna ClOrdID=B. Un reemplazo posterior referencia OrigClOrdID=B y asigna ClOrdID=C. El OMS debe mantener esta cadena para correlacionar correctamente todos los mensajes que pertenecen a la misma orden lógica. Romper la cadena — por ejemplo, referenciando un OrigClOrdID equivocado — hará que el centro rechace la solicitud o, peor aún, que cancele o reemplace la orden equivocada.

**Disciplina de los estados pendientes:** Mientras una orden está en Pendiente de cancelación o Pendiente de reemplazo, el OMS no debería enviar solicitudes adicionales de cancelación o reemplazo para la misma orden. Enviar solicitudes concurrentes de cancelación o reemplazo crea ambigüedad sobre qué solicitud está procesando el centro y puede dar lugar a resultados inesperados. Pon en cola cualquier nueva intención de cancelación o reemplazo hasta que se resuelva la solicitud pendiente.

### Validación de órdenes
La validación de órdenes es el conjunto de comprobaciones que se realizan antes de enviar una orden a un centro de ejecución. Una validación exhaustiva detecta errores de forma temprana, evita rechazos en el centro y hace cumplir las restricciones de gestión de riesgos y de cumplimiento normativo.

**Validación previa al envío (a nivel de OMS):**

- **Comprobación de poder de compra / margen:** Verifica que la cuenta dispone de efectivo o margen suficientes para cubrir la orden. Para las órdenes de compra, comprueba el efectivo disponible o el poder de compra. Para las órdenes de venta en corto, comprueba la disponibilidad de margen y los requisitos de localización de valores (Reg SHO).
- **Límites de posición:** Verifica que la orden no hiciera que la cuenta (o el agregado de la firma) superara los límites de posición, ya sean regulatorios (límites de posición impuestos por los mercados para opciones y futuros) o internos (límites de gestión de riesgos).
- **Cribado de listas de restricción:** Comprueba el valor frente a la lista de restricciones de la firma. Las órdenes de valores restringidos se bloquean de forma estricta. Esta comprobación es un requisito legal y de cumplimiento normativo para evitar negociar con información privilegiada relevante.
- **Validación del horario de mercado:** Verifica que la orden se envía durante el horario de mercado adecuado para el centro y el valor. Las órdenes previas a la apertura y posteriores al cierre requieren una habilitación explícita y pueden soportar solo determinados tipos de orden (normalmente órdenes limitadas).
- **Validación del símbolo:** Verifica que el identificador del valor (ticker, CUSIP, ISIN, SEDOL) es válido y corresponde a un valor activo y negociable en el centro de destino.
- **Validación del tamaño del lote:** Verifica que la cantidad de la orden se ajusta a los requisitos de tamaño de lote del centro (lote redondo, lote impar o lote mixto). Algunos centros rechazan las órdenes de lote impar o las encaminan de forma diferente.
- **Razonabilidad del precio:** Para las órdenes limitadas, comprueba que el precio límite está dentro de un rango razonable respecto al precio de mercado actual. Una orden de compra a 10 veces el precio actual es probablemente un error. Los umbrales configurables (p. ej., el precio límite debe estar dentro del 10% del último precio negociado) detectan errores de tecleo.
- **Detección de órdenes duplicadas:** Comprueba si se ha enviado recientemente una orden idéntica o casi idéntica para la misma cuenta y el mismo valor. Los duplicados pueden indicar errores de doble introducción.

**Validación a nivel de mercado:** Incluso después de la validación del OMS, el mercado realiza sus propias comprobaciones: símbolo válido para el centro, tipo de orden soportado por el centro, precio dentro de la banda de precios del centro (límite superior/límite inferior), cantidad dentro del tamaño máximo de orden del centro y permisos del participante. Los rechazos del mercado dan lugar a un Reject de FIX o a un ExecutionReport con ExecType=Rejected y un código de motivo.

**Tratamiento de rechazos y códigos de error:** Cuando se rechaza una orden —ya sea por el OMS o por el centro— el motivo del rechazo debe capturarse, registrarse y comunicarse al originador de la orden. La etiqueta 103 de FIX (OrdRejReason) proporciona códigos de rechazo estandarizados: opción del bróker/mercado (0), símbolo desconocido (1), mercado cerrado (2), la orden supera el límite (3), demasiado tarde para introducirla (4), orden desconocida (5), orden duplicada (6) y otros. El OMS debería asignar los códigos de rechazo específicos de cada centro a mensajes de error accionables para los operadores y el personal de operaciones.

### Órdenes multi-pata y contingentes
Los sistemas de negociación deben soportar órdenes que impliquen múltiples patas o lógica de ejecución contingente.

- **OCO (One Cancels Other):** Dos órdenes se vinculan de modo que, cuando una se ejecuta (o se ejecuta parcialmente), la otra se cancela automáticamente. Caso de uso habitual: una orden limitada de objetivo de beneficio y una orden stop-loss que delimitan una posición existente. Cuando una se activa, la otra deja de ser necesaria. El OMS debe monitorizar ambas órdenes e iniciar la cancelación de la orden superviviente cuando se ejecute la primera.
- **Órdenes bracket:** Una estructura de tres partes: una orden de entrada, una orden de objetivo de beneficio y una orden stop-loss. El objetivo de beneficio y el stop-loss se envían solo después de que se ejecute la orden de entrada, y forman un par OCO. Las órdenes bracket requieren lógica condicional en el OMS: las órdenes hijas dependen del estado de la orden padre.
- **Órdenes condicionales:** Órdenes que se activan solo cuando se cumple una condición especificada — por ejemplo, "enviar una orden de compra limitada de AAPL a 150 $ si el S&P 500 cae por debajo de 4.000". El OMS debe monitorizar la condición en tiempo real y enviar la orden cuando se active la condición.
- **Listas de órdenes:** Un grupo de órdenes enviadas juntas con una estrategia de ejecución definida (p. ej., todo o nada para la lista, ejecución secuencial o ejecución independiente). FIX soporta la mensajería de listas de órdenes mediante el mensaje NewOrderList (MsgType=E).
- **Relaciones padre-hijo:** Estructuras de órdenes complejas en las que una orden padre genera órdenes hijas al ejecutarse. Por ejemplo, una orden de compra padre de 10.000 acciones puede generar varias órdenes hijas encaminadas a distintos centros como parte de una estrategia de encaminamiento inteligente de órdenes. El OMS debe seguir la relación entre la orden padre y las hijas y agregar las ejecuciones de las hijas para actualizar el estado de la orden padre.

### Pista de auditoría de órdenes
Los requisitos regulatorios exigen pistas de auditoría exhaustivas para toda la actividad de órdenes.

**Consolidated Audit Trail (CAT):** El CAT, que sustituyó al OATS (Order Audit Trail System) de FINRA, exige que los bróker-dealers y otros participantes reporten eventos detallados del ciclo de vida de cada orden en valores NMS y opciones cotizadas. Entre los eventos reportables figuran la recepción de la orden, su originación, su encaminamiento, su modificación (cancelación/reemplazo), su ejecución y su cancelación. El CAT exige la identificación del cliente en el punto de originación de la orden, lo que permite a los reguladores rastrear cada orden desde su inicio hasta su ejecución o cancelación, en todos los centros e intermediarios.

**Precisión de las marcas de tiempo:** El CAT exige marcas de tiempo con precisión de milisegundos como mínimo, y muchas firmas capturan precisión de microsegundos o nanosegundos para analítica interna y cumplimiento normativo. La sincronización de relojes entre todos los sistemas del flujo de órdenes es esencial: la Regla 4590 de FINRA exige que los relojes estén sincronizados dentro de tolerancias especificadas (generalmente un segundo para eventos manuales y 50 milisegundos para eventos electrónicos). La deriva de marcas de tiempo entre el OMS, la pasarela FIX y los centros de ejecución puede crear inconsistencias en la pista de auditoría difíciles de resolver.

**Registro de eventos de órdenes:** Cada transición de estado, cada mensaje enviado y cada mensaje recibido debe registrarse con una marca de tiempo, el contenido del mensaje (o sus campos clave) y el componente del sistema que procesó el evento. El registro debe ser inmutable: las entradas no pueden modificarse ni eliminarse después de su creación. Este registro de eventos constituye la base para el reporte regulatorio, la resolución de disputas y la forensia operativa.

**Capacidad de reconstrucción:** Los reguladores pueden solicitar una reconstrucción completa de la actividad de órdenes para un período, un valor, una cuenta o un operador concretos. La pista de auditoría debe permitir la reconstrucción con cualquier nivel de granularidad: el ciclo de vida completo de una sola orden, todas las órdenes de un valor durante una sesión de negociación o todas las órdenes originadas por una mesa o una persona concretas. La reconstrucción exige correlacionar los registros del OMS, los registros de mensajes FIX, los informes de los centros de ejecución y los registros de compensación y liquidación.

## Ejemplos resueltos

Hay tres ejemplos resueltos en [references/examples.md](references/examples.md) — cárgalos para un escenario completo de principio a fin: (1) diseño de una máquina de estados de órdenes para el OMS de un bróker-dealer, (2) implementación de flujos de cancelación y reemplazo con tratamiento de condiciones de carrera, (3) integración de la conectividad FIX con un nuevo centro de ejecución (para el detalle de la capa de sesión, véase Conectividad con los mercados).

## Errores frecuentes
- Implementar la máquina de estados como una lista de denegación (bloquear transiciones concretas) en lugar de una lista de permitidos (permitir únicamente las transiciones definidas explícitamente): el enfoque de lista de denegación deja pasar en silencio transiciones inválidas novedosas
- No tratar la condición de carrera entre cancelación y ejecución, lo que provoca la pérdida de ejecuciones cuando llega un ExecutionReport de ejecución para una orden en estado PendingCancel
- Actualizar el ClOrdID de forma optimista antes de que el centro confirme un reemplazo, lo que hace que las solicitudes posteriores referencien un ClOrdID que el centro no reconoce
- Permitir solicitudes concurrentes de cancelación y reemplazo para la misma orden, creando un estado ambiguo en el centro
- No persistir el estado de la orden antes de acusar recibo de los mensajes entrantes o de actuar sobre ellos, lo que provoca pérdida de estado al reiniciar el sistema
- Tratar los números de secuencia FIX con ligereza: omitir el procesamiento de relleno de huecos o reiniciar los números de secuencia sin acuerdo bilateral conduce a la pérdida de mensajes
- Ignorar el LeavesQty de los ExecutionReports y calcular la cantidad restante de forma independiente, lo que puede divergir de la visión del centro tras ejecuciones parciales y reemplazos
- Implementar órdenes GTC sin un proceso de revisión periódica, permitiendo que órdenes limitadas obsoletas se ejecuten a precios que ya no reflejan la tesis de inversión
- Validar las órdenes solo en el centro (confiando en los rechazos del mercado) en lugar de realizar la validación previa al envío en el OMS, lo que aumenta las tasas de rechazo y la latencia de ida y vuelta
- Suponer que todos los centros implementan FIX de forma idéntica: cada centro tiene diferencias de interpretación, etiquetas personalizadas y comportamientos específicos de flujo de mensajes que deben descubrirse durante la certificación
- Registrar eventos de órdenes sin suficiente precisión de marca de tiempo o sin sincronización de relojes, lo que produce una pista de auditoría que no puede satisfacer los requisitos regulatorios de reconstrucción
- No implementar un procesamiento idempotente de mensajes, lo que hace que los ExecutionReports duplicados (frecuentes durante la recuperación de sesiones FIX) cuenten dos veces las ejecuciones y corrompan el seguimiento de posiciones
- No hacer cumplir la inmutabilidad de los estados terminales, permitiendo que errores de la aplicación saquen órdenes de los estados Ejecutada, Cancelada o Rechazada

## Referencias cruzadas
- **trade-execution** (plugin trade-execution del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): algoritmos de ejecución, selección de centros, encaminamiento inteligente de órdenes y microestructura de mercado que determinan cómo se ejecutan las órdenes una vez que salen del OMS.
- **pre-trade-compliance** (plugin pre-trade-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): comprobaciones de cumplimiento normativo que condicionan el envío de órdenes, incluido el cribado de listas de restricción, los límites de posición y las restricciones regulatorias integradas en el flujo de validación de órdenes.
- **post-trade-compliance** (plugin post-trade-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): monitorización del cumplimiento después de la ejecución, incluida la vigilancia de operaciones, el análisis de mejor ejecución y el reporte de excepciones que consume los datos del ciclo de vida de las órdenes.
- **settlement-clearing** (plugin settlement-clearing del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): el proceso posterior a la ejecución de la orden — casación de operaciones, compensación a través de una CCP o neteo bilateral y liquidación de valores y efectivo — que completa el ciclo de vida de la orden.
- **order-management-advisor** (plugin order-management-advisor del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): gestión de órdenes específica para asesores, que abarca negociación por bloques, asignación, negociación basada en modelos y encaminamiento a custodios, y que se apoya en los conceptos del ciclo de vida de las órdenes definidos aquí.
- **Conectividad con los mercados** (exchange-connectivity, skill incluida en esta biblioteca; originalmente en el plugin trading-operations): infraestructura técnica para conectarse a mercados y centros de ejecución, incluida la configuración del motor FIX, la arquitectura de red y el diseño de la conmutación por error.
- **books-and-records** (plugin books-and-records del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): requisitos de conservación de registros conforme a las Reglas 17a-3/17a-4 y la Regla 204-2 de la SEC, que rigen la conservación de los boletos de orden, los registros de ejecución y los datos de la pista de auditoría generados a lo largo del ciclo de vida de la orden.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
