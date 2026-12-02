---
name: margin-operations
description: "Guía el préstamo de margen (\"margin lending\"), los requisitos de margen (\"margin requirements\") y las operaciones de \"margin call\" en cuentas de corretaje y de asesoramiento. Úsala cuando haya que calcular el margen inicial de la Regulación T (\"Reg T\") o el poder de compra (\"buying power\"), determinar el margen de mantenimiento (\"maintenance margin\") o los requisitos internos de la firma (\"house requirements\"), evaluar la elegibilidad para el margen de cartera (\"portfolio margin\") conforme al OCC TIMS, generar o resolver margin calls (\"fed call\", \"house call\", \"exchange call\", \"day-trade call\"), diseñar la lógica en cascada de la liquidación forzosa (\"forced liquidation waterfall\"), estructurar líneas de crédito garantizadas con valores (\"SBLOC\"), calcular el impacto de los intereses de margen en la rentabilidad, evaluar el margen de posiciones concentradas, entender las reglas de \"pattern day trader\" o revisar los requisitos de la Regla 4210 de FINRA y de la Regulación U. También cubre los cálculos de la SMA (\"Special Memorandum Account\") y la mecánica del margen en posiciones cortas (\"short margin mechanics\"). Para el margen de derivados OTC (margen de variación/inicial, \"CSAs\", \"SIMM\"), véase counterparty-risk (plugin counterparty-risk del catálogo original, no incluida en esta biblioteca)."
---

# Operaciones de margen

## Conceptos fundamentales

### Margen inicial de la Regulación T
La Regulación T de la Reserva Federal (Regulation T) establece el requisito de margen inicial para comprar valores a crédito. Disposiciones clave:

- **Requisito de margen inicial del 50%:** un inversor debe depositar al menos el 50% del precio de compra de valores marginables ("marginable securities"). Para una compra de $100,000, el inversor debe depositar $50,000 (efectivo o valores marginables); el bróker-dealer puede prestar los $50,000 restantes.
- **Poder de compra de la Reg T ("buying power"):** el importe máximo en dólares que un cliente puede comprar dado su patrimonio disponible. Poder de compra = SMA x 2 (para valores de renta variable conforme a la Reg T). Si un cliente deposita $100,000 en efectivo en una cuenta de margen nueva, el poder de compra es de $200,000.
- **Cuenta de memorándum especial (Special Memorandum Account, SMA):** un registro contable que hace seguimiento del exceso de patrimonio de la Reg T del cliente. La SMA aumenta cuando: la cuenta tiene exceso de patrimonio por encima del 50%, se venden valores, o se depositan dividendos o efectivo. La SMA disminuye cuando se utiliza para comprar valores o retirar efectivo. La SMA es una marca de máximo histórico ("high-water mark"): no disminuye cuando caen los valores de mercado (salvo que se utilice).
- **Procedimientos de prórroga de la Reg T:** cuando un cliente no cumple el requisito de margen inicial en la fecha de liquidación, el bróker-dealer debe solicitar una prórroga a una organización autorregulada (self-regulatory organization, SRO). Las prórrogas se conceden normalmente por 1-5 días hábiles. El incumplimiento del requerimiento da lugar a una liquidación forzosa y a una congelación de 90 días (cuenta restringida).
- **Valores exentos:** los bonos del Tesoro de EE. UU., los bonos municipales y ciertos valores de agencias están exentos de los requisitos de margen de la Reg T; pueden comprarse con un margen inicial menor o nulo.
- **Margen de negociación intradía ("day-trade margin"):** la Regla 4210 de FINRA otorga a los "pattern day traders" (4 o más "day trades" en 5 días hábiles) un poder de compra intradía de 4:1 (25% de margen), pero exige un patrimonio mínimo de $25,000; poder de compra para day trading = (patrimonio - mínimo de $25,000) × 4. Las posiciones mantenidas de un día para otro vuelven al poder de compra estándar 2:1 de la Reg T.

### Margen de mantenimiento
Después de la compra inicial, los requisitos continuos de margen de mantenimiento determinan el patrimonio mínimo que debe mantener la cuenta:

- **Mínimo de la Regla 4210 de FINRA:** 25% de patrimonio para las posiciones largas. Patrimonio de la cuenta = valor de mercado de los valores menos el saldo deudor (debit balance). Si el patrimonio cae por debajo del 25% del valor de mercado, se activa un margin call de mantenimiento.
- **Requisitos de mantenimiento internos de la firma ("house maintenance requirements"):** la mayoría de los brókeres-dealers imponen requisitos superiores al mínimo de FINRA, normalmente del 30-40% para cuentas diversificadas. Los requisitos internos varían según la firma y pueden cambiar según las condiciones de mercado.
- **Margen de posiciones concentradas:** las posiciones en un solo valor que superan un umbral (p. ej., el 40-60% del valor de la cuenta) se enfrentan a requisitos de margen elevados, a menudo del 50-75% o superiores. Esto desincentiva la concentración excesiva en cuentas de margen.
- **Fórmula del margen en posiciones largas:** el requerimiento de mantenimiento se activa cuando patrimonio / valor de mercado < requisito de mantenimiento, donde el patrimonio de la cuenta = valor de mercado - saldo deudor. De forma equivalente, se activa un requerimiento cuando el valor de mercado cae hasta: saldo deudor / (1 - requisito de mantenimiento). El importe del requerimiento es (requisito de mantenimiento × valor de mercado) - patrimonio.
- **Requisitos de margen en posiciones cortas:** las posiciones cortas exigen un margen inicial del 50% (Reg T) y un mantenimiento del 30% del valor de mercado (mínimo de FINRA). Patrimonio de la cuenta corta = saldo acreedor (credit balance) - valor de mercado de los valores en corto. Una "short squeeze" (subida de precios) incrementa el requisito de mantenimiento.
- **Margen de opciones:** las estrategias con opciones tienen requisitos de margen específicos conforme a la Regla 4210 de FINRA y a las reglas de las bolsas. Las "covered calls" no requieren margen adicional (las acciones sirven de garantía). Las opciones cortas descubiertas ("naked short options") requieren un margen sustancial, normalmente el mayor de: (a) prima de la opción + 20% del valor del subyacente - importe fuera del dinero ("out-of-the-money"), o (b) prima de la opción + 10% del valor del subyacente. Los spreads tienen un margen de riesgo definido igual a la pérdida máxima.

### Margen de cartera ("portfolio margin")
Una metodología de margen basada en el riesgo que puede reducir significativamente los requisitos de margen de carteras cubiertas o diversificadas:

- **Metodología:** utiliza el Theoretical Intermarket Margin System de la Options Clearing Corporation (OCC TIMS) para calcular el margen a partir de la pérdida máxima teórica de la cartera en una serie de escenarios de estrés, en lugar de aplicar porcentajes fijos a cada posición de forma independiente.
- **Requisitos de elegibilidad:** patrimonio mínimo en la cuenta de $100,000 (Regla 4210(g) de FINRA), aprobación para negociar opciones (normalmente nivel 3 o 4), y la firma puede imponer requisitos adicionales como un patrimonio neto mínimo, experiencia de negociación o la firma de un acuerdo de margen de cartera ("portfolio margin agreement").
- **Escenarios de pruebas de estrés:** el modelo OCC TIMS evalúa el beneficio y la pérdida de la cartera ante movimientos estandarizados:
  - Renta variable de gran capitalización: +/- 15% (con puntos intermedios en +/- 5%, +/- 10%)
  - Renta variable de pequeña capitalización: +/- 10% de estrés adicional (efectivamente +/- 25%)
  - Índices de mercado amplios: +/- 8% a +/- 15%
  - Valores de alta volatilidad: recargos específicos de la firma
  - La mayor pérdida teórica entre todos los escenarios se convierte en el requisito de margen
- **Comparación entre margen de cartera y Reg T:** una cartera de renta variable cubierta con posiciones de opciones compensatorias podría requerir un 50% de margen conforme a la Reg T (aplicado posición por posición) pero solo un 10-20% con margen de cartera (reflejando el riesgo neto real). A la inversa, una cartera concentrada y sin cobertura puede obtener poco beneficio del margen de cartera.
- **Ventajas:** uso más eficiente del capital, requisitos de margen que reflejan el riesgo real de la cartera, capacidad de mantener posiciones mayores o más complejas y alineación entre el margen y el riesgo económico real.
- **Riesgos:** los requisitos de margen más bajos aumentan el apalancamiento, lo que amplifica tanto las ganancias como las pérdidas. Un cambio repentino de correlación o un movimiento con hueco ("gap move") puede producir pérdidas superiores a los escenarios de las pruebas de estrés. Las cuentas de margen de cartera pueden sufrir margin calls rápidos y severos durante las dislocaciones de mercado.

### Tipos de margin call
Pueden surgir varios tipos de margin call, cada uno con disparadores, plazos y procedimientos de resolución distintos:

- **Requerimiento inicial de la Reg T ("federal call"):** se activa cuando un cliente compra valores marginables y la cuenta no tiene patrimonio suficiente para cumplir el requisito del 50% de la Reg T. Debe cubrirse en la fecha de liquidación (T+1 para la mayoría de los valores). Se cubre depositando efectivo o valores marginables totalmente pagados. El incumplimiento da lugar a la liquidación y a una posible restricción de la cuenta de 90 días.
- **Margin call de mantenimiento ("house call"):** se activa cuando el patrimonio de la cuenta cae por debajo del requisito de mantenimiento interno de la firma (normalmente 30-40%). Al cliente se le suelen conceder T+5 días hábiles (o menos, a discreción de la firma) para depositar fondos o valores, o la firma liquidará posiciones. A diferencia de los requerimientos de la Reg T, no existe un mecanismo de prórroga de una SRO para los house calls: el plazo queda a discreción de la firma.
- **Requerimiento mínimo de la bolsa ("exchange minimum call"):** se activa cuando el patrimonio de la cuenta cae por debajo del mínimo de FINRA/la bolsa del 25%. Estos requerimientos exigen atención inmediata y pueden estar sujetos a resolución el mismo día o al día siguiente.
- **Requerimiento por negociación intradía ("day-trade call"):** se activa cuando el patrimonio de la cuenta de un pattern day trader cae por debajo del mínimo de $25,000 o cuando se excede el poder de compra para day trading. Debe cubrirse en 5 días hábiles. El incumplimiento restringe la cuenta a operar con el efectivo disponible.
- **Requerimiento por concentración ("concentration call"):** se activa cuando una sola posición supera el umbral de concentración de la firma y el patrimonio de la cuenta es insuficiente para cumplir el requisito elevado. Es habitual en cuentas con posiciones grandes en un único valor.

### Procedimientos de margin call
El proceso de extremo a extremo, desde la generación del requerimiento hasta su resolución:

- **Generación del requerimiento:** los margin calls se generan durante el proceso de valoración a mercado ("mark-to-market") de fin de día. El sistema de margen de la firma revaloriza todas las posiciones a los valores de cierre, recalcula el patrimonio y los requisitos de margen, e identifica las cuentas con déficit. La monitorización intradía puede generar alertas en tiempo real para déficits grandes.
- **Requisitos de notificación:** FINRA exige una notificación inmediata al cliente. Las firmas suelen notificar por múltiples canales: alertas automáticas del sistema, correo electrónico y llamadas telefónicas del departamento de margen. La notificación por escrito debe documentar el importe del requerimiento, las posiciones implicadas y el plazo de resolución.
- **Comunicación con el cliente:** el departamento de margen comunica el importe adeudado, el plazo y las opciones disponibles: depositar efectivo, depositar valores marginables, liquidar posiciones o alguna combinación de ellas. La buena práctica es confirmar por escrito las intenciones del cliente.
- **Seguimiento de la resolución de los requerimientos:** el sistema de margen hace seguimiento de cada requerimiento abierto, el plazo, los pagos parciales recibidos y el estado de escalado. Los requerimientos se resuelven cuando el patrimonio se restaura al nivel exigido o por encima de él.
- **Solicitudes de prórroga:** para los requerimientos de la Reg T, la firma puede solicitar una prórroga a su autoridad de examen designada ("designated examining authority", DEA) o a la SRO, normalmente de 1-5 días hábiles. Las prórrogas no son automáticas y se conceden según las circunstancias (p. ej., la liquidación pendiente de una venta, una transferencia en curso). Las solicitudes de prórroga repetidas para la misma cuenta pueden atraer el escrutinio regulatorio.
- **Disparadores de liquidación automática:** si el requerimiento no se cubre en el plazo y no se concede ninguna prórroga, la firma está obligada a liquidar las posiciones suficientes para que la cuenta vuelva al cumplimiento. Muchas firmas disponen de sistemas automatizados que inician la liquidación a una hora determinada el día del vencimiento.
- **Cumplimiento parcial del requerimiento:** un cliente puede satisfacer parcialmente un requerimiento mediante una combinación de depósitos y ventas. El sistema de margen debe hacer seguimiento de los pagos parciales y recalcular el importe restante del requerimiento después de cada acción.

### Liquidación forzosa
Cuando no se cubre un margin call, el bróker-dealer debe liquidar posiciones para que la cuenta vuelva al cumplimiento:

- **Cascada de liquidación ("liquidation waterfall"):** las firmas establecen un orden de prioridad sobre qué posiciones liquidar primero. Una cascada habitual:
  1. Posiciones totalmente pagadas (no sujetas a margen) sin consecuencias fiscales si están disponibles para su transferencia
  2. Posiciones identificadas específicamente por el cliente (si se comunican a tiempo)
  3. Posiciones más líquidas (mayor volumen medio diario, horquillas de compra-venta ("bid-ask") más estrechas)
  4. Posiciones con la menor plusvalía latente o la mayor pérdida latente (minimizando el impacto fiscal cuando sea factible)
  5. Posiciones concentradas que más contribuyen al déficit de margen
  6. Posiciones menos líquidas como último recurso
- **Reglas de prioridad de liquidación:** la firma tiene discreción sobre qué posiciones liquidar y no está obligada a seguir las preferencias del cliente, aunque la buena práctica es atender las peticiones del cliente cuando sea operativamente viable. La obligación primordial de la firma es reducir el déficit de margen.
- **Notificación al cliente:** la firma debe notificar al cliente antes de la liquidación o inmediatamente después, aunque FINRA no exige el consentimiento previo para liquidar cuentas con déficit de margen. El cliente no puede impedir que la firma liquide.
- **Mejor ejecución en la liquidación:** la liquidación forzosa debe cumplir igualmente las obligaciones de mejor ejecución. Las órdenes deben encaminarse para obtener el mejor precio razonablemente disponible, incluso bajo presión de tiempo. Las órdenes a mercado en valores ilíquidos durante una liquidación forzosa pueden crear un impacto adverso en el precio.
- **Estado de cuenta restringida:** una cuenta que no cubre un requerimiento de la Reg T puede quedar restringida durante 90 días, periodo durante el cual el cliente debe pagar por completo cualquier compra (sin extensión de margen). Las infracciones posteriores pueden dar lugar a restricciones más largas o al cierre de la cuenta.
- **Obligaciones de cierre ("close-out obligations"):** conforme a la Regla 15c3-3 de la SEC y a las reglas de las SRO, la firma debe cerrar las posiciones con fallos de entrega ("fail-to-deliver") dentro de los plazos especificados. La liquidación por margen debe completarse con prontitud, y cualquier posición corta resultante o entrega fallida debe resolverse según los requisitos regulatorios.

### Líneas de crédito garantizadas con valores (SBLOC)
Productos de préstamo que utilizan una cartera de inversión como garantía, distintos del préstamo de margen tradicional:

- **Préstamos no destinados a fines frente a préstamos destinados a fines ("non-purpose loans vs purpose loans"):** una SBLOC es normalmente un préstamo no destinado a fines: los fondos pueden usarse para cualquier fin excepto comprar, mantener o negociar valores. Esta distinción importa porque los préstamos no destinados a fines se rigen por la Regulación U (para bancos) o por la Regulación T (para brókeres-dealers), con requisitos distintos según el tipo de prestamista.
- **Requisitos de garantía:** la cartera de inversión garantiza el préstamo. Los prestamistas aplican ratios préstamo-valor (loan-to-value, LTV) para determinar la capacidad de endeudamiento:
  - Renta variable (gran capitalización, diversificada): 50-70% de LTV
  - Renta fija (grado de inversión): 70-90% de LTV
  - Fondos de inversión/ETF (mercado amplio): 50-75% de LTV
  - Efectivo y mercado monetario: 90-95% de LTV
  - Posiciones concentradas en un solo valor: 30-50% de LTV (reducido debido al riesgo específico)
  - Inversiones alternativas, acciones restringidas, "penny stocks": 0% de LTV (no se aceptan como garantía)
- **Límites de concentración:** los prestamistas limitan el porcentaje de la cartera de garantía que puede estar en un solo valor (normalmente un máximo del 40-60%). Las posiciones que superan el límite de concentración reciben un LTV reducido o nulo sobre el exceso.
- **Procedimientos de mantenimiento y de requerimientos:** al igual que las cuentas de margen, las líneas SBLOC tienen requisitos de mantenimiento. Si el valor de la cartera cae de modo que el LTV supera el umbral de mantenimiento, el prestamista emite un requerimiento de garantía ("collateral call"). El prestatario debe aportar garantía adicional, devolver parte del préstamo o afrontar la liquidación de la cartera pignorada.
- **Consideraciones regulatorias:** los bancos que ofrecen SBLOC están sujetos a la Regulación U (Fed), que impone un LTV máximo del 50% para los préstamos destinados a fines, pero no tiene ningún límite específico de LTV para los préstamos no destinados a fines; el banco aplica sus propios estándares de suscripción. Los brókeres-dealers que ofrecen crédito similar están sujetos a la Regulación T. La distinción entre destinado y no destinado a fines debe documentarse (Formulario U-1 para los bancos, Formulario T-4 para los brókeres-dealers).
- **Riesgos para el prestatario:** las caídas de la cartera pueden activar requerimientos de garantía; la liquidación forzosa de valores puede producirse a precios desfavorables y generar hechos imponibles; el tipo de interés es normalmente variable (prime + diferencial); y el prestatario conserva todo el riesgo de inversión de la cartera pignorada mientras añade obligaciones de servicio de la deuda.

### Gestión del riesgo de margen
Monitorización y gestión continuas de los riesgos relacionados con el margen en toda la firma y en las cuentas de los clientes:

- **Monitorización del margen a nivel de cartera:** el sistema de gestión de riesgos de la firma monitoriza continuamente la exposición agregada al margen, identificando cuentas que se acercan a los umbrales de margin call, posiciones concentradas y riesgos correlacionados en toda la base de clientes. La monitorización intradía en tiempo real complementa los cálculos de fin de día. La Regla 4521 de FINRA exige a las firmas miembro informar a FINRA de los saldos de margen agregados y los datos relacionados.
- **Pruebas de estrés de los requisitos de margen:** la firma debe someter la exposición al margen a pruebas de estrés en escenarios adversos: caídas de mercado del 10-20%, shocks específicos de un sector, picos de volatilidad y rupturas de correlación. Las pruebas de estrés revelan las cuentas y carteras que afrontarían grandes margin calls en condiciones de tensión.
- **Riesgo de posiciones concentradas:** las posiciones que representan un gran porcentaje del valor de la cuenta o un gran porcentaje de las acciones en circulación de un valor crean un riesgo de margen elevado. Las firmas suelen imponer requisitos de margen más altos y pueden imponer límites de posición o exigir planes de diversificación.
- **Impacto del margen en la rentabilidad de la inversión:** el margen amplifica tanto las ganancias como las pérdidas: rentabilidad del patrimonio = (rentabilidad de la cartera × apalancamiento) - (tipo de interés × (apalancamiento - 1)). Un margen del 50% (apalancamiento 2:1) duplica la ganancia o la pérdida porcentual:
  - Sin apalancamiento: $100K invertidos, mercado +10% = ganancia de $10K (rentabilidad del 10%)
  - Apalancado 2:1: $200K invertidos con $100K de patrimonio, mercado +10% = ganancia de $20K menos intereses = ~18% de rentabilidad sobre el patrimonio
  - Apalancado 2:1: $200K invertidos con $100K de patrimonio, mercado -10% = pérdida de $20K más intereses = ~-22% de rentabilidad sobre el patrimonio
- **Cálculo del tipo de interés sobre los saldos deudores de margen:** los intereses de margen se calculan diariamente sobre el saldo deudor pendiente:
  - Interés diario = saldo deudor x (tipo anual / 360)
  - Los intereses se cobran normalmente mensualmente (suma de los devengos diarios)
  - Los tipos son escalonados según el tamaño del saldo deudor: los saldos mayores obtienen tipos más bajos
  - Escala de tipos ilustrativa: <$25K = tipo de referencia del bróker ("broker call rate") + 1.5%; $25K-$100K = call rate + 1.0%; >$100K = call rate + 0.5% (los diferenciales y el propio call rate varían según la firma y el entorno de tipos)
- **Tratamiento fiscal de los intereses de margen:** los intereses de margen son deducibles como gasto por intereses de inversión en el Anexo A (Formulario 1040), pero solo hasta el importe de los ingresos netos por inversiones. El exceso de intereses de margen puede trasladarse a ejercicios posteriores. Los intereses de inversión no incluyen los dividendos cualificados ni las plusvalías a largo plazo, salvo que el contribuyente opte por tratarlos como renta ordinaria. Esta deducción exige detallar las deducciones.

## Ejemplos resueltos

Hay tres ejemplos resueltos en [references/examples.md](references/examples.md): cárgalos para un escenario de extremo a extremo: (1) cálculo de los requisitos de margen y del poder de compra de una cuenta diversificada nueva, (2) gestión de una secuencia de margin call desde su generación hasta su resolución y (3) evaluación del margen de cartera frente a la Reg T para un operador de opciones activo.

## Errores frecuentes
- Confundir la SMA con el patrimonio de la cuenta — la SMA es una marca de máximo histórico que no disminuye cuando caen los valores de mercado, lo que lleva a los clientes a creer que tienen más colchón del que realmente tienen
- No tener en cuenta los intereses de margen como lastre para la rentabilidad — con los tipos de margen del 7-8% típicos de los entornos de tipos recientes, la tasa mínima exigida ("hurdle rate") a las posiciones apalancadas es sustancial
- Confiar en el poder de compra de la Reg T sin vigilar los niveles de mantenimiento — una posición puede comprarse dentro del poder de compra pero activar rápidamente un requerimiento de mantenimiento tras una caída
- Suponer que el margen de cartera es siempre más favorable — las posiciones concentradas y sin cobertura pueden recibir un margen similar o superior en las pruebas de estrés del margen de cartera
- No planificar los plazos de los margin calls — los margin calls llegan durante tensiones de mercado, cuando el cliente tiene menos probabilidades de disponer de efectivo
- Tratar la SBLOC como liquidez "gratuita" — una caída del mercado puede activar un requerimiento de garantía al mismo tiempo que las pérdidas de inversión, creando un doble impacto
- Liquidar posiciones para cubrir margin calls sin considerar las consecuencias fiscales — las ventas forzosas pueden realizar ganancias o pérdidas en momentos inoportunos
- Sorpresa de margen por "pattern day trader" — las cuentas pueden reclasificarse como pattern day trader y afrontar inesperadamente el requisito de patrimonio mínimo de $25,000
- Ignorar la correlación entre los margin calls y la tensión de mercado — la capacidad del cliente de depositar efectivo puede verse mermada justo en el momento en que un margin call la exige
- Suponer que la firma debe contactar con el cliente antes de liquidar — la firma tiene derecho a liquidar cuentas con déficit de margen sin aviso previo ni consentimiento del cliente
- Pasar por alto la distinción entre fines y no fines en las SBLOC — usar los fondos de un préstamo no destinado a fines para comprar valores infringe la Regulación U y puede dar lugar a medidas regulatorias

## Referencias cruzadas
- **order-lifecycle** (plugin order-lifecycle del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): los requisitos de margen se comprueban como parte del proceso de validación de órdenes y previo a la negociación
- **trade-execution** (plugin trade-execution del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): la liquidación forzosa exige cumplir la mejor ejecución incluso bajo presión de tiempo
- **settlement-clearing** (plugin settlement-clearing del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): el margen se liquida como parte del proceso de liquidación de las operaciones; los fallos pueden activar obligaciones de margen
- **lending** (plugin lending del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): los productos SBLOC se solapan con el análisis de préstamos personales; comparación entre HELOC y SBLOC
- **liquidity-management** (plugin liquidity-management del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): los margin calls crean demandas repentinas de liquidez que deben anticiparse en la planificación de los flujos de caja
- **pre-trade-compliance** (plugin pre-trade-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): las comprobaciones de margen previas a la negociación evitan las órdenes que excederían la capacidad de margen
- **operational-risk** (plugin operational-risk del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): los fallos del sistema de margen, los errores de liquidación forzosa y las interrupciones en el procesamiento de los requerimientos son riesgos operacionales clave
- **counterparty-risk** (plugin counterparty-risk del catálogo original, no incluida en esta biblioteca; originalmente en el plugin trading-operations): el préstamo de margen crea exposición de contraparte entre la firma y el cliente
- **investment-suitability** (plugin investment-suitability del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): las cuentas de margen y las estrategias de apalancamiento exigen una evaluación de idoneidad
- **diversification** (en esta biblioteca): los requisitos de margen de las posiciones concentradas refuerzan los principios de diversificación

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
