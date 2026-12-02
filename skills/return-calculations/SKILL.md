---
name: return-calculations
description: "Calcula y compara métricas de rentabilidad de inversiones: TWR, MWR (IRR ponderado por dinero sobre los flujos de la cartera), CAGR y rentabilidades anualizadas. Úsala cuando pregunten por el cálculo del rendimiento de una cartera, comparar la rentabilidad de gestores, enlazar rentabilidades de subperiodos, entender por qué métodos distintos dan cifras distintas, convertir rentabilidades entre periodos o calcular la TIR de las aportaciones y retiradas de un inversor. También cuando mencionen 'cuánto he ganado', 'rentabilidad anual', 'crecimiento compuesto', 'ponderado por dinero frente a ponderado por tiempo', 'cuál fue mi rentabilidad', 'media geométrica frente a aritmética', 'rentabilidades logarítmicas' o pregunten por el efecto de los flujos en la rentabilidad publicada. Para TIR de proyectos o préstamos, VAN y problemas genéricos de 'resolver la tasa', usa time-value-of-money."
---

# Cálculo de rentabilidades

## Conceptos fundamentales

### Rentabilidad simple (del periodo de mantenimiento)

$$R = \frac{V_{fin} - V_{ini} + D}{V_{ini}}$$

donde `D` = distribuciones (dividendos, intereses) recibidas durante el periodo. Si `V_fin` ya refleja las distribuciones reinvertidas, no vuelvas a sumar `D`.

### Convenciones de media y rentabilidad logarítmica

- **Media aritmética** `R_a = (1/n) * suma(R_i)`: estimación insesgada de la rentabilidad esperada de *un solo periodo* (úsala para inputs prospectivos, por ejemplo optimización media-varianza). Siempre es mayor o igual que la media geométrica; sobreestima el crecimiento compuesto realizado.
- **Media geométrica** `R_g = [prod(1 + R_i)]^(1/n) - 1`: medida correcta del crecimiento compuesto realizado en varios periodos. La diferencia con la media aritmética se aproxima a `sigma^2 / 2` (arrastre de volatilidad).
- **Rentabilidad logarítmica** `r = ln(V_fin / V_ini)`: aditiva en el tiempo (`r_total = r_1 + ... + r_n`), por eso se prefiere para modelización estadística y agregación multiperiodo. Convierte con `R_simple = e^r - 1` y `r = ln(1 + R_simple)`. Las rentabilidades logarítmicas son aditivas en el tiempo pero **no** entre activos.

### CAGR (tasa de crecimiento anual compuesta)

$$CAGR = \left(\frac{V_{fin}}{V_{ini}}\right)^{1/n} - 1$$

donde `n` se mide en años. Es la tasa de crecimiento geométrico anualizada entre dos valoraciones sin flujos intermedios.

### Rentabilidad ponderada por tiempo (TWR)
Encadena las rentabilidades de cada subperiodo calculadas entre flujos externos, eliminando el efecto del momento en que se producen. La TWR mide la habilidad del gestor con independencia de las decisiones de aportación y retirada del inversor, y es el estándar GIPS para evaluar la rentabilidad de gestores.

$$1 + R_{TWR} = \prod_{i=1}^{n}(1 + R_i), \qquad R_i = \frac{V_{fin,i}}{V_{ini,i} + CF_i} - 1$$

La TWR exacta exige valorar la cartera en cada fecha de flujo.

### Rentabilidad de Dietz modificada
Cuando no hay valoraciones en cada fecha de flujo, la Dietz modificada aproxima la rentabilidad del periodo ponderando por días cada flujo externo:

$$R_{MD} = \frac{V_{fin} - V_{ini} - CF_{net}}{V_{ini} + \sum_i CF_i \times w_i}, \qquad w_i = \frac{CD - D_i}{CD}$$

donde `CF_net` = suma de flujos externos, `CD` = días naturales del periodo y `D_i` = día del flujo `i` (así `w_i` es la fracción del periodo durante la que el flujo estuvo invertido). Es una aproximación ponderada por dinero; encadenar Dietz modificada por subperiodos aproxima la TWR. La precisión empeora cuando los flujos son grandes respecto al valor de la cartera o el mercado es volátil dentro del periodo: en esos casos revalora en las fechas de flujo.

### Rentabilidad ponderada por dinero (MWR / TIR)
La tasa interna de rentabilidad que lleva a cero el VAN de todos los flujos del inversor (aportaciones, retiradas y valor final):

$$0 = \sum_{t=0}^{T} \frac{CF_t}{(1 + r)^t}$$

La MWR refleja la experiencia real del inversor porque es sensible al momento y al tamaño de los flujos. Se resuelve numéricamente (Newton-Raphson o bisección).

### Anualización

$$R_{anual} = (1 + R_{periodo})^{periodos\_por\_año} - 1$$

Por ejemplo, una rentabilidad trimestral del 2 % se anualiza a `(1,02)^4 - 1 = 8,24 %`.

### Enlace de subperiodos

$$(1 + R_{total}) = \prod_{i=1}^{n}(1 + R_i)$$

La identidad fundamental detrás de la TWR y del CAGR.

## Ejemplos resueltos

### Ejemplo 1: CAGR de una inversión a 5 años
**Datos:** una inversión de 10.000 $ crece hasta 16.105,10 $ en exactamente 5 años sin flujos intermedios.

**Calcular:** la tasa de crecimiento anual compuesta (CAGR).

**Solución:**

```
CAGR = (V_fin / V_ini)^(1/n) - 1
CAGR = (16.105,10 / 10.000)^(1/5) - 1
CAGR = (1,610510)^(0,2) - 1
CAGR = 1,10 - 1
CAGR = 0,10 = 10 %
```

La inversión creció a una tasa anual compuesta del **10 %** anual.

Verificación: `10.000 $ * (1,10)^5 = 10.000 $ * 1,61051 = 16.105,10 $`

### Ejemplo 2: divergencia entre TWR y MWR con un flujo mal sincronizado
**Datos:** un fondo con esta historia:
- Inicio del año 1: valor de cartera = 100.000 $
- Final del año 1: valor = 120.000 $ (rentabilidad = +20 %)
- Inicio del año 2: el inversor aporta 100.000 $, con lo que la cartera pasa a 220.000 $
- Final del año 2: valor = 198.000 $ (rentabilidad = −10 %)

**Calcular:** TWR y MWR, y explicar la divergencia.

**Solución:**

**Rentabilidad ponderada por tiempo (TWR):**
```
Rentabilidad del subperiodo 1: R_1 = (120.000 - 100.000) / 100.000 = +20 %
Rentabilidad del subperiodo 2: R_2 = (198.000 - 220.000) / 220.000 = -10 %

TWR (acumulada) = (1 + 0,20) * (1 + (-0,10)) - 1
                = 1,20 * 0,90 - 1
                = 1,08 - 1
                = +8,0 %

TWR (anualizada) = (1,08)^(1/2) - 1 = 3,92 %
```

**Rentabilidad ponderada por dinero (MWR / TIR):**
Flujos desde el punto de vista del inversor:
- t=0: −100.000 $ (inversión inicial)
- t=1: −100.000 $ (aportación adicional)
- t=2: +198.000 $ (valor final)

Resolver: `-100.000 + (-100.000)/(1+r) + 198.000/(1+r)^2 = 0`

Es una ecuación cuadrática en `x = 1/(1+r)`; la raíz positiva da r = −0,66815 % (verificable con el script incluido o con cualquier resolvedor de TIR).

Comprobación del VAN con r = −0,0066815:
```
-100.000 + (-100.000)/0,9933185 + 198.000/0,9933185^2
= -100.000 - 100.672,65 + 200.672,65
= 0,00  (exacto)
```

La MWR es aproximadamente **−0,67 % anualizada**.

**Interpretación:** la TWR de +3,92 % anualizada refleja la habilidad del gestor: el fondo ganó un 20 % y luego perdió un 10 %, con un neto de +8 % en dos años. La MWR de aproximadamente −0,67 % refleja la experiencia del inversor: había más dinero en riesgo durante el año perdedor (año 2) por la aportación grande, así que su resultado ponderado por dinero fue ligeramente negativo. Esta divergencia explica por qué se prefiere la TWR para evaluar gestores y por qué la MWR describe mejor el resultado real de un inversor concreto.

## Errores frecuentes
- **Confundir media aritmética y geométrica**: la aritmética siempre es mayor o igual que la geométrica (desigualdad AM-GM). Usar la aritmética para proyectar crecimiento compuesto sobreestima la riqueza final.
- **Usar la media aritmética para capitalización multiperiodo**: usa siempre la geométrica o el CAGR al describir crecimiento compuesto en varios periodos.
- **Anualizar rentabilidades de periodos muy cortos**: anualizar un 2 % semanal da `(1,02)^52 - 1 = 180 %`, que amplifica el ruido y engaña. La anualización tiene sentido sobre todo con periodos de al menos un año.
- **Ignorar el momento de los flujos cuando toca TWR**: la MWR mezcla la habilidad del gestor con las decisiones de *timing* del inversor. Usa TWR para evaluar al gestor.
- **Contar dividendos dos veces**: si el valor final `V_fin` ya incluye dividendos reinvertidos, no sumes `D` aparte en la fórmula de rentabilidad del periodo.
- **Confiar en Dietz modificada con flujos grandes dentro del periodo**: cuando un flujo supera aproximadamente el 10 % del valor de la cartera, revalora en la fecha del flujo en lugar de ponderar por días.

## Ejecutar el script
`scripts/return_calculations.py` ofrece una clase `Returns` con métodos estáticos para todas las fórmulas anteriores (rentabilidad del periodo, TWR, MWR/TIR por Newton, CAGR, anualización, enlace de subperiodos, medias aritmética y geométrica y conversión de rentabilidades logarítmicas). La Dietz modificada se compone fácilmente a partir de ellos.

- Ejecutar: `uv run scripts/return_calculations.py` (los metadatos de PEP 723 resuelven numpy automáticamente), o `python3 scripts/return_calculations.py` con numpy instalado.
- La ejecución sin argumentos (o con `--verify`) imprime una demo de todas las funciones **y** comprueba los valores de los ejemplos (CAGR del ejemplo 1 = 10 %; TWR del ejemplo 2 = +8,0 % acumulada / 3,92 % anualizada; MWR = −0,6682 %), saliendo con código distinto de cero si algo no coincide.
- `--help` lista las funciones disponibles y el uso como importación.
- Para uso programático, importa en lugar de ejecutar: `from return_calculations import Returns`.

## Referencias cruzadas
- **time-value-of-money** (en esta biblioteca): el VAN, la TIR y el descuento se solapan con el cálculo de la MWR; esa skill cubre la TIR de proyectos y préstamos.
- **statistics-fundamentals** (plugin *core* del catálogo original, no incluida aquí): medias aritmética y geométrica y análisis de distribuciones de rentabilidad.