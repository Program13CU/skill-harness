---
name: volatility-modeling
description: "Modela, pronostica e interpreta la volatilidad mediante modelos de series temporales y medidas implícitas en las opciones. Úsala cuando el usuario pregunte por EWMA, modelos GARCH, volatilidad implícita, superficies de volatilidad, estructura temporal de la volatilidad o el VIX. Actívala también cuando los usuarios mencionen 'volatility smile', 'volatility skew', 'realized vs implied vol', 'volatility risk premium', 'vol clustering', 'mean-reverting volatility', 'options pricing inputs', 'RiskMetrics', 'decay factor', o pregunten cómo pronosticar la volatilidad futura para la gestión de riesgos."
---

# Modelización de la volatilidad

## Conceptos fundamentales

### EWMA (media móvil ponderada exponencialmente)
Un modelo de volatilidad sencillo que otorga más peso a las observaciones recientes. RiskMetrics popularizó este enfoque con un factor de decaimiento estándar.

```
sigma^2_t = lambda * sigma^2_{t-1} + (1 - lambda) * r^2_{t-1}
```

donde:
- lambda = factor de decaimiento (estándar de RiskMetrics: 0,94 para datos diarios, 0,97 para datos mensuales)
- r_{t-1} = rentabilidad del periodo t-1 (normalmente sin media, aunque para rentabilidades diarias a menudo se supone que la media es cero)
- sigma^2_{t-1} = estimación de la varianza del periodo anterior

**Propiedades:**
- Asigna ponderaciones con decaimiento exponencial a las rentabilidades al cuadrado pasadas.
- La ventana efectiva es de aproximadamente 1/(1 - lambda) observaciones. Para lambda = 0,94, la ventana efectiva es de aproximadamente 17 días.
- No hay reversión a la media: el modelo equivale a un IGARCH (GARCH integrado) en el que alpha + beta = 1. Los shocks de volatilidad persisten indefinidamente.
- Es sencillo de implementar y solo requiere un parámetro.

### GARCH(1,1)
El modelo GARCH (Generalized Autoregressive Conditional Heteroskedasticity) añade un término constante que induce reversión a la media en la volatilidad.

```
sigma^2_t = omega + alpha * r^2_{t-1} + beta * sigma^2_{t-1}
```

donde:
- omega > 0: término constante (determina el nivel de varianza a largo plazo)
- alpha >= 0: coeficiente de reacción (sensibilidad a los shocks recientes)
- beta >= 0: coeficiente de persistencia (memoria de la varianza pasada)

**Condición de estacionariedad:** alpha + beta < 1. Esto garantiza que el proceso sea estacionario en covarianza y revierta a la media.

**Varianza a largo plazo (incondicional):**

```
V_L = omega / (1 - alpha - beta)
```

Volatilidad anualizada a largo plazo: sigma_L = sqrt(V_L * 252).

**Persistencia:** la cantidad alpha + beta mide la rapidez con la que la volatilidad revierte a su nivel de largo plazo. Una persistencia mayor implica una reversión a la media más lenta.

**Semivida de los shocks de volatilidad:** el número de periodos que tarda un shock de volatilidad en reducirse a la mitad:

```
h = -ln(2) / ln(alpha + beta)
```

Como alpha + beta < 1, entonces ln(alpha + beta) < 0, y h es positivo.

**Pronósticos a varios pasos:** el pronóstico GARCH(1,1) a h pasos:

```
E[sigma^2_{t+h}] = V_L + (alpha + beta)^h * (sigma^2_t - V_L)
```

El pronóstico converge a V_L cuando h tiende a infinito.

### Volatilidad implícita
El valor de volatilidad que, al introducirlo en un modelo de valoración de opciones (normalmente Black-Scholes), produce un precio teórico igual al precio de mercado observado.

Para una opción de compra europea bajo Black-Scholes:

```
C = S * N(d1) - K * exp(-rT) * N(d2)

d1 = [ln(S/K) + (r + sigma^2/2) * T] / (sigma * sqrt(T))
d2 = d1 - sigma * sqrt(T)
```

La volatilidad implícita es la sigma que resuelve C_model(sigma) = C_market. No existe solución en forma cerrada; debe hallarse numéricamente (por ejemplo, Newton-Raphson, bisección).

### Sonrisa y sesgo de volatilidad
En la práctica, la volatilidad implícita varía según el precio de ejercicio, lo que contradice el supuesto de volatilidad constante de Black-Scholes.

- **Sonrisa de volatilidad (volatility smile):** la VI es mayor tanto para las opciones muy dentro del dinero como para las muy fuera del dinero, formando una curva en U. Es habitual en los mercados de divisas.
- **Sesgo de volatilidad (volatility skew o smirk):** la VI aumenta para precios de ejercicio más bajos (las puts OTM tienen una VI mayor que las calls OTM). Es el patrón dominante en los mercados de renta variable y refleja la demanda de protección a la baja y la realidad de las colas izquierdas gruesas.
- **El sesgo suele cuantificarse** como la diferencia de VI entre una put con delta 25 y una call con delta 25, o entre precios de ejercicio con un moneyness del 90 % y del 110 %.

### Estructura temporal de la volatilidad
La volatilidad implícita varía según las fechas de vencimiento de las opciones.

- **Normal (con pendiente ascendente):** las opciones a más largo plazo tienen una VI mayor. Refleja que la incertidumbre aumenta con el tiempo.
- **Invertida (con pendiente descendente):** la VI a corto plazo supera a la VI a largo plazo. Es habitual en periodos de tensión de mercado, cuando la incertidumbre a corto plazo se dispara (por ejemplo, en torno a resultados empresariales, elecciones o crisis).
- **Con joroba (humped):** la VI alcanza su máximo en un vencimiento intermedio. Puede darse en torno a un acontecimiento concreto previsto.

### Superficie de volatilidad
La superficie bidimensional de la volatilidad implícita en función tanto del precio de ejercicio (o delta/moneyness) como del vencimiento. La superficie de volatilidad es la representación más completa de la visión del mercado de opciones sobre la incertidumbre futura.

Los profesionales interpolan la superficie para valorar opciones en combinaciones arbitrarias de precio de ejercicio y vencimiento. La dinámica de la superficie (cómo se desplaza, se inclina y se curva) es esencial para la gestión del riesgo de una cartera de opciones.

### Volatilidad realizada frente a implícita: la prima de riesgo de volatilidad
La volatilidad implícita supera sistemáticamente, por término medio, a la volatilidad realizada posterior. Esa diferencia es la **prima de riesgo de volatilidad (volatility risk premium, VRP)**.

```
VRP = IV - RV_subsequent
```

La VRP existe porque los inversores están dispuestos a pagar una prima por las opciones (seguro), y los vendedores de opciones exigen una compensación por asumir el riesgo de cola. La VRP suele ser positiva y ha sido una fuente persistente de rentabilidad para los vendedores de volatilidad.

Consideraciones clave:
- La VRP varía con el tiempo y es mayor en periodos de tensión de mercado.
- Vender volatilidad (capturar la VRP) aporta una prima estable, pero está expuesto a pérdidas grandes y poco frecuentes.
- La VRP puede volverse negativa durante acontecimientos extremos.

### Índice VIX
El índice de volatilidad de CBOE mide la expectativa del mercado sobre la volatilidad a 30 días vista, derivada de los precios de las opciones del S&P 500.

- El VIX se cotiza en puntos porcentuales anualizados (por ejemplo, VIX = 20 significa aproximadamente un 20 % de volatilidad anualizada esperada).
- El VIX se calcula a partir de una amplia franja de opciones put y call OTM, no a partir del modelo de Black-Scholes.
- Niveles del VIX: 12-15 = bajo/complaciente, 15-20 = normal, 20-30 = elevado, 30+ = tensión alta, 40+ = crisis.
- El VIX tiene fuertes propiedades de reversión a la media y tiende a dispararse durante las ventas masivas del mercado ("indicador del miedo").

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Varianza EWMA | sigma^2_t = lambda * sigma^2_{t-1} + (1-lambda) * r^2_{t-1} | Pronóstico sencillo de volatilidad |
| Varianza GARCH(1,1) | sigma^2_t = omega + alpha * r^2_{t-1} + beta * sigma^2_{t-1} | Pronóstico de volatilidad con reversión a la media |
| Varianza de largo plazo GARCH | V_L = omega / (1 - alpha - beta) | Nivel de varianza incondicional |
| Semivida GARCH | h = -ln(2) / ln(alpha + beta) | Velocidad de reversión a la media |
| Pronóstico GARCH a h pasos | V_L + (alpha+beta)^h * (sigma^2_t - V_L) | Pronóstico de volatilidad a varios periodos |
| Call de Black-Scholes | S * N(d1) - K * exp(-rT) * N(d2) | Valoración de opciones (extracción de la VI) |
| Prima de riesgo de volatilidad | IV - RV_subsequent | Prima obtenida por los vendedores de volatilidad |
| Ventana efectiva EWMA | aproximadamente 1 / (1 - lambda) | Periodo de lookback implícito |

## Ejemplos resueltos

### Ejemplo 1: actualización de la varianza EWMA
**Datos:** la estimación de la varianza de ayer sigma^2_{t-1} = 0,0004 (volatilidad diaria = 2 %), la rentabilidad de ayer r_{t-1} = -3 % (es decir, r = -0,03) y lambda = 0,94.

**Calcula:** la estimación de la varianza EWMA de hoy y la volatilidad diaria.

**Solución:**

```
sigma^2_t = 0.94 * 0.0004 + (1 - 0.94) * (-0.03)^2
          = 0.94 * 0.0004 + 0.06 * 0.0009
          = 0.000376 + 0.000054
          = 0.000430
```

Volatilidad diaria:

```
sigma_t = sqrt(0.000430) = 0.02074 = 2.074%
```

La gran rentabilidad negativa (-3 %) hizo que la estimación de volatilidad aumentara del 2,0 % al 2,074 %. La EWMA reaccionó al shock, pero el elevado lambda (0,94) amortiguó la reacción.

### Ejemplo 2: volatilidad de largo plazo y semivida de GARCH(1,1)
**Datos:** parámetros GARCH(1,1) estimados a partir de rentabilidades diarias del S&P 500: omega = 0,000002, alpha = 0,08, beta = 0,91.

**Calcula:** la varianza diaria de largo plazo, la volatilidad anualizada de largo plazo y la semivida de los shocks de volatilidad.

**Solución:**

**Comprobación de estacionariedad:** alpha + beta = 0,08 + 0,91 = 0,99 < 1 (estacionario, pero muy persistente).

**Varianza de largo plazo:**

```
V_L = 0.000002 / (1 - 0.99) = 0.000002 / 0.01 = 0.0002
```

**Volatilidad diaria de largo plazo:**

```
sigma_L = sqrt(0.0002) = 0.01414 = 1.414%
```

**Anualizada:**

```
sigma_annual = 0.01414 * sqrt(252) = 22.45%
```

**Semivida:**

```
h = -ln(2) / ln(0.99) = -0.6931 / (-0.01005) = 68.97 ~ 69 días de negociación
```

Interpretación: tras un shock de volatilidad, se necesitan aproximadamente 69 días de negociación (unos 3 meses) para que la volatilidad excedente se reduzca a la mitad. Esta alta persistencia (alpha + beta = 0,99) es típica de las rentabilidades de los índices de renta variable.

### Ejemplo 3: interpretación de la volatilidad implícita
**Datos:** una acción cotiza a 100 $. Una call ATM a 3 meses (K = 100 $) cotiza a 6,50 $. El tipo libre de riesgo es del 5 %. Con Black-Scholes, se determina (mediante un solver numérico) que la volatilidad implícita es del 30 %.

**Calcula:** ¿qué nos indica esto y cómo se compara con una volatilidad realizada del 22 %?

**Solución:**

La volatilidad implícita del 30 % representa el pronóstico consensuado del mercado sobre la volatilidad anualizada en los próximos 3 meses, tal como está incorporado en los precios de las opciones.

Comparándola con la volatilidad realizada (histórica) del 22 %:

```
VRP = IV - RV = 30% - 22% = 8%
```

La diferencia positiva de 8 puntos porcentuales es la prima de riesgo de volatilidad. Interpretaciones posibles:
- El mercado espera que la volatilidad suba por encima de los niveles realizados recientes.
- Los vendedores de opciones exigen una prima por asumir el riesgo de cola.
- Puede haber un acontecimiento próximo (resultados, decisión regulatoria) que provoque un repunte de la volatilidad.

Una estrategia sistemática de venta de volatilidad vendería esta opción, esperando beneficiarse de la VRP si la volatilidad realizada se mantiene cerca del 22 %. Sin embargo, el vendedor asume el riesgo de que la volatilidad realizada pueda superar el 30 %.

## Errores frecuentes
- **Estacionariedad de GARCH:** alpha + beta debe ser estrictamente menor que 1 para que el proceso GARCH(1,1) sea estacionario en covarianza. Si alpha + beta >= 1, la varianza de largo plazo no está definida y el modelo es un IGARCH (o explosivo). Comprueba siempre esta condición después de la estimación.
- **La EWMA no revierte a la media:** la EWMA equivale a un IGARCH (alpha + beta = 1), por lo que los shocks de volatilidad nunca decaen. Esto hace que la EWMA no sea adecuada para pronósticos de volatilidad a largo horizonte, donde se espera reversión a la media.
- **La volatilidad implícita depende del modelo:** la VI extraída con Black-Scholes supone rentabilidades log-normales, volatilidad constante, negociación continua y ausencia de saltos. La "sonrisa" y el "sesgo" existen precisamente porque estos supuestos se incumplen. La VI es una convención de cotización, no un pronóstico verdadero.
- **Confundir la volatilidad histórica con la prospectiva:** la volatilidad histórica (realizada) mide lo que ha ocurrido. La volatilidad implícita refleja las expectativas del mercado sobre el futuro. Responden a preguntas distintas y pueden divergir sustancialmente.
- **Usar GARCH diario para pronósticos a largo horizonte sin ajustar la estructura temporal:** los pronósticos GARCH diarios convergen a la varianza incondicional en horizontes largos. Utiliza la fórmula de pronóstico a varios pasos E[sigma^2_{t+h}] = V_L + (alpha+beta)^h * (sigma^2_t - V_L) y agrega de forma adecuada.
- **Sobreajustar los modelos GARCH:** los modelos GARCH(p,q) de orden superior o sus extensiones (EGARCH, TGARCH, GJR-GARCH) pueden sobreajustarse dentro de la muestra. GARCH(1,1) es sorprendentemente difícil de batir fuera de la muestra en la mayoría de las series de rentabilidades financieras. Empieza con GARCH(1,1) y justifica cualquier complejidad añadida.
- **Selección de lambda en la EWMA:** la elección de lambda afecta significativamente a la capacidad de respuesta. lambda = 0,94 responde con rapidez a los shocks (ventana efectiva de aproximadamente 17 días); lambda = 0,97 es más suave (ventana efectiva de aproximadamente 33 días). La elección debe ajustarse al horizonte de la aplicación.

## Referencias cruzadas
- **Análisis de riesgo histórico** (plugin wealth-management): los estimadores de volatilidad de cierre a cierre, Parkinson y Yang-Zhang proporcionan las referencias de volatilidad realizada con las que se comparan los pronósticos GARCH y la volatilidad implícita.
- **Análisis de riesgo prospectivo** (plugin wealth-management): los pronósticos de volatilidad de la EWMA y de GARCH son entradas directas para los cálculos de VaR paramétrico y de Monte Carlo.
- **Métricas de rendimiento ajustado al riesgo** (plugin wealth-management): las estimaciones de volatilidad afectan a los denominadores del Sharpe, el Sortino y otros ratios ajustados al riesgo. Utilizar volatilidad prospectiva (GARCH) puede producir ratios de rendimiento condicionales.

## Ejecución del script

```
uv run scripts/volatility_modeling.py
```

La cabecera PEP 723 resuelve automáticamente las dependencias numpy y scipy. Como alternativa, ejecuta `python3 scripts/volatility_modeling.py` después de `pip install numpy scipy`.

- Una ejecución sin argumentos imprime una demostración sobre rentabilidades sintéticas con dinámica GARCH: volatilidad EWMA, estimación GARCH(1,1) y pronósticos a varios pasos, volatilidad realizada y de Parkinson, estructura temporal y un cono de volatilidad.
- `--verify` vuelve a ejecutar los cálculos clave y comprueba que las salidas coinciden con los ejemplos resueltos de esta skill (imprime PASS/FAIL y sale con un código distinto de cero si no coinciden).
- `--help` enumera la clase y los métodos disponibles.

El archivo está pensado principalmente para importarse como módulo, por ejemplo: `from volatility_modeling import VolatilityModeling`.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
