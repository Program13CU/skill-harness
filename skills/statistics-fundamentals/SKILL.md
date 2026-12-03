---
name: statistics-fundamentals
description: "Aplica métodos estadísticos a datos financieros: estadística descriptiva, estimación de covarianzas, regresión, contraste de hipótesis y remuestreo. Úsala cuando el usuario pregunte por distribuciones de rentabilidades, correlación entre activos, cómo construir una matriz de covarianzas, cómo ejecutar una regresión CAPM, cómo contrastar si el alfa es significativo, cómo comprobar si las rentabilidades son normales o cómo estimar intervalos de confianza. Actívala también cuando el usuario mencione 'volatility', 'how correlated are these', 'fat tails', 'skewness', 'R-squared', 'beta of a fund', 'bootstrap a Sharpe ratio', 'shrinkage estimator', 'Ledoit-Wolf', o pregunte por qué su optimizador produce pesos inestables."
---

# Fundamentos de estadística

## Conceptos clave

### Convenciones y reglas de decisión

### Varianza muestral: usa n-1
Al estimar la varianza o la desviación típica a partir de una muestra de rentabilidades, divide entre `n - 1` (corrección de Bessel), no entre `n`. Dividir entre `n` infravalora sistemáticamente la dispersión. La desviación típica de las rentabilidades es la «volatilidad»; anualízala con `sigma_annual = sigma_period * sqrt(periods_per_year)` (por ejemplo, `* sqrt(12)` para datos mensuales, `* sqrt(252)` para datos diarios).

### Contraste de normalidad: Jarque-Bera y sus límites
`JB = (n/6) * (skew^2 + excess_kurtosis^2 / 4)`, que se distribuye como una chi-cuadrado con 2 grados de libertad bajo la hipótesis nula de normalidad (valor crítico al 5%: 5.99).

**Advertencia sobre la baja potencia:** con muestras pequeñas (n por debajo de unos 50), JB rara vez rechaza incluso con datos claramente no normales: no rechazar es una evidencia débil de normalidad, no una confirmación. Con muestras grandes, las series de rentabilidades financieras casi siempre rechazan por las colas gruesas y (en renta variable) la asimetría negativa. Trata el contraste como un cribado y combínalo con un examen de las magnitudes reales de asimetría y curtosis y de las observaciones extremas.

### Estimación de covarianzas y contracción de Ledoit-Wolf
La matriz de covarianzas muestral `Sigma_hat = (1/(n-1)) (X - X_bar)^T (X - X_bar)` queda mal condicionada o se vuelve singular cuando el número de activos `p` se acerca al número de observaciones `n`. Introducirla en un optimizador de media-varianza produce entonces pesos extremos e inestables que cambian ante pequeñas variaciones de los datos.

La contracción (shrinkage) mezcla la matriz muestral con un objetivo estructurado:

$$\hat{\Sigma}_{shrunk} = \delta \cdot F + (1 - \delta) \cdot \hat{\Sigma}$$

donde `F` es el objetivo (por ejemplo, la identidad escalada) y `delta` es la intensidad de contracción. Ledoit-Wolf (2004) derivan el `delta` que minimiza la distancia de Frobenius cuadrática esperada a la verdadera matriz de covarianzas, cambiando un poco de sesgo por una gran reducción de varianza, lo que produce matrices mejor condicionadas e invertibles y pesos de cartera estables.

**Nota:** la función `shrunk_covariance` del script incluido implementa una estimación *simplificada* de la intensidad de contracción, no el estimador completo de Ledoit-Wolf. Para trabajo en producción usa `sklearn.covariance.LedoitWolf`.

### Diagnóstico de regresiones (CAPM y modelos de factores)
Para la regresión CAPM de un solo factor `R_i - R_f = alpha + beta * (R_m - R_f) + epsilon`:
- `beta = rho * sigma_i / sigma_m` (sensibilidad al mercado); `alpha` es la rentabilidad excedente ajustada al riesgo.
- En una regresión de un solo factor, `R^2 = rho^2`.
- Juzga los coeficientes por sus estadísticos t (`t = coefficient / SE`); con `n - 2` grados de libertad, |t| por encima de aproximadamente 2 indica significación al 5%. Una estimación puntual de alfa positiva con |t| < 2 no es evidencia de habilidad.
- Añadir regresores siempre eleva el R cuadrado; usa el R cuadrado ajustado, el AIC/BIC o validación cruzada para protegerte del sobreajuste.

### Procedimiento de bootstrap
Remuestreo no paramétrico para obtener la distribución muestral de un estadístico cuando no hay errores estándar analíticos disponibles (ratio de Sharpe, alfa), la distribución no es normal o las muestras son pequeñas:

1. A partir de las `n` observaciones originales, extrae `B` remuestras de tamaño `n` **con reemplazo** (B = 1,000-10,000).
2. Calcula el estadístico en cada remuestra.
3. Método de percentiles: el intervalo de confianza del `(1 - alpha)` es el percentil `alpha/2` y el percentil `1 - alpha/2` de la distribución bootstrap; el error estándar bootstrap es la desviación típica de los `B` estadísticos.

Advertencia: el bootstrap i.i.d. ignora la autocorrelación y la agrupación de la volatilidad; usa bootstrap por bloques para series de rentabilidades con dependencia serial.

### Flujo de trabajo estándar de análisis

Dada una serie de rentabilidades, sigue esta secuencia:

1. **Estadísticas descriptivas** — media, volatilidad (n-1), asimetría, curtosis en exceso; anualízalas para el informe.
2. **Comprobaciones de distribución** — Jarque-Bera (ten en cuenta la advertencia sobre la baja potencia), inspecciona las magnitudes de asimetría/curtosis y los valores atípicos más extremos; decide si los métodos basados en la normalidad (VaR paramétrico, contrastes t) son defendibles.
3. **Covarianzas/correlaciones** (multiactivo) — matrices de covarianzas y de correlaciones muestrales; si `p` es grande en relación con `n`, aplica contracción antes de cualquier optimización.
4. **Diagnóstico de regresión** — regresión CAPM o de factores; informa del alfa/beta con sus estadísticos t y el R cuadrado; revisa los residuos en busca de estructura.
5. **Intervalos de confianza bootstrap** — para estadísticos sin errores estándar analíticos limpios (Sharpe, alfa, caída máxima), usa intervalos de confianza bootstrap en lugar de informar solo estimaciones puntuales.

## Ejemplos resueltos

### Ejemplo 1: Estadística descriptiva y contraste de normalidad
**Datos:** 12 rentabilidades mensuales (%): `[2.1, -0.5, 1.8, -3.2, 4.5, 0.3, -1.1, 2.7, -0.8, 3.4, 1.2, -0.6]`

```
Mean      = 9.8 / 12 = 0.8167% per month  (~9.8% annualized, simple x12)
s^2       = 52.977 / 11 = 4.816   ->   s = 2.195% per month
Ann. vol  = 2.195% * sqrt(12) = 7.60%
Skewness  = -0.045  (bias-corrected; near symmetric)
Ex. kurt  = -0.42   (bias-corrected; lighter tails than normal)

JB = (12/6) * ((-0.045)^2 + (-0.42)^2 / 4) = 0.09
```

JB = 0.09 < 5.99 (valor crítico de la chi-cuadrado al 5%, df=2): **no se rechaza** la normalidad. Con solo 12 observaciones el contraste tiene muy poca potencia: esto no es evidencia de que las rentabilidades sean realmente normales.

### Ejemplo 2: Regresión CAPM a partir de estadísticas resumidas
**Datos:** 24 observaciones mensuales. Rentabilidades excedentes del fondo: media 0.8%, desviación típica 4.2%. Rentabilidades excedentes del mercado: media 0.6%, desviación típica 3.8%. Correlación 0.85.

```
beta  = rho * sigma_i / sigma_m = 0.85 * 4.2 / 3.8 = 0.939
alpha = 0.8% - 0.939 * 0.6% = 0.236% per month (~2.84% annualized)
R^2   = rho^2 = 0.7225

Residual std = 4.2% * sqrt(1 - 0.7225) = 2.213%
SE(alpha) = 2.213% / sqrt(24) = 0.452%   ->  t(alpha) = 0.236 / 0.452 = 0.52
SE(beta)  = 2.213% / (3.8% * sqrt(23)) = 0.121  ->  t(beta) = 0.939 / 0.121 = 7.74
```

Con 22 grados de libertad, la t crítica bilateral al 5% es 2.074. La beta es muy significativa (7.74 >> 2.074); el alfa **no** es significativo (0.52 < 2.074): a pesar de la estimación puntual positiva, la muestra no puede distinguirlo de cero.

## Errores frecuentes
- Usar la varianza poblacional en lugar de la varianza muestral: usa siempre `n - 1` (corrección de Bessel) al estimar a partir de una muestra.
- Suponer normalidad cuando las rentabilidades financieras tienen colas gruesas: las rentabilidades de renta variable suelen mostrar asimetría negativa y curtosis en exceso positiva; los modelos basados en la normalidad (VaR estándar) infravaloran el riesgo de cola. Usa la t de Student o métodos no paramétricos.
- Ignorar la no estacionariedad: las distribuciones de rentabilidades cambian con el tiempo (cambios de régimen, agrupación de la volatilidad). La estimación con ventanas móviles o un GARCH pueden ser más apropiados que la estadística de la muestra completa.
- Sobreajustar con demasiados regresores: el R cuadrado siempre sube al añadir factores; usa el R cuadrado ajustado, criterios de información o validación cruzada.
- Matrices de covarianzas inestables con muestras pequeñas: cuando `p` se acerca o supera a `n`, aplica la contracción de Ledoit-Wolf o modelos de covarianzas basados en factores antes de optimizar.

## Ejecución del script
`scripts/statistics_fundamentals.py` ofrece una clase `StatisticsFundamentals` con métodos estáticos `descriptive_stats`, `covariance_matrix`, `correlation_matrix`, `shrunk_covariance` (Ledoit-Wolf simplificado; véase la nota anterior), `ols_regression`, `rolling_regression`, `bootstrap_mean` y `jarque_bera_test`.

- Ejecución: `uv run scripts/statistics_fundamentals.py` (los metadatos en línea de PEP 723 resuelven numpy y scipy), o `python3 scripts/statistics_fundamentals.py` con numpy/scipy instalados.
- Una ejecución sin argumentos (o con `--verify`) imprime una demo sobre datos sintéticos **y** verifica los valores del Ejemplo 1 resuelto anterior (media 0.8167, desviación típica 2.195, JB 0.09 en la serie de 12 meses), saliendo con código distinto de cero si algo no coincide.
- `--help` lista los métodos disponibles y el uso por importación.
- Para uso programático, importa en lugar de ejecutar: `from statistics_fundamentals import StatisticsFundamentals`, y luego llama, por ejemplo, a `StatisticsFundamentals.descriptive_stats(...)`.

## Referencias cruzadas
- **Cálculo de rentabilidades** (return-calculations, skill incluida en esta biblioteca; originalmente en el plugin *core*): rentabilidades medias aritméticas y geométricas, y rentabilidades logarítmicas para la modelización estadística
- **Valor del dinero en el tiempo** (time-value-of-money, skill incluida en esta biblioteca; originalmente en el plugin *core*): estimación de la tasa de descuento mediante la regresión CAPM; los cálculos de VAN y TIR usan entradas estadísticas
- **Inversión por factores** (factor-investing, skill incluida en esta biblioteca; originalmente en el plugin *wealth-management*): extiende la regresión CAPM/MCO de un solo factor a los modelos multifactoriales Fama-French para la atribución de alfa y la evaluación de fondos
- **Análisis de estados financieros** (financial-statements, skill incluida en esta biblioteca; originalmente en el plugin *wealth-management*): aplica la estadística descriptiva y el análisis de tendencias a los ratios financieros y a las comparaciones con pares

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
