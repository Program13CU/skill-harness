---
name: quantitative-valuation
description: "Estima el valor intrínseco de acciones y empresas mediante DCF ('discounted cash flow'), modelos de descuento de dividendos ('dividend discount models'), múltiplos comparables ('comparable multiples') y renta residual ('residual income'). Úsala cuando pregunten por flujos de caja descontados ('discounted cash flow'), modelos DCF ('DCF models'), WACC, valor terminal ('terminal value'), modelos de descuento de dividendos ('dividend discount models'), múltiplos comparables ('comparable multiples') o valoración por suma de las partes ('sum-of-the-parts valuation'). Actívala también cuando mencionen 'what is this stock worth', 'fair value estimate', 'Gordon growth model', 'free cash flow valuation', 'cost of equity', 'sensitivity analysis', 'exit multiple', o pregunten si una acción está sobrevalorada o infravalorada ('overvalued', 'undervalued')."
---

# Valoración cuantitativa

## Conceptos fundamentales

### Flujos de caja descontados (DCF)
El modelo DCF valora una empresa como el valor actual de sus flujos de caja libres futuros más un valor terminal:

V = Σ FCF_t / (1 + WACC)^t + TV / (1 + WACC)^n

donde FCF_t es el flujo de caja libre del año t, WACC es el coste medio ponderado del capital y TV es el valor terminal al final del periodo de previsión explícito.

### Valor terminal — modelo de crecimiento de Gordon
Estima el valor de todos los flujos de caja posteriores al periodo de previsión explícito asumiendo un crecimiento perpetuo:

TV = FCF_n × (1 + g) / (WACC - g)

donde g es la tasa de crecimiento sostenible a largo plazo (normalmente cercana al crecimiento del PIB nominal, 2-4 %).

### Valor terminal — método del múltiplo de salida
Estima el valor terminal aplicando un múltiplo de mercado a la métrica financiera del último año:

TV = EBITDA_n × EV/EBITDA multiple

El múltiplo de salida se basa normalmente en los múltiplos de cotización actuales de los comparables o en medias sectoriales de largo plazo.

### Coste medio ponderado del capital (WACC)
Combina el coste del capital propio y el coste de la deuda después de impuestos, ponderados por sus proporciones a valor de mercado:

WACC = w_e × r_e + w_d × r_d × (1 - τ)

donde w_e y w_d son los pesos del capital propio y de la deuda, r_e y r_d son sus costes respectivos y τ es el tipo impositivo marginal.

### Coste del capital propio — CAPM
El modelo de valoración de activos financieros (CAPM) estima la rentabilidad exigida al capital propio:

r_e = R_f + β × (R_m - R_f)

donde R_f es la tasa libre de riesgo, β es la sensibilidad de la acción a la rentabilidad del mercado y (R_m - R_f) es la prima de riesgo del capital propio.

### Modelo de descuento de dividendos (DDM)
Valora una acción como el valor actual de sus dividendos futuros. La forma de crecimiento de Gordon (una sola etapa):

P = D_1 / (r - g)

donde D_1 es el dividendo del próximo periodo, r es la rentabilidad exigida y g es la tasa de crecimiento constante de los dividendos.

### DDM multifase
Se adapta a empresas que atraviesan fases de crecimiento:
- **Fase 1 (alto crecimiento):** los dividendos crecen a g_1 durante n años
- **Fase 2 (transición):** el crecimiento desciende linealmente de g_1 a g_3
- **Fase 3 (estable):** los dividendos crecen a g_3 de forma perpetua (valorados mediante el crecimiento de Gordon)

### Modelo de renta residual
Valora una empresa como su valor contable más el valor actual de los beneficios económicos:

V = BV_0 + Σ (ROE - r) × BV_{t-1} / (1 + r)^t

Este modelo es útil cuando los flujos de caja libres son negativos pero la empresa obtiene una rentabilidad superior a su coste del capital propio.

### Múltiplos comparables
La valoración relativa utiliza ratios de precio de un grupo de comparables para inferir el valor:
- **PER (P/E, precio/beneficio):** el más habitual para empresas rentables
- **EV/EBITDA (valor de empresa/EBITDA):** neutral respecto a la estructura de capital
- **P/S (precio/ventas):** útil para empresas no rentables o en fase inicial
- **P/B (precio/valor contable):** útil para negocios intensivos en activos (bancos, REITs)

Usa la mediana del grupo de comparables para reducir el efecto de los valores atípicos. Ajusta por las diferencias de crecimiento, márgenes y riesgo.

### Valoración relativa
Compara el múltiplo actual de una acción con:
- Su propia media histórica (comparación de series temporales)
- La mediana del sector o de la industria (comparación transversal)

Una acción que cotiza con descuento respecto a ambas referencias puede estar infravalorada, o puede existir un deterioro fundamental.

### Suma de las partes (SOTP)
Valora cada segmento de negocio por separado con el método más adecuado (DCF, múltiplos o basado en activos) y luego suma. Resta la deuda neta y añade los activos no operativos para llegar al valor del capital propio.

### Análisis de sensibilidad
Varía los supuestos clave (el WACC y la tasa de crecimiento terminal son los que más impacto tienen) en una tabla de datos de doble entrada para entender el rango de valoraciones posibles. Esto revela qué supuestos determinan el resultado.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Valor DCF | V = Σ FCF_t/(1+WACC)^t + TV/(1+WACC)^n | Valoración de la empresa a partir de los flujos de caja |
| Valor terminal por crecimiento de Gordon | TV = FCF_n×(1+g)/(WACC-g) | Valor terminal asumiendo crecimiento perpetuo |
| Valor terminal por múltiplo de salida | TV = EBITDA_n × multiple | Valor terminal mediante múltiplos de mercado |
| WACC | WACC = w_e×r_e + w_d×r_d×(1-τ) | Tasa de descuento ponderada |
| CAPM | r_e = R_f + β×(R_m - R_f) | Estimación del coste del capital propio |
| DDM de crecimiento de Gordon | P = D_1/(r-g) | Valor de la acción a partir de los dividendos |
| Renta residual | V = BV_0 + Σ (ROE-r)×BV_{t-1}/(1+r)^t | Valor a partir del beneficio económico |
| Valor implícito (comparables) | V = Metric × Peer Median Multiple | Valoración relativa |

## Ejemplos resueltos

### Ejemplo 1: DCF en dos etapas
**Datos:**
- FCF actual: $100 M
- Fase 1: crecimiento del FCF del 15 % durante 5 años
- Tasa de crecimiento terminal: 3 %
- WACC: 10 %

**Calcula:** el valor de empresa

**Solución:**

Flujos de caja libres proyectados:
- Año 1: $100 M × 1,15 = $115,0 M
- Año 2: $115 M × 1,15 = $132,3 M
- Año 3: $132,3 M × 1,15 = $152,1 M
- Año 4: $152,1 M × 1,15 = $174,9 M
- Año 5: $174,9 M × 1,15 = $201,1 M

PV de los flujos de caja de la fase 1:
- PV = $115,0/1,10 + $132,3/1,102 + $152,1/1,103 + $174,9/1,104 + $201,1/1,105
- PV = $104,5 + $109,3 + $114,3 + $119,5 + $124,9 = $572,5 M

Valor terminal (crecimiento de Gordon):
- TV = $201,1 M × 1,03 / (0,10 - 0,03) = $207,2 M / 0,07 = $2.959,6 M
- PV del TV = $2.959,6 M / 1,105 = $1.837,7 M

Valor de empresa = $572,5 M + $1.837,7 M = $2.410,1 M

Nota: el valor terminal representa el 76 % del valor total, algo típico que, no obstante, subraya la importancia de los supuestos terminales.

### Ejemplo 2: Análisis de PER comparables
**Datos:**
- EPS de la empresa objetivo: $5,00
- Ratios PER del grupo de comparables: 15x, 17x, 18x, 19x, 22x

**Calcula:** el precio implícito de la acción usando la mediana de los comparables

**Solución:**

PER mediana de los comparables = 18x (valor central del conjunto ordenado)

Precio implícito de la acción = EPS × PER mediana de los comparables = $5,00 × 18 = $90,00

Si la acción cotiza a $75, parece infravalorada respecto a los comparables (descuento del 16,7 %). Antes de concluir, comprueba si un menor crecimiento, unos márgenes más bajos o un mayor riesgo justifican el descuento.

## Errores frecuentes
- El valor terminal domina el resultado del DCF (a menudo el 60-80 % del valor total): examina con lupa los supuestos terminales
- Basura entra, basura sale (garbage-in-garbage-out): un DCF vale lo que valen sus supuestos; la falsa precisión genera falsa confianza
- Usar múltiplos retrospectivos cuando los prospectivos son más relevantes para empresas de rápido crecimiento o cíclicas
- No ajustar los múltiplos comparables por diferencias en las tasas de crecimiento, los márgenes y la estructura de capital
- Referencia circular cuando el WACC depende de la capitalización bursátil, que a su vez depende de la valoración derivada del WACC: itera o usa la estructura de capital objetivo
- Proyectar tasas de crecimiento elevadas de forma indefinida sin considerar las dinámicas competitivas y la reversión a la media
- Ignorar la dilución procedente de la remuneración en acciones en las estimaciones de valor por acción

## Referencias cruzadas
- **historical-risk** (plugin historical-risk del catálogo original, no incluida en esta biblioteca): estimación histórica de la beta para las entradas del CAPM
- **forward-risk** (plugin forward-risk del catálogo original, no incluida en esta biblioteca): estimación del coste del capital propio mediante CAPM y modelos de factores
- **Análisis de estados financieros** (financial-statements): derivación del FCF y del EBITDA a partir de los estados financieros
- **Valoración cualitativa** (qualitative-valuation): complementa los modelos cuantitativos con el análisis de fosos económicos y de calidad
- **Asignación de activos** (asset-allocation): los resultados de la valoración alimentan las decisiones de construcción de cartera

## Ejecución del script

```
uv run scripts/quantitative_valuation.py
```

La cabecera PEP 723 resuelve automáticamente la dependencia de numpy. Como alternativa, ejecuta `python3 scripts/quantitative_valuation.py` después de `pip install numpy`.

- La ejecución sin argumentos imprime una demostración que cubre WACC/CAPM, un DCF en dos etapas con tabla de sensibilidad, modelos de descuento de dividendos, renta residual y múltiplos comparables.
- `--verify` vuelve a ejecutar los cálculos de la demostración y comprueba que las salidas coincidan con los ejemplos resueltos de esta skill (imprime PASS/FAIL y sale con código distinto de cero si no coinciden).
- `--help` lista las clases disponibles.

El archivo está pensado principalmente para importarse como módulo, p. ej. `from quantitative_valuation import DCF, WACC, DividendDiscount, ComparableMultiples`.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
