---
name: equities
description: "Analiza valores de renta variable, modelos de factores y construcción de carteras de renta variable. Úsala cuando el usuario pregunte por acciones, ratios de valoración de acciones, métodos de construcción de índices o análisis de estilo. Actívala también cuando mencionen 'P/E ratio', 'growth vs value', 'market cap weighting', 'sector allocation', 'GICS classification', 'earnings per share', 'Fama-French factors', 'CAPM', 'dividend yield', 'PEG ratio', 'EV/EBITDA', o pregunten qué factores explican la rentabilidad de las acciones."
---

# Renta variable

Esta skill es un procedimiento de decisión: qué métrica de valoración usar para cada empresa, qué metodología de índice encaja con cada mandato y el orden de las operaciones para analizar una acción. Da por supuesto que el usuario puede consultar las definiciones; el valor aquí está en elegir la herramienta correcta.

## Conceptos fundamentales

### Cómo elegir la métrica de valoración

Ajusta la métrica al sector y a la estructura de capital: usar la equivocada es el error más común en el análisis de renta variable.

| Situación | Usar | Evitar | Por qué |
|-----------|-----|-------|-----|
| Entidades financieras (bancos, aseguradoras) | P/B, P/TBV, ROE frente a P/B | EV/EBITDA | La deuda es materia prima, no financiación: EV y EBITDA no tienen sentido; el valor contable se marca más cerca del valor razonable |
| Intensivas en capital (industriales, telecomunicaciones, energía) | EV/EBITDA, EV/EBIT | Solo el P/E | Neutraliza la política de amortización y las diferencias de apalancamiento entre comparables |
| Pagadoras de dividendos maduras (utilities, consumo básico) | Rentabilidad por dividendo + sostenibilidad del payout, P/E | PEG | El crecimiento es bajo y estable; los ingresos y la cobertura son lo que más importa |
| Alto crecimiento, con beneficios bajos o nulos | EV/Ventas, PEG (si hay beneficios), economía unitaria | P/E, P/B | Los beneficios están deprimidos por la reinversión; el valor contable es en su mayor parte intangible |
| Cíclicas (automoción, semiconductores, materiales) | P/E de mitad de ciclo o normalizado, P/B en el valle | P/E puntual | El P/E es más bajo en el pico del ciclo y más alto en el valle: el P/E puntual invierte la señal de compra/venta |
| Beneficios negativos, flujo de caja positivo | EV/EBITDA, P/FCF | P/E, rentabilidad por beneficios | El ratio no está definido o engaña cuando el denominador es negativo |
| REITs e inmobiliario cotizado | P/FFO, P/AFFO, NAV | P/E | La amortización contable (GAAP) distorsiona el beneficio de los inmuebles: lo trata en detalle la skill real-assets (plugin real-assets del catálogo original, no incluida en esta biblioteca) |
| Transfronterizo / apalancamiento distinto | Múltiplos basados en EV | Múltiplos de capital | El valor de empresa normaliza la estructura de capital |

Comprobaciones cruzadas aplicables en todos los casos:
- Usa estimaciones forward (próximos doce meses) para decidir el numerador cuando el negocio esté cambiando; cifras históricas (trailing) cuando la calidad de las estimaciones sea mala.
- Compara con el historial de la propia empresa y con un conjunto de comparables real, no con todo el mercado.
- Traduce cualquier múltiplo a sus supuestos implícitos (crecimiento, margen, rentabilidad exigida) antes de declararlo barato o caro: un múltiplo bajo suele codificar un problema real.

### Cómo elegir la metodología del índice

| Mandato | Metodología | Contrapartida que hay que señalar |
|---------|-------------|-------------------|
| Exposición al mercado barata y fiscalmente eficiente | Ponderación por capitalización (S&P 500, mercado total) | Persigue el momentum por construcción; concentración en megacapitalizaciones: un solo sector puede superar el 30% |
| Reducir la concentración / sesgo a pequeña capitalización | Ponderación equitativa | Mayor rotación y coste de rebalanceo; sesgo estructural de tamaño y contracorriente |
| Romper el vínculo con el peso del precio | Ponderación por fundamentales (ingresos, beneficios, valor contable) | En la práctica, un sesgo value con pasos de más; compara el coste con el de un fondo value explícito |
| Exposición explícita a factores | Índice de factores/estilo (valor, momentum, calidad, baja volatilidad) | Verifica la definición del factor y las reglas de rebalanceo; el timing de factores rara vez funciona |
| Evitar | Ponderación por precio (estilo DJIA) | Un peso proporcional al precio de la acción es económicamente arbitrario: solo herencia |

Reglas de selección: por defecto, ponderación por capitalización para el beta central; añade ponderación equitativa o por fundamentales solo cuando el usuario quiera explícitamente el sesgo incorporado y acepte la rotación; trata cualquier producto "smart beta" como una cartera de factores y evalúa sus cargas de factores, no su nombre comercial.

### Secuencia de análisis de un valor

1. **Clasifica el negocio**: sector (GICS o equivalente), cíclico o defensivo, intensidad de capital, apalancamiento. Esto determina el conjunto de herramientas de valoración (tabla anterior).
2. **Filtro de calidad**: tendencia de ingresos, tendencia de márgenes, ROIC frente al coste del capital, riesgo de balance (deuda neta/EBITDA, cobertura de intereses), evolución del número de acciones (dilución frente a recompras).
3. **Base de beneficios**: elige BPA histórico o forward, revisa si hay partidas extraordinarias y usa el número de acciones diluido. En cíclicas, normaliza a mitad de ciclo.
4. **Valora con la métrica adecuada**: múltiplo principal de la tabla, un múltiplo de comprobación cruzada y, cuando los dividendos sean centrales, una comprobación basada en dividendos (crecimiento de Gordon: P = D1 / (r - g), válida solo cuando g < r).
5. **Contexto de factores y estilo**: estima por regresión (o a ojo) las exposiciones al beta de mercado, tamaño, valor, momentum y calidad. Distingue una tesis específica de la acción de una apuesta de factores que podrías comprar más barata con un índice.
6. **Encaje en cartera**: efecto marginal sobre la concentración sectorial y los sesgos de factores; la base de comparación es la rentabilidad total (precio + dividendos), nunca solo la rentabilidad de precio.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| EV/EBITDA | (Market Cap + Debt - Cash) / EBITDA | Valoración neutral a la estructura de capital |
| Rentabilidad por beneficios (earnings yield) | EPS / Price | Comparar la rentabilidad de la renta variable con la de los bonos |
| PEG | (P/E) / Earnings Growth Rate (in %) | Valoración ajustada por crecimiento |
| Crecimiento de Gordon (Gordon growth) | P = D1 / (r - g) | Valor intrínseco basado en dividendos |
| CAPM | E(R) = R_f + beta × (E(R_m) - R_f) | Rentabilidad exigida como dato de entrada de la valoración |
| Rentabilidad total (total return) | Price Return + Dividend Return | Base de comparación de la rentabilidad |

## Ejemplos resueltos

### Selección de métrica y valoración

**Datos:** Una empresa industrial con una capitalización bursátil de 500 M$, deuda total de 100 M$, caja de 50 M$, EBITDA de 75 M$, BPA de 7,50 $ y precio de 150 $.
**Decide y calcula:**
1. Industrial intensiva en capital → la métrica principal es EV/EBITDA (tabla anterior), con el P/E como comprobación cruzada.
2. EV = 500 M$ + 100 M$ − 50 M$ = 550 M$. EV/EBITDA = 550 M$ / 75 M$ = **7,33x**.
3. Comprobación cruzada: P/E = 150 $ / 7,50 $ = 20,0x; rentabilidad por beneficios = 7,50 / 150 = **5,0 %**.
4. Interpretación: un EV/EBITDA de 7,33x es moderado para una industrial si los márgenes son estables; compáralo con el conjunto de comparables y con el rango propio de la empresa de los últimos 5-10 años. El P/E de 20x parece más caro que el múltiplo de EV porque la empresa soporta poca deuda neta; el múltiplo de EV es la mejor comparación entre comparables.

## Errores frecuentes
- Aplicar EV/EBITDA a bancos o P/E a REITs: el desajuste entre métrica y sector es el error dominante que esta skill existe para prevenir
- Comprar cíclicas con un P/E histórico bajo en el pico del ciclo (la inversión de la "trampa de valor")
- Tratar un índice de ponderación por fundamentales o de smart beta como alfa en lugar de como un sesgo de factores empaquetado
- Confundir la rentabilidad de precio con la rentabilidad total: los dividendos se capitalizan hasta representar una parte importante de la rentabilidad bursátil a largo plazo
- Sesgo de supervivencia en los resultados de backtests de factores o de filtros de selección

## Referencias cruzadas
- **historical-risk** (plugin historical-risk del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): medición de volatilidad y drawdown para series de rentabilidad de acciones
- **statistics-fundamentals** (plugin statistics-fundamentals del catálogo original, no incluida en esta biblioteca; originalmente en el plugin core): estimación del beta mediante regresión CAPM
- **performance-metrics** (plugin performance-metrics del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): ratio de Sharpe y otras medidas de rentabilidad ajustada al riesgo
- **fund-vehicles** (plugin fund-vehicles del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): selección de fondos de renta variable (ETF, fondos de inversión, SMA)
- **Divisas y tipo de cambio** (currencies-and-fx, en esta biblioteca): efectos cambiarios en la renta variable internacional
- **Asignación de activos** (asset-allocation, en esta biblioteca): asignación de renta variable dentro de carteras multiactivo
- **real-assets** (plugin real-assets del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la valoración de REITs (P/FFO, NAV) es responsabilidad de esa skill
- **qualitative-valuation** (plugin qualitative-valuation del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management) y **quantitative-valuation** (plugin quantitative-valuation del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): flujos de trabajo de valoración de una sola empresa más detallados
- **Análisis de estados financieros** (financial-statements, en esta biblioteca): EBITDA, flujo de caja libre, ROIC y análisis de márgenes que sustentan la selección fundamental de acciones
- **equity-compensation** (plugin equity-compensation del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): las acciones del empleador adquiridas mediante RSU, opciones y ESPP conllevan riesgo de renta variable más restricciones fiscales y de uso de información privilegiada
- **factor-investing** (plugin factor-investing del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la evaluación de cargas de factores de los productos smart beta y de estilo prescrita más arriba corresponde a esa skill

## Ejecutar el script

```bash
uv run scripts/equities.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/equities.py --verify   # comprueba las salidas de la demo contra el ejemplo resuelto (sale con 1 si no coinciden)
python3 scripts/equities.py            # alternativa (requiere: pip install numpy)
```

La demo imprime métricas de valoración (incluidos el EV/EBITDA y la rentabilidad por beneficios del ejemplo resuelto), una regresión de factores sobre datos sintéticos y un análisis de concentración sectorial. Ejecuta `--help` para ver la lista de clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python equities.py`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
