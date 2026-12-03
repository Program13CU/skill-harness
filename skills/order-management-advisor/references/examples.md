# Gestión de órdenes (asesor) — Ejemplos resueltos

### Ejemplo 1: Cambio de modelo en 800 cuentas con encaminamiento multi-custodio y restricciones
**Escenario:** Un RIA que gestiona 1.200 millones de dólares en 800 cuentas de clientes decide sustituir el iShares Russell 1000 Value ETF (IWD) por el Vanguard Value ETF (VTV) en toda su cartera modelo de gran capitalización value. Las 800 cuentas se custodian en tres custodios: 500 cuentas en Schwab, 200 en Fidelity y 100 en Pershing. La firma descubre que 50 de las 800 cuentas tienen restricciones específicas del cliente que impiden la operación: 30 cuentas tienen restricciones fiscales (poseen participaciones de IWD con una base de coste muy baja que el cliente ha instruido no vender), 15 cuentas tienen restricciones ESG que excluyen VTV por sus participaciones en determinadas compañías energéticas, y 5 cuentas están en un proceso de liquidación de herencia con una congelación de negociación.

**Consideraciones de diseño:**

El flujo de trabajo de la operación se desarrolla como sigue:

El PMS genera 800 órdenes de venta de IWD y 800 órdenes de compra de VTV. Para cada cuenta, el sistema calcula la cantidad exacta de acciones a partir de la posición actual en IWD de la cuenta y la asignación objetivo a VTV.

El cribado de cumplimiento previo a la negociación señala las 50 cuentas restringidas: las 30 cuentas con restricción fiscal reciben bloqueos duros en la venta de IWD (la instrucción del cliente de conservar las participaciones de base baja prevalece sobre el cambio de modelo); las 15 cuentas con restricción ESG reciben bloqueos duros en la compra de VTV (VTV no supera el cribado ESG); y las 5 cuentas de herencia reciben bloqueos duros en ambos lados (congelación de negociación). Estas 50 cuentas se excluyen de la lista de operaciones y se notifica al gestor de carteras para que determine un tratamiento alternativo: las cuentas con restricción fiscal conservarán IWD, las cuentas con restricción ESG podrán recibir un ETF value alternativo compatible con criterios ESG, y las cuentas de herencia se abordarán una vez levantada la congelación de negociación.

Las 750 cuentas restantes pasan a la agregación en bloques. El OMS crea tres subbloques a nivel de custodio para cada lado de la operación: bloque de Schwab (450 cuentas, vender aproximadamente 120.000 acciones de IWD y comprar aproximadamente 150.000 acciones de VTV), bloque de Fidelity (200 cuentas, vender aproximadamente 55.000 acciones de IWD y comprar aproximadamente 68.000 acciones de VTV) y bloque de Pershing (100 cuentas, vender aproximadamente 28.000 acciones de IWD y comprar aproximadamente 35.000 acciones de VTV).

La selección de lotes fiscales para la venta de IWD debe especificarse a nivel de cuenta antes de la agregación. El método por defecto de la firma es la identificación específica con una prioridad fiscalmente eficiente: vender primero los lotes con mayor base de coste, después los lotes a corto plazo (para minimizar la ganancia neta) y por último los lotes a largo plazo. En las cuentas que solo tienen lotes de base baja y ninguna restricción fiscal, los lotes se venden según el método por defecto. El OMS registra la selección concreta de lotes para cada cuenta como parte de la documentación de asignación previa a la negociación.

Cada subbloque por custodio se encamina mediante FIX al custodio correspondiente. Los bloques de venta de IWD se ejecutan primero para generar efectivo para las compras de VTV. Dado el tamaño agregado (aproximadamente 203.000 acciones de IWD, lo que representa en torno al 2-3 % del volumen medio diario de IWD), la mesa de negociación opta por ejecutar las ventas de IWD con un algoritmo VWAP a lo largo de dos horas para minimizar el impacto en el mercado. Las compras de VTV se ejecutan después de confirmarse las ventas de IWD, también mediante VWAP.

**Análisis:**

Tras la ejecución, el OMS asigna las ejecuciones a las cuentas individuales mediante asignación a prorrata al precio medio de ejecución dentro de cada subbloque por custodio. Cada cuenta en Schwab recibe el mismo precio medio por su venta de IWD y el mismo precio medio por su compra de VTV. Como los tres subbloques por custodio pueden ejecutarse a precios medios ligeramente distintos (por diferencias de momento y movimientos del mercado), las cuentas de custodios diferentes pueden recibir precios ligeramente diferentes. Esto es aceptable: la asignación equitativa exige coherencia dentro de cada bloque, no un precio idéntico entre custodios.

Las 50 cuentas excluidas se documentan con el motivo de la exclusión y el plan de tratamiento alternativo. El departamento de cumplimiento revisa la lista de exclusiones para confirmar que cada restricción se identificó y aplicó correctamente. El gestor de carteras da su visto bueno al tratamiento alternativo de cada grupo de cuentas restringidas.

Todo el proceso —desde la decisión del cambio de modelo hasta la finalización de la asignación— debe documentarse en el OMS con marcas temporales, registros de decisiones, resultados de las comprobaciones de cumplimiento, detalles de encaminamiento, datos de ejecución y registros de asignación. Esta pista de auditoría satisface la Regla 204-2 de la SEC y aporta la documentación necesaria para la revisión de mejor ejecución y la supervisión.

### Ejemplo 2: Descubrimiento y corrección de un error de operación
**Escenario:** Un martes por la tarde, un analista de operaciones que revisa el blotter diario de operaciones observa que un asesor introdujo una orden de venta de 1.000 acciones de Johnson & Johnson (JNJ) en una cuenta de cliente. La cuenta poseía 1.000 acciones de JNJ y la operación se ejecutó a 158,50 USD por acción (producto total: 158.500 USD). Sin embargo, el asesor pretendía vender 1.000 acciones de JPMorgan Chase (JPM), que la cuenta también poseía, para obtener efectivo para un reembolso previsto. La venta de JNJ ya se ha liquidado (el error se descubre el miércoles, un día después de la liquidación a T+1). Mientras tanto, JNJ ha subido a 160,00 USD y JPM ha caído de 195,00 USD a 193,00 USD.

**Consideraciones de diseño:**

El proceso de corrección del error sigue estos pasos:

Primero, el error se documenta de inmediato: el analista de operaciones registra la naturaleza del error (valor equivocado — se vendió JNJ en lugar de JPM), la cuenta afectada, los detalles de la operación, la persona que introdujo la orden y el impacto financiero.

Segundo, se determinan las operaciones correctoras. Para devolver la cuenta del cliente a su posición prevista:
- Recomprar 1.000 acciones de JNJ para restituir la posición. El precio de mercado actual es 160,00 USD, por lo que la recompra cuesta aproximadamente 160.000 USD: una pérdida de 1.500 USD frente a los 158.500 USD del producto de la venta (160.000 USD - 158.500 USD).
- Vender 1.000 acciones de JPM para obtener el efectivo que el asesor pretendía originalmente. El precio actual es 193,00 USD, frente a 195,00 USD cuando debería haberse ejecutado la operación original: un coste de oportunidad de 2.000 USD (195.000 USD - 193.000 USD).

Tercero, las operaciones correctoras se ejecutan a través de la cuenta de errores de la firma. La recompra de JNJ a 160,00 USD y la venta de JPM a 193,00 USD pasan por la cuenta de errores. El coste neto para la firma es: la pérdida de 1.500 USD en JNJ (recomprada más cara de lo que se vendió) más el déficit de 2.000 USD en JPM (vendida a un precio inferior al disponible cuando debería haberse producido la operación original), en total aproximadamente 3.500 USD. La cuenta del cliente queda indemne: acaba manteniendo los mismos valores que tendría si se hubiera ejecutado la operación correcta, y el efectivo obtenido es de 193.000 USD (el producto de JPM) en lugar de los 195.000 USD que habrían estado disponibles el martes, pero la firma absorbe esa diferencia.

Cuarto, se notifica al cliente. El asesor llama al cliente para explicarle el error, la corrección y que ha quedado indemne. A continuación se envía una confirmación por escrito.

**Análisis:**

La firma debe investigar cómo se produjo el error y qué controles podrían evitarlo. Entre las posibles mejoras del OMS figuran: (1) una validación del valor que exija al asesor confirmar el nombre del valor además del ticker antes del envío —mostrar «Johnson & Johnson (JNJ)» de forma destacada en la pantalla de confirmación de la orden ayudaría a detectar confusiones de ticker—; (2) una advertencia cuando una orden vaya a liquidar una posición completa, que pida al asesor confirmar su intención; (3) una comprobación de conciliación que compare el valor que se vende con el propósito declarado de la operación (si el asesor marcó la operación como «obtención de efectivo para un reembolso», el sistema podría verificar que el valor seleccionado se ajusta a la metodología de prioridad de obtención de efectivo).

El error, la corrección y los costes asociados se registran en los registros de la cuenta de errores de la firma y se reportan a cumplimiento. Si la firma tiene doble registro con un bróker-dealer, puede ser necesario evaluar el error conforme a la Regla 4530 de FINRA a efectos de obligación de reporte. La actividad de la cuenta de errores está sujeta a revisión supervisora y a examen regulatorio.

Con el tiempo, la firma debe analizar los patrones de error. Si los errores por valor equivocado son recurrentes, puede indicar problemas sistémicos en la interfaz del OMS, carencias de formación o problemas de flujo de trabajo que deben abordarse.

### Ejemplo 3: Revisión de mejor ejecución multi-custodio
**Escenario:** Un RIA de tamaño medio custodia los activos de sus clientes en tres custodios: Schwab (60 % del AUM), Fidelity (30 % del AUM) y Pershing (10 % del AUM). El comité de cumplimiento de la firma ha encargado a la mesa de negociación realizar la revisión anual de mejor ejecución para evaluar la calidad de ejecución en los tres custodios y documentar los hallazgos para los registros fiduciarios de la firma.

**Consideraciones de diseño:**

La revisión de mejor ejecución debe seguir una metodología estructurada:

Recopilación de datos: el OMS mantiene registros de ejecución de todas las operaciones en cada custodio. La mesa de negociación extrae 12 meses de datos de operaciones, incluidos: valor, tipo de orden, tamaño de la orden, precio de ejecución, mejor cotización nacional de compra y venta (NBBO) en el momento de la ejecución, centro de ejecución, tiempo de ejecución (tiempo desde el envío de la orden hasta la ejecución), mejora o empeoramiento del precio respecto del NBBO, y diferencial efectivo (la diferencia entre el precio de ejecución y el punto medio del NBBO en el momento de introducir la orden). Estos datos se segmentan por custodio, tipo de valor (renta variable, ETF, fondo de inversión, renta fija), tamaño de la orden y condiciones de mercado.

Criterios de evaluación: la revisión evalúa cada custodio en múltiples dimensiones:
- **Mejora de precio:** ¿qué porcentaje de órdenes recibió una mejora de precio (se ejecutó a un precio mejor que el NBBO)? ¿Cuál es la mejora de precio media en centavos por acción? Schwab, Fidelity y Pershing publican cada uno sus propias estadísticas de mejora de precio, pero la firma debe verificarlas de forma independiente con sus propios datos de operaciones.
- **Diferencial efectivo:** el diferencial efectivo medio (precio de ejecución menos punto medio) de todas las operaciones. Un diferencial efectivo menor indica una mejor calidad de ejecución.
- **Tasa de ejecución:** ¿qué porcentaje de órdenes limitadas se ejecutó? ¿Cuál es el tiempo medio hasta la ejecución?
- **Tasa de rechazo:** ¿qué porcentaje de órdenes rechazó el custodio y por qué motivos?
- **Impacto en el mercado:** en las órdenes grandes, ¿movió la ejecución el precio de mercado? ¿Cuál es el déficit de implementación medio (la diferencia entre el precio de decisión y el precio medio de ejecución)?
- **Análisis del centro de ejecución:** ¿a dónde se encaminan las órdenes —a la mesa de ejecución interna del custodio, a creadores de mercado externos o a bolsas—? ¿Existe alguna preocupación sobre el pago por el flujo de órdenes que afecte a la calidad de ejecución?

Análisis comparativo: la mesa de negociación compara las métricas de calidad de ejecución de los tres custodios mediante medidas homogéneas. Por ejemplo, si Schwab ofrece una mejora de precio media de 1,2 centavos por acción en órdenes de renta variable, mientras que Fidelity ofrece 0,8 centavos y Pershing 1,0 centavo, esa diferencia se documenta. Sin embargo, la mejor ejecución no se determina por una única métrica: la revisión debe considerar la totalidad de los factores, incluidos la velocidad de ejecución, la fiabilidad, las capacidades de tratamiento de órdenes y el coste total de la relación de custodia.

**Análisis:**

Los hallazgos de la revisión se documentan en un informe escrito que incluye: la metodología utilizada, el periodo de datos y el tamaño de la muestra, las métricas evaluadas, los resultados de cada custodio, un análisis comparativo y las conclusiones. Si la revisión identifica preocupaciones materiales sobre la calidad de ejecución en algún custodio —por ejemplo, una mejora de precio sistemáticamente pobre o tasas de rechazo elevadas—, el informe debe incluir acciones recomendadas, como contactar con el custodio para tratar sus prácticas de ejecución, modificar las preferencias de encaminamiento de órdenes o, en casos extremos, plantear un cambio de custodio para las cuentas afectadas.

El informe se presenta al comité de cumplimiento y se conserva como parte de los libros y registros de la firma. Los examinadores de la SEC y de FINRA solicitan sistemáticamente la documentación de la revisión de mejor ejecución. La revisión debe hacer referencia a la política de mejor ejecución de la firma, que establece la frecuencia de las revisiones (al menos anual), las métricas que deben evaluarse, los responsables y el proceso de escalado de las deficiencias identificadas.

El OMS facilita este proceso al mantener datos de ejecución completos en un formato estructurado y consultable. Las firmas sin capacidades de reporting adecuadas en el OMS pueden necesitar complementarlas con datos de los informes de calidad de ejecución de los custodios (informes de la Regla 605, antes Regla 11Ac1-5) y con servicios de análisis de costes de transacción (TCA) proporcionados por proveedores terceros.
