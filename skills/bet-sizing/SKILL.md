---
name: bet-sizing
description: "Determina cuánto capital asignar a cada posición dentro de una cartera. Úsala cuando el usuario pregunte por el tamaño de las posiciones, el criterio de Kelly, el Kelly fraccionario, el presupuesto de riesgo o la ponderación por convicción. Actívala también cuando mencionen 'how much to put in one stock', 'maximum position size', 'how concentrated should my portfolio be', 'number of holdings', 'VaR budget per position', 'how big a bet', o cuando pregunten por cómo escalar el tamaño de las posiciones según la volatilidad."
---

# Tamaño de las apuestas

## Conceptos fundamentales

### Criterio de Kelly (discreto)
Para una apuesta binaria con cuota de pago b, probabilidad de ganar p y probabilidad de perder q = 1-p:

f* = (b*p - q) / b

donde f* es la fracción óptima de riqueza a apostar. El criterio de Kelly maximiza el logaritmo esperado de la riqueza (tasa de crecimiento geométrico) a lo largo de apuestas repetidas.

Propiedades:
- f* = 0 cuando la ventaja = 0 (no apostar cuando no hay ventaja)
- f* < 0 cuando la ventaja es negativa (la fórmula te dice que apuestes al otro lado)
- f* > 0 solo cuando b*p > q (valor esperado positivo)

Nota: la función `discrete_kelly` del script de referencia recorta a 0 las fracciones de Kelly negativas (no apostar) en lugar de devolver un valor negativo; no recomienda tomar el lado contrario.

### Criterio de Kelly (continuo / inversión)
Para una rentabilidad de inversión con distribución normal, con exceso de rentabilidad esperado mu-r_f y varianza sigma^2:

f* = (mu - r_f) / sigma^2

Esto da la fracción de la riqueza total que hay que asignar. Por ejemplo, un activo con un exceso de rentabilidad esperado del 8% y una volatilidad del 20%: f* = 0.08 / 0.04 = 2.0 (200% de la riqueza, lo que implica apalancamiento).

### Kelly fraccionario
El tamaño según el Kelly completo es teóricamente óptimo, pero en la práctica es demasiado agresivo porque:
- Asume un conocimiento perfecto de las probabilidades y de los pagos
- Produce caídas máximas (drawdowns) grandes (la caída esperada del Kelly completo es significativa)
- El error de estimación en los parámetros puede convertir lo óptimo en catastrófico

Enfoque práctico: usar una fracción del Kelly, habitualmente:
- **Medio Kelly (f*/2):** logra el 75% de la tasa de crecimiento con una varianza y un riesgo de caída sustancialmente menores
- **Un tercio de Kelly (f*/3):** aún más conservador; adecuado cuando la incertidumbre de los parámetros es alta
- **Un cuarto de Kelly (f*/4):** apropiado para estimaciones muy inciertas

La idea clave: la curva de la tasa de crecimiento es plana cerca del máximo. Pasar del Kelly completo al medio Kelly solo sacrifica el 25% del crecimiento, pero reduce el riesgo de forma drástica.

### Presupuesto de riesgo
Asignar riesgo (no capital) entre las posiciones. El presupuesto de riesgo total es el riesgo máximo aceptable de la cartera (por ejemplo, un VaR del 10% o un tracking error del 5%).

**Presupuesto basado en el VaR:**
- Presupuesto total de VaR: por ejemplo, 1 M$ con un 95% de confianza
- Asignarlo entre las posiciones: VaR de la posición i <= VaR asignado a la posición i
- VaR de la posición = w_i * sigma_i * z_alpha * Valor de la cartera

**Presupuesto de tracking error (para gestores activos):**
- Presupuesto total de riesgo activo: por ejemplo, un tracking error del 4%
- Asignarlo entre las apuestas: cada apuesta activa consume una parte del tracking error
- Dimensionar las posiciones activas de modo que la suma de las contribuciones al riesgo iguale el presupuesto de riesgo total

### Tamaños máximos de posición
Límites duros a las posiciones individuales para evitar el riesgo de concentración:

**Límites basados en la liquidez:**
- Posición < X% del volumen medio diario (ADV); límites habituales: 10-25% del ADV
- Garantiza la capacidad de salir en un plazo razonable (por ejemplo, 5-10 días de negociación)

**Límites basados en el riesgo:**
- Contribución de la posición al riesgo < X% de la volatilidad de la cartera (por ejemplo, como máximo el 10% del riesgo de la cartera)
- Posición individual < X% del valor de la cartera (habitual: 5% para una cartera diversificada, 10% para una concentrada)

**Límites regulatorios / del mandato:**
- Fondo de inversión colectiva: no más del 5% en un solo valor (fondo diversificado) o del 25% (no diversificado)
- Replicación de índices: el peso no puede desviarse del índice de referencia más de la cantidad especificada

### Ponderación por convicción
Dimensionar las posiciones en proporción a la solidez de la tesis de inversión:

- **Convicción alta (posiciones más grandes):** ventaja fuerte, investigación profunda, múltiples factores que la confirman
- **Convicción media:** tesis sólida, pero con alguna incertidumbre o información limitada
- **Convicción baja (posiciones más pequeñas):** idea en fase inicial, ventaja limitada o motivada puramente por la diversificación

Marco de trabajo: puntuar cada posición según la fuerza de la ventaja (1-5) y la certeza (1-5). Dimensionar en proporción al producto: ventaja * certeza.

### Número óptimo de posiciones
Compromiso entre diversificación y convicción:

- **Concentrada (10-20 posiciones):** convicción alta, investigación profunda. Cada posición representa el 5-10% de la cartera. Adecuada cuando el gestor tiene habilidad y ventaja genuinas.
- **Diversificada (50-100 posiciones):** menor convicción por posición, pero una reducción del riesgo más amplia. Cada posición representa el 1-3%. Adecuada para estrategias sistemáticas o basadas en factores.
- **Muy diversificada (100+):** similar a un índice. El riesgo proviene de los sesgos hacia factores, no de las posiciones individuales.

### Escalado por volatilidad
Ajustar el tamaño de las posiciones de forma inversa a la volatilidad para mantener un riesgo constante por posición:

Tamaño ajustado = Riesgo objetivo / Volatilidad actual

Cuando la volatilidad se duplica, el tamaño de la posición se reduce a la mitad, manteniendo constante el riesgo en unidades monetarias. Este es un principio central en los managed futures y en las estrategias de objetivo de riesgo.

### Dimensionamiento anti-martingala (tipo Kelly)
Aumentar el tamaño de las posiciones después de ganancias (la riqueza crece, así que la fracción de Kelly se aplica a una base mayor) y reducirlo después de pérdidas. Esto contrasta con las estrategias de martingala (doblar la apuesta después de las pérdidas), que pueden llevar a la ruina.

Kelly implementa de forma natural un dimensionamiento anti-martingala: apostar una fracción constante de la riqueza actual, de modo que el tamaño absoluto de la apuesta crece con la riqueza y se reduce con las pérdidas.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|-------------|
| Kelly (discreto) | f* = (b*p - q) / b | Dimensionamiento de apuestas binarias |
| Kelly (continuo) | f* = (mu - r_f) / sigma^2 | Dimensionamiento de posiciones de inversión |
| Medio Kelly | f = f* / 2 | Dimensionamiento práctico conservador |
| Tasa de crecimiento en Kelly | g* = (mu - r_f)^2 / (2*sigma^2) | Crecimiento geométrico máximo |
| Tasa de crecimiento en f | g(f) = f*(mu - r_f) - f^2*sigma^2/2 | Tasa de crecimiento para cualquier fracción |
| Tamaño escalado por volatilidad | w = target_risk / sigma_i | Riesgo constante por posición |
| VaR de la posición | VaR_i = w_i * sigma_i * z_alpha * V | Riesgo a nivel de posición |

## Ejemplos resueltos

### Ejemplo 1: Criterio de Kelly para una apuesta discreta
**Datos:**
- Probabilidad de ganar: p = 55%
- Probabilidad de perder: q = 45%
- Pago de igual cuantía: b = 1 (se gana 1 $ por cada 1 $ apostado)

**Calcular:** Tamaño óptimo de la apuesta

**Solución:**

f* = (b*p - q) / b = (1 * 0.55 - 0.45) / 1 = 0.10 / 1 = **10%**

Interpretación: apostar el 10% de la riqueza actual en cada apuesta. Esto maximiza el crecimiento geométrico a largo plazo.

Ajuste práctico (medio Kelly): f = 10% / 2 = **5%** — logra el 75% de la tasa de crecimiento máxima con un riesgo de caída mucho menor.

Caída esperada del Kelly completo: la probabilidad de perder el 50% de la riqueza en algún momento es sustancial. El medio Kelly reduce drásticamente este riesgo de cola.

### Ejemplo 2: Kelly continuo para una inversión
**Datos:**
- Exceso de rentabilidad esperado (mu - r_f): 8%
- Volatilidad (sigma): 20%

**Calcular:** Asignación óptima según Kelly

**Solución:**

f* = (mu - r_f) / sigma^2 = 0.08 / (0.20)^2 = 0.08 / 0.04 = **2.00 (200%)**

Esto implica una asignación del 200% (apalancamiento de 2x), que es extremadamente agresiva.

Ajustes prácticos:
- Medio Kelly: 100% (sin apalancamiento, totalmente invertido)
- Un tercio de Kelly: asignación del 67%
- Un cuarto de Kelly: asignación del 50%

Dado que la rentabilidad esperada del 8% y la volatilidad del 20% son estimaciones con una incertidumbre significativa, el medio Kelly (100%) o menos es prudente. La curva de la tasa de crecimiento es:
- Kelly completo: g* = 0.08^2 / (2 * 0.04) = 8% anual
- Medio Kelly: g(1.0) = 1.0 * 0.08 - 1.0^2 * 0.04/2 = 6% anual (75% del máximo)
- Un cuarto de Kelly: g(0.5) = 0.5 * 0.08 - 0.5^2 * 0.04/2 = 3.5% anual (44% del máximo)

## Errores frecuentes
- El Kelly completo es demasiado agresivo para usarlo en la práctica: los errores de estimación en las probabilidades y en los pagos pueden llevar a apostar en exceso y a la ruina; usa siempre el Kelly fraccionario
- Kelly asume probabilidades y pagos conocidos, pero en la realidad se estiman con un error significativo, lo que hace peligroso el Kelly completo
- Kelly maximiza el logaritmo de la riqueza (tasa de crecimiento geométrico), lo que puede no coincidir con la función de utilidad real del inversor ni con su tolerancia al riesgo
- Ignorar las restricciones de liquidez: el tamaño óptimo según Kelly puede superar lo que el mercado puede absorber sin impacto
- Correlación entre posiciones: la fórmula de Kelly para un solo activo no tiene en cuenta los efectos de cartera; las posiciones con riesgo correlacionado exigen colectivamente un tamaño menor
- Sesgo de supervivencia en la estimación de parámetros: las tasas de acierto históricas pueden exagerar la ventaja futura
- No ajustar por cambios de régimen: la ventaja y la volatilidad varían en el tiempo

## Referencias cruzadas
- **historical-risk** (plugin historical-risk del catálogo original, no incluida en esta biblioteca): la volatilidad realizada como dato clave para el dimensionamiento según Kelly
- **forward-risk** (plugin forward-risk del catálogo original, no incluida en esta biblioteca): las previsiones de rentabilidad esperada como datos de entrada del criterio de Kelly
- **Diversificación** (skill `diversification` de esta biblioteca): la tensión entre concentración (apuestas grandes) y diversificación (muchas apuestas pequeñas)
- **Asignación de activos** (skill `asset-allocation` de esta biblioteca): el tamaño de las apuestas opera dentro del marco de asignación de activos
- **Rebalanceo de cartera** (skill `rebalancing` de esta biblioteca): las posiciones se desvían de los tamaños objetivo y requieren rebalanceo
- **quantitative-valuation** (plugin quantitative-valuation del catálogo original, no incluida en esta biblioteca): las estimaciones de ventaja basadas en la valoración alimentan la ponderación por convicción

## Ejecución del script

```bash
uv run scripts/bet_sizing.py            # ejecuta la demo (usa las dependencias en línea de PEP 723)
uv run scripts/bet_sizing.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/bet_sizing.py            # alternativa (requiere: pip install numpy)
```

La demo imprime los cálculos cubiertos arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para ver la lista de clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python bet_sizing.py`.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
