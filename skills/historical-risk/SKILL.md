---
name: historical-risk
description: "Cuantifica el riesgo realizado a partir de datos históricos mediante estimadores de volatilidad, análisis de caídas (drawdown) y métricas de riesgo a la baja. Úsala cuando el usuario pregunte por volatilidad histórica, caída máxima, duración de la caída, VaR histórico, desviación a la baja, semivarianza o error de seguimiento. Actívala también cuando los usuarios mencionen 'how risky has this been', 'worst decline', 'Parkinson estimator', 'Yang-Zhang', 'peak-to-trough loss', 'recovery time', 'annualized volatility', o pregunten cómo medir el riesgo pasado de una inversión."
---

# Análisis de riesgo histórico

## Conceptos fundamentales

### Volatilidad de cierre a cierre
El estimador de volatilidad más simple y más común. Se calcula la desviación estándar de las rentabilidades logarítmicas y se anualiza.

```
sigma_annual = sigma_daily * sqrt(N)
```

donde N = número de periodos de negociación por año (habitualmente 252 para datos diarios, 52 para semanales y 12 para mensuales).

Se prefieren las rentabilidades logarítmicas: r_t = ln(P_t / P_{t-1}).

### Estimador de Parkinson (máximo-mínimo)
Utiliza los precios máximo y mínimo intradía para capturar la volatilidad intradía que la volatilidad de cierre a cierre no recoge. Es más eficiente que la de cierre a cierre cuando el proceso real es continuo.

```
sigma^2_Park = (1 / (4 * n * ln(2))) * sum( ln(H_i / L_i)^2 )
```

Este estimador es aproximadamente 5 veces más eficiente que el de cierre a cierre para un proceso de difusión, pero está sesgado a la baja cuando hay saltos o cuando el rango está discretizado.

### Estimador de Yang-Zhang
Combina los componentes nocturno (cierre a apertura), de apertura a cierre y de Rogers-Satchell. No tiene sesgo para procesos con deriva y saltos de apertura.

```
sigma^2_YZ = sigma^2_overnight + k * sigma^2_open-to-close + (1 - k) * sigma^2_RS
```

donde k se elige para minimizar la varianza del estimador:

```
k = 0.34 / (1.34 + (n + 1) / (n - 1))
```

con n el número de observaciones, y sigma^2_RS es el estimador de Rogers-Satchell, que utiliza los cuatro precios OHLC de cada periodo.

### Análisis de caídas (drawdown)
La caída en el momento t mide el descenso desde el máximo acumulado:

```
DD_t = (Peak_t - Value_t) / Peak_t
```

donde Peak_t = max(Value_s) para todo s <= t.

- **Caída máxima (MDD, Maximum Drawdown):** MDD = max(DD_t) durante el periodo de evaluación.
- **Duración de la caída:** el número de periodos desde un máximo hasta que se alcanza un nuevo máximo.
- **Tiempo de recuperación:** el número de periodos desde el mínimo hasta volver al nivel del máximo anterior.

### VaR histórico
El Valor en Riesgo no paramétrico (empírico) es simplemente el percentil alfa de la distribución histórica de rentabilidades. No se hace ninguna hipótesis sobre la distribución.

```
VaR_alpha = -Percentile(R, alpha)
```

Por ejemplo, el VaR al 95% utiliza el percentil 5 de las rentabilidades. El signo negativo es una convención para que el VaR se exprese como un número de pérdida positivo.

### Desviación a la baja
Mide la dispersión de las rentabilidades por debajo de una Rentabilidad Mínima Aceptable (MAR, Minimum Acceptable Return):

```
sigma_d = sqrt( (1/n) * sum( min(R_i - MAR, 0)^2 ) )
```

Elecciones habituales para la MAR: 0%, la tasa libre de riesgo o la rentabilidad media.

### Error de seguimiento
Desviación estándar de la diferencia entre las rentabilidades de la cartera y las del índice de referencia, anualizada:

```
TE = std(R_p - R_b) * sqrt(N)
```

Esto mide con qué constancia la cartera replica (o se desvía de) su índice de referencia.

### Semivarianza
Varianza calculada utilizando solo las rentabilidades por debajo de la media (o por debajo de un umbral):

```
SV = (1/n) * sum( min(R_i - mean(R), 0)^2 )
```

La semivarianza aísla el riesgo a la baja y es la base del ratio de Sortino (véase Métricas de rendimiento ajustado al riesgo).

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Volatilidad anualizada | sigma_ann = sigma_period * sqrt(N) | Convertir la volatilidad del periodo en volatilidad anual |
| Rentabilidad logarítmica | r_t = ln(P_t / P_{t-1}) | Calcular rentabilidades compuestas de forma continua |
| Varianza de Parkinson | sigma^2 = (1 / (4n ln2)) * sum(ln(H/L)^2) | Volatilidad a partir de datos de máximo-mínimo |
| Caída (drawdown) | DD_t = (Peak_t - Value_t) / Peak_t | Medir el descenso de máximo a mínimo |
| Caída máxima | MDD = max(DD_t) | Peor descenso histórico |
| VaR histórico (95%) | 5th percentile of return series | Estimación de pérdida no paramétrica |
| Desviación a la baja | sigma_d = sqrt((1/n) * sum(min(R_i - MAR, 0)^2)) | Riesgo asimétrico por debajo de la MAR |
| Error de seguimiento | TE = std(R_p - R_b) * sqrt(N) | Desviación de la cartera frente al índice de referencia |
| Semivarianza | (1/n) * sum(min(R_i - mean(R), 0)^2) | Varianza por debajo de la media |

## Ejemplos resueltos

### Ejemplo 1: Volatilidad anualizada a partir de rentabilidades diarias
**Datos:** una acción tiene rentabilidades logarítmicas diarias con una desviación estándar muestral del 1,2%. Supón 252 días de negociación al año.

**Calcula:** la volatilidad anualizada.

**Solución:**

```
sigma_annual = 0.012 * sqrt(252)
             = 0.012 * 15.875
             = 0.1905
             ~ 19.05%
```

La volatilidad anualizada de la acción es aproximadamente del 19%.

### Ejemplo 2: Caída máxima a partir de una serie de precios
**Datos:** el valor liquidativo de un fondo sigue esta trayectoria a lo largo de seis meses: $120, $135, $150, $130, $105, $125.

**Calcula:** la caída máxima e identifica el máximo y el mínimo.

**Solución:**

Máximos acumulados: $120, $135, $150, $150, $150, $150.

Caídas en cada punto:
- $120: (120-120)/120 = 0%
- $135: (135-135)/135 = 0%
- $150: (150-150)/150 = 0%
- $130: (150-130)/150 = 13,3%
- $105: (150-105)/150 = 30,0%
- $125: (150-125)/150 = 16,7%

**Caída máxima = 30,0%**, que va del máximo de $150 al mínimo de $105. En la última observación ($125), la caída todavía no se ha recuperado por completo.

### Ejemplo 3: VaR histórico
**Datos:** 500 rentabilidades diarias ordenadas de la peor a la mejor. La vigesimoquinta peor rentabilidad es -2,8% y la vigesimosexta peor es -2,6%.

**Calcula:** el VaR histórico a 1 día con un 95% de confianza.

**Solución:**

El percentil 5 corresponde a la observación número 25 de 500 (500 * 0,05 = 25).

```
VaR_95% = -(-2.8%) = 2.8%
```

Interpretación: según la distribución histórica, en el 95% de los días no se espera que la pérdida supere el 2,8%.

## Errores frecuentes
- **No anualizar la volatilidad correctamente:** la volatilidad escala con la raíz cuadrada del tiempo (se multiplica por sqrt(N)), no de forma lineal. Multiplicar la volatilidad diaria por 252 en lugar de por sqrt(252) produce cifras desmesuradamente infladas.
- **Mezclar días naturales y días de negociación de forma inconsistente:** al anualizar, usa 252 días de negociación (no 365 días naturales) para los mercados de renta variable. Los mercados de renta fija y algunos mercados internacionales pueden ser distintos.
- **Sesgo de supervivencia en los datos históricos:** los conjuntos de datos que excluyen valores excluidos de cotización o fallidos infravaloran el riesgo realizado.
- **Sensibilidad al periodo de observación (lookback):** un periodo de observación de 1 año recoge regímenes de riesgo distintos de los de un periodo de 5 años. Indica siempre la ventana de observación y valora si abarca condiciones de mercado relevantes.
- **Confundir la dirección del nivel de confianza del VaR:** el VaR al 95% corresponde al percentil 5 de las rentabilidades (la cola de pérdidas). El «95%» se refiere al nivel de confianza, no al percentil de ganancias.
- **Rentabilidades logarítmicas frente a rentabilidades simples:** para estimar la volatilidad se prefieren las rentabilidades logarítmicas porque son aditivas en el tiempo. Para informar de la rentabilidad acumulada, las rentabilidades simples son más intuitivas.

## Referencias cruzadas
- **Métricas de rendimiento ajustado al riesgo** (performance-metrics): utiliza la volatilidad, la desviación a la baja, el error de seguimiento y la caída máxima como denominadores en los ratios ajustados por riesgo (Sharpe, Sortino, ratio de información, Calmar).
- **forward-risk** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): el VaR histórico y la volatilidad histórica sirven de datos de entrada para los modelos de VaR prospectivos y las pruebas de estrés.
- **volatility-modeling** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): los modelos EWMA y GARCH amplían los estimadores de volatilidad histórica simples que se tratan aquí hacia marcos de previsión.
- **retirement-decumulation** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): el historial de caídas y de volatilidad determina el riesgo de secuencia de rentabilidades en las carteras en fase de retirada
## Ejecución del script
Ejecútalo con `uv run scripts/historical_risk.py` (la cabecera PEP 723 resuelve numpy automáticamente) o con `python3 scripts/historical_risk.py` después de `pip install numpy scipy`. Una ejecución sin argumentos imprime un análisis de riesgo completo (volatilidad anualizada y de Parkinson, caída máxima con su cronología, VaR histórico al 95%/99%, desviación a la baja, semivarianza, error de seguimiento y volatilidad móvil) sobre datos sintéticos generados con semilla y con un evento de caída inyectado. Usa `--verify` para comprobar que las salidas coinciden con los ejemplos resueltos de esta skill y con los valores esperados de la demo (código de salida 0 en PASS) y `--help` para ver una panorámica de la clase. El archivo está pensado principalmente para importarse como módulo (por ejemplo, `from historical_risk import HistoricalRiskAnalyzer`).

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
