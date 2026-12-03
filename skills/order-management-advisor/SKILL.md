---
name: order-management-advisor
description: "Gestiona el ciclo de vida de las operaciones del asesor desde la entrada de la orden hasta la liquidación, abarcando la negociación por bloques, la asignación, el cumplimiento previo a la negociación, el encaminamiento a custodios y la corrección de errores. Úsala cuando el usuario pregunte por el diseño de un OMS para un RIA, la ejecución de cambios en carteras modelo en muchas cuentas, la estructuración de operaciones por bloques con asignación equitativa, la configuración de reglas de cumplimiento previo a la negociación o de listas de restricción, el encaminamiento de órdenes a múltiples custodios, el tratamiento de errores o correcciones de operaciones, la gestión del efectivo en los flujos de trabajo de negociación, o la evaluación de plataformas OMS. Actívala también cuando los usuarios mencionen 'block trade', 'trade allocation', 'order management system', 'iRebal', 'Orion Trading', 'Tamarac Trading', 'best execution', 'trade error', 'mutual fund vs ETF orders' o 'audit trail'."
---

# Gestión de órdenes — Asesor

## Conceptos fundamentales

### El sistema de gestión de órdenes (OMS) en el contexto del asesoramiento
El sistema de gestión de órdenes es el puente operativo entre las decisiones de inversión y la ejecución de las operaciones. En un despacho de asesoramiento, el OMS recibe las instrucciones de negociación generadas por el sistema de gestión de carteras (PMS), las valida contra las reglas de cumplimiento, las agrega en órdenes bloque cuando procede, las encamina a los custodios o brókeres para su ejecución y las sigue a lo largo de la liquidación.

Las plataformas OMS de asesoramiento difieren materialmente de las plataformas OMS institucionales. Un OMS de asesoramiento está optimizado para la negociación basada en modelos en muchas cuentas pequeñas: un único cambio de modelo puede generar cientos o miles de operaciones individuales a nivel de cuenta que deben agregarse, someterse a comprobaciones de cumplimiento y encaminarse de forma eficiente. Un OMS institucional, en cambio, está diseñado para órdenes grandes con estrategias de ejecución complejas, como la negociación algorítmica, el acceso a dark pools y la división de órdenes entre múltiples centros.

Las funciones centrales de un OMS en un contexto de asesoramiento incluyen:

- **Creación de órdenes:** traducir las propuestas de negociación generadas por el PMS en órdenes ejecutables, incluidos la identificación del valor, el cálculo de la cantidad y la selección del tipo de orden.
- **Validación:** verificar que cada orden satisface las reglas de cumplimiento previo a la negociación antes de su envío.
- **Agregación:** combinar las órdenes de cuentas individuales para el mismo valor en órdenes bloque, a fin de lograr una mejor ejecución y menores costes.
- **Encaminamiento:** transmitir las órdenes al custodio o bróker adecuado según el mapeo cuenta-custodio y las reglas de encaminamiento.
- **Gestión de la ejecución:** monitorizar el estado de la orden, gestionar las ejecuciones parciales y administrar las modificaciones o cancelaciones de órdenes.
- **Asignación:** distribuir los resultados de la ejecución del bloque entre las cuentas individuales a precios y cantidades justos y equitativos.
- **Confirmación y seguimiento de la liquidación:** recibir las confirmaciones de ejecución, generar las confirmaciones a nivel de cliente y hacer seguimiento del estado de liquidación hasta T+1 (para renta variable desde mayo de 2024).

El OMS se sitúa entre el PMS (que genera las operaciones) y el custodio (que las ejecuta y las liquida). Los datos fluyen en ambos sentidos: el PMS envía las propuestas de negociación al OMS, y el OMS devuelve los resultados de ejecución al PMS para las actualizaciones de la contabilidad de cartera.

Entre las plataformas OMS de asesoramiento habituales figuran Orion Trading (integrada con Orion Portfolio Solutions), Tamarac Trading (parte del ecosistema de Envestnet), Schwab iRebal (ahora parte de Schwab Advisor Services, ampliamente utilizada por los RIA que custodian en Schwab) y las herramientas de negociación de Fidelity (disponibles para los asesores de la plataforma Fidelity Institutional). Muchas de estas plataformas combinan funcionalidad de OMS y de rebalanceo, difuminando la frontera entre PMS y OMS.

### Tipos de orden y vigencia temporal
Los tipos de orden estándar (mercado, limitada, stop, stop-limit) y las instrucciones de vigencia temporal (day, GTC, IOC, FOK) conservan sus significados habituales; a continuación se exponen las consideraciones específicas del asesoramiento. Dos notas operativas: los custodios suelen limitar la duración de las órdenes GTC a 60 o 90 días naturales, y el FOK rara vez se utiliza en la negociación de asesoramiento, salvo en órdenes bloque en las que las ejecuciones parciales crearían complicaciones de asignación.

**Órdenes sensibles al NAV (fondos de inversión):**

- **Market-on-close (MOC):** para renta variable y ETF, una orden destinada a ejecutarse al precio de cierre. Se utiliza cuando el asesor quiere replicar un índice de referencia que emplea precios de cierre.
- **Limit-on-close (LOC):** una orden destinada a ejecutarse al cierre, pero solo si el precio de cierre es igual o mejor que un límite especificado.
- **Precio forward de los fondos de inversión:** las órdenes de fondos de inversión no se ejecutan a un precio de mercado durante la jornada de negociación. Conforme a la Regla 22c-1 de la SEC, las participaciones de los fondos de inversión se valoran al siguiente valor liquidativo (NAV) calculado después de recibirse la orden. Las órdenes cursadas antes del corte de valoración del fondo (habitualmente las 16:00, hora del Este) reciben el NAV de ese día. Las órdenes cursadas después del corte reciben el NAV del siguiente día hábil. Esto significa que las órdenes de fondos de inversión son intrínsecamente órdenes a mercado: el asesor no puede especificar un precio.
- **Tipos de orden de fondos de inversión:** suscripción, reembolso y traspaso (vender participaciones de un fondo y comprar participaciones de otro dentro de la misma familia de fondos, lo que puede desencadenar o no un hecho imponible según el tipo de cuenta).

**Tratamiento de órdenes de ETF frente a fondos de inversión:** los ETF se negocian intradía en bolsas, igual que las acciones, y admiten todos los tipos de orden estándar (mercado, limitada, stop, stop-limit) y las instrucciones de vigencia temporal. Los fondos de inversión se negocian una vez al día a NAV y solo admiten órdenes de suscripción, reembolso y traspaso. Esta distinción tiene implicaciones significativas para la negociación por bloques: los bloques de ETF pueden ejecutarse con control de precio durante el horario de mercado, mientras que los bloques de fondos de inversión liquidan al mismo NAV independientemente de cuándo se curse la orden (siempre que sea antes del corte).

### Negociación por bloques y asignación
La negociación por bloques es la práctica de agregar órdenes del mismo valor de múltiples cuentas de clientes en una única orden bloque. Así se logra una mejor ejecución gracias a un mayor tamaño de orden (que puede acceder a mejores precios o reducir los costes de transacción por acción) y una mayor eficiencia operativa (una orden en lugar de cientos).

**Marco regulatorio:**

La negociación por bloques por parte de los asesores de inversión se rige por las cartas de no objeción (no-action letters) de la SEC (en particular, la carta de no objeción de SMC Capital, Inc. de 1995) y por la guía de FINRA. La SEC ha permitido la negociación por bloques por parte de los asesores siempre que:

- El asesor disponga de una política de asignación escrita establecida antes de ejecutar la operación.
- Todas las cuentas participantes reciban un trato justo y equitativo.
- Ninguna cuenta resulte sistemáticamente favorecida o perjudicada por la metodología de asignación.
- La asignación se determine antes de cursar la orden bloque (asignación previa a la negociación), y no después de conocerse los resultados (lo que permitiría el cherry-picking).

**Métodos de asignación equitativa:**

- **Asignación a prorrata:** cada cuenta recibe una parte de la ejecución proporcional al tamaño de su orden respecto del total de la orden bloque. Por ejemplo, si la cuenta A pidió 1.000 acciones y la cuenta B pidió 500 acciones en un bloque de 1.500 acciones, la cuenta A recibe el 66,7 % y la cuenta B el 33,3 % de cada ejecución. Es el método más común y ampliamente aceptado.
- **Asignación a precio medio:** todas las cuentas del bloque reciben el mismo precio medio de ejecución. Si el bloque se ejecuta en varios tramos a precios distintos, se calcula el precio medio y se aplica a cada cuenta. Así se garantiza la equidad de precio cuando la ejecución se produce en múltiples tramos.
- **Rotación:** las cuentas rotan la prioridad para recibir asignaciones de las operaciones por bloques. La cuenta A puede recibir prioridad en la primera operación por bloques, la cuenta B en la segunda, y así sucesivamente. Este método es apropiado cuando los tamaños mínimos de lote impiden una asignación perfectamente a prorrata.

**Ejecuciones parciales:** cuando una orden bloque solo se ejecuta parcialmente, la metodología de asignación debe aplicarse a la ejecución parcial. Con la asignación a prorrata, cada cuenta recibe su parte proporcional de la ejecución parcial, redondeada a acciones enteras. Los ajustes por redondeo deben seguir un procedimiento documentado y coherente (por ejemplo, las cuentas con mayores fracciones de acción redondean al alza primero, o la prioridad de redondeo rota). La parte no ejecutada restante puede arrastrarse como una nueva orden o cancelarse, según la política de negociación del asesor.

**Requisitos de documentación:**

- **Previa a la negociación:** la metodología de asignación debe documentarse antes de cursar la orden bloque. El OMS debe registrar la asignación prevista para cada cuenta del bloque.
- **Posterior a la negociación:** debe registrarse la asignación real a cada cuenta, incluidos el precio de ejecución, la cantidad asignada y los ajustes por redondeo. Si la asignación real se desvía de la metodología previa a la negociación (lo que debería ser poco frecuente), debe documentarse el motivo y obtener la aprobación de cumplimiento.

### Cumplimiento previo a la negociación
El cumplimiento previo a la negociación es la comprobación automatizada (y en ocasiones manual) de las órdenes propuestas contra un conjunto de reglas y restricciones antes de enviarlas a ejecución. Es un punto de control crítico del flujo de trabajo de negociación: detectar las infracciones antes de la ejecución evita correcciones costosas, perjuicios al cliente y exposición regulatoria.

**Comprobaciones habituales de cumplimiento previo a la negociación:**

- **Cribado de listas de restricción y de vigilancia:** las órdenes se criban contra la lista de restricción de la firma (valores que no pueden negociarse por poseer información material no pública u otras restricciones regulatorias) y la lista de vigilancia (valores bajo vigilancia reforzada). Las infracciones de la lista de restricción producen bloqueos duros; las coincidencias con la lista de vigilancia pueden producir bloqueos blandos que exigen revisión de cumplimiento.
- **Límites de concentración:** reglas que impiden una exposición excesiva a un único valor, sector o clase de activo. Por ejemplo: no más del 5 % de una cuenta en una única posición de renta variable, no más del 25 % en un único sector, no más del 10 % en bonos de alto rendimiento. Estos límites pueden fijarse a nivel de firma, de modelo o de cuenta individual.
- **Restricciones específicas del cliente:** limitaciones propias de cada cuenta, como exclusiones ESG (nada de empresas de combustibles fósiles, tabaco ni armas de fuego), listas de no compra, restricciones sobre posiciones heredadas (el cliente no quiere vender acciones heredadas de un valor concreto) y cribados de inversión religiosos o éticos.
- **Cumplimiento de la política de inversión:** las órdenes se verifican contra la declaración de política de inversión (IPS) de cada cuenta. La IPS puede especificar clases de activos admisibles, mínimos de calidad (por ejemplo, solo bonos con grado de inversión), restricciones de vencimiento, requisitos de liquidez o tipos de inversión prohibidos.
- **Límites regulatorios:** para las sociedades de inversión registradas (fondos de inversión), las reglas de diversificación de la Ley de Sociedades de Inversión de 1940 imponen límites de concentración (no más del 5 % de los activos en un único emisor para el 75 % del fondo, no más del 25 % en una única industria).

**Bloqueos duros frente a bloqueos blandos:**

- Los **bloqueos duros** impiden por completo el envío de la orden. La orden no puede continuar hasta que se resuelva la condición subyacente o se modifique la orden. Ejemplos: negociar un valor de la lista de restricción, superar un límite regulatorio de concentración, negociar en una cuenta congelada o suspendida.
- Los **bloqueos blandos** generan una advertencia que exige acuse de recibo y justificación documentada antes de que la orden pueda continuar. Ejemplos: superar una directriz interna de concentración, negociar un valor de la lista de vigilancia, una desviación menor respecto de la asignación del modelo. Las anulaciones (overrides) de bloqueos blandos deben registrarse con la identidad de la persona que autoriza la anulación, la marca temporal y la justificación declarada.

**Expectativas regulatorias:** el cumplimiento previo a la negociación no es una mera buena práctica: es una expectativa regulatoria. La Regla 3110 de FINRA (supervisión) exige que las firmas establezcan sistemas de supervisión razonablemente diseñados para prevenir infracciones. Las comprobaciones automatizadas de cumplimiento previo a la negociación son un componente clave de ese sistema de supervisión. El personal de examen de la SEC evalúa sistemáticamente el alcance, la eficacia y la documentación de los procesos de cumplimiento previo a la negociación. Las lagunas en el cumplimiento previo a la negociación —como no cribar contra las listas de restricción o no hacer cumplir las restricciones de la IPS— son hallazgos de examen habituales.

### Flujo de trabajo de negociación: de la decisión a la liquidación
El ciclo de vida completo de la operación en una firma de asesoramiento recorre una secuencia definida de etapas, cada una con responsables específicos, interacciones de sistema y requisitos de tratamiento de excepciones.

**Etapa 1 — Decisión de inversión:** el comité de inversiones, el gestor de carteras o el asesor individual decide realizar una operación. Puede tratarse de un cambio en la cartera modelo (sustituir un valor por otro en todas las cuentas asignadas al modelo), un rebalanceo (devolver las cuentas desviadas a sus pesos objetivo) o una operación puntual (una transacción específica de un cliente, como obtener efectivo para un reembolso).

**Etapa 2 — Generación de operaciones en el PMS:** el sistema de gestión de carteras traduce la decisión de inversión en propuestas de negociación a nivel de cuenta. Para un cambio de modelo, el PMS identifica todas las cuentas asignadas al modelo afectado, calcula la operación necesaria para cada cuenta a partir de las posiciones actuales y los pesos objetivo, y genera una lista de operaciones. Para un rebalanceo, el PMS aplica umbrales de desviación y pesos objetivo para generar las operaciones que devuelven cada cuenta a su alineación.

**Etapa 3 — Comprobación de cumplimiento previo a la negociación:** las operaciones generadas se criban contra el motor de reglas de cumplimiento. Los bloqueos duros se señalan para su resolución. Los bloqueos blandos se señalan para revisión. Las operaciones que superan todas las comprobaciones se marcan como conformes y aptas para ejecución.

**Etapa 4 — Revisión y aprobación del asesor:** según el flujo de trabajo de la firma, un asesor o gestor de carteras revisa la lista de operaciones antes de su envío. Algunas firmas exigen aprobación explícita de todas las operaciones; otras aprueban automáticamente las operaciones derivadas del modelo y solo exigen aprobación manual para las excepciones. El paso de revisión aporta un punto de control humano para detectar errores que el cumplimiento automatizado puede pasar por alto (por ejemplo, una operación técnicamente conforme pero inapropiada dadas las circunstancias de una conversación con el cliente esa misma mañana).

**Etapa 5 — Encaminamiento de la orden al custodio o bróker:** las órdenes aprobadas se transmiten al custodio o bróker ejecutor. El OMS aplica reglas de encaminamiento basadas en el mapeo cuenta-custodio (cada cuenta se custodia en un custodio concreto), el tipo de orden (algunos custodios admiten ciertos tipos de orden que otros no) y cualquier preferencia de la firma sobre centros de ejecución. Las órdenes pueden transmitirse electrónicamente mediante el protocolo FIX, mediante API del custodio o, en algunos casos, introducirse manualmente en la plataforma de negociación del custodio.

**Etapa 6 — Ejecución:** el custodio o bróker ejecuta la orden en una bolsa, a través de una mesa de ejecución interna o mediante un bróker tercero. La ejecución puede producirse en un único tramo o en varias ejecuciones parciales a lo largo del tiempo.

**Etapa 7 — Notificación de ejecución:** el custodio transmite las confirmaciones de ejecución de vuelta al OMS. Los datos de la ejecución incluyen el precio de ejecución, la cantidad ejecutada, la hora de ejecución y el centro de ejecución.

**Etapa 8 — Asignación (para bloques):** en las órdenes bloque, el OMS asigna los resultados de la ejecución a las cuentas individuales según la metodología de asignación previa a la negociación. Cada cuenta recibe su parte de la ejecución al precio medio de ejecución.

**Etapa 9 — Generación de confirmaciones:** el OMS genera confirmaciones de operación para cada cuenta de cliente que reflejan los detalles de la ejecución asignados. Las confirmaciones se entregan a los clientes conforme a los requisitos de la Regla 10b-10 de la SEC.

**Etapa 10 — Liquidación:** se intercambian valores y efectivo entre las contrapartes. Desde el 28 de mayo de 2024, el ciclo de liquidación estándar de la renta variable estadounidense es T+1 (un día hábil después de la fecha de operación). Los fondos de inversión generalmente también liquidan a T+1, aunque ciertos tipos de fondo pueden tener ciclos de liquidación diferentes. Los valores de deuda pública liquidan a T+1. Las opciones cotizadas ya liquidaban a T+1 antes del cambio de ciclo de la renta variable de 2024 y siguen haciéndolo.

**Seguimiento de estado:** el OMS mantiene el estado en tiempo real de cada orden: pendiente (a la espera de la comprobación de cumplimiento), aprobada (cumplimiento superado, a la espera de envío), enviada (remitida al custodio), parcialmente ejecutada, ejecutada, asignada, confirmada y liquidada. Los estados de excepción incluyen rechazada (por el custodio o por cumplimiento), cancelada y error.

**Tratamiento de excepciones:** las órdenes rechazadas exigen investigación; entre los motivos habituales figuran fondos insuficientes, un identificador de valor inválido o un error del sistema del custodio. Las ejecuciones parciales exigen decidir si se deja abierta la orden restante, se cancela o se reenvía. Las operaciones anuladas por la bolsa (busted trades: operaciones canceladas por la bolsa después de su ejecución, normalmente por precios erróneos) exigen revertir la asignación y notificarlo al cliente.

### Integración con custodios y encaminamiento de órdenes
Las firmas de asesoramiento encaminan las órdenes a los custodios para su ejecución. La integración entre el OMS y los sistemas de los custodios es un vínculo operativo crítico.

**Protocolo FIX (Financial Information eXchange):** FIX es el protocolo estándar del sector para el encaminamiento electrónico de órdenes, la notificación de ejecuciones y la mensajería de asignación de operaciones. Las conexiones FIX proporcionan envío de órdenes y notificación de ejecuciones automatizados y en tiempo real. La mayoría de los custodios institucionales y brókeres ejecutores admiten conectividad FIX. Los mensajes FIX siguen un formato definido de etiqueta-valor que incluye el tipo de orden, la cantidad, el precio, la vigencia temporal, el identificador de cuenta y otros parámetros de la operación.

**API propias de los custodios:** algunos custodios ofrecen API propias además de FIX o en lugar de él. Estas API pueden aportar funcionalidad más allá del encaminamiento básico de órdenes, como consultas de datos de cuentas, informes de posiciones y consultas de saldos de efectivo. Schwab, Fidelity y Pershing ofrecen cada uno API propias para sus plataformas de asesoramiento.

**Entrada manual:** como alternativa de reserva, las órdenes pueden introducirse manualmente en la plataforma de negociación del custodio (web o de escritorio). La entrada manual es propensa a errores, lenta y no escala, pero puede ser necesaria para custodios que no admiten integración electrónica, para tipos de orden no admitidos por la interfaz electrónica o durante interrupciones del sistema.

**Entornos multi-custodio:** muchas firmas de asesoramiento custodian los activos de los clientes en varios custodios (por ejemplo, Schwab para algunos clientes, Fidelity para otros y Pershing para otros). El OMS debe mantener un mapeo cuenta-custodio y encaminar cada orden al custodio correcto. Una única operación por bloques puede tener que dividirse en subbloques específicos por custodio, cada uno encaminado al custodio correspondiente. El motor de asignación debe entonces conciliar las ejecuciones entre custodios.

**Centros de ejecución:** las órdenes encaminadas a un custodio pueden ejecutarse a través de varios centros:

- **Mesa de ejecución interna del custodio:** muchos custodios ejecutan internamente las órdenes de renta variable, ya sea como principal o como agente.
- **Bróker tercero:** el custodio puede encaminar órdenes a brókeres ejecutores externos para acceder a determinados conjuntos de liquidez o algoritmos de ejecución.
- **Bolsa directa:** las órdenes pueden encaminarse directamente a una bolsa (NYSE, NASDAQ, CBOE).

**Mejor ejecución:** las firmas de asesoramiento tienen una obligación fiduciaria de procurar la mejor ejecución en las operaciones de los clientes. Esto no significa necesariamente obtener el precio más bajo posible en cada operación, sino considerar la totalidad de los factores de calidad de ejecución, incluidos la mejora de precio, la velocidad de ejecución, la certeza de ejecución y el coste total. En un entorno multi-custodio, las revisiones de mejor ejecución deben evaluar la calidad de ejecución en todos los custodios. Las firmas deben realizar revisiones periódicas de mejor ejecución (normalmente trimestrales o anuales) que comparen las métricas de calidad de ejecución entre custodios, analicen las estadísticas de mejora de precio, evalúen el impacto de las prácticas de tratamiento de órdenes propias de cada custodio y documenten los hallazgos y las acciones correctoras adoptadas.

### Negociación basada en modelos
La negociación basada en modelos es el proceso sistemático de generar y ejecutar operaciones a partir de cambios en las carteras modelo. Es el paradigma de negociación dominante en las firmas de asesoramiento que utilizan gestión de carteras basada en modelos.

**Flujo de trabajo de un cambio de modelo:**

1. **Actualización del modelo:** el comité de inversiones aprueba un cambio en la cartera modelo; por ejemplo, aumentar el peso objetivo de la renta variable internacional del 15 % al 20 % y reducir el de grandes capitalizaciones nacionales del 45 % al 40 %.
2. **Recálculo de la desviación:** el PMS recalcula la desviación de cada cuenta asignada al modelo, incorporando los nuevos pesos objetivo.
3. **Generación de propuestas de negociación:** el PMS genera propuestas de negociación a nivel de cuenta. Para cada cuenta, el sistema calcula los valores y las cantidades concretos necesarios para implementar el cambio de modelo, considerando las posiciones actuales, los saldos de efectivo, los lotes fiscales y cualquier restricción específica de la cuenta.
4. **Agregación en bloques:** el OMS agrega las operaciones de las cuentas individuales en bloques por valor. Todas las órdenes de venta del valor A en todas las cuentas se convierten en un bloque de venta; todas las órdenes de compra del valor B se convierten en un bloque de compra.
5. **Comprobación de cumplimiento:** los bloques agregados y las operaciones subyacentes a nivel de cuenta se criban contra las reglas de cumplimiento previo a la negociación.
6. **Ejecución:** los bloques se encaminan a los custodios y se ejecutan.
7. **Asignación:** los resultados de la ejecución se asignan de vuelta a las cuentas individuales.

**Consideraciones de escala:** un único cambio de modelo puede generar cientos o miles de operaciones individuales por cuenta. Una firma con 2.000 cuentas en un mismo modelo que implemente un intercambio de dos valores genera hasta 4.000 operaciones individuales (una venta y una compra por cuenta). El OMS debe gestionar este volumen de forma eficiente, con comprobación de cumplimiento, agregación en bloques y asignación automatizadas.

**Gestión del impacto en el mercado:** cuando un cambio de modelo exige comprar o vender una cantidad significativa de un valor en muchas cuentas, la orden agregada puede ser lo bastante grande como para mover el mercado. La gestión del impacto en el mercado exige considerar:

- **Tamaño de la orden en relación con el volumen medio diario (ADV):** las órdenes que superan el 10-20 % del ADV pueden experimentar un impacto significativo en el mercado. La mesa de negociación puede optar por ejecutar el bloque a lo largo de varios días.
- **Momento de la ejecución:** evitar ejecutar en la apertura o el cierre del mercado, cuando la volatilidad suele ser mayor. Utilizar algoritmos de ejecución VWAP (precio medio ponderado por volumen) o TWAP (precio medio ponderado por tiempo) para repartir la orden en el tiempo.
- **Filtración de información:** si el cambio de modelo llega a conocimiento del mercado antes de completarse la ejecución, otros participantes pueden negociar por delante. Minimizar el tiempo entre la decisión de inversión y la finalización de la ejecución reduce este riesgo.

### Gestión del efectivo en la negociación
La gestión del efectivo dentro del flujo de trabajo de negociación garantiza que las cuentas de los clientes mantengan niveles de efectivo adecuados para cumplir sus obligaciones y sus objetivos de inversión.

**Funciones centrales de gestión del efectivo:**

- **Asignación de efectivo objetivo:** cada cuenta tiene un porcentaje de efectivo objetivo (por ejemplo, el 2 % del valor de la cuenta). El OMS monitoriza los niveles reales de efectivo frente a los objetivos y señala las desviaciones.
- **Inversión de nuevas entradas de efectivo:** cuando un cliente ingresa efectivo nuevo, el OMS puede generar automáticamente operaciones para invertir ese efectivo según la asignación del modelo de la cuenta. Esta funcionalidad se denomina a veces «invertir efectivo».
- **Obtención de efectivo para reembolsos:** cuando un cliente solicita un reembolso, el OMS genera operaciones para vender valores y obtener el efectivo necesario. Las órdenes de venta deben considerar la selección de lotes fiscales (vender primero los lotes fiscalmente más eficientes), mantener proporcionalmente la asignación objetivo de la cuenta y cualquier preferencia específica del cliente.
- **Gestión de dividendos y distribuciones:** el efectivo recibido de dividendos y distribuciones de ganancias de capital se acumula en las cuentas. El OMS puede configurarse para reinvertir automáticamente esos importes cuando superan un umbral, o para mantenerlos como efectivo.

**Alertas de umbral de efectivo:** el OMS debe señalar las cuentas cuyo nivel de efectivo esté fuera de los rangos aceptables:

- **Exceso de efectivo:** efectivo significativamente por encima de la asignación objetivo, lo que indica activos no invertidos que pueden lastrar la rentabilidad.
- **Efectivo insuficiente:** efectivo por debajo del mínimo necesario para cubrir reembolsos pendientes, comisiones o requisitos de margen.

**Prioridad de obtención de efectivo:** al vender valores para obtener efectivo, la firma debe definir una metodología de prioridad:

- **Liquidación fiscalmente eficiente:** vender primero los lotes con mayor base de coste (minimizando las ganancias de capital), vender pérdidas cuando las haya (generando oportunidades de cosecha de pérdidas fiscales) y considerar el periodo de tenencia a corto frente a largo plazo.
- **Reducción proporcional:** vender en todas las posiciones proporcionalmente para mantener la asignación objetivo mientras se obtiene efectivo.
- **Selección de valores concretos:** vender valores concretos identificados por el asesor (por ejemplo, una posición sobreponderada o un valor que se está retirando del modelo).

**Barrido sistemático de efectivo frente a gestión manual del efectivo:** algunos custodios barren automáticamente el exceso de efectivo hacia fondos del mercado monetario o programas de depósito bancario. El OMS debe tener en cuenta el momento y los umbrales del barrido al calcular el efectivo invertible. La gestión manual del efectivo da al asesor más control, pero exige una monitorización más frecuente.

**Flujos de efectivo pendientes:** el OMS debe tener en cuenta los eventos de efectivo futuros conocidos al generar operaciones. Los reembolsos programados, los ingresos previstos, los cargos de comisiones pendientes y los pagos de dividendos anticipados deben incorporarse a las proyecciones de efectivo, de modo que no se generen operaciones que dejen a la cuenta sin efectivo suficiente.

### Tratamiento de errores y correcciones de operaciones
Los errores de operación son una realidad operativa en los despachos de asesoramiento. La capacidad de la firma para detectar, corregir y documentar errores es una medida de su integridad operativa.

**Errores de operación habituales:**

- **Valor equivocado:** la orden se cursó con el ticker equivocado (por ejemplo, comprar AAPL en lugar de APLE).
- **Cantidad equivocada:** la orden especificó un número de acciones incorrecto (por ejemplo, comprar 10.000 acciones en lugar de 1.000).
- **Cuenta equivocada:** la operación se ejecutó en la cuenta de cliente equivocada.
- **Lado equivocado:** una orden de compra se introdujo como venta, o viceversa.
- **Orden duplicada:** la misma orden se envió y se ejecutó dos veces.

**Cronología de identificación de errores:**

- **Detección el mismo día:** los errores detectados antes de la liquidación a menudo pueden corregirse mediante la funcionalidad de cancelar/corregir o con operaciones compensatorias. Las correcciones del mismo día son menos costosas y complejas.
- **Detección posterior a la liquidación:** los errores descubiertos después de la liquidación (T+1 o posterior) exigen operaciones compensatorias y pueden implicar la cuenta de errores de la firma.

**Proceso de corrección de errores:**

1. **Identificación y documentación:** se identifica y documenta el error, incluidos la naturaleza del error, las cuentas afectadas, el impacto financiero y la persona responsable.
2. **Cancelar/corregir:** si el error se detecta antes de la liquidación, la firma puede cancelar la operación errónea y reenviar la orden correcta. Los custodios tienen procedimientos y plazos específicos para las solicitudes de cancelar/corregir.
3. **Operaciones compensatorias:** si el error ya se ha liquidado, la firma ejecuta operaciones correctoras para situar la cuenta del cliente en la posición en la que estaría si el error no se hubiera producido.
4. **Cuenta de errores:** las firmas mantienen una cuenta de errores propia para absorber las consecuencias financieras de los errores de operación. Si corregir un error genera una pérdida, esta se imputa a la cuenta de errores (la firma asume el coste). Si corregir un error genera una ganancia, esta suele permanecer en la cuenta del cliente (el cliente se beneficia de la corrección).
5. **Notificación al cliente:** deben notificarse los clientes cuyas cuentas se vieron afectadas por el error. La notificación debe explicar qué ocurrió, qué acción correctora se adoptó y confirmar que el cliente ha quedado indemne.

**Requisitos regulatorios:**

- Para los bróker-dealers, la Regla 4530 de FINRA exige notificar determinados eventos, incluidos los errores de operación que superan umbrales definidos o que tienen un impacto financiero significativo.
- La documentación y la corrección de errores deben conservarse como parte de los libros y registros de la firma conforme a las Reglas 17a-3 y 17a-4 de la SEC (para BD) y a la Regla 204-2 (para IA).

**Prevención de errores:** el OMS puede implantar controles para reducir la frecuencia de errores:

- **Validación del valor:** verificar que el identificador del valor (CUSIP, ticker, ISIN) coincide con el valor previsto antes de enviar la orden.
- **Comprobaciones de razonabilidad de la cantidad:** señalar las órdenes cuya cantidad difiere significativamente del tamaño de operación habitual de la cuenta o de sus posiciones totales.
- **Detección de órdenes duplicadas:** señalar las órdenes que coinciden con una orden enviada recientemente para la misma cuenta y el mismo valor.
- **Verificación del lado:** exigir confirmación cuando se introduce una orden de venta de un valor que la cuenta no posee actualmente, o cuando una orden de compra aumenta una posición más allá de un umbral razonable.

**Seguimiento de la tasa de errores:** las firmas deben hacer seguimiento de la tasa de errores (errores por volumen de operaciones) como métrica de riesgo operacional. El aumento de la tasa de errores puede indicar problemas de sistemas, carencias de formación o problemas de dotación de personal. Los datos de la tasa de errores deben reportarse periódicamente a la dirección y a cumplimiento.

### Pista de auditoría y conservación de registros
Toda operación en un despacho de asesoramiento debe estar respaldada por una pista de auditoría completa y accesible. La pista de auditoría permite el examen regulatorio, la supervisión interna, la resolución de disputas con clientes y el análisis operativo.

**Componentes de una pista de auditoría de operaciones completa:**

- **Registro de inicio:** quién inició la operación (decisión del comité de inversiones, cambio de modelo, solicitud del asesor, instrucción del cliente), cuándo se inició y con qué justificación.
- **Registro de aprobación:** quién aprobó la operación para su ejecución, la marca temporal de la aprobación y cualquier condición asociada.
- **Registro de la comprobación de cumplimiento:** los resultados del cribado de cumplimiento previo a la negociación, incluidas todas las reglas comprobadas, los resultados de apto/no apto y cualquier anulación de bloqueo blando (con la identidad del autorizador y su justificación).
- **Detalles de la orden:** valor, cantidad, tipo de orden, vigencia temporal, instrucciones de precio e instrucciones especiales de tratamiento.
- **Registro de encaminamiento:** qué custodio o bróker recibió la orden, el método de transmisión (FIX, API, manual) y la marca temporal.
- **Detalles de ejecución:** precio de ejecución, cantidad ejecutada, centro de ejecución, marca temporal de la ejecución y cualquier información de ejecución parcial.
- **Registro de asignación:** en las operaciones por bloques, la asignación a cada cuenta, incluidas la cantidad, el precio y cualquier ajuste por redondeo.
- **Registro de confirmación:** detalles de la confirmación de operación a nivel de cliente y marca temporal de la entrega.
- **Registro de liquidación:** fecha de liquidación, estado de liquidación y cualquier fallo o excepción.

**Reglas 17a-3/17a-4 de la SEC (conservación de registros de bróker-dealers):** para las firmas con doble registro o los asesores que operan a través de un bróker-dealer, la Regla 17a-3 exige crear boletos de orden para cada transacción, y la Regla 17a-4 exige conservar los registros de órdenes durante un mínimo de seis años (los dos primeros años en un lugar de fácil acceso). Los boletos de orden deben incluir los términos de la orden, la hora de entrada, la hora de ejecución, el precio y la identidad de la persona asociada que aceptó y ejecutó la orden.

**Regla 204-2 de la SEC (conservación de registros de asesores de inversión):** para los asesores de inversión registrados ante la SEC, la Regla 204-2 exige conservar memorandos de cada orden dada para la compra o venta de cualquier valor. Estos registros deben conservarse durante cinco años desde el final del ejercicio fiscal en el que se realizó el último asiento.

**Registro de Auditoría Consolidado (CAT):** el Registro de Auditoría Consolidado, que sustituyó al Order Audit Trail System (OATS) de FINRA, exige a los bróker-dealers notificar información detallada sobre órdenes y ejecuciones a un repositorio central. El CAT sigue todo el ciclo de vida de una orden, desde su recepción hasta su encaminamiento, ejecución, modificación y cancelación. Aunque las obligaciones de reporte al CAT recaen principalmente en los bróker-dealers, las firmas de asesoramiento que encaminan órdenes a través de BD afiliados o que tienen doble registro deben comprender los datos del CAT que fluyen de su actividad de negociación.

**Periodos de conservación:** los registros de órdenes, los registros de ejecución y los registros de asignación deben conservarse un mínimo de seis años para los bróker-dealers (Regla 17a-4) o cinco años para los asesores de inversión (Regla 204-2). La mejor práctica es aplicar el periodo más largo (seis años) a todos los registros, independientemente del tipo de registro.

**Documentación de la revisión supervisora:** la Regla 3110 de FINRA exige una revisión supervisora documentada de la actividad de negociación. El supervisor debe revisar los blotters de operaciones, los informes de excepciones y los registros de asignación. La revisión debe documentarse con la identidad del revisor, la fecha de la revisión, el alcance de la revisión y los hallazgos o las acciones adoptadas. Los registros de la revisión supervisora están a su vez sujetos al calendario de conservación de la firma.

## Ejemplos resueltos

Consulta [references/examples.md](references/examples.md) para ver tres ejemplos resueltos de extremo a extremo: un cambio de modelo en 800 cuentas con encaminamiento multi-custodio y restricciones, un error de operación por valor equivocado descubierto después de la liquidación, y una revisión de mejor ejecución multi-custodio. Cárgalo cuando el usuario necesite un recorrido completo de un escenario.

## Errores frecuentes
- No establecer ni documentar una metodología de asignación previa a la negociación para las operaciones por bloques — asignar una vez conocidos los resultados de la ejecución crea la apariencia de cherry-picking aunque la asignación sea justa
- Utilizar la asignación a prorrata sin un procedimiento de redondeo documentado, lo que lleva a un trato inconsistente de las fracciones de acción entre cuentas
- Confiar únicamente en los bloqueos duros para el cumplimiento previo a la negociación sin implantar bloqueos blandos y documentación de anulaciones para las restricciones basadas en el juicio
- Dar por supuesto que las órdenes de fondos de inversión y las de ETF pueden tratarse de forma idéntica en el OMS — los fondos de inversión se negocian una vez al día a NAV con precio forward, mientras que los ETF se negocian intradía en bolsas
- Ejecutar grandes cambios de modelo como una única orden a mercado en lugar de usar algoritmos de ejecución (VWAP, TWAP) para gestionar el impacto en el mercado, especialmente en posiciones que representan un porcentaje significativo del volumen medio diario
- No tener en cuenta los flujos de efectivo pendientes (reembolsos programados, ingresos previstos, comisiones pendientes) al generar operaciones, lo que deja cuentas con efectivo insuficiente tras la liquidación de las operaciones
- No mantener una cuenta de errores separada para absorber el impacto financiero de los errores de operación, lo que genera ambigüedad sobre si el coste lo asume el cliente o la firma
- Introducir órdenes manuales en el custodio cuando el OMS está disponible, eludiendo las comprobaciones de cumplimiento previo a la negociación y la generación de la pista de auditoría
- Tratar la mejor ejecución como una evaluación puntual en lugar de una obligación continua que exige revisión y documentación periódicas
- No documentar la justificación de excluir cuentas concretas de una operación de modelo — los reguladores pueden cuestionar si la exclusión estaba justificada o si representa un trato preferente
- Ignorar el paso de selección de lotes fiscales en las órdenes bloque de venta, permitiendo que el custodio aplique su método por defecto (a menudo FIFO) en lugar del método fiscalmente eficiente especificado en la IPS del cliente
- No probar el motor de reglas de cumplimiento del OMS cuando se añaden nuevas restricciones — una regla configurada que no se dispara correctamente genera una falsa confianza

## Referencias cruzadas
- **sistemas de gestión de carteras (PMS)** (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca): el PMS genera las propuestas de negociación que llegan al OMS para su comprobación de cumplimiento, agregación y ejecución. La integración PMS-OMS es la interfaz de datos más crítica del flujo de trabajo de negociación del asesoramiento.
- **Facturación de comisiones de asesoramiento** (skill `fee-billing`, de esta biblioteca): la actividad de negociación afecta directamente a los cálculos de facturación. Las cuentas con comisión global (wrap fee) incluyen los costes de negociación en la comisión de asesoramiento, mientras que las cuentas basadas en transacciones soportan comisiones separadas. El OMS debe hacer seguimiento del número y del coste de las operaciones para la conciliación de la facturación.
- **Prácticas de venta** (skill `sales-practices`, de esta biblioteca): la supervisión de la actividad de negociación es un requisito central de FINRA conforme a la Regla 3110. La pista de auditoría del OMS aporta los datos que revisan los supervisores al cumplir sus obligaciones de supervisión.
- **Libros y registros** (skill `books-and-records`, de esta biblioteca): los registros de operaciones generados por el OMS —boletos de orden, registros de ejecución, registros de asignación, confirmaciones— están sujetos a los requisitos de conservación de las Reglas 17a-3/17a-4 y de la Regla 204-2 de la SEC.
- **Regulation Best Interest (Reg BI) de la SEC** (skill `reg-bi`, de esta biblioteca): las recomendaciones de operaciones deben satisfacer la obligación de cuidado y la obligación de conflictos de interés de la Reg BI. Las comprobaciones de cumplimiento previo a la negociación del OMS pueden hacer cumplir las restricciones de idoneidad y de interés superior en el punto de entrada de la orden.
- **Conflictos de interés** (skill `conflicts-of-interest`, de esta biblioteca): la equidad en la asignación de bloques es una cuestión de gestión de conflictos. Los asesores deben demostrar que ninguna cuenta resulta sistemáticamente favorecida o perjudicada por la metodología de asignación, especialmente cuando las cuentas tienen estructuras de comisiones diferentes.
- **Idoneidad de las inversiones** (skill `investment-suitability`, de esta biblioteca): las comprobaciones de cumplimiento previo a la negociación hacen cumplir las restricciones de idoneidad, incluidos los límites de concentración, la alineación con la tolerancia al riesgo y el cumplimiento de la política de inversión a nivel de cuenta, antes de enviar las órdenes.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
