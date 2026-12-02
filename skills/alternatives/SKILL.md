---
name: alternatives
description: "Analiza inversiones alternativas, incluidos los fondos de cobertura (\"hedge funds\"), el capital riesgo (\"private equity\") y el capital emprendedor (\"venture capital\"). Úsala cuando el usuario pregunte por estrategias de fondos de cobertura (\"long/short\", \"macro\", \"event-driven\"), métricas de rentabilidad de PE o VC (\"IRR\", \"TVPI\", \"DPI\"), estructuras de comisiones (\"2-and-20\", \"carry\", \"hurdle rates\"), el efecto de la curva J (\"J-curve\"), las primas de iliquidez (\"illiquidity premiums\"), los periodos de bloqueo (\"lock-up periods\") o la replicación de fondos de cobertura (\"hedge fund replication\"). Actívala también cuando los usuarios mencionen \"managed futures\", \"CTA\", \"fund of funds\", \"vintage year\", \"capital calls\", \"distributions\", \"carried interest\", o pregunten cómo evaluar a un gestor de inversiones alternativas."
---

# Inversiones alternativas

## Conceptos clave

### Estrategias de fondos de cobertura
- **Renta variable largo/corto (Long/Short Equity):** combina posiciones largas en acciones infravaloradas con posiciones cortas en acciones sobrevaloradas. La exposición neta puede ir desde neta larga hasta neutra al mercado.
- **Neutra al mercado (Market Neutral):** busca una beta cero respecto al mercado. Las rentabilidades proceden del alfa de la selección de valores, no de la dirección del mercado.
- **Macro global (Global Macro):** toma posiciones en divisas, tipos de interés, renta variable y materias primas basándose en opiniones macroeconómicas. Muy discrecional.
- **Impulsada por eventos (Event-Driven):** obtiene beneficios de los eventos corporativos: fusiones (arbitraje de fusiones), reestructuraciones, escisiones y quiebras.
- **Valor relativo (Relative Value):** explota las discrepancias de precio entre valores relacionados (arbitraje de convertibles, arbitraje de renta fija, arbitraje de estructura de capital).
- **Futuros gestionados/CTA (Managed Futures/CTA):** estrategias sistemáticas de seguimiento de tendencias en los mercados de futuros. Históricamente aportan convexidad positiva (se comportan bien en las crisis).

### Estructuras de comisiones
La comisión estándar de los fondos de cobertura es "2-and-20": una comisión anual de gestión del 2% sobre el patrimonio gestionado (AUM) más una comisión de éxito del 20% sobre los beneficios.

- **Marca de máximo histórico (high-water mark):** las comisiones de éxito solo se cobran sobre los nuevos beneficios que superan el NAV máximo anterior. Protege a los inversores de pagar comisiones por recuperar pérdidas.
- **Tasa de rentabilidad mínima (hurdle rate):** una rentabilidad mínima (a menudo el tipo libre de riesgo) que debe superarse antes de que se apliquen las comisiones de éxito.
- **Clawback (recuperación):** mecanismo para recuperar comisiones de éxito si pérdidas posteriores erosionan ganancias anteriores (más habitual en PE).

### Métricas de capital riesgo (Private Equity)
- **IRR (Internal Rate of Return, tasa interna de rentabilidad):** el tipo de descuento que hace que el VAN de todos los flujos de caja (llamadas de capital y distribuciones) sea cero. La rentabilidad ponderada por dinero canónica: es sensible al momento y al tamaño de los flujos de caja, a diferencia de las rentabilidades ponderadas por tiempo que se utilizan para los fondos de mercados públicos.
- **TVPI (Total Value to Paid-In):** (distribuciones + valor residual) / capital total llamado. Un múltiplo del capital invertido.
- **DPI (Distributions to Paid-In):** distribuciones / capital total llamado. Mide solo la rentabilidad realizada: el múltiplo "cash-on-cash".
- **RVPI (Residual Value to Paid-In):** valor residual / capital total llamado. Mide el valor no realizado. TVPI = DPI + RVPI.

### Curva J (J-Curve)
Los fondos de capital riesgo suelen mostrar rentabilidades negativas en los primeros años porque las comisiones de gestión se cobran sobre el capital comprometido, las inversiones iniciales se registran a coste o con ligeras correcciones a la baja, y las rentabilidades aún no se han materializado. A medida que las empresas en cartera maduran y se desinvierten, las rentabilidades mejoran. La forma característica —pérdidas iniciales seguidas de ganancias— recuerda a la letra J.

### Diversificación por año de cosecha (vintage year)
La rentabilidad de los fondos de PE está influida de forma significativa por el entorno económico en el momento de la inversión. Repartir los compromisos entre varios años de cosecha reduce el riesgo de invertir todo el capital a valoraciones desfavorables.

### Prima de iliquidez
La rentabilidad excedente esperada que se exige por aceptar iliquidez: la imposibilidad de vender rápidamente a valor razonable. El capital riesgo, el capital emprendedor y ciertos fondos de cobertura imponen periodos de bloqueo (1-10+ años). La prima de iliquidez es, en teoría, de 150-400 pb para PE y crédito privado, aunque las estimaciones varían y son objeto de debate.

### Periodos de bloqueo, puertas (gates) y bolsillos segregados (side pockets)
- **Periodo de bloqueo (lock-up):** periodo durante el cual los inversores no pueden reembolsar (normalmente 1-3 años en fondos de cobertura y 7-12 años en PE).
- **Puertas (gates):** límites al porcentaje de los activos del fondo que puede reembolsarse en un único periodo (por ejemplo, 10-25% por trimestre).
- **Bolsillos segregados (side pockets):** posiciones ilíquidas o difíciles de valorar, separadas de la cartera principal. Los inversores no pueden reembolsar los activos en bolsillos segregados hasta que se materialicen.

### Replicación y exposición a factores
Muchas rentabilidades de los fondos de cobertura pueden replicarse con exposición sistemática a factores (mercado de renta variable, tamaño, valor, momentum, crédito, venta de volatilidad). La investigación muestra que una parte significativa del "alfa" de los fondos de cobertura es en realidad beta alternativa: compensación por factores de riesgo bien conocidos. El alfa verdadero (habilidad del gestor neta de la exposición a factores) es escaso y decreciente.

### Diligencia debida (due diligence)
Áreas clave: riesgo operacional (back-office, custodia, prácticas de valoración), capacidad de la estrategia (¿puede escalar la estrategia?), habilidad del gestor frente a exposición a factores, transparencia y reporting, alineación de intereses y cumplimiento normativo.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Comisión de gestión | AUM × Management Fee Rate | Comisión anual sobre los activos |
| Comisión de éxito | max(0, Gains Above HWM) × Perf Fee Rate | Comisión sobre los beneficios |
| Rentabilidad neta (2-and-20) | Gross Return - 2% - 20% × max(0, Gross - Hurdle) | Rentabilidad después de comisiones |
| TVPI | (Distributions + NAV) / Paid-In Capital | Múltiplo de rentabilidad total |
| DPI | Distributions / Paid-In Capital | Múltiplo de rentabilidad realizada |
| RVPI | NAV / Paid-In Capital | Múltiplo de rentabilidad no realizada |
| IRR | Rate r: sum CF_t/(1+r)^t = 0 | Rentabilidad ponderada por dinero |

## Ejemplos resueltos

### Ejemplo 1: lastre de comisiones en un fondo de cobertura
**Datos:** $10M invertidos, rentabilidad bruta = 8%, comisión de gestión del 2%, comisión de éxito del 20%, sin tasa de rentabilidad mínima
**Calcular:** rentabilidad neta y lastre de comisiones
**Solución:**
Comisión de gestión = $10M × 2% = $200,000
Beneficio bruto = $10M × 8% = $800,000
Comisión de éxito = 20% × $800,000 = $160,000 (se cobra sobre los beneficios brutos; con esta estructura de comisiones la comisión de gestión se calcula de forma independiente y no se deduce primero — algunos fondos, en cambio, cobran la comisión de incentivo neta de la comisión de gestión, lo que daría 20% × $600,000 = $120,000; comprueba siempre la documentación del fondo)
Comisiones totales = $200,000 + $160,000 = $360,000
Rentabilidad neta = ($800,000 - $360,000) / $10,000,000 = 4.4%
Lastre de comisiones = 8.0% - 4.4% = 3.6 puntos porcentuales

El inversor conserva un 4.4% de la rentabilidad bruta del 8.0%. Las comisiones consumen el 45% de las rentabilidades brutas en este ejemplo. Con rentabilidades brutas más bajas, el lastre de comisiones en porcentaje se vuelve todavía más severo.

### Ejemplo 2: curva J y múltiplos en capital riesgo
**Datos:** un fondo de PE llama $2M al año durante 5 años (total $10M). Distribuciones: año 4 = $1M, año 5 = $3M, año 6 = $5M, año 7 = $8M, año 8 = $4M. No hay valor residual después del año 8.
**Calcular:** DPI, TVPI y TIR aproximada
**Solución:**
Distribuciones totales = $1M + $3M + $5M + $8M + $4M = $21M
Capital total desembolsado = $2M × 5 = $10M
DPI = $21M / $10M = 2.1x
TVPI = (21M + 0) / $10M = 2.1x (sin residual, por lo que TVPI = DPI)

Flujos de caja para la TIR: año 1: -$2M, año 2: -$2M, año 3: -$2M, año 4: -$2M + $1M = -$1M, año 5: -$2M + $3M = +$1M, año 6: +$5M, año 7: +$8M, año 8: +$4M
Resolver la TIR numéricamente da aproximadamente un 23%.

La curva J es visible: flujos de caja netos negativos en los años 1-4, que se vuelven positivos en el año 5, con la mayor parte del valor devuelto en los años 6-7.

## Errores frecuentes
- Manipulación de la TIR mediante líneas de crédito de suscripción: pedir prestado a nivel del fondo retrasa las llamadas de capital, lo que infla artificialmente la TIR inicial sin mejorar las rentabilidades reales
- Sesgo de supervivencia y de relleno (backfill bias) en las bases de datos de fondos de cobertura: los fondos que fracasan se eliminan y los nuevos entrantes pueden rellenar rentabilidades históricas, inflando la rentabilidad reportada del sector
- La iliquidez enmascara la volatilidad real: las rentabilidades de PE y de los fondos de cobertura se basan en tasaciones o marcas, lo que suaviza la volatilidad reportada y subestima el riesgo real
- Comparar directamente la TIR de PE con las rentabilidades ponderadas por tiempo de los mercados públicos: utiliza el PME (Public Market Equivalent, equivalente de mercado público) para una comparación homogénea

## Referencias cruzadas
- **historical-risk** (plugin historical-risk del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): medición de la rentabilidad y rentabilidad ajustada al riesgo
- **equities** (plugin equities del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): estrategias de renta variable largo/corto y exposiciones a factores
- **fixed-income-corporate** (plugin fixed-income-corporate del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): crédito privado y mercados de préstamos apalancados
- **performance-attribution** (plugin performance-attribution del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): evaluación del alfa del gestor frente a la beta de factores
- **private-placements** (plugin private-placements del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): la vertiente de elegibilidad regulatoria y cumplimiento de las ofertas exentas de la inversión en fondos privados

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
