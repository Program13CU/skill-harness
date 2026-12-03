---
name: corporate-actions
description: "Tramita y gestiona las acciones societarias desde el anuncio hasta la liquidación. Úsala al tratar dividendos ('dividends'), splits de acciones ('stock splits'), contrasplits ('reverse splits'), fusiones ('mergers') o escisiones ('spin-offs'), al gestionar elecciones voluntarias de ofertas públicas de adquisición ('tender offers'), ofertas de derechos ('rights offerings') u ofertas de canje ('exchange offers'), al calcular los derechos por la fecha de registro ('record date') y la fecha ex ('ex-date') bajo liquidación T+1, al recopilar y enviar elecciones a DTC o a los custodios, al tratar acciones fraccionarias ('fractional shares') y el prorrateo ('proration') en eventos de reorganización, al ajustar la base de coste ('cost basis') y los lotes fiscales ('tax lots') tras los eventos, al conciliar los derechos esperados frente a los cobros reales, o al investigar acciones societarias omitidas o tramitadas incorrectamente."
---

# Acciones societarias

## Conceptos básicos

### 1. Tipos de acciones societarias

Las acciones societarias son eventos iniciados por una empresa que afectan a sus valores. Se dividen en cuatro grandes categorías según el nivel de participación de los accionistas que exigen.

**Acciones obligatorias.** Se producen automáticamente para todos los titulares registrados y no requieren elección alguna. El titular recibe el derecho sin realizar ninguna acción.
- Dividendos en efectivo (ordinarios, especiales, a cuenta, complementarios)
- Dividendos en acciones (acciones liberadas distribuidas a prorrata)
- Splits de acciones (los splits directos aumentan el número de acciones y reducen el precio proporcionalmente)
- Contrasplits de acciones (reducen el número de acciones y aumentan el precio proporcionalmente)
- Fusiones con términos fijos (contraprestación solo en efectivo o en acciones con una relación fija)
- Escisiones (acciones de la nueva entidad distribuidas a los titulares de la empresa matriz)
- Cambios de nombre y de símbolo (el CUSIP/ISIN puede cambiar)

**Obligatorias con opción.** La acción se producirá en cualquier caso, pero el titular puede elegir entre varias alternativas. Si no se realiza ninguna elección, se aplica una opción predeterminada.
- Elección de dividendo en acciones o en efectivo (el titular elige acciones o efectivo; lo predeterminado suele ser efectivo)
- Elección de la contraprestación de la fusión (efectivo, acciones o mixta; sujeta a prorrateo si hay sobresuscripción)

**Acciones voluntarias.** El titular puede elegir si participa. La no participación implica que el titular conserva su posición existente sin cambios.
- Ofertas públicas de adquisición (OPA) (el emisor o un tercero ofrece comprar acciones a un precio especificado)
- Ofertas de derechos (los titulares existentes reciben derechos para comprar acciones nuevas con descuento)
- Ofertas de canje (los titulares pueden canjear valores existentes por valores diferentes)
- Solicitudes de consentimiento (se pide a los titulares que consientan cambios en las cláusulas o los términos de los bonos)
- OPAs por subasta holandesa (los titulares especifican el precio dentro de un rango)
- OPAs de lotes impares (los titulares pequeños pueden acudir a la oferta en condiciones favorables)

**Eventos solo informativos.** Sin impacto financiero directo en las posiciones, pero requieren seguimiento y comunicación.
- Notificaciones de juntas anuales y extraordinarias
- Solicitudes de voto por poder
- Cambios en las calificaciones crediticias
- Presentaciones regulatorias (por ejemplo, presentaciones del emisor ante la SEC que afectan al valor)

### 2. Ciclo de vida de las acciones societarias

Toda acción societaria sigue una secuencia desde el anuncio hasta la liquidación final. La exactitud del procesamiento depende de una ejecución disciplinada en cada etapa.

**Anuncio.** El emisor o su agente anuncia la acción societaria. Los datos se difunden a través de DTCC (mediante su familia de productos de Corporate Actions, incluido GCA — Global Corporate Actions), proveedores de datos de mercado (Bloomberg, Refinitiv, ICE Data Services) y presentaciones ante las bolsas (SEC EDGAR para los emisores estadounidenses). Las distintas fuentes de proveedores pueden comunicar detalles o fechas diferentes, lo que exige una depuración y un cotejo cruzado.

**Depuración y validación de datos.** El equipo de operaciones o el sistema automatizado recibe el anuncio en bruto y valida los campos clave: tipo de evento, identificadores del valor (CUSIP, ISIN, SEDOL), fecha de registro, fecha ex, fecha de pago/efectiva, términos (relación, precio, contraprestación), opciones de elección y plazos, y elección predeterminada. Las discrepancias entre fuentes de proveedores deben resolverse antes de dar de alta el evento en los sistemas internos. Se establece una jerarquía de «fuente autorizada» (por ejemplo, DTCC como fuente principal para los eventos estadounidenses, después Bloomberg y después Refinitiv).

**Configuración en los sistemas.** El evento validado se introduce en el sistema de tramitación de acciones societarias. Esto incluye asignar el evento a las cuentas afectadas, calcular los derechos preliminares y marcar las cuentas que requieren notificación al cliente (para eventos voluntarios u obligatorios con opción).

**Notificación al cliente.** En los eventos voluntarios y en los obligatorios con opción, debe notificarse a los clientes (o a sus asesores) con antelación suficiente para que tomen decisiones informadas. La notificación incluye la descripción del evento, las opciones disponibles, la elección predeterminada, el plazo de elección y cualquier análisis relevante (por ejemplo, la comparación económica entre el precio de la OPA y el precio de mercado).

**Recogida y envío de elecciones.** En los eventos voluntarios, las elecciones se recogen de los clientes, se validan contra sus posiciones, se agregan y se envían a DTC (mediante los sistemas PTOP o ATOP) o al custodio antes del plazo de elección. Las elecciones tardías pueden ser rechazadas o estar sujetas a penalización.

**Cálculo de los derechos.** En la fecha de registro, el sistema determina qué cuentas mantienen el valor afectado y calcula los derechos en función del tamaño de la posición y de los términos del evento (relación, tasa, precio). Para las acciones fraccionarias, el sistema aplica la política de acciones fraccionarias del emisor (efectivo sustitutivo, redondeo al alza o redondeo a la baja).

**Liquidación y pago.** En la fecha de pago o efectiva, se liquidan los derechos: se abona el efectivo, se entregan las acciones nuevas, se retiran las acciones antiguas o se ajustan las posiciones. El depositario (DTC para los valores estadounidenses) tramita los derechos globales y los asigna a los participantes (custodios/casas de bolsa), que a su vez los asignan a las cuentas de los titulares efectivos.

**Conciliación posterior a la liquidación.** Los cobros reales del depositario o del agente se concilian frente a los derechos esperados. Las discrepancias (pagos cortos, entregas en exceso, asignaciones faltantes) se investigan y se resuelven mediante procesos de reclamación.

### 3. Mecánica de la fecha de registro y la fecha ex

La relación entre la fecha de registro, la fecha ex y el ciclo de liquidación es fundamental para tramitar correctamente los derechos.

**Fecha de registro.** La fecha en la que el emisor (a través de su agente de transferencias) determina los titulares registrados que tienen derecho a la acción societaria. Solo los titulares cuyos nombres figuran en el registro de accionistas al cierre de la jornada de la fecha de registro reciben el derecho.

**Fecha ex.** La fecha a partir de la cual (inclusive) el valor cotiza sin el derecho. Bajo el ciclo de liquidación T+1 de Estados Unidos (vigente desde mayo de 2024), la fecha ex de los dividendos ordinarios coincide con la fecha de registro: una operación ejecutada en la fecha de registro se liquida el siguiente día hábil, de modo que el comprador no es titular registrado en la fecha de registro y no recibe el derecho. (Bajo el ciclo anterior T+2, la fecha ex era un día hábil antes de la fecha de registro.) Verifica la convención en los mercados no estadounidenses, que siguen sus propios ciclos de liquidación.

**Con dividendo frente a sin dividendo.** Un valor que cotiza «con dividendo» (antes de la fecha ex) da derecho al comprador a recibir el próximo dividendo. Un valor que cotiza «sin dividendo» (en la fecha ex o después) no lo da. En la fecha ex, el precio de mercado suele caer aproximadamente en el importe del dividendo o en el valor del derecho.

**Pagarés de deuda («due bills»).** Cuando se ejecuta una operación entre la fecha ex y la fecha de registro en circunstancias en las que la liquidación normal daría lugar a que la parte equivocada recibiera el derecho, puede emitirse un pagaré de deuda («due bill»). El pagaré de deuda obliga al vendedor a transmitir el derecho al comprador. Los pagarés de deuda son más frecuentes en eventos de reorganización complejos y cuando cambian los ciclos de liquidación.

**Variaciones internacionales.** Las convenciones de fecha ex difieren según el mercado. Algunos mercados fijan la fecha ex dos días hábiles antes de la fecha de registro (bajo liquidación T+2). Las acciones societarias transfronterizas exigen conocer la convención de cada mercado.

### 4. Tramitación de dividendos

Los dividendos son la acción societaria más frecuente y requieren una tramitación sistemática a lo largo de las fechas de declaración, registro, ex y pago.

**Ciclo de vida del dividendo en efectivo.**
- Fecha de declaración: el consejo declara el importe del dividendo, la fecha de registro y la fecha de pago
- Fecha ex: el valor empieza a cotizar sin derecho al dividendo
- Fecha de registro: se fija el registro de accionistas; los titulares registrados tienen derecho
- Fecha de pago: el efectivo del dividendo se distribuye a los titulares con derecho

**Aplicación de la tasa de dividendo.** El derecho se calcula así: acciones mantenidas en la fecha de registro multiplicadas por la tasa de dividendo por acción. En el caso de los ADR (American Depositary Receipts), el dividendo se declara en la divisa extranjera y se convierte a USD, menos las comisiones del depositario de ADR y las retenciones fiscales extranjeras.

**Dividendos en acciones.** En lugar de efectivo, se distribuyen acciones adicionales. Un dividendo en acciones del 5% significa 5 acciones nuevas por cada 100 mantenidas. Surgen acciones fraccionarias cuando la posición no es divisible de forma exacta. La política del emisor determina si las acciones fraccionarias se pagan en efectivo sustitutivo, se redondean o se acumulan.

**Dividendos especiales y extraordinarios.** Dividendos puntuales o irregulares declarados al margen del calendario ordinario de dividendos. Pueden indicar ingresos inusuales, ventas de activos o devolución de capital. Exigen una clasificación cuidadosa a efectos de reporte fiscal (renta ordinaria frente a devolución de capital).

**Devolución de capital (ROC).** Una distribución clasificada como devolución de capital no es renta imponible en el periodo en que se recibe, sino que reduce la base de coste del titular. Cuando la base de coste llega a cero, la ROC adicional se trata como plusvalía. La clasificación correcta exige la notificación de reclasificación de fin de año del emisor, que puede no estar disponible hasta enero o febrero del año siguiente. Puede que haya que revisar las estimaciones preliminares.

**Dividendos cualificados frente a no cualificados.** La legislación fiscal estadounidense distingue entre dividendos cualificados (tributados a los tipos de las plusvalías) y no cualificados (tipos de la renta ordinaria). La cualificación depende de que el emisor sea una sociedad estadounidense o una sociedad extranjera cualificada, y del requisito de periodo de tenencia (mantenido más de 60 días dentro del periodo de 121 días que rodea la fecha ex). Esta distinción afecta al reporte fiscal en el Formulario 1099-DIV.

**Retención fiscal extranjera.** Los dividendos de emisores extranjeros pueden estar sujetos a retención fiscal por el país de origen. Los tipos de los convenios fiscales pueden reducir el tipo de retención estándar. La retención se reporta en el Formulario 1099-DIV y puede dar derecho a una deducción por impuestos extranjeros en la declaración del cliente. Los titulares de ADR afrontan una capa adicional de complejidad, ya que el banco depositario gestiona la retención y no siempre aplica el tipo óptimo del convenio.

**Reinversión de dividendos (DRIP).** Los clientes inscritos en planes de reinversión de dividendos ven cómo sus dividendos en efectivo se utilizan automáticamente para comprar acciones adicionales. La tramitación del DRIP exige: calcular el importe de reinversión (neto de comisiones), determinar el precio de reinversión (a menudo el precio de cierre de la fecha de pago, a veces con descuento), comprar acciones enteras y fraccionarias, y crear nuevos lotes fiscales con la fecha y el precio de la reinversión como fecha de adquisición y base de coste.

**Comisiones de los ADR.** Los bancos depositarios de ADR cobran comisiones periódicas (normalmente de 0.01 a 0.05 USD por acción al año) que a menudo se deducen de los pagos de dividendos. Estas comisiones deben seguirse por separado del dividendo bruto para un reporte fiscal exacto.

### 5. Eventos de reorganización

Las reorganizaciones alteran la estructura fundamental del valor: el número de acciones, la identidad del emisor o el tipo de valor.

**Splits de acciones.** Un split directo aumenta el número de acciones en circulación y reduce proporcionalmente el precio por acción. Un split 2 por 1 duplica el número de acciones y divide el precio por la mitad. La tramitación exige:
- Multiplicar la posición de cada cuenta por la relación del split
- Dividir la base de coste por acción por la relación del split (la base de coste total no cambia)
- Actualizar las órdenes pendientes y los precios límite
- Tratar las acciones fraccionarias según la política del emisor
- Ajustar los contratos de opciones (precios de ejercicio y multiplicadores del contrato)

**Contrasplits de acciones.** Un contrasplit reduce el número de acciones y aumenta el precio por acción (por ejemplo, un contrasplit 1 por 10 convierte 1.000 acciones en 100 acciones a 10 veces el precio). Los contrasplits generan con frecuencia acciones fraccionarias, que normalmente se abonan en efectivo. Este abono en efectivo genera un evento imponible por la parte fraccionaria.

**Fusiones y adquisiciones.** Cuando la Sociedad A adquiere la Sociedad B, los titulares de la Sociedad B reciben una contraprestación que puede ser:
- Todo en efectivo: se elimina la posición en la Sociedad B y se abona efectivo. Evento imponible: se reconoce una ganancia o una pérdida.
- Todo en acciones: la posición en la Sociedad B se sustituye por acciones de la Sociedad A a la relación de canje. Puede cualificar como reorganización libre de impuestos (ganancia/pérdida diferida).
- Mixta (efectivo y acciones): combinación de los casos anteriores. La parte en efectivo («boot») es imponible; la parte en acciones puede tener los impuestos diferidos.
- Sujeta a prorrateo: cuando el adquirente ofrece elegir entre efectivo o acciones pero limita el total de efectivo o de acciones disponible, las elecciones se prorratean de modo que cada titular que elige recibe una parte proporcional del fondo disponible.

**Escisiones.** La empresa matriz distribuye acciones de una filial como nueva empresa independiente. La tramitación exige:
- Asignar la base de coste de la matriz entre la matriz y la escindida en función de los valores razonables de mercado relativos en la fecha de distribución (el emisor publica normalmente los porcentajes de asignación mediante el Formulario 8937 del IRS)
- Crear posiciones nuevas para las acciones de la escindida
- Actualizar la base de coste de la posición de la matriz (reducida en el importe asignado a la escindida)
- Tratar las acciones fraccionarias de la escindida (efectivo sustitutivo)
- Ajustar los lotes fiscales individualmente: cada lote fiscal de la matriz debe dividirse proporcionalmente

**Ofertas públicas de adquisición.** Una oferta pública de adquisición es una invitación a los accionistas a vender (acudir con) sus acciones a un precio especificado, normalmente con prima sobre el mercado. La tramitación incluye:
- Notificar a los clientes los términos de la oferta, la prima sobre el mercado, las condiciones y el plazo
- Recoger las elecciones de acudir o no acudir
- Enviar las acciones presentadas a DTC o al agente depositario
- Gestionar el prorrateo si la oferta está sobresuscrita (se presentan más acciones de las que el oferente aceptará)
- Liquidar las adhesiones aceptadas (retirar acciones, abonar efectivo)
- Devolver las acciones no aceptadas en escenarios de prorrateo
- Reconocer las plusvalías o minusvalías de las acciones presentadas

**Ofertas de derechos.** Los titulares existentes reciben derechos para comprar acciones adicionales a un precio de suscripción con descuento. Cada derecho suele facultar al titular a comprar un número especificado de acciones nuevas. La tramitación incluye:
- Distribuir los derechos a los titulares registrados
- Notificar a los clientes los términos de suscripción, el precio y el plazo
- Recoger las elecciones de suscripción y el pago
- Tramitar la sobresuscripción (si la oferta permite suscripciones adicionales por encima del derecho básico)
- Tratar los derechos no ejercidos (que vencen sin valor o pueden venderse en el mercado abierto si los derechos son transferibles)
- Crear posiciones nuevas para las acciones suscritas con el precio de suscripción como base de coste

### 6. Tramitación de elecciones en acciones voluntarias

Las acciones voluntarias exigen un proceso estructurado que garantice que se notifica a todos los clientes afectados, que las elecciones se recogen con exactitud y que los envíos se realizan a tiempo.

**Flujo de notificación al cliente.** Tras validar un evento voluntario, el sistema genera notificaciones a todos los clientes afectados o a sus asesores. Las notificaciones incluyen: resumen del evento, opciones disponibles con análisis económico (por ejemplo, precio de la OPA frente al precio de mercado actual, precio de suscripción frente al precio de mercado), elección predeterminada si no se recibe respuesta, plazo de elección (plazo interno, fijado antes del plazo de DTC para disponer de tiempo de tramitación) e instrucciones para enviar la elección.

**Reglas de elección predeterminada.** Las firmas deben establecer y revelar políticas de elección predeterminada. Valores predeterminados habituales:
- Ofertas públicas de adquisición: lo predeterminado suele ser «no acudir» (preserva la posición del cliente)
- Obligatorias con opción (dividendo en acciones/efectivo): lo predeterminado suele ser efectivo
- Ofertas de derechos: lo predeterminado suele ser «no suscribir» (los derechos vencen)
- Ofertas de canje: lo predeterminado suele ser «no canjear»

Los valores predeterminados deben documentarse en el contrato con el cliente o revelarse en la notificación. El cliente debe disponer de tiempo suficiente para modificar la elección predeterminada.

**Gestión de los plazos de elección.** La ruta crítica de las acciones voluntarias es la cadena de plazos de elección:
- Plazo de DTC (el plazo límite impuesto por el depositario)
- Plazo del custodio (normalmente un día hábil antes del plazo de DTC)
- Plazo interno de la firma (normalmente uno o dos días hábiles antes del plazo del custodio)
- Plazo de notificación al cliente (dejando tiempo suficiente para que los clientes respondan: normalmente al menos cinco días hábiles antes del plazo interno)

Incumplir cualquier plazo de esta cadena puede dar lugar a que se aplique la elección predeterminada o, peor aún, a que la elección sea rechazada por completo.

**Envío de elecciones.** Las elecciones agregadas se envían a DTC (mediante sus sistemas PTOP/ATOP para los valores estadounidenses) o directamente al custodio. El envío debe especificar: identificador del valor, identificador del evento, datos de la cuenta o del participante, número de acciones que eligen cada opción y cualquier condición o contingencia.

**Sobreelección y prorrateo.** Cuando una acción voluntaria tiene un límite de participación (por ejemplo, una OPA limitada al 30% de las acciones en circulación), el total de elecciones de todos los titulares puede superar el límite. El agente prorratea las elecciones proporcionalmente. Las firmas deben entonces prorratear la cantidad aceptada de vuelta a las cuentas individuales de los clientes, normalmente a prorrata del número de acciones con el que cada cliente decidió acudir. Los resultados del prorrateo de acciones fraccionarias se redondean, y la metodología de redondeo debe documentarse y aplicarse de forma coherente.

**Tratamiento de elecciones tardías.** Las elecciones recibidas después del plazo interno de la firma pero antes del plazo del custodio o de DTC pueden tramitarse con el mejor esfuerzo. Las elecciones recibidas después del plazo de DTC se rechazan por lo general. Las firmas deben registrar todas las elecciones tardías, el motivo del retraso y si la elección fue finalmente aceptada o rechazada, a efectos de gestión de riesgos y de comunicación con el cliente.

### 7. Impacto en la contabilidad de carteras

Las acciones societarias afectan directamente a las cantidades de las posiciones, la base de coste, los saldos de efectivo y los cálculos derivados de todos los sistemas de contabilidad y reporte de carteras.

**Ajustes de la base de coste.**
- Splits de acciones: la base de coste por acción se divide por la relación del split; la base de coste total no cambia.
- Contrasplits: la base de coste por acción se multiplica por la relación inversa; la base de coste total no cambia para la parte no fraccionaria. El efectivo sustitutivo de las acciones fraccionarias genera una ganancia o pérdida reconocida.
- Fusiones (libres de impuestos): la base de coste de la empresa adquirida se transmite a las acciones recibidas de la empresa adquirente. Base por acción = base total antigua / acciones nuevas recibidas.
- Fusiones (imponibles): la base de coste de las acciones nuevas es el valor razonable de mercado en el momento de la fusión. Se reconoce la ganancia o pérdida de las acciones antiguas.
- Escisiones: la base de coste de la matriz se asigna entre la matriz y la escindida según la relación de asignación publicada por el emisor. Cada lote fiscal original se divide proporcionalmente.
- Devolución de capital: la base de coste se reduce en el importe de la ROC por acción. Si la ROC supera la base, el exceso es plusvalía.

**Actualización de las cantidades de posición.** Los splits, los contrasplits, los dividendos en acciones, las fusiones y las escisiones cambian el número de acciones mantenidas. El sistema de tramitación debe actualizar las posiciones de forma atómica: eliminar las posiciones antiguas y crear las nuevas en una única transacción para evitar estados transitorios que provocarían descuadres de conciliación.

**Registro del efectivo.** Los dividendos en efectivo, el efectivo sustitutivo de acciones fraccionarias, la contraprestación en efectivo de las fusiones, el producto de las OPAs y las distribuciones por devolución de capital generan apuntes de efectivo. El registro debe realizarse en la fecha correcta (fecha de pago para los dividendos, fecha de liquidación para las fusiones y las OPAs) y en la cuenta correcta.

**Ajustes de rentas devengadas.** En el caso de los bonos, acciones societarias como los incumplimientos del emisor, los reembolsos anticipados o las solicitudes de consentimiento pueden afectar a los cálculos de intereses devengados. El sistema debe reconocer los intereses devengados hasta la fecha efectiva y ajustar el devengo posterior.

**Recálculo de las plusvalías/minusvalías no realizadas.** Tras cualquier ajuste de la base de coste, deben recalcularse las plusvalías y minusvalías no realizadas de todos los lotes fiscales afectados. Esto afecta al reporte al cliente, a las proyecciones fiscales y a las decisiones de reequilibrio.

**Actualización de los lotes fiscales.** Cada acción societaria debe aplicarse a nivel de lote fiscal individual, no a nivel de posición agregada. Un cliente que adquirió acciones en varias fechas y a varios precios tendrá importes de base de coste distintos por lote, y la acción societaria debe respetar estas diferencias. En una escisión, cada lote fiscal de la posición de la matriz genera un lote fiscal correspondiente en la posición de la escindida.

**Impacto en el cálculo de la rentabilidad.** Las acciones societarias deben reflejarse correctamente en los cálculos de rentabilidad para no distorsionar los resultados. Los dividendos son rentas de inversión. Los splits y los contrasplits son eventos no económicos que no deben crear ganancias o pérdidas artificiales. Las fusiones y las escisiones pueden exigir enlazar los valores antiguos y nuevos en el motor de cálculo de rentabilidad. El método Modified Dietz o el de valoración diaria debe tener en cuenta los flujos de caja de las acciones societarias en las fechas correctas.

### 8. Riesgo y controles de las acciones societarias

La complejidad y la sensibilidad temporal de las acciones societarias las convierten en una fuente significativa de riesgo operacional. Un marco de control sólido es esencial.

**Exactitud del origen del anuncio.** Basarse en una única fuente de datos aumenta el riesgo de tramitar un evento con términos incorrectos. La buena práctica es cotejar al menos dos fuentes independientes (por ejemplo, DTCC y Bloomberg) y marcar las discrepancias para revisión manual.

**Gestión de los plazos de tramitación.** Un calendario de plazos o un sistema de recordatorios debe hacer seguimiento de cada acción societaria abierta con sus fechas clave (fecha ex, fecha de registro, plazo de elección, fecha de pago). Las alertas automatizadas deben dispararse a intervalos definidos antes de cada plazo (por ejemplo, 5 días hábiles, 2 días hábiles y 1 día hábil antes del plazo de elección).

**Conciliación de derechos.** Tras el pago o la liquidación, los derechos esperados (calculados a partir de las posiciones mantenidas en la fecha de registro) deben conciliarse frente a los cobros reales del depositario o del custodio. Las diferencias pueden deberse a: posiciones que se liquidan después de la fecha de registro, ajustes de reclamaciones de DTC, errores del agente o diferencias de redondeo. Todas las variaciones deben investigarse y resolverse.

**Verificación de las elecciones en acciones voluntarias.** Antes del envío, las elecciones deben verificarse contra las posiciones del cliente (no se puede elegir más acciones de las que se mantienen), las instrucciones del cliente (la elección coincide con lo que el cliente solicitó) y las políticas de la firma (sin conflictos de interés, adecuada para el perfil de inversión del cliente). Un proceso de preparación y verificación (una persona prepara, otra revisa y aprueba) reduce el riesgo de error.

**Detección de acciones societarias omitidas.** Debe realizarse un barrido periódico que compare las posiciones mantenidas con un flujo de acciones societarias anunciadas para detectar cualquier evento que no se haya tramitado. Los dividendos omitidos son la laguna más frecuente, en particular en valores con poca negociación o extranjeros. Una conciliación de las rentas esperadas frente a las recibidas a nivel de cuenta es un control general eficaz.

**Procedimientos de corrección de errores.** Cuando una acción societaria se tramita incorrectamente (relación equivocada, fecha equivocada, cuentas equivocadas), el proceso de corrección debe: revertir los apuntes incorrectos, aplicar los apuntes correctos, notificar a los clientes afectados si el error afectó a sus extractos o a su reporte fiscal, y documentar la causa raíz y los pasos de remediación. Todas las correcciones deben ser revisadas y aprobadas por un supervisor.

**Segregación de funciones.** La configuración, la aprobación y el envío de las acciones societarias deben implicar al menos a dos personas. Quien introduce los parámetros del evento no debe ser la misma persona que aprueba la tramitación. Las acciones societarias tramitadas incorrectamente pueden trasladarse al Formulario 1099-B (reporte de base de coste), al Formulario 1099-DIV (rentas por dividendos) y a los extractos de los clientes. Los errores detectados después de emitir los formularios fiscales exigen declaraciones rectificativas, que son operativamente gravosas y dañan la confianza del cliente.

## Ejemplos resueltos

Tres ejemplos resueltos numéricamente —una fusión mixta de efectivo y acciones con asignación de base conforme a la Sección 368 entre lotes fiscales, una OPA con sobresuscripción y prorrateo (prioridad de lotes impares y cálculo de la ganancia por cuenta), y una escisión con asignación de base del Formulario 8937 y efectivo sustitutivo por fracciones— están en [references/examples.md](references/examples.md); cárgalo al tramitar un evento de reorganización concreto o al validar los cálculos de derechos y de base.

## Errores frecuentes

- **Usar datos de anuncio obsoletos o de una sola fuente.** Tramitar una acción societaria con términos incorrectos (relación equivocada, fecha equivocada, contraprestación equivocada) propaga errores por todas las cuentas afectadas. Coteja siempre al menos dos fuentes independientes y resuelve las discrepancias antes de la configuración.
- **Pasar por alto la relación entre la fecha ex y la fecha de registro.** Aplicar la convención de fecha ex equivocada (por ejemplo, usar las reglas T+2 en un mercado con liquidación T+1) da lugar a cálculos de derechos incorrectos. La convención de fecha ex debe coincidir con el ciclo de liquidación vigente del mercado correspondiente.
- **No tramitar a nivel de lote fiscal.** Aplicar los ajustes de base de coste a nivel de posición agregada en lugar de por lote fiscal produce una base de coste incorrecta para los lotes individuales, lo que genera errores en la ganancia/pérdida realizada cuando finalmente se venden las acciones.
- **Ignorar las consecuencias fiscales de las acciones fraccionarias.** El efectivo sustitutivo de las acciones fraccionarias es un evento imponible. No calcular ni reportar la ganancia o pérdida de las partes fraccionarias es un error de reporte fiscal.
- **Incumplir los plazos de elección de las acciones voluntarias.** Los plazos internos deben fijarse con suficiente antelación respecto a los plazos del custodio y de DTC. Un plazo incumplido da lugar a que se aplique la elección predeterminada, que puede no ser lo más conveniente para el cliente.
- **No conciliar los derechos frente a los cobros reales.** Dar por supuesto que los derechos esperados equivalen a los cobros reales sin verificarlo permite que los errores persistan. Las reclamaciones de DTC, las liquidaciones pendientes y los errores de los agentes generan discrepancias que exigen investigación.
- **Clasificación incorrecta de la devolución de capital.** Tratar la devolución de capital como renta ordinaria (o al contrario) sobrevalora la renta imponible y produce un reporte incorrecto en el 1099-DIV. Los datos de reclasificación definitiva del emisor pueden no estar disponibles hasta el enero siguiente.
- **Aplicar mal las relaciones de split a la base de coste.** En un split de acciones, la base de coste total debe permanecer sin cambios; solo cambia la base por acción. Los errores en este punto crean ganancias o pérdidas fantasma.
- **Pasar por alto los lotes de DRIP en la tramitación de reorganizaciones.** Los lotes pequeños de DRIP con bases de coste singulares se omiten con facilidad al tramitar fusiones o escisiones, lo que da lugar a posiciones residuales o a cálculos de base incorrectos.
- **No actualizar las órdenes pendientes tras los splits o contrasplits.** Las órdenes límite y las órdenes stop abiertas deben tener sus precios y cantidades ajustados tras un split. Las órdenes sin ajustar pueden ejecutarse a precios no previstos.
- **Tramitar el mismo evento dos veces.** La tramitación duplicada (por ejemplo, procedente de dos flujos de proveedores distintos) duplica los derechos y crea descuadres de conciliación. Deben existir controles de deduplicación basados en los identificadores de evento.
- **No comunicar a los clientes los resultados del prorrateo.** Tras una OPA prorrateada, los clientes necesitan saber cuántas acciones fueron aceptadas, cuántas se devolvieron y la ganancia/pérdida realizada. Una comunicación tardía o ausente erosiona la confianza.

## Referencias cruzadas

- **Conciliación de carteras** (plugin reconciliation del catálogo original, no incluida en esta biblioteca): conciliación de derechos frente a los registros del depositario y del custodio; conciliación de posiciones tras la tramitación de acciones societarias.
- **Mantenimiento de cuentas** (plugin account-maintenance del catálogo original, no incluida en esta biblioteca): actualizaciones a nivel de cuenta desencadenadas por acciones societarias, incluidos los cambios de posición y de saldo de efectivo.
- **Liquidación y compensación** (skill settlement-clearing, de esta biblioteca): mecánica de liquidación de los derechos de las acciones societarias, tramitación de DTC y reclamaciones.
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca): implicaciones fiscales de las acciones societarias: ajustes de la base de coste, reconocimiento de ganancias y pérdidas, determinación de dividendos cualificados y tratamiento de la devolución de capital.
- **Atribución de rentabilidad** (skill performance-attribution, de esta biblioteca): impacto de las acciones societarias en los cálculos de rentabilidad de la cartera y en el análisis de atribución.
- **Libros y registros** (skill books-and-records, de esta biblioteca): requisitos de conservación de registros para la tramitación de acciones societarias, las elecciones y los derechos.
- **Sistemas de gestión de carteras** (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca): integración de sistemas para el flujo de datos de acciones societarias, las actualizaciones de posiciones y los ajustes de base de coste.
- **Riesgo operacional** (skill operational-risk, de esta biblioteca): la tramitación de acciones societarias como ámbito clave de riesgo operacional; controles, gestión de plazos y detección de errores.

> *Los scripts incluidos conservan sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
