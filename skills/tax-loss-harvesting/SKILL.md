---
name: tax-loss-harvesting
description: "Ejecuta un flujo de trabajo completo de cosecha de pérdidas fiscales (tax-loss harvesting) desde la identificación de candidatos hasta el seguimiento posterior a la cosecha. Úsala cuando el usuario pregunte por cómo encontrar candidatos de TLH, presupuestar ganancias y pérdidas, seleccionar valores de reemplazo, cumplir la regla de wash sale o planificar la ejecución de la cosecha. Actívate también cuando los usuarios mencionen 'unrealized losses in my portfolio', 'swap ETFs for tax purposes', 'harvest losses before year-end', 'substantially identical security', 'wash-sale window', 'NIIT offset', 'loss carryforward', o pregunten cuánto impuesto pueden ahorrar cosechando pérdidas."
---

# Cosecha de pérdidas fiscales

## Conceptos fundamentales

### Identificación de candidatos
Analiza la cartera en busca de posiciones con pérdidas latentes que cumplan los tres filtros:

- **Umbral de materialidad:** pérdida absoluta mínima (p. ej., 2.000 $) o ratio mínimo de pérdida sobre valor (p. ej., la pérdida supera el 5 % del valor de mercado de la posición). Cosechar una pérdida de 200 $ en una cartera de 50.000 $ no compensa el coste operativo.
- **Filtro del periodo de mantenimiento:** las posiciones mantenidas menos de 31 días pueden no tener pérdidas significativas y generan complejidad de wash sale a corto plazo. Las posiciones que se acercan al año (días 335-365) pueden beneficiarse de esperar para convertir una pérdida a corto plazo en una pérdida a largo plazo solo si se espera que la posición siga cayendo.
- **Ordenación por magnitud de la pérdida:** ordena los candidatos por Beneficio fiscal = Pérdida latente * Tipo impositivo aplicable. Prioriza las pérdidas a corto plazo (gravadas a tipos ordinarios de hasta el 37 %) sobre las pérdidas a largo plazo (gravadas a tipos de plusvalías del 15-20 %) cuando el presupuesto de ganancias y pérdidas lo permita.

### Presupuestación de ganancias y pérdidas
Antes de cosechar, construye el presupuesto fiscal del año en curso:

1. **Ganancias realizadas en lo que va de año:** suma todas las plusvalías a corto y a largo plazo ya realizadas (incluidas las distribuciones de fondos).
2. **Exposición a ganancias prevista:** estima las ganancias de las operaciones de rebalanceo pendientes, las liquidaciones planificadas o las distribuciones de plusvalías esperadas de los fondos.
3. **Saldo de arrastre de pérdidas:** comprueba el arrastre de pérdidas de capital no utilizadas de años anteriores (compensan ganancias antes de que lo hagan las nuevas cosechas).
4. **Importe objetivo de cosecha:** Cosecha objetivo = (Ganancias realizadas en lo que va de año + Ganancias previstas) - Arrastre de pérdidas + 3.000 $ de compensación de renta ordinaria. Cosechar este importe compensa todas las ganancias esperadas Y captura la deducción anual completa de 3.000 $ contra la renta ordinaria; cosecha más para construir arrastre para años futuros.

### Selección del valor de reemplazo
El reemplazo debe mantener la exposición al mercado sin ser "sustancialmente idéntico":

- **Intercambios de ETF a ETF:** cambia entre fondos que siguen índices distintos (p. ej., Vanguard Total Stock Market a Schwab Broad Market, o S&P 500 a Russell 1000). Una metodología de índice distinta suele ser suficiente.
- **Reemplazo de acciones individuales:** sustituye una sola acción por un ETF sectorial o una empresa comparable. Ejemplo: vende Apple, compra Technology Select Sector SPDR (XLK).
- **Presupuesto de error de seguimiento:** el reemplazo debería tener una correlación de 0,95+ y un error de seguimiento inferior al 2 % anualizado respecto a la posición original. Un error de seguimiento mayor es aceptable cuando el beneficio fiscal es mayor.
- **Diferencia de ratio de gastos:** asegúrate de que el reemplazo no tenga gastos significativamente superiores. Un aumento de coste de 10 pb en una posición de 100.000 $ mantenida 30 días cuesta aproximadamente 8 $ — insignificante frente a un beneficio fiscal de 2.000 $ o más.

### Cumplimiento de la regla de pérdida por venta y recompra (wash sale)
La regla de pérdida por venta y recompra (wash sale, IRC Sección 1091) no admite una pérdida si se adquiere un valor sustancialmente idéntico dentro de la ventana de 61 días (30 días antes + fecha de venta + 30 días después):

- **Alcance entre cuentas:** la regla se aplica a TODAS las cuentas del contribuyente: corretaje sujeto a impuestos, IRA tradicional, Roth IRA, 401(k), HSA y las cuentas del cónyuge. Una compra en cualquiera de estas cuentas activa la no admisión de la pérdida por wash sale.
- **Trampa de wash sale en la IRA:** si una compra en una IRA activa una wash sale, la pérdida no admitida se pierde de forma permanente — no puede añadirse a la base de coste de la IRA. Este es el escenario de wash sale más peligroso.
- **Suspensión del DRIP:** la reinversión automática de dividendos (DRIP) en el valor vendido o en un fondo sustancialmente idéntico debe suspenderse durante la ventana de 61 días. Reinvertir incluso un dividendo pequeño activa una wash sale parcial.
- **Coordinación con el cónyuge:** las compras en las cuentas del cónyuge (incluidas las cuentas de jubilación) activan las reglas de wash sale. Deben revisarse las inversiones automáticas, las aportaciones al 401(k) y la configuración de DRIP de ambos cónyuges.

### Planificación de la ejecución
Convierte los candidatos en una lista de operaciones ejecutable:

- **Método de selección de lotes:** usa la Identificación específica (Spec ID) para elegir primero los lotes con la base de coste más alta (HIFO). Esto maximiza la pérdida realizada por acción vendida. Si solo se necesita una cosecha parcial, vende únicamente los lotes cuya base de coste supere el precio de mercado actual.
- **Coordinación con el rebalanceo:** si la cartera también necesita rebalanceo, combina las ventas de TLH con las ventas de rebalanceo para reducir el número total de operaciones. Una posición que está a la vez sobreponderada y en pérdidas es el candidato ideal — la cosecha y el rebalanceo son la misma operación.
- **Estrategia de momento:** la cosecha de fin de año (octubre-diciembre) captura las pérdidas de todo el año, pero se enfrenta al riesgo de sincronización con el mercado. La cosecha oportunista a lo largo del año durante caídas del 5 % o más captura pérdidas que pueden recuperarse antes de fin de año.
- **Campos de la lista de operaciones:** valor, cuenta, acción (vender/comprar), acciones, IDs de lote, pérdida estimada, valor de reemplazo y fechas de inicio y fin de la ventana de wash sale.

### Cálculo del ahorro fiscal
Cuantifica el valor en dólares de cada cosecha propuesta:

- **Selección del tipo federal:** las pérdidas a corto plazo compensan primero las ganancias a corto plazo (hasta el tipo ordinario del 37 %). Las pérdidas a largo plazo compensan las ganancias a largo plazo (tipo del 15-20 %). Las pérdidas netas de cualquiera de los dos tipos pueden cruzarse para compensar el otro y, después, hasta 3.000 $ compensan la renta ordinaria.
- **Impacto del impuesto estatal:** la mayoría de los estados gravan las plusvalías como renta ordinaria (los tipos van del 0 % hasta el tipo estatutario máximo de California sobre rentas de inversión del 13,3 %; el tipo máximo efectivo de California sobre rentas salariales es del 14,4 % o más desde que se eliminó el tope del SDI en 2024). Incluye el ahorro del impuesto estatal en el cálculo; para un residente de California en el tramo del 13,3 %, el impuesto estatal casi duplica el beneficio de cada cosecha.
- **Interacción con el NIIT:** el Impuesto sobre la Renta Neta de Inversión del 3,8 % (IRC Sección 1411) se aplica al menor entre la renta neta de inversión y el MAGI que supere los 250.000 $ (MFJ, declaración conjunta) — un umbral estatutario que no está indexado a la inflación. Las pérdidas cosechadas reducen la renta neta de inversión, lo que puede eliminar la exposición al NIIT.

### Seguimiento posterior a la cosecha
Después de ejecutar la cosecha:

- **Seguimiento de la ventana de wash sale:** mantén un calendario de ventanas de wash sale abiertas con identificadores de valores y fechas de vencimiento. Señala cualquier compra pendiente (incluidas las automáticas) que pudiera infringir la ventana.
- **Rentabilidad del reemplazo:** vigila el error de seguimiento entre el reemplazo y el valor original. Si el reemplazo se comporta significativamente peor (divergencia superior al 3 %), evalúa si el beneficio fiscal justificó el intercambio.
- **Actualizaciones de la base de coste:** verifica que los extractos del bróker reflejen la nueva base de coste (más baja) de los valores de reemplazo. La base del reemplazo es igual al precio de compra, no a la base del valor original.
- **Momento del intercambio inverso:** a partir del día 31, el inversor puede vender el reemplazo y recomprar el valor original si lo desea. Evalúa si el propio intercambio inverso genera una plusvalía imponible en la posición de reemplazo.

### Coordinación a nivel de hogar
El TLH en un hogar con varias cuentas exige un seguimiento centralizado:

- **Matriz de tipos de cuenta:** las cuentas sujetas a impuestos son las únicas en las que el TLH genera beneficios fiscales directos. Las cuentas de jubilación no tienen ganancias ni pérdidas realizadas a efectos fiscales, pero pueden activar wash sales en las cuentas sujetas a impuestos.
- **Gestionadas por el asesor frente a externas:** si el cliente tiene cuentas en otras entidades (plan 401(k), bróker externo), el asesor no puede controlar las compras. Documenta las posiciones externas e indica al cliente que evite comprar valores sustancialmente idénticos durante las ventanas de wash sale abiertas.
- **Lista de verificación de coordinación conyugal:** (1) revisa la oferta de fondos del 401(k) del cónyuge por posibles solapamientos, (2) suspende el DRIP de los valores cosechados en las cuentas del cónyuge, (3) coordina cualquier operación fiscal de fin de año entre ambos cónyuges.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Beneficio fiscal | Benefit = Realized_Loss * Applicable_Tax_Rate | Valor en dólares de una sola cosecha |
| Alfa fiscal neta | Alpha = Tax_Savings - Tracking_Error_Cost - Transaction_Costs | Valor real después de los costes de implementación |
| Periodo de mantenimiento de equilibrio | T_be = Tax_Savings / (Annual_Tracking_Error_Cost + Annual_Expense_Delta) | Cuánto tiempo puede mantenerse el reemplazo antes de que los costes superen el beneficio |
| Base ajustada por wash sale | New_Basis = Replacement_Purchase_Price + Disallowed_Loss | Base de coste cuando se activa una wash sale |
| Capacidad anual de TLH | Capacity = Portfolio_Value * Expected_Volatility * Loss_Capture_Rate | Estimación de las pérdidas cosechables al año |
| Importe objetivo de cosecha | Target = Realized_Gains_YTD + Planned_Gains - Loss_Carryforward + 3000 | Cosecha necesaria para compensar todas las ganancias más la deducción de 3.000 $ sobre la renta ordinaria |

## Ejemplos resueltos

### Ejemplo 1: cosecha de una sola posición con selección de reemplazo
**Datos:**
- El cliente tiene 500 acciones de XYZ Corp compradas a 80 $/acción (base de coste de 40.000 $), precio actual 62 $/acción (valor de mercado de 31.000 $), mantenidas 8 meses (corto plazo)
- El cliente tiene 12.000 $ de ganancias realizadas a corto plazo en lo que va de año, tipo federal marginal del 35 %, tipo estatal del 9,3 %, se aplica el NIIT (3,8 %)
- Candidato de reemplazo: ETF sectorial (correlación 0,97, error de seguimiento del 1,4 % anualizado, ratio de gastos del 0,10 % frente al 0 % de una acción individual)

**Calcular:** el beneficio fiscal, el alfa fiscal neta y el periodo de mantenimiento de equilibrio del reemplazo.

**Solución:**
1. **Pérdida latente:** 31.000 $ - 40.000 $ = -9.000 $ (corto plazo)
2. **Tipo aplicable:** 35 % federal + 9,3 % estatal + 3,8 % NIIT = 48,1 % combinado
3. **Beneficio fiscal:** 9.000 $ * 48,1 % = **4.329 $**
4. **Costes de transacción:** comisión 0 $ (bróker sin comisiones) + coste de horquilla estimado 0,05 % * 31.000 $ * 2 operaciones = 31 $
5. **Coste del error de seguimiento:** 1,4 % anualizado * 31.000 $ * (30/365) = **36 $** (por el mantenimiento mínimo de 30 días)
6. **Alfa fiscal neta:** 4.329 $ - 31 $ - 36 $ = **4.262 $**
7. **Coste anual del reemplazo:** 31.000 $ * (0,10 % de gastos + estimación de lastre del 0,05 % sobre un error de seguimiento del 1,4 %) = 46,50 $/año
8. **Periodo de mantenimiento de equilibrio:** 4.262 $ / 46,50 $ = **91,7 años** — el beneficio fiscal justifica abrumadoramente el intercambio
9. **Acción:** vende XYZ Corp (Spec ID, todos los lotes) y compra el ETF sectorial. Fija un recordatorio de la ventana de wash sale para 31 días naturales. Suspende cualquier DRIP de XYZ en todas las cuentas del hogar.

### Ejemplo 2: análisis de TLH de toda la cartera con presupuesto de ganancias y pérdidas
**Datos:**
- Cartera sujeta a impuestos de 2 millones de $, 15 posiciones de renta variable, estamos a mediados de octubre
- Ganancias realizadas en lo que va de año: 18.000 $ a largo plazo, 5.000 $ a corto plazo
- Arrastre de pérdidas de años anteriores: 0 $
- Las operaciones de rebalanceo planificadas materializarán aproximadamente 4.000 $ adicionales de ganancias a largo plazo
- Tres posiciones muestran pérdidas latentes: Posición A (-14.000 $ LP, a largo plazo), Posición B (-6.500 $ CP, a corto plazo), Posición C (-2.100 $ LP, a largo plazo)
- Tipo federal de plusvalías a largo plazo del 20 %, tipo ordinario del 37 %, estatal del 5 %, NIIT del 3,8 %

**Calcular:** el importe objetivo de cosecha, la lista de operaciones priorizada y el ahorro fiscal total.

**Solución:**
1. **Presupuesto de ganancias y pérdidas:**
   - Ganancias esperadas totales: 18.000 $ LP + 5.000 $ CP + 4.000 $ LP (previstas) = 22.000 $ LP + 5.000 $ CP = 27.000 $
   - Arrastre de pérdidas: 0 $
   - Cosecha objetivo: 27.000 $ - 0 $ + 3.000 $ = **30.000 $** para compensar íntegramente las ganancias y capturar la deducción de 3.000 $ sobre la renta ordinaria
2. **Ordenación de candidatos por beneficio fiscal:**
   - Posición B: 6.500 $ CP * (37 % + 5 % + 3,8 %) = 6.500 $ * 45,8 % = **2.977 $** (tipo más alto — cosechar primero)
   - Posición A: 14.000 $ LP * (20 % + 5 % + 3,8 %) = 14.000 $ * 28,8 % = **4.032 $** (mayor beneficio absoluto)
   - Posición C: 2.100 $ LP * 28,8 % = **605 $**
3. **Plan de cosecha:** cosecha las tres: 14.000 $ + 6.500 $ + 2.100 $ = 22.600 $ de pérdidas totales — 7.400 $ por debajo del objetivo de 30.000 $, así que cada dólar cosechado se consume compensando ganancias y no se llega a la compensación de 3.000 $ sobre la renta ordinaria
   - 5.000 $ de pérdidas CP compensan 5.000 $ de ganancias CP al 45,8 % = 2.290 $ ahorrados
   - 1.500 $ de pérdidas CP restantes se cruzan para compensar ganancias LP al 28,8 % = 432 $ ahorrados
   - 16.100 $ de pérdidas LP (14.000 $ de A + 2.100 $ de C) compensan 16.100 $ de los 22.000 $ de ganancias LP al 28,8 % = 4.637 $ ahorrados
   - Ganancias LP imponibles restantes: 22.000 $ - 16.100 $ - 1.500 $ = **4.400 $** aún sujetos a impuestos
   - **Ahorro fiscal total: 2.290 $ + 432 $ + 4.637 $ = 7.359 $**
4. **Coordinar con el rebalanceo:** la Posición A también está un 2 % sobreponderada — su venta por TLH sirve a la vez como venta de rebalanceo, lo que ahorra una operación de ida y vuelta.

### Ejemplo 3: infracción de la regla de wash sale entre cuentas
**Datos:**
- El 5 de noviembre, el cliente vende VTI (Vanguard Total Stock Market ETF) en la cuenta sujeta a impuestos con una pérdida a largo plazo de 8.000 $
- El 20 de noviembre (15 días después), el 401(k) del cliente hace su aportación quincenal habitual, que incluye una asignación a un Vanguard Total Stock Market Index Fund (clase de participación institucional del mismo fondo)
- Aportación al 401(k) destinada al fondo de mercado total: 750 $

**Calcular:** el impacto de la wash sale y la base de coste corregida.

**Solución:**
1. **Wash sale activada:** el fondo del 401(k) es sustancialmente idéntico a VTI (mismo índice subyacente, misma familia de fondos). La compra del 20 de noviembre cae dentro de la ventana de 30 días posterior a la venta (5 de noviembre + 30 = 5 de diciembre).
2. **Pérdida no admitida:** la no admisión por wash sale es proporcional a las acciones de reemplazo adquiridas. Si se vendieron 500 acciones de VTI y la compra de 750 $ en el 401(k) adquirió el equivalente a aproximadamente 3 acciones a 250 $/acción, entonces 3/500 = 0,6 % de la pérdida no se admite.
3. **Importe no admitido:** 8.000 $ * (3/500) = **48 $ no admitidos**
4. **Pérdida admitida restante:** 8.000 $ - 48 $ = **7.952 $** — sigue siendo deducible
5. **Ajuste de la base — trampa del 401(k):** los 48 $ de pérdida no admitida normalmente se añadirían a la base de coste del valor de reemplazo. Sin embargo, como el reemplazo se compró dentro de un 401(k), el ajuste de la base de coste no aporta ningún beneficio fiscal futuro (las distribuciones del 401(k) tributan como renta ordinaria con independencia de la base). Los 48 $ se pierden de forma permanente.
6. **Prevención:** antes de ejecutar el TLH, revisa la oferta de fondos y el calendario de aportaciones del 401(k) del cliente. Si el 401(k) mantiene un fondo sustancialmente idéntico, o bien (a) redirige temporalmente esa asignación del 401(k) a un fondo no idéntico durante la ventana de wash sale, o bien (b) retrasa la venta de TLH hasta después de la siguiente aportación al 401(k) y asegúrate de que no se produzca ninguna aportación durante los 30 días siguientes.

## Errores frecuentes
- Cosechar pérdidas sin comprobar si hay posiciones sustancialmente idénticas en las cuentas de jubilación, lo que activa la no admisión permanente de la pérdida en IRA y 401(k)
- Olvidar suspender el DRIP del valor vendido y de los fondos relacionados en todas las cuentas del hogar durante la ventana de 61 días
- Cosechar pérdidas pequeñas (menos de 1.000 $) cuando los costes de transacción y la complejidad operativa superan el beneficio fiscal
- Cosechar en exceso en los primeros años, deprimiendo la base de coste hasta tal punto que las ventas futuras generan plusvalías desproporcionadas (efecto compuesto de la reducción de base)
- No coordinar con las inversiones automáticas del cónyuge (aportaciones al 401(k) vía nómina, compras de robo-advisors)
- Elegir un valor de reemplazo que es sustancialmente idéntico (mismo índice, misma familia de fondos, distinta clase de participación) — esto no evita las reglas de wash sale
- No hacer seguimiento del periodo de mantenimiento de los valores de reemplazo, lo que provoca plusvalías a corto plazo no deseadas cuando el reemplazo se vende después
- Ignorar las diferencias de impuesto estatal al calcular el valor de la cosecha — los estados sin impuesto sobre la renta (FL, TX, NV) reducen el beneficio entre 5 y 13 puntos porcentuales frente a los estados con impuestos altos

## Referencias cruzadas
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca): contexto más amplio de inversión con criterio fiscal; el TLH es una estrategia dentro del marco general de eficiencia fiscal
- **Rebalanceo de cartera** (skill rebalancing, de esta biblioteca): las operaciones de TLH deben coordinarse con el rebalanceo para minimizar el número total de transacciones
- **investment-suitability** (plugin investment-suitability del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): los valores de reemplazo deben seguir cumpliendo los requisitos de idoneidad
- **Política de inversión** (skill investment-policy, de esta biblioteca): la IPS puede especificar parámetros de la política de TLH (umbral mínimo de pérdida, pares de reemplazo aprobados)
- **performance-attribution** (plugin performance-attribution del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): el alfa fiscal procedente del TLH debe seguirse y atribuirse por separado
- **client-review-prep** (plugin client-review-prep del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): las oportunidades de TLH se señalan durante la preparación de las revisiones periódicas con clientes
- **financial-planning-workflow** (plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): el TLH es una recomendación fiscal concreta que puede surgir del plan financiero
- **equity-compensation** (plugin equity-compensation del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): los vencimientos periódicos de RSU y las compras de ESPP pueden activar wash sales contra las pérdidas cosechadas en acciones del empleador

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
