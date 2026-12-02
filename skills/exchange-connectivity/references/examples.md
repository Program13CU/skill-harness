# Conectividad con los mercados — Ejemplos resueltos

## Contenido

1. Ejemplo 1: Diseño de la conectividad FIX con múltiples centros de ejecución para un bróker-dealer
2. Ejemplo 2: Creación de una infraestructura de datos de mercado con flujos consolidados y directos
3. Ejemplo 3: Implementación del tratamiento de las suspensiones de negociación en los sistemas de gestión de órdenes y de datos de mercado

### Ejemplo 1: Diseño de la conectividad FIX con múltiples centros de ejecución para un bróker-dealer

**Escenario:** un bróker-dealer está construyendo un sistema de encaminamiento de órdenes para conectarse a cinco centros de ejecución de renta variable estadounidenses: NYSE, Nasdaq, Cboe BZX, Cboe EDGX e IEX. La firma necesita soportar el encaminamiento inteligente de órdenes entre estos centros y debe cumplir los requisitos de acceso al mercado de la Regla 15c3-5 de la SEC.

**Decisiones sobre la arquitectura de conectividad:**

La firma debe decidir entre FIX y protocolos propietarios para cada centro. Para una primera implantación, FIX es la opción pragmática en los cinco centros — ofrece una interfaz uniforme, simplifica el desarrollo y reduce el número de implementaciones de protocolo que mantener. Si más adelante la firma necesita una latencia inferior al milisegundo, puede añadir pasarelas de protocolos propietarios (OUCH para Nasdaq, BOE para Cboe, Pillar binario para NYSE) para el flujo sensible a la latencia, manteniendo FIX para los tipos de orden menos sensibles al tiempo.

**Disposición de las sesiones:**
- Dos sesiones FIX por centro (primaria y de respaldo) — 10 sesiones en total. Las sesiones primarias se encaminan a través de una extranet (p. ej., TNS); las sesiones de respaldo, a través de una segunda (p. ej., IPC).
- SenderCompID distintos para cada sesión. La firma solicita identificadores de participante de mercado y credenciales FIX a cada mercado.
- Intervalo de heartbeat: 30 segundos para todas las sesiones de órdenes.
- Persistencia de los números de secuencia: los números de secuencia se guardan en disco (mediante una base de datos con journaling o un archivo plano con fsync), lo que permite recuperar la sesión sin reiniciarla tras un reinicio de la aplicación.

**Controles de riesgo previos a la negociación (Regla 15c3-5):**
La firma implanta una pasarela de riesgo entre el encaminador inteligente de órdenes y las sesiones FIX de los mercados. Todas las órdenes pasan por la pasarela de riesgo antes de llegar al mercado. Los controles incluyen:
- **Collarín de precio:** rechazar órdenes con un precio límite que se aleje más de un 10% del NBBO para títulos líquidos (nivel 1) o más de un 20% para títulos menos líquidos (nivel 2).
- **Límite de tamaño de orden:** rechazar órdenes individuales que superen un máximo configurable (p. ej., 50.000 acciones para la mayoría de los títulos de renta variable). El máximo es ajustable por título en función del volumen medio diario.
- **Límite de exposición de posición/capital:** hacer seguimiento de la exposición neta por símbolo y de forma agregada. Rechazar las órdenes que infringirían el límite de capital por símbolo o agregado.
- **Detección de órdenes duplicadas:** marcar y rechazar las órdenes que coincidan con una orden enviada recientemente en símbolo, sentido, cantidad y precio dentro de una ventana temporal configurable (p. ej., 1 segundo).
- **Interruptor de emergencia (kill switch):** un interruptor de emergencia de toda la firma que cancela todas las órdenes abiertas en todos los centros e impide el envío de nuevas órdenes. Se activa manualmente desde la gestión de riesgos o automáticamente cuando la exposición agregada supera un umbral de emergencia.
- **Lista de títulos restringidos:** los títulos restringidos por suspensión y los restringidos por la firma se bloquean antes de llegar al mercado.

**Procedimientos operativos:**
- **Arranque matinal:** las sesiones FIX se conectan a las 7:00 ET. Los números de secuencia se sincronizan mediante ResendRequest si hay un hueco respecto a la sesión anterior. La pasarela de riesgo se inicializa con los datos de posición actuales del proceso nocturno por lotes. Las órdenes de premercado se aceptan a partir de las 7:30 ET.
- **Monitorización intradía:** el personal de operaciones vigila el estado de las sesiones FIX, la salud de los heartbeats y las métricas de latencia en un panel en tiempo real. Se disparan alertas si una sesión se desconecta, si la latencia supera los 5 ms o si la sesión de respaldo no se ha probado en los últimos 30 días.
- **Fin de día:** después de que cierre la entrada de órdenes del postmercado (17:00 ET), la firma reconcilia todas las ejecuciones de todos los centros contra el registro interno (blotter). Los números de secuencia se persisten. Las sesiones de drop-copy (sesiones FIX separadas de solo lectura que reciben una copia de todos los informes de ejecución) se usan para verificar de forma cruzada que no se perdió ninguna ejecución en las sesiones primarias.

### Ejemplo 2: Creación de una infraestructura de datos de mercado con flujos consolidados y directos

**Escenario:** un bróker-dealer institucional está construyendo una infraestructura de datos de mercado para dar soporte a su mesa de negociación algorítmica y a su función de análisis de mejor ejecución. La mesa algorítmica necesita la menor latencia disponible para las decisiones de negociación en tiempo real. El equipo de mejor ejecución necesita una visión consolidada para el análisis de costes de transacción. La firma negocia títulos de renta variable estadounidenses cotizados en NYSE y Nasdaq.

**Arquitectura de flujos:**

Para la mesa algorítmica, la firma se suscribe a los flujos directos de cada mercado:
- Nasdaq TotalView-ITCH (nivel 3, orden a orden) — proporciona el libro de órdenes completo de Nasdaq.
- NYSE Integrated Feed a través de Pillar — proporciona datos de profundidad del libro para los títulos cotizados en NYSE.
- Flujos Cboe PITCH para BZX, BYX, EDGX y EDGA — proporcionan datos orden a orden de los centros de Cboe.
- IEX DEEP — proporciona profundidad agregada por niveles de precio para IEX.

Estos flujos directos se reciben en la presencia de co-location de la firma, tanto en el centro de datos de Nasdaq/Carteret como en el de NYSE/Mahwah. La firma ejecuta un proceso gestor de flujos (feed handler) por cada protocolo de mercado que descodifica los mensajes binarios y publica eventos de datos de mercado normalizados en un bus de mensajería interno.

Para el equipo de mejor ejecución, la firma se suscribe a los flujos consolidados del SIP:
- CTA/CQS (para títulos cotizados en NYSE) — proporciona el NBBO consolidado y la última operación.
- UTP (para títulos cotizados en Nasdaq) — proporciona el NBBO consolidado y la última operación.

Los flujos del SIP sirven como referencia regulatoria del NBBO y se usan en el análisis de costes de transacción para medir la calidad de ejecución frente al NBBO vigente en el momento de cada orden.

**Capa de normalización:**
Un servicio de normalización de datos de mercado consume la salida de todos los gestores de flujos y produce una representación interna unificada:
- Cada título se identifica con el ID de título interno de la firma (mapeado desde la simbología específica de cada mercado mediante el maestro de títulos).
- Todos los precios se representan en formato decimal con una precisión común.
- Las marcas de tiempo se normalizan a nanosegundos UTC, conservando la marca de tiempo original del mercado y añadiendo la marca de tiempo de recepción de la firma.
- El servicio de normalización construye un "NBBO directo" comparando el top of book de cada flujo directo, lo que proporciona un NBBO sintético que normalmente está disponible varios cientos de microsegundos antes que el NBBO del SIP.
- Se mantiene el estado del libro de cada centro y se ofrece un libro agregado entre centros para los algoritmos que necesitan la profundidad de mercado completa.

**Redundancia:**
- Cada flujo directo tiene una línea primaria y otra de respaldo (los mercados ofrecen instancias de flujo "A" y "B" con contenido idéntico enviadas por rutas de red separadas). El gestor de flujos arbitra entre las dos líneas, usando la primera copia que llega de cada mensaje y rellenando los huecos con la otra.
- Los flujos del SIP son igualmente de doble redundancia.
- Si se pierde por completo un flujo directo (tanto la línea A como la B), el sistema recurre al SIP para la contribución de ese centro al NBBO, y se alerta a la mesa algorítmica de que la profundidad específica de ese centro no está disponible.

**Monitorización del rendimiento:**
- La latencia del gestor de flujos se mide como el tiempo entre el evento con marca de tiempo del mercado y la marca de tiempo de publicación interna de la firma. Objetivo: menos de 10 microsegundos desde la recepción del flujo hasta la publicación interna para los gestores de flujos en co-location.
- Detección de huecos: cada gestor de flujos hace seguimiento de los números de secuencia y alerta ante huecos. Los huecos en los flujos de datos de mercado (a diferencia de las sesiones FIX de órdenes) normalmente no pueden recuperarse en tiempo real — los datos simplemente se pierden y el libro debe reconstruirse a partir de la siguiente instantánea (snapshot) o de una actualización completa del libro.
- Monitorización del caudal: durante los picos de tasa de mensajes (p. ej., la apertura del mercado, eventos de alta volatilidad), el sistema vigila las profundidades de cola y los atrasos de procesamiento para detectar problemas de capacidad antes de que provoquen pérdida de datos.

### Ejemplo 3: Implementación del tratamiento de las suspensiones de negociación en los sistemas de gestión de órdenes y de datos de mercado

**Escenario:** el equipo tecnológico de un bróker-dealer está implantando un tratamiento integral de las suspensiones en su sistema de gestión de órdenes (OMS), su encaminador inteligente de órdenes (SOR) y su plataforma de datos de mercado. La firma debe tratar correctamente los interruptores automáticos de ámbito de mercado, las pausas de negociación LULD y las suspensiones regulatorias de títulos individuales.

**Capa de detección:**
Los eventos de suspensión se detectan desde múltiples fuentes:
- **Mensajes administrativos del SIP:** el SIP difunde mensajes de suspensión y reanudación de la negociación (indicadores de suspensión/reanudación de UTP y CTA). Son la fuente autorizada para las suspensiones regulatorias y las pausas de negociación LULD.
- **Flujos directos de los mercados:** el flujo propietario de cada mercado incluye indicadores de suspensión y reanudación específicos de ese centro.
- **Mensajes de bandas de precio LULD:** el SIP publica las bandas de precio LULD (precios límite superior e inferior) de cada título. La plataforma de datos de mercado consume estas bandas y sigue las transiciones de estado de límite.

La plataforma de datos de mercado publica los eventos de suspensión en el bus de mensajería interno con la siguiente información: identificador del título, tipo de suspensión (MWCB nivel 1/2/3, pausa LULD, suspensión regulatoria T1, suspensión regulatoria T2, suspensión de la SEC, específica de un mercado), hora de inicio de la suspensión, centro(s) afectado(s) (todos los centros para MWCB y suspensiones regulatorias; un centro concreto para las suspensiones específicas de un mercado) y mecanismo de reanudación previsto (subasta, por tiempo, discrecional).

**Tratamiento de suspensiones en el OMS:**
Cuando el OMS recibe un evento de suspensión:
1. **Aceptación de órdenes:** las nuevas órdenes del título suspendido se marcan. Para las suspensiones regulatorias y el MWCB, las nuevas órdenes se rechazan con un código de motivo descriptivo ("Security halted — regulatory"). Para las pausas LULD, la firma puede optar por encolar las órdenes para liberarlas cuando se reanude la negociación o por rechazarlas — la decisión depende de las políticas de la firma y del tipo de orden.
2. **Gestión de órdenes abiertas:** el OMS consulta todas las órdenes abiertas del título suspendido en todos los centros. Según el tipo de suspensión: algunas suspensiones hacen que los mercados cancelen todas las órdenes en reposo (p. ej., determinadas suspensiones regulatorias), otras dejan las órdenes en reposo en el libro (p. ej., las pausas LULD en algunos centros), y para las suspensiones que cancelan órdenes en reposo el OMS debe actualizar el estado de la orden a "Canceled — halt" y notificarlo al operador.
3. **Notificación a los operadores:** el OMS envía alertas de suspensión a las estaciones de trabajo de los operadores y al registro de la mesa de negociación, indicando el título, el tipo de suspensión y el tiempo estimado de reanudación (si está disponible).
4. **Tratamiento de la reanudación:** cuando se recibe un mensaje de reanudación de la negociación, el OMS: libera las órdenes encoladas (si la política de la firma es encolar durante las suspensiones), vuelve a habilitar la aceptación de nuevas órdenes del título y alerta a los operadores de que la negociación se ha reanudado.

**Tratamiento de suspensiones en el SOR:**
El encaminador inteligente de órdenes mantiene una tabla de estado de suspensiones en tiempo real:
- Antes de encaminar cualquier orden hija a un centro, el SOR consulta la tabla de estado de suspensiones. Si el título está suspendido en el centro de destino, la orden no se envía.
- Para LULD, el SOR consulta las bandas de precio vigentes y rechaza o ajusta las órdenes con precios límite fuera de las bandas.
- Cuando la negociación se reanuda con una subasta de reapertura, el SOR puede encaminar las órdenes elegibles para subasta (p. ej., órdenes LOC o MOC) al mercado de cotización principal para el cruce de reapertura.

**Tratamiento de los interruptores automáticos de ámbito de mercado:**
Un evento MWCB es el tipo de suspensión más grave. Cuando se activa un MWCB de nivel 1 o nivel 2:
1. La plataforma de datos de mercado detecta la suspensión (mediante mensajes del SIP o de los mercados) y publica un evento de suspensión de todos los títulos.
2. El OMS suspende inmediatamente toda la entrada de órdenes y marca todas las órdenes abiertas. Los mercados cancelarán las órdenes en reposo.
3. El SOR deja de encaminar. Se aplica una suspensión de negociación de toda la firma.
4. El sistema inicia un temporizador de cuenta atrás de 15 minutos. A los operadores se les muestra la cuenta atrás en sus estaciones de trabajo.
5. En la reanudación, los mercados celebran subastas de reapertura. El OMS levanta la suspensión y el SOR reanuda el encaminamiento.

Para un MWCB de nivel 3 (caída del 20%), la negociación se suspende durante el resto del día. El sistema marca toda la sesión como suspendida e impide cualquier actividad posterior de órdenes.

**Pruebas y validación:**
- La firma realiza pruebas trimestrales de tratamiento de suspensiones usando mensajes de suspensión simulados inyectados en la plataforma de datos de mercado. Las pruebas cubren: suspensión regulatoria de un solo título, pausa LULD con subasta de reapertura, MWCB de nivel 1 con pausa de 15 minutos y MWCB de nivel 3 con suspensión hasta el final del día.
- Cada prueba valida que: las nuevas órdenes se rechazan o se encolan según lo esperado, las órdenes abiertas se gestionan correctamente, se entregan las notificaciones a los operadores, el tratamiento de la reanudación vuelve a habilitar correctamente la negociación y todos los eventos de suspensión quedan registrados para la notificación al CAT.
