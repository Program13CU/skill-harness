---
name: financial-statements
description: "Analiza estados financieros para decidir inversiones: deriva EBITDA y flujo de caja libre (FCFF/FCFE) desde la cuenta de resultados y el estado de flujos, calcula ROIC y márgenes, y descompone el ROE con DuPont; evalúa además la calidad del beneficio con devengos y capital circulante. Úsala cuando pregunten por 'leer un informe anual', 'cuenta de resultados frente a estado de flujos', 'cómo calcular el flujo de caja libre', 'FCFF frente a FCFE', 'ajustes al EBITDA', 'ROIC frente a WACC', 'análisis DuPont', 'calidad del beneficio', 'ratio de devengos', 'ciclo de conversión de caja', 'señales de alarma en el reconocimiento de ingresos', 'impuestos diferidos' o 'base de coste y plusvalías latentes'. También para preguntas de análisis fundamental como si el beneficio contable está respaldado por caja, si la empresa crea valor por encima de su coste de capital o las consecuencias fiscales de vender una posición revalorizada."
---

# Análisis de estados financieros

## Conceptos fundamentales

### Los tres estados y cómo se conectan
- **Cuenta de resultados**: ingresos menos gastos de un periodo, en base devengo. Termina en el beneficio neto.
- **Balance**: activo = pasivo + patrimonio neto en un instante. El beneficio neto (menos dividendos) pasa a reservas, lo que enlaza ambos estados.
- **Estado de flujos de caja**: concilia el beneficio neto con el movimiento real de caja, dividido en actividades de explotación (CFO), inversión (CFI) y financiación (CFF). Parte del beneficio neto, añade los cargos no monetarios (amortizaciones, retribución en acciones, deterioros) y ajusta las variaciones de capital circulante. La caja final cuadra con la línea de caja del balance.

La contabilidad de devengo implica que beneficio contable y generación de caja pueden divergir durante periodos largos. La mayor parte del trabajo analítico consiste en medir e interpretar esa divergencia.

### EBITDA y sus ajustes
EBITDA = EBIT + amortizaciones y deterioros. Aproxima la generación de caja operativa antes de impuestos y de financiación, y es neutral a la estructura de capital, por eso se usa en múltiplos EV/EBITDA. El «EBITDA ajustado» elimina además partidas que la dirección considera no recurrentes (reestructuraciones, litigios, retribución en acciones). Examina cada ajuste: los cargos «puntuales» que se repiten y la retribución en acciones son costes económicos reales. El EBITDA ignora por completo el capex, así que favorece artificialmente a los negocios intensivos en capital.

### Flujo de caja libre: FCFF y FCFE
**FCFF** (flujo de caja libre para la empresa) es la caja disponible para todos los proveedores de capital:
- Desde CFO: FCFF = CFO + Intereses × (1 − τ) − Capex
- Desde EBITDA/EBIT: FCFF = EBIT × (1 − τ) + Amortizaciones − ΔNOF − Capex, donde EBIT = EBITDA − Amortizaciones y EBIT × (1 − τ) es el NOPAT

**FCFE** (flujo de caja libre para el accionista) es la caja disponible para los accionistas tras el servicio de la deuda:
- FCFE = CFO − Capex + Deuda neta emitida
- FCFE = FCFF − Intereses × (1 − τ) + Deuda neta emitida

El FCFF se descuenta al WACC (DCF de empresa); el FCFE, al coste de los recursos propios (DCF de acciones). Nunca los mezcles.

### ROIC y el test ROIC frente a WACC
ROIC = NOPAT / Capital invertido, donde NOPAT = EBIT × (1 − τ) y capital invertido = deuda total + patrimonio − caja excedente (equivalentemente, capital circulante neto + activo fijo neto). Una empresa crea valor solo cuando el ROIC supera el WACC; crecer con un ROIC inferior al WACC destruye valor. Un ROIC persistentemente superior al WACC es la firma cuantitativa de una ventaja competitiva sostenible: valida (o refuta) las afirmaciones cualitativas sobre el foso defensivo.

### Análisis de márgenes y descomposición DuPont
- Margen bruto = Beneficio bruto / Ingresos — poder de fijación de precios y costes de inputs
- Margen operativo = EBIT / Ingresos — añade la disciplina de costes operativos
- Margen neto = Beneficio neto / Ingresos — añade financiación e impuestos

DuPont descompone el ROE en tres palancas:

ROE = (Beneficio neto / Ingresos) × (Ingresos / Activo) × (Activo / Patrimonio) = Margen neto × Rotación del activo × Apalancamiento

Dos empresas con el mismo ROE pueden tener calidad muy distinta: una lo gana con márgenes y rotación y otra con apalancamiento. Un ROE que sube solo por el multiplicador del patrimonio es una señal de riesgo, no una mejora operativa.

### Calidad del beneficio
El beneficio es de alta calidad cuando está respaldado por caja y proviene de operaciones recurrentes:
- **Ratio de devengos** = (Beneficio neto − CFO) / Activo total medio. Unos devengos positivos y crecientes de forma persistente indican que el beneficio va por delante de la caja: históricamente es un predictor de rentabilidades futuras pobres y de reformulaciones.
- **Señales en el reconocimiento de ingresos**: cuentas a cobrar creciendo mucho más rápido que los ingresos, envíos fuertes al cierre de trimestre (canalización), ventas con facturación anticipada, estimaciones agresivas de grado de avance, cuentas a cobrar no facturadas crecientes.
- **Partidas puntuales**: cargos de «reestructuración» recurrentes, plusvalías por venta de activos metidas en el resultado operativo, liberación de provisiones que hincha el beneficio.
- **Juegos de capitalización**: capitalizar costes que los comparables llevan a gasto (desarrollo de software, captación de clientes) traslada el gasto de la cuenta de resultados al balance e infla a la vez el beneficio y el CFO (el desembolso pasa a CFI).

### Dinámica del capital circulante
Capital circulante neto (NOF) = activo operativo corriente − pasivo operativo corriente (excluye caja y deuda a corto). El crecimiento normalmente consume capital circulante; un ciclo de conversión de caja creciente consume más. El ciclo de conversión de caja:

CCC = DSO + DIO − DPO

donde DSO = Cuentas a cobrar / Ingresos × 365, DIO = Existencias / Coste de ventas × 365 y DPO = Cuentas a pagar / Coste de ventas × 365. Un CCC que se alarga inmoviliza caja y a menudo precede a deterioros de existencias o problemas de cobro; un CCC negativo (los clientes pagan antes de pagar a proveedores) significa que crecer genera caja.

### Impuestos diferidos y base de coste
La contabilidad financiera y la fiscal divergen en el momento de reconocer partidas. La amortización fiscal acelerada hace que el impuesto pagado sea menor que el gasto contable al principio de la vida del activo, generando un **pasivo por impuesto diferido** (DTL) que se revierte después. Las pérdidas fiscales pendientes de compensar y las provisiones por garantías generan **activos por impuesto diferido** (DTA), que solo valen si habrá beneficio fiscal futuro que los absorba. El tipo federal estadounidense usado en estos cálculos es el 21 % en 2026.

Para inversores sujetos a impuestos, la misma lógica de diferimiento aplica a la cartera. La **base de coste** es el precio de compra (ajustado por distribuciones reinvertidas, devolución de capital y reglas de pérdidas por venta y recompra); vender realiza la plusvalía y genera impuesto ahora, mientras que mantenerlo lo difiere. El impuesto latente de una posición es:

Impuesto latente = (Valor de mercado − Base de coste) × Tipo aplicable a plusvalías

con el tipo federal máximo de largo plazo en el 23,8 % (20 % + 3,8 % de impuesto sobre rentas netas de inversión) en 2026, y las plusvalías a corto plazo tributando al tipo ordinario. El diferimiento tiene valor real: el impuesto no realizado es un préstamo sin intereses del Estado. Esta es la base contable del rebalanceo fiscalmente eficiente: compara el coste en error de seguimiento de mantener el exceso frente al coste fiscal de venderlo, prefiere lotes con base alta (identificación de lote específico) y recuerda que la base se actualiza al fallecimiento según la ley estadounidense vigente en 2026.

### Señales de alarma habituales
- CFO persistentemente inferior al beneficio neto (ratio de devengos positivo) durante varios años
- Cuentas a cobrar o existencias creciendo materialmente más rápido que los ingresos
- Cambios frecuentes de políticas contables, estimaciones o auditores
- DSO creciente junto a un crecimiento agresivo de ingresos
- Capex muy por debajo de las amortizaciones en un negocio que no se está reduciendo (infrainversión)
- Cargos «no recurrentes» en serie y dependencia fuerte de métricas ajustadas
- Brecha creciente entre EBITDA ajustado y CFO

## Fórmulas clave

| Fórmula | Expresión | Uso |
|---|---|---|
| EBITDA | EBITDA = EBIT + Amortizaciones | Beneficio operativo neutral a la estructura de capital |
| NOPAT | NOPAT = EBIT × (1 − τ) | Beneficio operativo después de impuestos para ROIC y FCFF |
| FCFF (desde CFO) | FCFF = CFO + Int × (1 − τ) − Capex | Caja de la empresa para DCF de empresa |
| FCFF (desde EBIT) | FCFF = EBIT × (1 − τ) + Amort. − ΔNOF − Capex | Lo mismo, construido desde la cuenta de resultados |
| FCFE | FCFE = CFO − Capex + Deuda neta emitida | Caja del accionista para DCF de acciones |
| ROIC | ROIC = NOPAT / Capital invertido | Test de creación de valor frente al WACC |
| Capital invertido | CI = Deuda + Patrimonio − Caja excedente | Denominador del ROIC |
| DuPont ROE | ROE = Margen neto × Rotación del activo × Apalancamiento | Descomponer el origen del ROE |
| Ratio de devengos | (BN − CFO) / Activo total medio | Filtro de calidad del beneficio |
| Ciclo de conversión de caja | CCC = DSO + DIO − DPO | Eficiencia del capital circulante |
| Impuesto latente | (VM − Base de coste) × Tipo de plusvalías | Coste fiscal de vender una posición revalorizada |

## Ejemplos resueltos

### Ejemplo 1: EBITDA, FCFF y FCFE desde los estados
**Datos** (ejercicio, millones): ingresos 500, coste de ventas 300, gastos generales 80, amortizaciones 30, gastos financieros 10, tipo impositivo 25 %. Aumento del capital circulante neto 15, capex 35, deuda neta emitida 5.

**Solución:**
- Beneficio bruto = 500 − 300 = 200 M (margen bruto 40,0 %)
- EBIT = 200 − 80 − 30 = 90 M (margen operativo 18,0 %)
- EBITDA = EBIT + Amortizaciones = 90 + 30 = 120 M
- Beneficio antes de impuestos = 90 − 10 = 80 M; impuestos = 80 × 0,25 = 20 M; beneficio neto = 60 M (margen neto 12,0 %)
- CFO = BN + Amortizaciones − ΔNOF = 60 + 30 − 15 = 75 M
- FCFF (desde CFO) = 75 + 10 × (1 − 0,25) − 35 = 75 + 7,5 − 35 = 47,5 M
- FCFF (desde EBIT) = 90 × 0,75 + 30 − 15 − 35 = 67,5 + 30 − 15 − 35 = 47,5 M — ambas rutas coinciden
- FCFE = CFO − Capex + Deuda neta emitida = 75 − 35 + 5 = 45,0 M
- Comprobación: FCFE = FCFF − Int × (1 − τ) + Deuda neta emitida = 47,5 − 7,5 + 5 = 45,0 M

Fíjate en que el beneficio neto (60 M) sobreestima la caja distribuible a la empresa (47,5 M) porque el capex supera las amortizaciones y el capital circulante consumió caja.

### Ejemplo 2: ROIC frente a WACC y descomposición DuPont
**Datos** (misma empresa, millones): EBIT 90, tipo impositivo 25 %, deuda total 150, patrimonio 300, caja excedente 50, activo total 600, ingresos 500, beneficio neto 60, WACC 9 %.

**Solución:**
- NOPAT = 90 × (1 − 0,25) = 67,5 M
- Capital invertido = 150 + 300 − 50 = 400 M
- ROIC = 67,5 / 400 = 16,875 %
- ROIC − WACC = 16,875 % − 9 % = +7,9 puntos: la empresa gana bastante por encima de su coste de capital; crecer reinvirtiendo crea valor, coherente con una ventaja competitiva duradera

DuPont:
- Margen neto = 60 / 500 = 12,0 %
- Rotación del activo = 500 / 600 = 0,8333
- Apalancamiento = 600 / 300 = 2,0
- ROE = 0,12 × 0,8333 × 2,0 = 20,0 % (comprobación: 60 / 300 = 20,0 %)

El ROE se gana sobre todo con margen y rotación y con un apalancamiento moderado: un 20 % de mayor calidad que uno construido sobre un multiplicador del patrimonio de 4×.

### Ejemplo 3: calidad del beneficio e impuesto latente
**Parte A — Devengos.** Dos empresas declaran un beneficio neto de 80 M con un activo total medio de 500 M. La empresa X tiene un CFO de 30 M; la empresa Y, de 95 M.
- Ratio de devengos de X = (80 − 30) / 500 = +10,0 %: el beneficio va muy por delante de la caja; investiga cuentas a cobrar, existencias y política de capitalización
- Ratio de devengos de Y = (80 − 95) / 500 = −3,0 %: beneficio plenamente respaldado por caja

**Parte B — Ciclo de conversión de caja** (empresa X, millones): cuentas a cobrar 75, existencias 60, cuentas a pagar 45, ingresos 500, coste de ventas 300.
- DSO = 75 / 500 × 365 = 54,75 días; DIO = 60 / 300 × 365 = 73,0 días; DPO = 45 / 300 × 365 = 54,75 días
- CCC = 54,75 + 73,0 − 54,75 = 73,0 días. Si el DSO era de 40 días hace un año, ese salto de 15 días con ingresos planos es una señal clásica de reconocimiento agresivo de ingresos.

**Parte C — Impuesto latente para rebalancear.** Un cliente sujeto a impuestos tiene una posición en un fondo con valor de mercado 150.000 $ y base de coste 100.000 $, mantenida más de un año y en el tramo máximo.
- Impuesto latente = (150.000 − 100.000) × 23,8 % = 11.900 $ (20 % de plusvalía a largo plazo + 3,8 % de NIIT, en 2026)
- Valor de liquidación después de impuestos = 150.000 − 11.900 = 138.100 $
- Una venta completa para rebalancear cuesta 11.900 $ (7,9 % del valor de la posición) hoy; ese coste debe compararse con la reducción de riesgo que aporta recortar, y reducirse cuando sea posible vendiendo primero los lotes con base más alta.

## Errores frecuentes
- **Tratar el EBITDA como caja**: ignora capex, capital circulante, impuestos pagados e intereses; los negocios intensivos en capital pueden mostrar un EBITDA fuerte y un flujo libre negativo indefinidamente.
- **Descontar el FCFF al coste de los recursos propios o el FCFE al WACC**: emparejar mal flujo y tasa de descuento corrompe la valoración.
- **Aceptar todos los ajustes del EBITDA ajustado**: la retribución en acciones y las reestructuraciones «puntuales» en serie son costes económicos recurrentes.
- **Calcular el ROIC con el activo total en lugar del capital invertido** o dejar la caja excedente en el denominador: ambos infravaloran la rentabilidad operativa real.
- **Leer un ROE alto como calidad sin DuPont**: el apalancamiento puede fabricar ROE mientras la operación se deteriora.
- **Ignorar el capital circulante en el flujo libre**: crecer rápido con un ciclo de caja largo puede dejar a una empresa rentable crónicamente escasa de caja.
- **Comparar márgenes entre sectores sin contexto**: un margen neto del 4 % es excelente para un supermercado y alarmante para software empresarial.
- **Rebalancear cuentas sujetas a impuestos como si fueran planes de jubilación**: ignorar la base de coste y las plusvalías latentes convierte un diferimiento en una factura fiscal inmediata y evitable.
- **Usar la base de coste media** cuando la identificación de lote específico permitiría vender los lotes de base alta y realizar menos plusvalía.

## Referencias cruzadas
Estas skills pertenecen al catálogo original (plugins *wealth-management* y *core*) y **no forman parte de esta biblioteca**:
- **quantitative-valuation**: las cifras de FCFF, FCFE y EBITDA que se derivan aquí son las entradas del DCF y de la valoración por múltiplos.
- **qualitative-valuation**: la persistencia del ROIC, la tendencia de márgenes y los patrones de caja aportan la evidencia cuantitativa del foso defensivo y de la calidad de la dirección.
- **equities**: el análisis de estados sostiene la selección fundamental de acciones y la clasificación de estilo (métricas de valor frente a crecimiento).
- **tax-efficiency**: la base de coste, las plusvalías latentes y el valor del diferimiento alimentan las decisiones de selección de lotes, cosecha de pérdidas y localización de activos.
- **statistics-fundamentals**: las tendencias de ratios y las comparaciones con pares se apoyan en pensamiento distribucional (medianas frente a medias, tratamiento de valores atípicos).

Dentro de esta biblioteca, las skills relacionadas son **return-calculations** (rentabilidades y su descomposición) y **time-value-of-money** (descuento de los flujos que aquí se calculan).

## Ejecutar el script

```
uv run scripts/financial_statements.py
```

La cabecera de PEP 723 resuelve la dependencia de numpy automáticamente. También puedes ejecutar `python3 scripts/financial_statements.py` tras `pip install numpy`.

- La ejecución sin argumentos imprime una demo que cubre la construcción desde la cuenta de resultados, el EBITDA y los puentes FCFF/FCFE, el ROIC frente al WACC, la descomposición DuPont, el ratio de devengos, el ciclo de conversión de caja y el impuesto latente.
- `--verify` recalcula la demo y comprueba que las salidas coinciden con los ejemplos de esta skill (imprime PASS/FAIL y sale con código distinto de cero si no coinciden).
- `--help` lista las clases disponibles.

El archivo está pensado sobre todo para importarse como módulo, por ejemplo `from financial_statements import FreeCashFlow, Profitability, EarningsQuality, TaxBasis`.