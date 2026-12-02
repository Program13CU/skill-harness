---
name: fund-vehicles
description: "Compara y selecciona vehículos de inversión, incluidos los fondos de inversión colectiva ('mutual funds'), los ETF, los fondos indexados y las cuentas gestionadas por separado ('separately managed accounts', SMA). Úsala cuando el usuario pregunte por 'ETF vs mutual fund', los ratios de gastos ('expense ratios'), la eficiencia fiscal de los fondos, la creación y el reembolso de participaciones de ETF ('ETF creation/redemption'), el tracking error o las comparaciones entre clases de participaciones. Actívala también cuando el usuario mencione 'which fund should I buy', 'Vanguard vs Fidelity', 'index fund costs', '12b-1 fees', 'load vs no-load', 'SMA vs ETF', 'fund turnover ratio', 'securities lending', o pregunte cómo se acumulan las comisiones a lo largo del tiempo."
---

# Vehículos de inversión

## Conceptos clave

### Comparación de vehículos: diferencias relevantes para la decisión
- **Negociación:** los ETF cotizan intradía a precios de mercado que pueden desviarse del valor liquidativo (VL) (primas y descuentos, sobre todo en mercados volátiles o cuando los activos subyacentes son poco líquidos); los fondos de inversión colectiva se negocian una vez al día a su valor liquidativo.
- **Eficiencia fiscal:** los ETF suelen distribuir muchas menos plusvalías que los fondos de inversión colectiva (el mecanismo se explica más abajo); las SMA permiten cosechar pérdidas fiscales a nivel de lote, algo que los vehículos colectivos no pueden hacer.
- **Personalización:** las SMA mantienen valores individuales directamente, de modo que el inversor puede excluir acciones o sectores y cosechar lotes concretos; los mínimos son típicamente $100K-$1M+ y las comisiones superan las de los ETF indexados.
- **Coste:** los ETF indexados amplios y los fondos indexados de inversión colectiva cuestan desde 0.01-0.05%; los fondos de gestión activa suelen costar 0.50-1.00% o más antes de cualquier comisión de suscripción.

### Ratios de gastos
Es el coste anual total como porcentaje del patrimonio bajo gestión (AUM) y se deduce de la rentabilidad del fondo. Incluye las comisiones de gestión, los costes administrativos y, a veces, las comisiones de distribución 12b-1. El ratio de gastos es el factor que mejor predice la rentabilidad futura de un fondo: dentro de la misma categoría, los fondos de bajo coste superan de forma sistemática a los de coste elevado.

### Diferencia de seguimiento (tracking difference)
Es la brecha de rentabilidad real entre un fondo y su índice de referencia a lo largo de un periodo. Diferencia de seguimiento = Rentabilidad del fondo - Rentabilidad del índice. El ratio de gastos es un suelo para la diferencia de seguimiento, pero hay factores adicionales (ingresos por préstamo de valores, muestreo, arrastre del efectivo, costes de negociación) que pueden hacer que la diferencia de seguimiento sea mejor o peor que el ratio de gastos.

### Eficiencia fiscal y el mecanismo de creación/reembolso
La jerarquía general de eficiencia fiscal es: ETF > fondos indexados de inversión colectiva > fondos de inversión colectiva de gestión activa.

Los participantes autorizados (AP) crean participaciones de ETF entregando una cesta de los valores subyacentes en especie, y las reembolsan recibiendo valores en especie. Estas transferencias en especie no generan plusvalías, por lo que los ETF rara vez distribuyen ganancias. Los fondos de inversión colectiva, en cambio, deben vender valores para atender los reembolsos y distribuyen las ganancias resultantes entre todos los partícipes que permanecen en el fondo: hechos imponibles incluso para los inversores que compran y mantienen.

### Ingresos por préstamo de valores
Los fondos pueden prestar sus posiciones a vendedores en descubierto a cambio de una comisión. Estos ingresos pueden compensar total o parcialmente los gastos del fondo y a veces dan lugar a una diferencia de seguimiento mejor que el ratio de gastos. Los grandes fondos indexados son prestamistas de valores muy destacados.

### Ratio de rotación
Mide con qué frecuencia un fondo compra y vende sus posiciones. Una rotación más alta genera más distribuciones de plusvalías imponibles, mayores costes de transacción y un mayor impacto en el mercado. Rotación típica: fondos indexados 3-10%, fondos activos 50-200%+.

### Comisiones 12b-1 y comisiones de suscripción y reembolso
- **Comisiones 12b-1:** comisiones anuales de distribución y comercialización (0.25-1.0%), incluidas en el ratio de gastos.
- **Comisiones de suscripción iniciales (front-end loads):** cargo único de venta en la compra (típicamente 3-5.75%), que reduce la inversión inicial.
- **Comisiones de reembolso (back-end loads, CDSC):** comisiones de venta diferidas contingentes que se pagan al reembolsar y que normalmente se reducen hasta el 0% a lo largo de 5-7 años.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Arrastre de gastos (anual) | AUM × Ratio de gastos | Coste anual de poseer el fondo |
| Diferencia de seguimiento | Rentabilidad del fondo - Rentabilidad del índice | Coste real de la indexación |
| Impacto de las comisiones (compuesto) | FV = PV × (1 + r - ER)^n vs PV × (1 + r)^n | Arrastre de comisiones a largo plazo |
| Ratio de coste fiscal | Rentabilidad antes de impuestos - Rentabilidad después de impuestos | Medida de la eficiencia fiscal |
| VL | (Activos totales - Pasivos) / Participaciones en circulación | Valor de la participación del fondo |

## Ejemplos resueltos

### Ejemplo 1: impacto de las comisiones a largo plazo
**Datos:** $100,000 invertidos durante 30 años con una rentabilidad bruta del 8%. Fondo A: ratio de gastos del 0.03%. Fondo B: ratio de gastos del 0.75%.
**Calcula:** los valores finales y el arrastre de comisiones de cada fondo
**Solución:**
Fondo A: $100,000 × (1 + 0.08 - 0.0003)^30 = $100,000 × (1.0797)^30 = $997,914
Fondo B: $100,000 × (1 + 0.08 - 0.0075)^30 = $100,000 × (1.0725)^30 = $816,430
Diferencia: $997,914 - $816,430 = $181,484

La diferencia anual de comisiones del 0.72% (0.75% - 0.03%) se capitaliza hasta $181,484 en 30 años, aproximadamente el 18% del valor terminal del fondo de bajo coste. Es riqueza destruida por las comisiones con una rentabilidad bruta idéntica.

### Ejemplo 2: eficiencia fiscal de un ETF frente a un fondo de inversión colectiva
**Datos:** carteras idénticas sobre el S&P 500, $100,000 invertidos durante 20 años. Rentabilidad bruta del 10% y ratio de gastos del 0.03% para ambas, de modo que las dos crecen al 9.97% antes de los impuestos sobre las distribuciones. El ETF distribuye $0 en plusvalías (reembolsos en especie). El fondo de inversión colectiva distribuye cada fin de año el 2% del NAV en plusvalías a largo plazo. El inversor está en el tramo del 20% del impuesto sobre plusvalías a largo plazo (LTCG).

**Supuestos:** las distribuciones tributan al 20% en el año en que se reciben; el remanente después de impuestos se reinvierte y se suma al coste de adquisición. Ambas posiciones se liquidan al final del año 20, y las ganancias latentes restantes tributan al 20%.

**Calcula:** los valores de liquidación después de impuestos
**Solución:**

ETF — todas las ganancias se difieren hasta la venta:
- Valor terminal antes de impuestos: $100,000 × (1.0997)^20 = $669,090
- Impuesto de liquidación: ($669,090 - $100,000) × 20% = $113,818
- **Valor después de impuestos: $555,272**

Fondo de inversión colectiva — año a año, la posición crece un 9.97%, distribuye el 2% del NAV y paga un 20% de impuestos sobre la distribución (equivalente a multiplicar por 1.0997 × 0.996 cada año):
- Valor antes de la liquidación después de 20 años: $617,549
- Impuestos pagados por las distribuciones durante el periodo: $23,888 (sobre $119,442 de distribuciones acumuladas)
- Coste de adquisición: $100,000 + $95,554 de distribuciones después de impuestos reinvertidas = $195,554
- Impuesto de liquidación: ($617,549 - $195,554) × 20% = $84,399
- **Valor después de impuestos: $617,549 - $84,399 = $533,150**

La ventaja del diferimiento fiscal del ETF es de $555,272 - $533,150 = **$22,122** en 20 años sobre esta inversión de $100,000: el coste de pagar impuestos cada año en lugar de dejar que todo el saldo se capitalice hasta la venta.

## Errores frecuentes
- Ignorar la diferencia de seguimiento: puede ser peor que el ratio de gastos debido al arrastre del efectivo, el muestreo y los costes de negociación
- No tener en cuenta la eficiencia fiscal al comparar rentabilidades: las rentabilidades de los fondos antes de impuestos exageran lo que realmente conservan los inversores sujetos a tributación
- Confundir el VL con el precio de mercado en los ETF: los ETF pueden cotizar con primas o descuentos respecto al VL, sobre todo en mercados volátiles o cuando los activos subyacentes son poco líquidos
- Pasar por alto los ingresos por préstamo de valores que compensan los gastos: algunos fondos indexados logran una diferencia de seguimiento mejor que su ratio de gastos

## Referencias cruzadas
- **Renta variable** (plugin wealth-management): selección de fondos de renta variable y seguimiento de índices de renta variable
- **Renta fija soberana** (plugin wealth-management): consideraciones sobre fondos de bonos (véase también **Renta fija corporativa** (plugin wealth-management))
- **Inversión fiscalmente eficiente** (plugin wealth-management): análisis integral de la inversión después de impuestos
- **Asignación de activos** (plugin wealth-management): selección de vehículos dentro de una asignación de activos
- **Inversión por factores** (plugin wealth-management): evaluación de ETF de factores y fondos smart-beta según la pureza del factor, la rotación, la capacidad y la comisión por unidad de carga

## Ejecución del script

```
uv run scripts/fund_vehicles.py
```

El encabezado PEP 723 resuelve automáticamente la dependencia de numpy. Como alternativa, ejecuta `python3 scripts/fund_vehicles.py` después de `pip install numpy`.

- Una ejecución sin argumentos imprime una demostración que cubre el impacto de las comisiones, el tracking error, la prima o el descuento sobre el VL, el solapamiento entre fondos y la eficiencia fiscal de un ETF frente a un fondo de inversión colectiva.
- `--verify` vuelve a ejecutar los cálculos de la demostración y comprueba que las salidas coincidan con los ejemplos resueltos de esta skill (imprime PASS/FAIL y termina con un código distinto de cero si no coinciden).
- `--help` enumera las clases disponibles.

El archivo está pensado principalmente para importarse como módulo, p. ej. `from fund_vehicles import ExpenseAnalysis, TrackingAnalysis, TaxEfficiency`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
