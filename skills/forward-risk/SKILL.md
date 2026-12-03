---
name: forward-risk
description: "Estima las posibles pérdidas futuras mediante VaR, déficit esperado (Expected Shortfall), simulación de Monte Carlo y pruebas de estrés. Úsala cuando el usuario pregunte por el valor en riesgo (Value-at-Risk), el CVaR, el déficit esperado, el análisis de escenarios, las pruebas de estrés o la descomposición del riesgo por factores. Actívala también cuando los usuarios mencionen 'how much could I lose', 'worst-case scenario', 'tail risk', 'risk budget', 'component VaR', 'marginal VaR', '99% confidence loss', 'Monte Carlo simulation' o pregunten cómo proyectar hacia adelante el riesgo de una cartera."
---

# Análisis de riesgo prospectivo

## Conceptos fundamentales

### VaR paramétrico (varianza-covarianza)
Asume que las rentabilidades se distribuyen de forma normal. Para un solo activo o una cartera expresada en dólares (suponiendo una rentabilidad esperada nula en horizontes cortos):

```
VaR = W * z_alpha * sigma_p
```

donde:
- W = valor de la cartera
- z_alpha = puntuación z para el nivel de confianza (1.645 para el 95%, 2.326 para el 99%)
- sigma_p = volatilidad de la cartera en el horizonte correspondiente

De forma más general, incluyendo la rentabilidad esperada:

```
VaR_alpha = mu - z_alpha * sigma
```

Para convertir un VaR a 1 día en un VaR a h días (suponiendo rentabilidades i.i.d.):

```
VaR_h = VaR_1 * sqrt(h)
```

### VaR de cartera (múltiples activos)
Para una cartera con vector de ponderaciones w y matriz de covarianzas Sigma:

```
sigma_p = sqrt(w' * Sigma * w)
VaR_p   = W * z_alpha * sqrt(w' * Sigma * w)
```

La matriz de covarianzas recoge tanto las volatilidades individuales como las correlaciones entre activos.

### VaR de Monte Carlo
Simula un número elevado de escenarios de rentabilidad de la cartera (por ejemplo, 10,000+) y toma el percentil alfa de la distribución de pérdidas simulada.

Pasos:
1. Estima los parámetros de la distribución de rentabilidades (vector de medias, matriz de covarianzas o un modelo de cópulas).
2. Genera N escenarios de rentabilidad aleatorios (por ejemplo, mediante la descomposición de Cholesky de la matriz de covarianzas para una normal multivariante).
3. Calcula la rentabilidad de la cartera para cada escenario.
4. Ordena los resultados e identifica la pérdida en el percentil alfa.

El VaR de Monte Carlo puede acomodar distribuciones no normales, colas gruesas, instrumentos dependientes de la trayectoria y pagos no lineales (por ejemplo, opciones).

### VaR condicional (CVaR) / déficit esperado
El CVaR responde a la pregunta: "Dado que las pérdidas superan el VaR, ¿cuál es la pérdida esperada?"

```
ES_alpha = E[Loss | Loss > VaR_alpha]
```

Para una distribución normal:

```
ES_alpha = mu + sigma * phi(z_alpha) / (1 - alpha)
```

donde phi es la función de densidad de probabilidad de una normal estándar.

El CVaR es una **medida de riesgo coherente** (a diferencia del VaR) porque satisface la subaditividad: CVaR(A+B) <= CVaR(A) + CVaR(B). Esto significa que la diversificación siempre reduce o mantiene el CVaR, algo que no está garantizado con el VaR.

### VaR por componentes
Descompone el VaR total de la cartera en las contribuciones de cada posición. Los VaR por componentes suman el VaR total.

```
CVaR_i = w_i * beta_i * VaR_p
```

donde beta_i = Cov(R_i, R_p) / Var(R_p) es la beta del activo respecto a la cartera.

De forma equivalente:

```
CVaR_i = w_i * (partial VaR / partial w_i)
sum(CVaR_i) = VaR_p
```

Esta descomposición identifica qué posiciones son las que más contribuyen al riesgo de la cartera.

### VaR marginal
Mide la tasa de variación del VaR de la cartera ante un pequeño aumento del peso de una posición.

```
MVaR_i = partial(VaR_p) / partial(w_i) = z_alpha * (Sigma * w)_i / sigma_p
```

El VaR marginal se usa para dimensionar posiciones: añadir a una posición con un VaR marginal bajo reduce el riesgo de la cartera de forma más eficiente.

### Análisis de escenarios
Aplica movimientos de mercado históricos o hipotéticos concretos a la cartera actual para estimar el impacto en el resultado (P&L).

- **Escenarios históricos:** reproducir acontecimientos de mercado reales (por ejemplo, la crisis financiera global de 2008, el crash de la COVID de 2020, el ciclo de subidas de tipos de 2022) con las posiciones actuales.
- **Escenarios hipotéticos:** construir perturbaciones a medida (por ejemplo, "renta variable -20%, tipos +200bp, diferenciales de crédito +300bp, USD +10%").

El P&L del escenario se calcula aplicando las rentabilidades del escenario a las exposiciones actuales de las posiciones y revalorizando.

### Pruebas de estrés
Un marco estructurado para evaluar la resistencia de la cartera en condiciones extremas pero plausibles.

Escenarios de estrés habituales:
- Crash de renta variable: S&P 500 -30% a -40%
- Perturbación de tipos de interés: desplazamiento paralelo de +300bp
- Crisis de crédito: diferenciales de grado de inversión +200bp, alto rendimiento +800bp
- Congelación de liquidez: los diferenciales bid-ask se amplían 10x, ventas forzosas con descuento
- Perturbación cambiaria: movimientos del 15-20% en los principales pares de divisas
- Estanflación: inflación +5%, PIB -3%, tipos +200bp

Las pruebas de estrés deben incluir efectos de segundo orden: llamadas de margen, necesidades de liquidez, picos de correlación y riesgo de contraparte.

### Descomposición del riesgo por factores
Separa el riesgo total de la cartera en riesgo sistemático por factores y riesgo idiosincrásico (específico de cada valor).

```
sigma^2_p = b' * Sigma_f * b + sum(w_i^2 * sigma^2_epsilon_i)
```

donde:
- b = vector de exposiciones a factores de la cartera
- Sigma_f = matriz de covarianzas de los factores
- sigma^2_epsilon_i = varianza idiosincrásica del activo i

Modelos de factores habituales: Fama-French (mercado, tamaño, valor, momentum), modelos de riesgo Barra y factores estadísticos basados en PCA.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| VaR paramétrico (único) | W * z_alpha * sigma | VaR de una posición simple |
| VaR de cartera | W * z_alpha * sqrt(w' * Sigma * w) | VaR multiactivo |
| VaR a varios días | VaR_1 * sqrt(h) | Escalar a un horizonte de h días |
| CVaR (normal) | mu + sigma * phi(z_alpha) / (1 - alpha) | Pérdida esperada en la cola |
| VaR por componentes | w_i * beta_i * VaR_p | Contribución al riesgo por posición |
| VaR marginal | z_alpha * (Sigma * w)_i / sigma_p | Sensibilidad a un cambio de peso |
| Riesgo por factores | b' * Sigma_f * b | Componente de riesgo sistemático |
| Riesgo idiosincrásico | sum(w_i^2 * sigma^2_epsilon_i) | Riesgo específico del valor |

## Ejemplos resueltos

### Ejemplo 1: VaR paramétrico al 95%
**Datos:** una cartera de renta variable de $1,000,000 con una volatilidad anualizada del 15%.

**Calcula:** el VaR paramétrico a 1 día al 95% (suponiendo 252 días de negociación y una rentabilidad diaria esperada nula).

**Solución:**

Volatilidad diaria:

```
sigma_daily = 0.15 / sqrt(252) = 0.15 / 15.875 = 0.00945
```

VaR a 1 día al 95%:

```
VaR = $1,000,000 * 1.645 * 0.00945 = $15,545
```

Alternativamente, calculándolo directamente a partir de las cifras anuales:

```
VaR_annual = $1,000,000 * 1.645 * 0.15 = $246,750
VaR_1day   = $246,750 / sqrt(252)       = $15,545
```

Interpretación: existe un 5% de probabilidad de perder más de $15,545 en un solo día en condiciones normales de mercado.

### Ejemplo 2: VaR de Monte Carlo
**Datos:** una cartera de dos activos (60% renta variable, 40% bonos). Renta variable: mu = 10%, sigma = 18%. Bonos: mu = 4%, sigma = 5%. Correlación rho = -0.2. Valor de la cartera = $1,000,000.

**Calcula:** el VaR anual al 95% mediante simulación de Monte Carlo (pasos conceptuales).

**Solución:**

1. **Construir la matriz de covarianzas:**

```
Sigma = | 0.0324  -0.0018 |
        | -0.0018  0.0025 |
```

2. **Descomposición de Cholesky** de Sigma para obtener la matriz triangular inferior L.

3. **Simular 10,000 escenarios:** en cada simulación, extrae z ~ N(0, I), calcula r = mu + L*z y, a continuación, la rentabilidad de la cartera R_p = w' * r.

4. **Calcular el P&L de la cartera** en cada escenario: P&L = $1,000,000 * R_p.

5. **Ordenar el P&L** de peor a mejor. El 500.º peor (percentil 5) es el VaR al 95%.

Para esta cartera, la solución analítica sirve de referencia:

```
sigma_p = sqrt(0.6^2 * 0.0324 + 0.4^2 * 0.0025 + 2 * 0.6 * 0.4 * (-0.0018))
        = sqrt(0.011664 + 0.0004 - 0.000864)
        = sqrt(0.0112)
        = 10.58%

VaR_95% = $1,000,000 * 1.645 * 0.1058 = $174,090
```

El resultado de Monte Carlo debería converger aproximadamente a este valor bajo el supuesto de normal multivariante.

### Ejemplo 3: Déficit esperado
**Datos:** de la simulación de Monte Carlo anterior, las pérdidas que superan el VaR (los 500 peores escenarios de 10,000) tienen una pérdida media de $225,000.

**Calcula:** el CVaR al 95%.

**Solución:**

```
CVaR_95% = $225,000
```

Interpretación: cuando las pérdidas superan el umbral del VaR al 95%, la pérdida media es de $225,000. Esto es aproximadamente un 29% peor que la cifra de VaR de $174,090, lo que pone de manifiesto la gravedad de los eventos de cola.

## Errores frecuentes
- **El VaR no dice nada sobre la forma de la cola:** el VaR solo identifica un umbral. Dos carteras con el mismo VaR pueden tener pérdidas en la cola muy distintas. Calcula siempre el CVaR junto con el VaR para entender la gravedad de la cola.
- **El VaR paramétrico asume normalidad:** las rentabilidades financieras presentan colas gruesas y asimetría. El VaR paramétrico subestima sistemáticamente el riesgo de cola. Usa Monte Carlo con distribuciones de colas gruesas o simulación histórica para obtener estimaciones más realistas.
- **La correlación se rompe en las crisis:** las correlaciones se disparan hacia 1.0 durante las tensiones de mercado, precisamente cuando la diversificación es más necesaria. Las pruebas de estrés deben usar correlaciones de periodos de crisis, no de periodos tranquilos.
- **Usar una ventana demasiado corta para estimar covarianzas:** una ventana demasiado corta es ruidosa; una demasiado larga incluye datos obsoletos de regímenes de mercado distintos. Un compromiso habitual es 1-3 años de datos diarios, o usar covarianzas ponderadas por EWMA.
- **No distinguir entre VaR absoluto y VaR relativo:** el VaR absoluto incluye la rentabilidad esperada (VaR = -mu + z*sigma); el VaR relativo la excluye (VaR = z*sigma). En horizontes cortos (1-10 días), la rentabilidad esperada es despreciable y la distinción es menor. En horizontes más largos, importa.
- **Limitaciones del escalado por la raíz cuadrada del tiempo:** VaR_h = VaR_1 * sqrt(h) asume rentabilidades i.i.d. Con correlación serial o agrupamiento de la volatilidad, este escalado es inexacto.

## Referencias cruzadas
- **historical-risk** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): el VaR histórico y la volatilidad realizada sirven como alternativas no paramétricas y como referencias de calibración para los modelos prospectivos de esta skill.
- **Métricas de rendimiento ajustado al riesgo** (performance-metrics, en esta biblioteca): el VaR y el CVaR pueden usarse como denominadores de riesgo en ratios ajustados al riesgo modificados (por ejemplo, rentabilidad/CVaR).
- **volatility-modeling** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): las previsiones de volatilidad EWMA y GARCH proporcionan las entradas de volatilidad (sigma) para el VaR paramétrico y el de Monte Carlo.

## Ejecutar el script

```bash
uv run scripts/forward_risk.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/forward_risk.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/forward_risk.py            # alternativa (requiere: pip install numpy scipy)
```

La demo imprime los cálculos cubiertos más arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para ver la lista de clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python forward_risk.py`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
