---
name: performance-metrics
description: "Evalúa el rendimiento de una inversión en términos ajustados al riesgo mediante ratios estándar del sector y análisis de captura. Úsala cuando el usuario pregunte por el ratio de Sharpe, el ratio de Sortino, el ratio de información (Information Ratio), el ratio de Treynor, el ratio de Calmar, el ratio Omega o la captura al alza/a la baja. Actívala también cuando los usuarios mencionen 'risk-adjusted returns', 'return per unit of risk', 'M-squared', 'is this fund worth the volatility', 'how to compare two managers', 'capture ratio', o pregunten qué inversión obtuvo mejor resultado después de tener en cuenta el riesgo (rendimientos ajustados al riesgo, rentabilidad por unidad de riesgo, M-cuadrado, si merece la pena la volatilidad de este fondo, cómo comparar a dos gestores, ratio de captura)."
---

# Métricas de rendimiento

## Conceptos fundamentales

### Ratio de Sharpe
La medida de rendimiento ajustado al riesgo más utilizada. Divide el exceso de rentabilidad (sobre la tasa libre de riesgo) entre la volatilidad total.

```
SR = (R_p - R_f) / sigma_p
```

- R_p: rentabilidad anualizada de la cartera
- R_f: tasa libre de riesgo anualizada
- sigma_p: volatilidad anualizada de la cartera (desviación estándar de las rentabilidades)

Un ratio de Sharpe más alto indica más rentabilidad por unidad de riesgo total. Referencias habituales: SR < 0,5 es pobre, 0,5-1,0 es aceptable, > 1,0 es sólido, > 2,0 es excepcional.

**Anualización:** si se calcula con datos mensuales, SR_anual = SR_mensual * sqrt(12).

### Ratio de Sortino
Sustituye la volatilidad total por la desviación a la baja, penalizando solo la volatilidad perjudicial (rentabilidades por debajo de una Rentabilidad Mínima Aceptable, MAR por sus siglas en inglés).

```
Sortino = (R_p - R_f) / sigma_downside
```

donde sigma_downside = sqrt((1/n) * sum(min(R_i - MAR, 0)^2)).

Elecciones habituales de MAR: 0%, la tasa libre de riesgo o una rentabilidad objetivo. Indica siempre qué MAR se utiliza y usa el mismo punto de referencia en el numerador que en la desviación a la baja: si la MAR no es la tasa libre de riesgo, el numerador debe ser (R_p - MAR), no (R_p - R_f). Mezclar puntos de referencia hace que el ratio sea internamente incoherente.

### Ratio de información
Mide la rentabilidad activa (alfa) por unidad de riesgo activo (error de seguimiento o tracking error) respecto a un índice de referencia.

```
IR = (R_p - R_b) / TE
```

donde TE = std(R_p - R_b) * sqrt(N).

Un IR superior a 0,5 se considera generalmente bueno; por encima de 1,0 es excepcional y difícil de sostener.

### Ratio de Treynor
Mide el exceso de rentabilidad por unidad de riesgo sistemático (beta) en lugar del riesgo total.

```
Treynor = (R_p - R_f) / beta_p
```

Es útil para evaluar carteras diversificadas en las que el riesgo idiosincrásico ya se ha diversificado. Para posiciones no diversificadas, el ratio de Sharpe es más apropiado.

### Ratio de Calmar
Relaciona la rentabilidad anualizada con la peor caída de pico a valle (drawdown máximo).

```
Calmar = CAGR / |MaxDrawdown|
```

Un ratio de Calmar superior a 1,0 significa que la rentabilidad anualizada supera la caída máxima. Este ratio es popular entre los CTA y los inversores en fondos de cobertura. Normalmente se calcula sobre una ventana de 3 años.

### Ratio Omega
Un ratio de ganancias y pérdidas que considera toda la distribución de rentabilidades por encima y por debajo de un umbral tau.

```
Omega(tau) = integral desde tau hasta +inf de [1 - F(r)] dr
             / integral desde -inf hasta tau de F(r) dr
```

donde F(r) es la función de distribución acumulada de las rentabilidades.

En la práctica, se calcula así:

```
Omega(tau) = sum(max(R_i - tau, 0)) / sum(max(tau - R_i, 0))
```

Omega > 1 significa que las ganancias esperadas por encima de tau superan las pérdidas esperadas por debajo de tau. A diferencia del Sharpe, Omega captura la forma completa de la distribución (asimetría, curtosis).

### Ratios de captura al alza y a la baja
Miden cómo participa la cartera en los mercados alcistas y bajistas del índice de referencia.

```
Captura al alza   = R_p(en meses al alza) / R_b(en meses al alza) * 100
Captura a la baja = R_p(en meses a la baja) / R_b(en meses a la baja) * 100
Ratio de captura  = Captura al alza / Captura a la baja
```

Perfil ideal: Captura al alza > 100% y Captura a la baja < 100%, lo que da un ratio de captura > 1. Los "meses al alza" y los "meses a la baja" se definen, respectivamente, por si la rentabilidad del índice de referencia es positiva o negativa.

### M-cuadrado (Modigliani-Modigliani)
Expresa la rentabilidad ajustada al riesgo en las mismas unidades que la rentabilidad, apalancando o desapalancando la cartera para igualar la volatilidad del índice de referencia.

```
M^2 = R_f + SR_p * sigma_b
    = R_f + ((R_p - R_f) / sigma_p) * sigma_b
```

Interpretación: "si esta cartera se escalara para tener la misma volatilidad que el índice de referencia, habría rentado el M-cuadrado". Esto la hace directamente comparable con las rentabilidades del índice de referencia.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Ratio de Sharpe | (R_p - R_f) / sigma_p | Rentabilidad por unidad de riesgo total |
| Ratio de Sortino | (R_p - R_f) / sigma_downside | Rentabilidad por unidad de riesgo a la baja |
| Ratio de información | (R_p - R_b) / TE | Rentabilidad activa por unidad de riesgo activo |
| Ratio de Treynor | (R_p - R_f) / beta_p | Rentabilidad por unidad de riesgo sistemático |
| Ratio de Calmar | CAGR / |MaxDD| | Rentabilidad por unidad de riesgo de caída |
| Ratio Omega | sum(max(R_i - tau, 0)) / sum(max(tau - R_i, 0)) | Ratio de ganancias y pérdidas de la distribución completa |
| Captura al alza | R_p(al alza) / R_b(al alza) * 100 | Participación en mercados al alza |
| Captura a la baja | R_p(a la baja) / R_b(a la baja) * 100 | Participación en mercados a la baja |
| M-cuadrado | R_f + SR_p * sigma_b | Rentabilidad ajustada al riesgo en unidades de rentabilidad |

## Ejemplos resueltos

### Ejemplo 1: cálculo del ratio de Sharpe
**Datos:** un fondo rentó un 12% anualizado, la tasa libre de riesgo es del 4% y la volatilidad anualizada del fondo es del 15%.

**Calcula:** el ratio de Sharpe.

**Solución:**

```
SR = (0.12 - 0.04) / 0.15
   = 0.08 / 0.15
   = 0.533
```

El fondo obtuvo 0,533 unidades de exceso de rentabilidad por unidad de riesgo. Esto está en el rango "aceptable", pero por debajo de 1,0.

### Ejemplo 2: comparar fondos con Sharpe y Sortino
**Datos:**
- Fondo A: Sharpe = 0,8, Sortino = 1,2
- Fondo B: Sharpe = 0,7, Sortino = 1,5

**Calcula:** qué fondo es mejor para un inversor con aversión a las caídas.

**Solución:**

El fondo A tiene un ratio de Sharpe más alto (0,8 frente a 0,7), lo que indica un mejor rendimiento ajustado al riesgo total. Sin embargo, el fondo B tiene un ratio de Sortino notablemente más alto (1,5 frente a 1,2), lo que significa que ofrece bastante más rentabilidad por unidad de riesgo a la baja.

La divergencia implica que la volatilidad del fondo B está más sesgada al alza: su volatilidad total incluye más volatilidad "buena" (ganancias), mientras que su volatilidad a la baja está relativamente contenida.

**Para un inversor con aversión a las caídas, el fondo B es preferible**, porque el ratio de Sortino captura mejor el riesgo que le preocupa (las pérdidas) y el Sortino superior del fondo B indica una mejor gestión del riesgo a la baja.

### Ejemplo 3: ratio de información
**Datos:** una cartera rentó un 10% anualizado, su índice de referencia rentó un 8% y el error de seguimiento es del 4%.

**Calcula:** el ratio de información.

**Solución:**

```
IR = (0.10 - 0.08) / 0.04
   = 0.02 / 0.04
   = 0.50
```

El gestor generó 0,50 unidades de rentabilidad activa por unidad de riesgo activo. Se considera generalmente un IR bueno, lo que sugiere una generación de alfa consistente en relación con las desviaciones respecto al índice de referencia.

## Errores frecuentes
- **Anualizar el Sharpe incorrectamente:** el ratio de Sharpe escala por sqrt(N), donde N es el número de periodos por año. SR_anual = SR_mensual * sqrt(12), no * 12. El exceso de rentabilidad y la volatilidad deben estar en unidades coherentes antes de dividir.
- **Usar una frecuencia equivocada de la tasa libre de riesgo:** si se calcula el Sharpe mensual, usa la tasa libre de riesgo mensual (tasa anual / 12), no la tasa anual directamente.
- **Ambigüedad de la MAR en el Sortino:** el resultado del ratio de Sortino cambia de forma significativa según si MAR = 0, MAR = tasa libre de riesgo o MAR = alguna rentabilidad objetivo. Indica siempre explícitamente el supuesto de MAR.
- **Muestras pequeñas que hacen poco fiables los ratios:** los ratios calculados con menos de 36 observaciones mensuales no son estadísticamente fiables. Un ratio de Sharpe calculado con 12 meses de datos tiene un error estándar de aproximadamente sqrt((1 + SR^2/2) / 12), que es muy amplio.
- **Comparar ratios de Sharpe entre periodos distintos:** un Sharpe de 1,0 en un entorno de baja volatilidad no es lo mismo que 1,0 en un entorno de alta volatilidad. Los ratios de rendimiento son específicos de cada periodo y no son directamente comparables entre regímenes de mercado diferentes.

## Referencias cruzadas
- **historical-risk** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): aporta las medidas de riesgo (volatilidad, caída, desviación a la baja, error de seguimiento) que se usan como denominadores en estos ratios de rendimiento.
- **performance-reporting** (plugin wealth-management del catálogo original, no incluida en esta biblioteca) y **Cálculo de rentabilidades** (return-calculations): para la metodología de cálculo de TWR/MWR y la presentación de informes, consulta performance-reporting y core/return-calculations.
- **forward-risk** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): las medidas de riesgo prospectivas (VaR, CVaR) complementan la evaluación retrospectiva del rendimiento estimando las pérdidas potenciales futuras.
- **volatility-modeling** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): los pronósticos de volatilidad de GARCH o EWMA pueden usarse para calcular ratios de Sharpe prospectivos o condicionales.
- **factor-investing** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): las regresiones de factores descomponen el alfa que hay detrás de estos ratios; el cribado de fondos clonados de índice (closet index) usa el error de seguimiento y un ratio de información de equilibrio.
## Ejecución del script
Ejecútalo con `uv run scripts/performance_metrics.py` (la cabecera PEP 723 resuelve numpy automáticamente) o con `python3 scripts/performance_metrics.py` después de `pip install numpy scipy`. Una ejecución sin argumentos imprime una tarjeta de puntuación completa (Sharpe, Sortino, ratio de información, Calmar, Treynor, Omega, ratios de captura, batting average, ganancias/pérdidas) sobre datos sintéticos de cartera y de índice de referencia generados con semilla. Usa `--verify` para comprobar que las salidas coinciden con los ejemplos resueltos de esta skill y con los valores esperados de la demo (código de salida 0 en PASS) y `--help` para ver una panorámica de la clase. El archivo está pensado principalmente para importarse como módulo (por ejemplo, `from performance_metrics import PerformanceScorecard`).

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
