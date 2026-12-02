---
name: fixed-income-structured
description: "Analiza productos estructurados de renta fija, incluidos los valores respaldados por hipotecas (MBS), los valores respaldados por activos (ABS) y los CLO. Úsala cuando el usuario pregunte por MBS, ABS, CLO, CDO, riesgo de prepago, tranchas o estructuras de cascada (waterfall). Actívala también cuando se mencionen 'mortgage bonds', 'agency MBS', 'pass-through securities', 'PSA prepayment speed', 'negative convexity', 'extension risk', 'contraction risk', 'CMO tranches', 'securitization', o cuando pregunten cómo los productos estructurados redistribuyen el riesgo de crédito y de prepago."
---

# Renta fija — Productos estructurados

## Conceptos fundamentales

### Pass-throughs de MBS (valores de traspaso)
Un pool de hipotecas cuyos flujos de caja (principal, intereses, prepagos) se transmiten a los inversores a prorrata. Los MBS de agencia (Ginnie Mae, Fannie Mae, Freddie Mac) cuentan con una garantía del Gobierno o de las GSE frente a pérdidas de crédito, lo que aísla el riesgo de prepago como preocupación principal. Los MBS no de agencia carecen de esta garantía y soportan tanto el riesgo de crédito como el de prepago.

### Riesgo de prepago
Los prestatarios pueden refinanciarse cuando bajan los tipos, devolviendo principal de forma anticipada. Esto crea convexidad negativa: cuando los tipos caen, los precios de los MBS suben menos que los de Treasuries comparables porque los prepagos se aceleran y acortan la vida efectiva del bono. El riesgo de prepago tiene dos caras:

**Riesgo de contracción:** los tipos caen, los prepagos se aceleran, la duración se acorta. Los inversores recuperan el principal cuando los tipos de reinversión son más bajos.

**Riesgo de extensión:** los tipos suben, los prepagos se ralentizan, la duración se alarga. Los inversores quedan atrapados en cupones por debajo del mercado durante más tiempo del esperado.

### Modelo de prepago PSA
El modelo de la Public Securities Association (Asociación de Valores Públicos) proporciona una velocidad de prepago de referencia:

100% PSA = rampa lineal desde 0% CPR hasta 6% CPR a lo largo de los primeros 30 meses, y después constante al 6% CPR.

Al 150% PSA, todas las velocidades se multiplican por 1.5 (p. ej., la meseta es del 9% CPR). Al 200% PSA, la meseta es del 12% CPR.

### CPR y SMM
**CPR (Conditional Prepayment Rate, tasa de prepago condicional):** tasa de prepago anualizada como porcentaje del saldo remanente del pool.

**SMM (Single Monthly Mortality, mortalidad mensual única):** tasa de prepago mensual.

SMM = 1 - (1 - CPR)^(1/12)

### Vida media ponderada (WAL)
WAL = sum(t × Principal_t) / Total Principal. A diferencia del vencimiento, la WAL tiene en cuenta el momento en que se producen las devoluciones de principal (tanto las programadas como los prepagos). La WAL es más corta que el vencimiento en los valores amortizables y es sensible a los supuestos de prepago.

### Tranchas de CMO
Las Collateralized Mortgage Obligations (obligaciones hipotecarias garantizadas) redistribuyen los flujos de caja de los MBS en tranchas con perfiles de riesgo diferentes:

**Pago secuencial:** el principal fluye a la primera trancha hasta que se amortiza por completo, luego a la segunda, etc. Las tranchas anteriores tienen menor duración y las posteriores, mayor duración.

**PAC (Planned Amortization Class, clase de amortización planificada):** proporciona un calendario de principal predecible dentro de una banda de velocidades de prepago (p. ej., 100-250% PSA). La estabilidad se consigue a costa de las tranchas companion/support, que absorben la variabilidad de los prepagos.

**Tranchas support/companion (de apoyo):** absorben los prepagos excesivos o deficitarios para proteger a las tranchas PAC. Duración muy volátil.

### ABS (Asset-Backed Securities, valores respaldados por activos)
Pools titulizados de activos distintos de las hipotecas:
- Préstamos para automóviles: amortizables, con flujos de caja relativamente predecibles
- Tarjetas de crédito: rotativas, con un periodo revolvente seguido de un periodo de amortización controlada
- Préstamos estudiantiles: mayor duración; la devolución vinculada a los ingresos genera incertidumbre

### CLO (Collateralized Loan Obligations, obligaciones de préstamos garantizadas)
Carteras tranchadas de préstamos apalancados (normalmente 150-250 préstamos). Las tranchas AAA se benefician de una subordinación significativa (un 30-40% de la estructura por debajo de ellas). Las tranchas de capital (equity) reciben los flujos de caja residuales después de que se hayan pagado todas las tranchas sénior. Los tests de la cascada (tests de sobrecolateralización y de cobertura de intereses) redirigen los flujos de caja para proteger a las tranchas sénior cuando la cartera se deteriora.

### Estructura de cascada (waterfall)
Los flujos de caja se distribuyen por prelación: las tranchas sénior reciben primero los intereses y el principal, después las mezzanine y por último el capital (equity). Si el comportamiento del pool se deteriora, las tranchas inferiores absorben las pérdidas primero (la subordinación protege a las tranchas sénior). Los tests de sobrecolateralización (OC) y de cobertura de intereses (IC) activan desvíos de flujos de caja cuando se incumplen.

### OAS para productos estructurados
La OAS es esencial para los MBS porque recoge la opcionalidad de prepago. La duración modificada estándar no es apropiada para los MBS: hay que usar la duración efectiva (calculada con modelos de OAS) o la duración empírica. La simulación de Monte Carlo de trayectorias de tipos de interés y de las respuestas de prepago correspondientes es el enfoque de valoración estándar para los MBS.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| SMM a partir de CPR | SMM = 1 - (1-CPR)^(1/12) | Tasa de prepago mensual |
| CPR a partir de SMM | CPR = 1 - (1-SMM)^12 | Anualizar la tasa mensual |
| CPR según PSA (mes t, t<=30) | CPR = 6% × (t/30) × PSA/100 | Modelo de prepago con rampa |
| CPR según PSA (mes t, t>30) | CPR = 6% × PSA/100 | Modelo de prepago en meseta |
| WAL | sum(t × Principal_t) / Total Principal | Momento medio del principal |
| Precio con OAS | P = E[sum CF_t(path) / (1+s_t+OAS)^t] | Valoración de MBS |

## Ejemplos resueltos

### Ejemplo 1: convertir PSA en CPR
**Datos:** 150% PSA, mes 20
**Calcula:** el CPR y el SMM en el mes 20
**Solución:**
Al 100% PSA, mes 20: CPR = 6% × (20/30) = 4.0%
Al 150% PSA: CPR = 4.0% × 1.5 = 6.0%
SMM = 1 - (1 - 0.06)^(1/12) = 1 - (0.94)^(0.0833) = 1 - 0.99486 = 0.00514 = 0.514%

En el mes 20 al 150% PSA, aproximadamente el 0.514% del saldo remanente del pool se prepaga cada mes, lo que equivale a un 6.0% anualizado.

### Ejemplo 2: análisis de las tranchas de un CLO
**Datos:** un CLO con 500 M$ de activos totales. Trancha AAA = 325 M$ (65%), AA = 50 M$ (10%), A = 37.5 M$ (7.5%), BBB = 25 M$ (5%), BB = 12.5 M$ (2.5%), capital (equity) = 50 M$ (10%).
**Calcula:** el nivel de subordinación de la trancha AAA
**Solución:**
Subordinación por debajo de AAA = AA + A + BBB + BB + capital
= 50 M$ + 37.5 M$ + 25 M$ + 12.5 M$ + 50 M$ = 175 M$
Subordinación % = 175 M$ / 500 M$ = 35%

La trancha AAA tiene un 35% de subordinación: la cartera tendría que perder más del 35% de su valor antes de que los inversores de la trancha AAA sufran cualquier pérdida de principal. Este refuerzo crediticio sustancial es la razón por la que las tranchas AAA de los CLO han registrado históricamente cero impagos.

## Errores frecuentes
- Ignorar la convexidad negativa de los MBS: los MBS se comportan peor que los Treasuries tanto en las subidas de precios (contracción) como en las caídas (extensión)
- Usar la duración modificada para los MBS: hay que usar la duración efectiva/OAS, ya que los flujos de caja cambian con los tipos
- Suponer velocidades de prepago constantes: las velocidades varían con los tipos, la estacionalidad, la demografía de los prestatarios y la rotación del parque inmobiliario
- No entender que la mecánica de la cascada afecta de forma distinta al riesgo de cada trancha: las tranchas sénior y subordinadas de una misma emisión tienen perfiles de riesgo muy diferentes

## Referencias cruzadas
- **Renta fija soberana** (fixed-income-sovereign, incluida en esta biblioteca; originalmente en el plugin wealth-management): la curva del Tesoro y los conceptos de duración/convexidad
- **Renta fija corporativa** (fixed-income-corporate, incluida en esta biblioteca; originalmente en el plugin wealth-management): los conceptos de diferencial de crédito aplicados a los MBS no de agencia y a los CLO
- **Activos reales** (real-assets, incluida en esta biblioteca; originalmente en el plugin wealth-management): los fundamentos del mercado inmobiliario que subyacen a los MBS
- **Asignación de activos** (asset-allocation, incluida en esta biblioteca): los productos estructurados en carteras multiactivo

## Ejecución del script

```bash
uv run scripts/fixed_income_structured.py            # ejecuta la demo (usa dependencias en línea PEP 723)
uv run scripts/fixed_income_structured.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/fixed_income_structured.py            # alternativa (requiere: pip install numpy)
```

La demo imprime los cálculos cubiertos más arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para obtener una lista de las clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python fixed_income_structured.py`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
