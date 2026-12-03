---
name: pre-trade-compliance
description: "Guía el diseño y la implementación de sistemas automatizados de cumplimiento previo a la negociación ('pre-trade compliance') que validan las órdenes antes de su ejecución. Úsala al construir un motor de reglas de cumplimiento para un asesor de inversiones registrado (RIA) o un bróker-dealer ('compliance rule engine', 'RIA', 'broker-dealer'), al configurar bloqueos duros y bloqueos blandos ('hard blocks', 'soft blocks'), al mantener listas de valores restringidos y listas de vigilancia, incluidas las restricciones derivadas de información material no pública ('restricted lists', 'watch lists', 'MNPI'), al fijar límites de concentración por valor, sector o emisor ('concentration limits'), al implementar límites de posición o controles de ventas en corto ('position limits', 'short selling controls'), al aplicar la detección de wash sales, la prevención del free-riding o la identificación de patrones de day trader ('wash sale detection', 'free-riding prevention', 'pattern day trader'), al aplicar cribados ESG específicos del cliente o restricciones legales ('ESG screens', 'legal constraints'), al diseñar flujos de override de cumplimiento con autorización y documentación ('compliance override workflows'), al hacer backtesting de reglas de cumplimiento ('backtesting') o al evaluar el impacto de la latencia de las comprobaciones de cumplimiento en la calidad de ejecución ('compliance check latency', 'execution quality')."
---

# Cumplimiento previo a la negociación

## Conceptos fundamentales

### Arquitectura del cumplimiento previo a la negociación
El sistema de cumplimiento previo a la negociación intercepta las órdenes después de que las genere el sistema de gestión de carteras o la interfaz de entrada de órdenes, y antes de su encaminamiento a los custodios o a los centros de ejecución. El sistema evalúa cada orden contra un conjunto de reglas y permite que la orden continúe, la bloquea por completo (bloqueo duro) o la marca para revisión (bloqueo blando).

**Diseño del motor de reglas: evaluación secuencial frente a paralela:**

- **Evaluación secuencial:** las reglas se evalúan en un orden definido y el procesamiento se detiene en el primer fallo. Este enfoque es eficiente cuando es probable que las primeras reglas capturen la mayoría de las infracciones (por ejemplo, comprobar si la cuenta está congelada antes de evaluar los límites de concentración). La evaluación secuencial reduce la latencia de las órdenes que fallan pronto, pero proporciona información de diagnóstico incompleta: el operador solo ve la primera infracción, no todas.
- **Evaluación paralela:** todas las reglas se evalúan simultáneamente y el sistema devuelve el conjunto completo de resultados. Este enfoque proporciona una salida de diagnóstico exhaustiva: el operador ve en una sola pasada todas las reglas que infringe la orden. La evaluación paralela es preferible en los flujos de asesoramiento en los que las órdenes se revisan antes de su envío y el equipo de cumplimiento se beneficia de ver el panorama completo. La contrapartida es un mayor coste computacional por orden, aunque para volúmenes típicos de órdenes de asesoramiento resulta despreciable.
- **Enfoque híbrido:** las reglas críticas (estado de la cuenta, lista de restringidos) se evalúan primero como una barrera de fallo rápido. Si la orden las supera, el resto de las reglas se evalúan en paralelo. Esto equilibra la latencia con la exhaustividad del diagnóstico.

**Puntos de interceptación de órdenes:**

- **Previo al encaminamiento:** la comprobación de cumplimiento se realiza antes de que la orden se transmita al custodio o al centro de ejecución. Es el punto de interceptación principal y detecta las infracciones antes de cualquier interacción con el mercado. En esta fase, la orden solo existe dentro de los sistemas de la firma.
- **Previo a la ejecución:** en las firmas con acceso directo al mercado o capacidades de ejecución algorítmica, puede realizarse una segunda comprobación de cumplimiento después del encaminamiento pero antes de liberar la orden para su ejecución. Esto detecta problemas que surgen de las condiciones de mercado entre el encaminamiento y la ejecución (por ejemplo, una posición que cambia rápidamente y ahora infringe un límite).
- **Posterior a la agregación, previo al encaminamiento:** en las operaciones por bloques, las comprobaciones de cumplimiento deben aplicarse tanto a nivel de cuenta individual (¿infringe esta cuenta su límite de concentración?) como a nivel del bloque agregado (¿supera el tamaño total del bloque el umbral del volumen medio diario del valor?).

**Bloqueos duros frente a bloqueos blandos:**

- Los **bloqueos duros** impiden que la orden continúe en cualquier circunstancia sin resolver antes la condición subyacente. La orden no puede ser objeto de override: debe modificarse, cancelarse o debe eliminarse la condición que la bloquea (por ejemplo, retirar un valor de la lista de restringidos, descongelar una cuenta). Los bloqueos duros se reservan para requisitos regulatorios y políticas de la firma en los que no se permite ninguna excepción: infracciones de la lista de restringidos, negociación en cuentas congeladas o suspendidas, superación de límites de posición regulatorios y negociación en valores sujetos a una retención legal.
- Los **bloqueos blandos** generan una advertencia que exige acuse de recibo y una justificación documentada antes de que la orden pueda continuar. Los bloqueos blandos son apropiados para directrices en las que el juicio profesional puede justificar una excepción: directrices internas de concentración (a diferencia de los límites regulatorios), coincidencias con la lista de vigilancia, desviaciones menores respecto de la asignación del modelo y operaciones que activan una alerta de asesoramiento (por ejemplo, acercarse a un límite sin superarlo). Todo override de un bloqueo blando debe registrarse con la identidad del autorizador, la marca de tiempo y la justificación declarada.

**Requisitos de latencia de las comprobaciones de cumplimiento:**

Las comprobaciones de cumplimiento previo a la negociación deben completarse en un plazo que no perjudique materialmente la calidad de ejecución. En las órdenes de renta variable y ETF, donde los precios de mercado se mueven, la latencia del cumplimiento afecta directamente al riesgo de precio de ejecución. Valores de referencia de latencia objetivo: una comprobación de cumplimiento de una sola orden debe completarse en menos de 100 milisegundos para flujos de negociación en tiempo real; las comprobaciones de cumplimiento por lotes para operaciones dirigidas por modelos (cientos o miles de órdenes) deben completarse en segundos, no en minutos. Los motores de reglas que requieren consultas a bases de datos en tiempo real (por ejemplo, comprobar una lista de restringidos almacenada en un sistema externo) deben usar estrategias de caché para cumplir los objetivos de latencia. Las estrategias de caché incluyen: cargar las listas de restringidos y los umbrales de concentración en memoria al arrancar el sistema, con actualización incremental ante eventos de cambio; precalcular las métricas de la cartera (ponderaciones por sector, exposiciones por emisor) y actualizarlas de forma incremental a medida que cambian las posiciones, en lugar de recalcularlas desde cero en cada comprobación de cumplimiento; y mantener instantáneas en memoria del estado de cumplimiento a nivel de cuenta que se actualicen tras cada operación en lugar de consultarse en la base de datos en cada comprobación.

**Prioridad y ordenación de las reglas:**

Las reglas deben organizarse por prioridad para garantizar que las comprobaciones más críticas se evalúen primero y que las interacciones entre reglas se gestionen correctamente. Un orden de prioridad típico es: (1) comprobaciones del estado de la cuenta (congelada, suspendida, cerrada), (2) cribado de la lista de restringidos, (3) límites de posición regulatorios, (4) reglas de cumplimiento regulatorio (wash sale, free-riding), (5) restricciones específicas del cliente, (6) límites de concentración a nivel de firma, (7) cumplimiento del modelo y de las directrices. Cuando varias reglas se activan sobre la misma orden, prevalece el resultado más restrictivo: un bloqueo duro de cualquier regla prevalece sobre los bloqueos blandos de las demás reglas.

### Listas de valores restringidos y de vigilancia
Las listas de valores restringidos y de vigilancia son herramientas centrales de cumplimiento que controlan la negociación en valores en los que la firma o su personal tienen conflictos, ventajas de información u obligaciones regulatorias.

**Lista de restringidos de la firma (derivada de MNPI):**

La lista de restringidos de la firma contiene valores sobre los que la firma o sus filiales poseen información material no pública (MNPI). En los bróker-dealers con filiales de banca de inversión, la lista de restringidos se rellena cuando la firma participa en un encargo de asesoramiento (fusiones y adquisiciones, aseguramiento de emisiones, reestructuraciones) que afecta a una sociedad cotizada. La negociación en valores de la lista de restringidos está prohibida en todas las cuentas de la firma: propias, de asesoramiento y personales. La lista de restringidos la mantiene el departamento de cumplimiento, normalmente con aportaciones del departamento jurídico y del grupo de barreras de información (Chinese walls). Las altas y bajas son sensibles al tiempo: un valor debe añadirse antes de que la MNPI se difunda dentro de la firma y solo puede retirarse una vez que la información se hace pública o finaliza el encargo.

**Lista de restringidos de negociación personal:**

Las personas con acceso —empleados con acceso a información no pública sobre operaciones de clientes, posiciones de cartera o recomendaciones de inversión— están sujetas a restricciones de negociación personal. La lista de restringidos de negociación personal puede incluir valores que la firma negocia activamente para clientes (para evitar el front-running), valores bajo cobertura activa de análisis y valores de OPV y ofertas limitadas (que requieren autorización previa conforme a la Regla 204A-1 de la SEC). Las restricciones de negociación personal funcionan con independencia de la lista de restringidos de la firma y pueden ser más o menos restrictivas según el rol del empleado.

**Valores restringidos específicos del cliente:**

Las cuentas de clientes individuales pueden tener sus propias listas de valores restringidos derivadas de limitaciones legales (condición de iniciado en una sociedad, sentencia de divorcio que prohíbe vender determinadas posiciones), obligaciones contractuales (acuerdos de lock-up) o preferencias del cliente (el cliente instruye a la firma para que no compre valores de una sociedad concreta). Estas restricciones se mantienen a nivel de cuenta y se comprueban durante el cumplimiento previo a la negociación de esa cuenta concreta.

**Propagación de restricciones por emisor (matriz/filiales):**

Cuando un valor se añade a la lista de restringidos, la restricción debe propagarse a los valores relacionados. Si la sociedad matriz está restringida, todas las filiales, sociedades afiliadas y entidades relacionadas también deberían estarlo. Esto exige mantener una jerarquía de emisores que mapee las relaciones societarias. La propagación debe abarcar: acciones ordinarias, acciones preferentes, valores convertibles, opciones, warrants, valores de renta fija y cualquier otro instrumento emitido por el emisor restringido o vinculado a él. No propagar las restricciones a todo el grupo societario es una laguna de cumplimiento habitual que los reguladores comprueban específicamente.

**Lista de vigilancia frente a lista de restringidos (acciones distintas):**

La lista de vigilancia contiene valores que están bajo vigilancia reforzada pero que no están sujetos a una prohibición absoluta de negociación. Los valores de la lista de vigilancia pueden negociarse, pero las operaciones generan alertas para revisión del cumplimiento. La lista de vigilancia se usa cuando la firma tiene motivos para monitorizar la negociación de un valor, pero la información o la situación no alcanza el nivel que exigiría una restricción completa; por ejemplo, cuando la firma está en conversaciones preliminares sobre un posible encargo, cuando circulan rumores sobre una sociedad que la firma cubre o cuando un empleado ha comunicado un posible conflicto. Las coincidencias con la lista de vigilancia producen bloqueos blandos; las coincidencias con la lista de restringidos producen bloqueos duros.

**Lista gris (nivel adicional de vigilancia):**

Algunas firmas mantienen una lista gris además de las listas de restringidos y de vigilancia. La lista gris se usa para valores en los que la firma puede recibir pronto MNPI pero aún no la ha recibido; por ejemplo, cuando hay una presentación comercial de banca de inversión en curso pero todavía no se ha firmado ninguna carta de encargo. Los valores de la lista gris no tienen restringida la negociación, pero todas las operaciones se marcan para revisión posterior a la negociación por parte del equipo de vigilancia de cumplimiento. La lista gris proporciona un mecanismo de alerta temprana y ayuda a establecer que la firma tenía procedimientos de vigilancia antes de recibir la MNPI, lo que puede ser importante para defenderse de acusaciones de uso de información privilegiada.

**Mantenimiento y actualización de las listas:**

Las listas de restringidos y de vigilancia deben actualizarse con prontitud a medida que cambian las circunstancias. Las listas obsoletas generan dos riesgos: (1) valores que deberían estar restringidos no lo están, lo que expone a la firma a responsabilidad por uso de información privilegiada, y (2) valores que deberían haberse retirado siguen restringidos, bloqueando innecesariamente negociación legítima. Las buenas prácticas incluyen: actualizaciones de las listas en tiempo real o diarias, alimentaciones automatizadas desde los sistemas de gestión de operaciones (para las restricciones derivadas de la banca de inversión), ciclos de revisión periódicos para confirmar que todas las entradas siguen siendo válidas, y pistas de auditoría que documenten cada alta, baja y modificación con el motivo y la persona que la autorizó.

### Límites de concentración
Los límites de concentración evitan una exposición excesiva a un único valor, emisor, sector o clase de activo. Estos límites sirven tanto a la gestión de riesgos como al cumplimiento regulatorio.

**Concentración a nivel de valor:**

El límite de concentración más habitual restringe el porcentaje máximo de una cartera que puede invertirse en un único valor. Los umbrales típicos van del 5% al 10% del valor de la cuenta para una única posición de renta variable. El sistema de cumplimiento debe calcular el valor de la posición posterior a la operación (posición actual más la orden propuesta) como porcentaje del valor total de la cuenta y compararlo con el límite. Para las órdenes de compra, la comprobación es directa: ¿hará que esta compra supere la posición el X% de la cartera? Para las órdenes de venta de otros valores, la comprobación debe considerar si la venta altera el denominador (el valor total de la cartera) de modo que las posiciones restantes superen ahora sus límites de concentración.

**Límites por sector e industria:**

Los límites por sector restringen la exposición agregada a un único sector GICS (por ejemplo, no más del 25% en Tecnología) o industria (por ejemplo, no más del 10% en Semiconductores). Implementar límites por sector exige mapear cada valor de la cartera a su clasificación de sector e industria, lo que a su vez requiere una base de datos fiable de maestros de valores con datos de clasificación actualizados. Las comprobaciones de límites por sector deben agregar todas las posiciones dentro del sector, incluida la operación propuesta, y comparar el total con el límite.

**Límites por clase de activo:**

Los límites por clase de activo restringen la exposición entre grandes categorías: renta variable, renta fija, alternativos, efectivo. Estos límites suelen derivarse de la declaración de política de inversión (IPS) y se expresan como rangos (por ejemplo, renta variable 40-70%, renta fija 20-50%, alternativos 0-15%, efectivo 1-5%). La comprobación de cumplimiento previo a la negociación verifica que la operación propuesta no lleve ninguna asignación de clase de activo fuera de su rango permitido.

**Límites por emisor:**

Los límites por emisor restringen la exposición total a un único emisor a través de todos los tipos de valores. Un cliente puede mantener acciones ordinarias, bonos corporativos y pagarés convertibles del mismo emisor: el límite por emisor agrega todas estas exposiciones. Esto es especialmente importante para la gestión del riesgo de crédito: si un emisor incumple, todos los valores se ven afectados independientemente de su tipo.

**Límites regulatorios (fondos registrados):**

La Ley de Sociedades de Inversión de 1940 (Investment Company Act of 1940) impone requisitos específicos de diversificación a las sociedades de inversión registradas (fondos de inversión). Un fondo diversificado debe cumplir el test 75-5-10: al menos el 75% de los activos del fondo debe estar diversificado de forma que no más del 5% de los activos totales se invierta en un único emisor y no se posea más del 10% de los valores con derecho a voto en circulación de un emisor. El 25% restante de los activos no está sujeto a estos límites. Son límites regulatorios duros que producen bloqueos duros.

**Agregación entre cuentas y unidades familiares:**

Algunos límites de concentración se aplican no solo a cuentas individuales, sino a través de cuentas relacionadas: una unidad familiar, un grupo familiar o todas las cuentas gestionadas con la misma estrategia. Los límites de concentración a nivel de unidad familiar exigen que el sistema de cumplimiento agregue las posiciones de todas las cuentas de la unidad familiar antes de evaluar el límite. Esto evita la situación en la que cada cuenta individual está dentro de los límites, pero la exposición total de la unidad familiar a un único valor o sector es excesiva. La agregación añade complejidad porque las cuentas pueden estar en distintos custodios, en distintos tipos de cuenta (sujeta a impuestos, IRA, fideicomiso) y con distintas políticas de inversión.

### Límites de posición y de exposición
Los límites de posición y de exposición controlan el tamaño absoluto y la exposición al riesgo de las posiciones, y complementan los límites de concentración basados en porcentajes.

**Tamaño máximo de posición:**

Límites absolutos sobre el número de acciones o el valor nocional de una posición en un único valor. Estos límites pueden fijarse a nivel de cuenta, de estrategia o de firma. Los límites de posición a nivel de firma evitan que las posiciones agregadas de la firma en un único valor lleguen a ser lo bastante grandes como para activar umbrales de reporting regulatorio (por ejemplo, la obligación de presentar los formularios 13D/13G al alcanzar el 5% de las acciones en circulación) o para crear preocupaciones de impacto de mercado y liquidez.

**Límites de exposición nocional:**

Para derivados e instrumentos apalancados, los límites de exposición nocional acotan la exposición económica total independientemente del desembolso de efectivo. Una cartera con 1 millón de dólares en activos que mantiene 5 millones de dólares de exposición nocional en futuros tiene un apalancamiento de 5x. Los límites de exposición nocional son esenciales para las estrategias que usan derivados, ya que una pequeña inversión de efectivo puede crear una exposición de mercado desproporcionada. El sistema de cumplimiento debe calcular la exposición nocional multiplicando el número de contratos por el multiplicador del contrato y por el precio del subyacente.

**Límites de posición en opciones (impuestos por los mercados):**

Los mercados de valores imponen límites de posición sobre las opciones cotizadas que acotan el número de contratos del mismo lado del mercado (todas las calls y puts vendidas, o todas las puts y calls vendidas) que cualquier persona o grupo de personas que actúen concertadamente pueden mantener o emitir. Los límites de posición varían según el valor subyacente en función del volumen de negociación y del capital flotante. La OCC (Options Clearing Corporation) publica los límites de posición vigentes. Superar los límites de posición impuestos por los mercados da lugar a actuaciones regulatorias y a una posible liquidación forzosa.

**Restricciones a las ventas en corto:**

La Regulación SHO regula las ventas en corto en Estados Unidos e impone varios requisitos previos a la negociación:
- **Requisito de localización (locate):** antes de ejecutar una venta en corto, el bróker-dealer debe tener motivos razonables para creer que el valor puede tomarse en préstamo y entregarse en la fecha de liquidación. Esta localización debe documentarse antes de enviar la orden de venta en corto.
- **Listas de difícil préstamo (hard-to-borrow):** los valores para los que es difícil obtener préstamos se mantienen en listas de difícil préstamo. Las ventas en corto de estos valores pueden exigir préstamos previos (tomar realmente las acciones en préstamo antes de ejecutar la venta) en lugar de una simple localización.
- **Valores umbral (threshold securities):** los valores con fallos de entrega significativos se incluyen en la lista de valores umbral. A las posiciones cortas en valores umbral se les aplican requisitos adicionales de cierre.
- **Regla alternativa de uptick (Regla 201):** cuando el precio de un valor cae un 10% o más respecto del cierre del día anterior, se activan restricciones de precio para las ventas en corto durante el resto del día y el día siguiente. Las ventas en corto solo pueden ejecutarse a un precio superior al mejor precio de compra nacional vigente (national best bid).

**Límites de apalancamiento:**

En las cuentas de margen, la Regulación T fija los requisitos de margen inicial (generalmente el 50% para valores de renta variable) y la Regla 4210 de FINRA fija los requisitos de margen de mantenimiento (generalmente el 25% para posiciones largas y el 30% para posiciones cortas). El sistema de cumplimiento previo a la negociación debe verificar que la operación propuesta no haga que la cuenta supere su capacidad de margen ni caiga por debajo de los requisitos de mantenimiento. En las cuentas de margen de cartera, el cálculo es más complejo y utiliza una metodología basada en riesgos.

### Reglas de cumplimiento regulatorio
Los sistemas de cumplimiento previo a la negociación deben aplicar reglas regulatorias específicas que rigen la conducta en la negociación.

**Detección de wash sales (ventana de 30 días):**

La Sección 1091 del Código de Rentas Internas (IRC) no permite deducir una pérdida fiscal si el contribuyente compra un valor "sustancialmente idéntico" en los 30 días anteriores o posteriores a la venta con pérdida (la ventana de 61 días). El sistema de cumplimiento previo a la negociación debería marcar las posibles wash sales: (1) comprobando si la cuenta vendió el mismo valor o uno sustancialmente idéntico con pérdida en los 30 días anteriores (la recompra activa la wash sale), y (2) comprobando si hay una compra pendiente o prevista del mismo valor en los 30 días posteriores a una venta con pérdida propuesta. Los valores sustancialmente idénticos incluyen las mismas acciones, las opciones sobre las mismas acciones y, según algunas interpretaciones, los ETF que replican el mismo índice. La detección de wash sales entre cuentas relacionadas (cónyuge, IRA) añade complejidad, ya que el IRS aplica las reglas de wash sale a través de las cuentas controladas por el mismo contribuyente.

**Prevención del free-riding (Regulación T):**

En una cuenta de efectivo (sin margen), un cliente no puede comprar un valor y venderlo antes de pagarlo íntegramente. Si un cliente compra un valor, la compra debe pagarse en la fecha de liquidación (T+1). Si el cliente vende el valor antes de pagarlo, esto constituye free-riding y la cuenta queda sujeta a un bloqueo de 90 días (todas las compras deben hacerse con fondos liquidados durante 90 días). El sistema de cumplimiento previo a la negociación debe hacer seguimiento de las compras no liquidadas e impedir las ventas de valores no pagados en cuentas de efectivo.

**Detección del patrón de day trader:**

La Regla 4210 de FINRA define a un patrón de day trader como un cliente que ejecuta cuatro o más day trades (compra y venta del mismo valor en el mismo día) en cinco días hábiles, siempre que el número de day trades represente más del 6% de la actividad total de negociación del cliente en ese periodo. Los patrones de day trader deben mantener al menos 25.000 dólares de patrimonio en su cuenta de margen. El sistema de cumplimiento previo a la negociación debería contar los day trades en la ventana móvil de cinco días y alertar o bloquear cuando se acerque el umbral.

**Restricciones al market timing en fondos de inversión:**

La negociación frecuente de participaciones de fondos de inversión (compras y reembolsos rápidos) puede perjudicar a los partícipes de largo plazo por dilución y mayores costes de transacción. La mayoría de los folletos de fondos de inversión incluyen políticas de market timing que restringen las operaciones de ida y vuelta dentro de periodos especificados (a menudo de 30 a 90 días). El sistema de cumplimiento previo a la negociación debería hacer seguimiento de las compras y reembolsos de fondos y marcar las operaciones que infrinjan la política de market timing declarada por el fondo. La Regla 22c-2 de la SEC exige que los fondos tengan acuerdos con intermediarios para compartir datos de transacciones de partícipes con fines de vigilancia del market timing.

**Prevención del uso de información privilegiada (Sección 16, Regla 144):**

La Sección 16 de la Ley del Mercado de Valores (Securities Exchange Act) exige que los iniciados corporativos (directivos, consejeros y beneficiarios efectivos del 10%) declaren sus transacciones y devuelvan los beneficios de operaciones de corto plazo (beneficios de compras y ventas dentro de una ventana de seis meses). La Regla 144 restringe la reventa de valores de control y valores restringidos, imponiendo requisitos de periodo de mantenimiento y limitaciones de volumen. Cuando la firma gestiona cuentas de iniciados corporativos, el sistema de cumplimiento previo a la negociación debe aplicar: (1) requisitos de autorización previa antes de cualquier operación con valores de la sociedad del iniciado, (2) restricciones de periodos de bloqueo (los iniciados normalmente no pueden negociar en el periodo previo al anuncio de resultados), (3) límites de volumen de la Regla 144 (las ventas en cualquier periodo de tres meses no pueden superar el mayor de entre el 1% de las acciones en circulación o el volumen medio semanal de negociación de las cuatro semanas anteriores), y (4) coordinación de la presentación del Formulario 4.

**Reglas de transacciones prohibidas de ERISA:**

En las cuentas sujetas a la Ley de Seguridad de la Jubilación de los Empleados (ERISA), están prohibidas determinadas transacciones entre el plan y las "partes interesadas" (fiduciarios, proveedores de servicios, empleadores, sindicatos). El sistema de cumplimiento previo a la negociación debe mantener una lista de partes interesadas por cada cuenta de plan ERISA y bloquear las transacciones que constituirían transacciones prohibidas; por ejemplo, comprar valores emitidos por el patrocinador del plan o sus filiales, o participar en acuerdos de préstamo o arrendamiento con partes interesadas. Existen exenciones al amparo de las Exenciones de Transacciones Prohibidas (PTE) emitidas por el Departamento de Trabajo, y el sistema debería ser configurable para reconocer las exenciones aplicables.

### Restricciones específicas del cliente
Más allá de las reglas de la firma y las regulatorias, las cuentas de clientes individuales pueden llevar restricciones específicas que el sistema de cumplimiento debe aplicar.

**Restricciones de la política de inversión:**

La declaración de política de inversión (IPS) de cada cuenta puede especificar exclusiones basadas en la industria (sin tabaco, sin armas de fuego, sin juego), la geografía (sin mercados emergentes, sin países concretos), el tipo de valor (sin derivados, sin productos estructurados, sin colocaciones privadas), la calidad (solo bonos con grado de inversión, sin calificaciones inferiores a BBB) u otros criterios. Estas restricciones se mapean a atributos de los valores y se aplican como bloqueos duros o blandos según la firmeza de la restricción. Las restricciones de la IPS deben codificarse en el sistema de cumplimiento al dar de alta la cuenta y actualizarse cuando se revise la IPS.

**Coordinación de la cosecha de pérdidas fiscales:**

Las cuentas que realizan activamente cosecha de pérdidas fiscales requieren coordinación de cumplimiento para evitar wash sales. Cuando una cuenta vende un valor con pérdida a efectos fiscales, el sistema de cumplimiento debe impedir la recompra del mismo valor, o de uno sustancialmente idéntico, dentro de la ventana de wash sale de 30 días, no solo en la misma cuenta sino en todas las cuentas del mismo contribuyente (incluidas las cuentas del cónyuge y las IRA). Esto exige una monitorización de wash sales entre cuentas con vinculación a nivel de unidad familiar.

**Valores legalmente restringidos:**

Las órdenes judiciales, las sentencias de divorcio, las disposiciones de fideicomisos y otros documentos legales pueden restringir la negociación de valores concretos o imponer condiciones a las transacciones. Ejemplos: una sentencia de divorcio que prohíbe vender bienes gananciales (incluidos valores) durante el procedimiento, una disposición de fideicomiso que exige la aprobación del fiduciario antes de vender posiciones concentradas, una congelación de activos ordenada por un tribunal a la espera de litigio, o restricciones impuestas por una orden de consentimiento regulatorio. Estas restricciones suelen introducirse manualmente por cumplimiento y codificarse como bloqueos duros.

**Cribados ESG/SRI:**

Los cribados ambientales, sociales y de gobernanza (ESG) y los criterios de inversión socialmente responsable (SRI) excluyen valores por factores no financieros. Los cribados habituales incluyen: exclusión de combustibles fósiles (sociedades que obtienen más de un porcentaje especificado de sus ingresos de la extracción de carbón, petróleo o gas), exclusión de armas (fabricantes de armas controvertidas, armas de fuego civiles), exclusión de tabaco y alcohol, exclusión de experimentación con animales y cribados de derechos humanos. Los cribados ESG exigen mapear los valores a proveedores de datos ESG (MSCI ESG, Sustainalytics, ISS ESG) y mantener datos de clasificación actualizados. Dado que las clasificaciones ESG pueden cambiar a medida que evolucionan las sociedades, los datos de cribado deben actualizarse periódicamente.

**Restricciones de negociación a nivel de cuenta:**

Determinadas condiciones a nivel de cuenta exigen restricciones de negociación: cuentas congeladas (a la espera de una actuación regulatoria, una investigación por actividad sospechosa o una disputa con el cliente), cuentas con documentación pendiente (documentación de apertura incompleta, IPS sin firmar, designación de beneficiario ausente), cuentas en liquidación de herencia (congelación de la negociación a la espera de la confirmación de la autoridad legal) y cuentas sujetas a embargo o retención (en las que pueden prohibirse las transacciones de salida). Estas marcas a nivel de cuenta producen bloqueos duros sobre toda la actividad de negociación o sobre tipos concretos de actividad.

### Flujo de trabajo de los overrides de cumplimiento
Los bloqueos blandos requieren un proceso de override estructurado que equilibre la eficiencia operativa con el rigor del cumplimiento.

**Proceso de revisión de bloqueos blandos:**

Cuando se activa un bloqueo blando, la orden queda en estado de revisión de cumplimiento pendiente. El sistema presenta al responsable de cumplimiento o al revisor autorizado: los detalles de la orden, la regla que activó el bloqueo, el estado actual de la métrica relevante (por ejemplo, "esta compra llevaría la asignación al sector Tecnología al 27%, superando la directriz del 25%") y cualquier contexto relevante (por ejemplo, la IPS de la cuenta permite sobreponderaciones tácticas de hasta el 5% con aprobación del asesor). El revisor evalúa si la operación está justificada a pesar del incumplimiento de la directriz y aprueba (override) o rechaza la orden.

**Niveles de autorización del override:**

No todos los overrides deben autorizarse en el mismo nivel. Una estructura de autorización por niveles ajusta la gravedad del override a la seniority del autorizador:
- **Nivel 1 (operador/asesor):** desviaciones menores de las directrices dentro de una tolerancia definida (por ejemplo, una concentración que supera la directriz en menos de 2 puntos porcentuales). El operador o asesor puede autorizarla por sí mismo con documentación.
- **Nivel 2 (responsable de cumplimiento):** desviaciones moderadas o coincidencias con la lista de vigilancia. Un responsable de cumplimiento debe revisarlas y aprobarlas.
- **Nivel 3 (director de cumplimiento o comité):** desviaciones significativas, overrides repetidos de la misma regla para la misma cuenta u overrides que implican un riesgo regulatorio elevado. Requiere la aprobación del CCO o del comité de cumplimiento.

**Requisitos de documentación del override:**

Todo override debe documentarse con: (1) los detalles de la orden, (2) la regla que se activó, (3) los detalles cuantitativos de la infracción (cuánto supera la métrica el umbral), (4) la identidad de la persona que solicita el override, (5) la identidad de la persona que autoriza el override, (6) la marca de tiempo de la autorización, (7) la justificación declarada del override, y (8) cualquier condición asociada a la aprobación (por ejemplo, "aprobado siempre que la sobreponderación se reduzca en 30 días"). Esta documentación debe conservarse como parte de los registros de cumplimiento de la firma y está sujeta a examen regulatorio.

**Procedimientos de escalado:**

Cuando un revisor tiene dudas sobre si aprobar un override, o cuando el override implica una situación especialmente delicada (por ejemplo, una operación que suscita posibles preocupaciones de uso de información privilegiada), el sistema debe ofrecer una vía de escalado clara. El escalado puede dirigir el override al CCO, al departamento jurídico o a un comité de cumplimiento. La vía de escalado y la resolución deben documentarse.

**Auditoría posterior al override:**

Cumplimiento debe auditar periódicamente la actividad de overrides para identificar patrones y problemas sistémicos. La auditoría debe examinar: el volumen total y la frecuencia de los overrides, los overrides por tipo de regla (qué reglas se anulan con más frecuencia), los overrides por cuenta o asesor (¿hay asesores concretos que activan y anulan sistemáticamente las mismas reglas?), si se cumplieron las condiciones asociadas a los overrides aprobados (por ejemplo, ¿se redujo realmente la sobreponderación en 30 días como se exigía?) y si algún override dio lugar a resultados adversos (perjuicio al cliente, problemas regulatorios).

**Análisis de patrones de overrides:**

Si una misma regla se anula con frecuencia, puede indicar que el umbral de la regla está mal calibrado (demasiado ajustado, generando excesivos falsos positivos), que un asesor o una estrategia concretos operan sistemáticamente fuera de la directriz (lo que exige ajustar la directriz o cambiar la estrategia), o que la regla ya no es apropiada dadas las condiciones de mercado o los requisitos regulatorios actuales. El análisis de patrones de overrides alimenta directamente el proceso de ajuste de reglas.

### Configuración y mantenimiento de las reglas
La eficacia del sistema de cumplimiento previo a la negociación depende de una gestión continua de las reglas: añadir reglas nuevas, modificar umbrales, retirar reglas obsoletas y garantizar que el conjunto de reglas refleje los requisitos regulatorios y las políticas de la firma vigentes.

**Alta y modificación de reglas:**

Pueden ser necesarias reglas nuevas cuando cambian las regulaciones, la firma entra en una nueva línea de negocio o cumplimiento identifica una laguna en el conjunto de reglas existente. El proceso de alta de reglas debería incluir: (1) definir la lógica de la regla (qué condición activa el bloqueo, qué tipo de bloqueo produce), (2) fijar el umbral o los valores de los parámetros, (3) determinar a qué cuentas o tipos de cuenta se aplica la regla, (4) probar la regla contra datos históricos de órdenes para evaluar su impacto (cuántas órdenes habría bloqueado), (5) obtener la aprobación del CCO o del comité de cumplimiento, (6) desplegar la regla en modo de solo monitorización antes de activar el bloqueo (modo sombra), y (7) activar la regla con el bloqueo habilitado una vez que el periodo sombra confirme el comportamiento esperado.

**Backtesting de reglas con órdenes históricas:**

Antes de activar una regla nueva o modificar un umbral, la regla debería someterse a backtesting contra una muestra representativa de órdenes históricas. El backtesting revela: la tasa de bloqueo esperada (porcentaje de órdenes que se bloquearían), la tasa de falsos positivos (órdenes que se bloquearían pero que en realidad son legítimas) y la tasa de falsos negativos (órdenes que deberían bloquearse pero no se detectan). Estos datos informan la calibración de los umbrales y ayudan al equipo de cumplimiento a anticipar el impacto operativo de la nueva regla.

**Análisis de falsos positivos:**

Una tasa alta de falsos positivos socava la credibilidad del sistema de cumplimiento y crea fricción operativa. Si los operadores y asesores anulan rutinariamente los bloqueos blandos porque los perciben como inválidos, pueden desarrollar "fatiga de alertas" y empezar a anular bloqueos sin la debida evaluación, incluidos bloqueos que sí son válidos. El equipo de cumplimiento debería hacer seguimiento de la tasa de overrides de cada regla e investigar las reglas con tasas de override superiores a un umbral definido (por ejemplo, reglas que se anulan más del 50% de las veces). La remediación puede incluir ajustar el umbral, refinar la lógica de la regla o reclasificar la regla de bloqueo blando a alerta de monitorización.

**Ajuste de reglas:**

El ajuste de reglas es el proceso continuo de modificar umbrales y parámetros para optimizar el equilibrio entre detectar infracciones reales y minimizar los bloqueos falsos. El ajuste debe basarse en datos: el equipo de cumplimiento analiza las tasas de bloqueo, las tasas de override y los resultados de las operaciones anuladas para determinar si los umbrales están bien calibrados. Las decisiones de ajuste deben documentarse y ser aprobadas por el CCO.

**Control de versiones de las reglas:**

El conjunto de reglas de cumplimiento debería estar sujeto a control de versiones, de forma similar al código de software. Cada cambio de regla (alta, modificación, ajuste de umbral o retirada) debe registrarse con la fecha de entrada en vigor, la persona que realizó el cambio, la aprobación y el motivo. El control de versiones permite al equipo de cumplimiento reconstruir el conjunto de reglas vigente en cualquier fecha histórica, algo esencial para los exámenes e investigaciones regulatorios que exigen demostrar qué controles había en vigor en el momento de una operación concreta.

**Gestión de cambios regulatorios:**

Cuando cambian las regulaciones, el equipo de cumplimiento debe evaluar el impacto en el conjunto de reglas de cumplimiento previo a la negociación e implementar las modificaciones necesarias. Esto exige monitorizar la evolución regulatoria (comunicados de la SEC, avisos regulatorios de FINRA, cambios en las reglas de los mercados), analizar el impacto en las reglas existentes, modificar o añadir reglas según sea necesario, hacer backtesting de las reglas modificadas y desplegar los cambios antes de la fecha de entrada en vigor regulatoria. Un calendario de gestión de cambios regulatorios debería hacer seguimiento de las próximas fechas de entrada en vigor y del estado de las modificaciones de reglas.

## Ejemplos resueltos

Hay tres ejemplos resueltos en [references/examples.md](references/examples.md): cárgalos para un escenario de principio a fin: (1) diseñar un motor de reglas de cumplimiento previo a la negociación para un RIA multicustodio, (2) implementar la gestión de la lista de restringidos para un bróker-dealer con filiales de banca de inversión, (3) configurar límites de concentración a nivel de unidad familiar en torno a una posición concentrada heredada.

## Errores frecuentes
- Implementar solo límites de concentración a nivel de cuenta sin agregación a nivel de unidad familiar, lo que permite que se acumule una exposición excesiva de la unidad familiar entre cuentas relacionadas
- No propagar las entradas de la lista de restringidos a todo el grupo societario (matriz, filiales, afiliadas), dejando lagunas que los reguladores comprueban específicamente
- Configurar todas las infracciones de cumplimiento como bloqueos duros, creando un bloqueo operativo; la distinción entre bloqueos duros y blandos es esencial para equilibrar el cumplimiento con la eficiencia de la negociación
- No hacer seguimiento ni analizar los patrones de overrides, pasando por alto problemas sistémicos como umbrales mal calibrados o asesores que eluden rutinariamente las directrices
- Desplegar reglas nuevas directamente en producción sin backtesting ni pruebas en modo sombra, lo que provoca bloqueos inesperados que alteran las operaciones de negociación
- Mantener listas de restringidos o de vigilancia obsoletas: los valores que deberían haberse retirado siguen ahí bloqueando operaciones legítimas, mientras que se pasan por alto valores que deberían haberse añadido
- Ignorar la latencia de las comprobaciones de cumplimiento, permitiendo que una evaluación lenta de las reglas degrade la calidad de ejecución de las órdenes sensibles al tiempo
- Aplicar los mismos límites de concentración a todos los tamaños de cuenta sin considerar que las cuentas pequeñas requieren umbrales distintos por las limitaciones de tamaño de posición
- No coordinar la detección de wash sales entre las cuentas de una unidad familiar, socavando los programas de cosecha de pérdidas fiscales
- No aplicar control de versiones a las reglas de cumplimiento, lo que imposibilita reconstruir el conjunto de reglas vigente en el momento de una operación histórica durante los exámenes regulatorios
- Tratar el cumplimiento previo a la negociación como una implantación puntual en lugar de un proceso continuo que requiere backtesting, ajuste y gestión de cambios regulatorios de forma regular
- Permitir overrides de reglas de cumplimiento sin documentación estructurada, creando riesgo de examen cuando los reguladores solicitan los registros de justificación de los overrides
- Comprobar los límites de concentración solo en las órdenes de compra sin considerar que las órdenes de venta de otras posiciones pueden alterar el denominador (el valor total de la cartera) y llevar las posiciones restantes por encima de sus umbrales porcentuales
- Depender de un único proveedor de datos ESG sin validación periódica, lo que da lugar a resultados de cribado obsoletos o incoherentes a medida que cambian las clasificaciones de las sociedades con el tiempo
- No distinguir entre límites de posición regulatorios (que deben ser bloqueos duros) y directrices internas de riesgo (que pueden ser bloqueos blandos), aplicando tipos de bloqueo inadecuados que generan una rigidez innecesaria o un control insuficiente

## Referencias cruzadas
- **Ciclo de vida de las órdenes** (order-lifecycle, skill incluida en esta biblioteca; originalmente en el plugin trading-operations): el cumplimiento previo a la negociación es una etapa crítica del ciclo de vida de la orden, que intercepta las órdenes entre su generación y su encaminamiento; la skill del ciclo de vida de las órdenes ofrece el contexto más amplio de dónde encajan las comprobaciones de cumplimiento en el flujo de negociación
- **post-trade-compliance** (plugin post-trade-compliance del catálogo original, no incluida en esta biblioteca): la monitorización del cumplimiento posterior a la negociación detecta infracciones que no se captaron antes de la negociación, incluidas las derivadas de movimientos de mercado posteriores a la ejecución; juntas, el cumplimiento previo y posterior a la negociación forman un marco completo de vigilancia del cumplimiento
- **order-management-advisor** (plugin order-management-advisor del catálogo original, no incluida en esta biblioteca): el OMS ejecuta el flujo de trabajo de comprobación de cumplimiento, gestiona los estados de bloqueo duro y blando y registra la documentación de overrides como parte de la pista de auditoría de la operación
- **investment-suitability** (plugin investment-suitability del catálogo original, no incluida en esta biblioteca): el análisis de idoneidad y de mejor interés se solapa con el cumplimiento previo a la negociación en el punto de evaluar si una operación es apropiada para el perfil de riesgo, los objetivos de inversión y la situación financiera del cliente
- **Conflictos de interés** (conflicts-of-interest, skill incluida en esta biblioteca; originalmente en el plugin compliance): la gestión de la lista de restringidos y las restricciones de negociación personal son controles directos de conflictos de interés; la skill de conflictos de interés abarca el marco más amplio para identificar y mitigar conflictos
- **Política de inversión** (investment-policy, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): las restricciones de la IPS (rangos de clases de activo, mínimos de calidad, listas de exclusión) se codifican como reglas de cumplimiento previo a la negociación; los cambios en la IPS exigen actualizaciones correspondientes en la configuración de las reglas de cumplimiento
- **portfolio-management-systems** (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca): el PMS genera las propuestas de operaciones que alimentan el motor de cumplimiento previo a la negociación; los resultados de las comprobaciones de cumplimiento vuelven al PMS para informar a los gestores de carteras de las órdenes bloqueadas o marcadas
- **Libros y registros** (books-and-records, skill incluida en esta biblioteca; originalmente en el plugin compliance): la documentación de overrides, los resultados de las comprobaciones de cumplimiento y los registros de cambios de reglas forman parte de los libros y registros de la firma sujetos a los requisitos de conservación de la SEC y FINRA
- **Liquidación y compensación** (settlement-clearing, skill incluida en esta biblioteca; originalmente en el plugin trading-operations): los plazos de liquidación afectan a la detección del free-riding y a las comprobaciones de disponibilidad de efectivo; el ciclo de liquidación T+1 determina la ventana dentro de la cual el cumplimiento previo a la negociación debe validar que los fondos o los valores estarán disponibles

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
