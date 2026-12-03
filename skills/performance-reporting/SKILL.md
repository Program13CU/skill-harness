---
name: performance-reporting
description: "Genera informes de rendimiento claros y precisos para carteras de inversión, con índices de referencia, atribución y paneles de riesgo. Úsala cuando el usuario pregunte por informes de rendimiento de carteras, resúmenes de rentabilidad, comparación con el índice de referencia, paneles de riesgo, seguimiento del avance hacia los objetivos o informes conformes con GIPS. Actívala también cuando el usuario mencione 'quarterly report', 'how did my portfolio do', 'time-weighted vs money-weighted return', 'annualized returns', 'net-of-fee performance', 'rolling Sharpe', o pregunte cómo presentar los resultados de inversión a los clientes."
---

# Informes de rendimiento — Informes y comunicación

## Conceptos fundamentales

### Presentación de rentabilidades
El cálculo exacto y coherente de las rentabilidades es la base de todo informe de rendimiento.

**Rentabilidades por periodo:** presenta los periodos temporales estándar — MTD (month-to-date, lo que va de mes), QTD (quarter-to-date, lo que va de trimestre), YTD (year-to-date, lo que va de año), 1 año, 3 años, 5 años, 10 años y desde el inicio. Indica siempre la fecha exacta de inicio.

**Acumulada frente a anualizada:** anualiza las rentabilidades solo para periodos superiores a 1 año. Anualizar una rentabilidad de 3 meses induce a error, porque implica que esa tasa es sostenible durante un año completo. Para periodos inferiores a 1 año, presenta únicamente rentabilidades acumuladas (totales).

- Fórmula de la rentabilidad anualizada: `(1 + cumulative_return)^(1/years) - 1`
- Para periodos de varios años, presenta siempre tanto las cifras acumuladas como las anualizadas, de modo que el lector pueda ver el crecimiento total del patrimonio y la tasa de capitalización compuesta.

**Bruta frente a neta de comisiones:** especifica siempre si las rentabilidades son brutas o netas de comisiones de gestión, comisiones de asesoramiento y costes de transacción. Las rentabilidades netas de comisiones son las que el inversor experimenta realmente y deben ser la presentación principal. Si muestras rentabilidades brutas, muestra también el lastre de las comisiones (fee drag).

**GIPS (Global Investment Performance Standards, normas globales de rendimiento de las inversiones):** para los informes institucionales, sigue los requisitos de GIPS — construcción de composites, divulgación completa, cálculos verificados y presentación normalizada. Incluso en los informes no conformes con GIPS se aplican los principios de representación justa y divulgación completa.

**Rentabilidades ponderadas por tiempo frente a ponderadas por dinero:**
- La rentabilidad ponderada por tiempo (TWR) elimina el impacto de los flujos de efectivo — úsala para evaluar la habilidad del gestor de inversiones.
- La rentabilidad ponderada por dinero (MWR / TIR) refleja la experiencia real del inversor, incluido el momento de las aportaciones y los reembolsos — úsala para evaluar el resultado del inversor.

### Motores de cálculo
`scripts/performance_reporting.py` implementa los cálculos de rentabilidad que hay detrás de estos informes:

- **Dietz modificado (`ModifiedDietz`):** aproxima la TWR ponderando cada flujo de efectivo externo por la fracción del periodo durante la que estuvo invertido: R = (V_end - V_start - sum(CF)) / (V_start + sum(w_i * CF_i)), con w_i = (D - d_i)/D. Es una aproximación aceptable según GIPS cuando no se dispone de valoraciones diarias.
- **TWR verdadera (`TimeWeightedReturn`):** encadena las rentabilidades de los subperiodos, prod(1 + r_t) - 1, con un asistente de anualización que rechaza los periodos inferiores a 1 año.
- **TIR / MWR (`MoneyWeightedReturn`):** resuelve numéricamente VAN(tasa) = 0 mediante el método de búsqueda de raíces de Brent (`scipy.optimize.brentq`) sobre un intervalo de acotación, y devuelve la rentabilidad anual ponderada por dinero.
- **Composites GIPS (`CompositeReturn`):** rentabilidad del composite ponderada por activos usando los valores de inicio de periodo como pesos, más la rentabilidad equiponderada y la dispersión interna ponderada por activos que GIPS exige para los composites con 6 o más carteras.
- **Periodos estándar (`PeriodReturns`):** ventanas móviles al estilo MTD/QTD/YTD (de 1 mes a 10 años) y desde el inicio hasta la fecha a partir de una serie de rentabilidades diarias, anualizando solo los periodos de 1 año o más.

### Comparación con el índice de referencia
Una cifra de rentabilidad aislada carece de significado. El contexto exige un índice de referencia.

**Selección del índice de referencia adecuado:** el índice de referencia debe coincidir con el estilo de inversión, la geografía, la capitalización y la combinación de clases de activos de la cartera. Una cartera de renta variable de gran capitalización estadounidense debería compararse con el S&P 500 o el Russell 1000, no con el MSCI Emerging Markets Index.

- Para carteras multiactivo, usa un índice de referencia combinado (por ejemplo, 60% S&P 500 / 40% Bloomberg Aggregate).
- El índice de referencia debe ser invertible — el inversor podría haberlo mantenido como alternativa pasiva.
- Documenta la justificación del índice de referencia y mantenlo coherente a lo largo del tiempo para evitar la selección interesada (cherry-picking).

**Rentabilidad activa (alfa):** rentabilidad de la cartera menos rentabilidad del índice de referencia. Un alfa positivo indica un comportamiento superior al índice; un alfa negativo, un comportamiento inferior.

**Error de seguimiento y ratio de información:** para las definiciones y el cálculo, consulta Métricas de rendimiento ajustado al riesgo (performance-metrics). En los informes, preséntalos junto a la rentabilidad activa para que el lector pueda juzgar con qué consistencia se logró la rentabilidad superior.

### Panel de riesgo
Complementa la presentación de rentabilidades con métricas de riesgo para ofrecer una imagen completa. Para las definiciones y el cálculo de estas métricas (volatilidad, VaR, caída, etc.), consulta historical-risk (plugin wealth-management del catálogo original, no incluida en esta biblioteca).

**Métricas de la instantánea actual:**
- Volatilidad anualizada
- Caída máxima y caída actual
- Valor en riesgo (VaR) con niveles de confianza del 95% y 99%
- Beta respecto al índice de referencia

**Métricas móviles:** muestran cómo evoluciona el riesgo a lo largo del tiempo, no solo una estimación puntual.
- Ratio de Sharpe móvil a 12 meses
- Volatilidad móvil a 12 meses
- Beta móvil a 36 meses
- Gráfico de caída móvil

**Desglose de la exposición al riesgo:**
- Concentración sectorial y pesos frente al índice de referencia
- Exposiciones a factores (valor, crecimiento, momentum, calidad, tamaño)
- Asignación geográfica
- Duración y calidad crediticia (para renta fija)

### Resumen de atribución
Explica *por qué* la cartera obtuvo una rentabilidad superior o inferior.

**Atribución de Brinson (asignación, selección, interacción) y descomposición por factores:** para la metodología y las fórmulas, consulta Atribución de rentabilidad (performance-attribution). En un informe, resume cada efecto en una frase en lenguaje llano (por ejemplo, "la ponderación sectorial aportó 0.2%, la selección de valores aportó 0.4%").

**Mayores contribuidores positivos y negativos (a nivel de posiciones):**
- Enumera las 5-10 posiciones que contribuyeron más positiva y más negativamente a la rentabilidad de la cartera.
- Muestra tanto la rentabilidad de la posición como su contribución a la rentabilidad total de la cartera (peso x rentabilidad).
- Aporta un comentario breve sobre por qué cada uno de los principales contribuidores, positivos o negativos, se comportó como lo hizo.

### Seguimiento del avance hacia los objetivos
Para los inversores orientados a objetivos, enmarca el rendimiento en términos del avance hacia sus objetivos concretos.

**Evaluación de la senda (on-track):** ¿la cartera va por buen camino, por detrás o por delante respecto al plan financiero?

**Probabilidad de éxito:** usa una simulación de Monte Carlo para estimar la probabilidad de alcanzar el objetivo dados los activos actuales, la tasa de ahorro, el horizonte temporal y los supuestos de rentabilidad/riesgo esperados. Exprésala como porcentaje (por ejemplo, "82% de probabilidad de financiar la jubilación a los 65 años").

**Rentabilidad proyectada frente a rentabilidad requerida:** compara la rentabilidad necesaria para alcanzar el objetivo con la rentabilidad esperada de la cartera actual. Si la rentabilidad requerida supera lo que es razonable, señálalo como una brecha de planificación.

**Seguimiento de hitos:** expresa el avance como porcentaje del objetivo financiado. Por ejemplo: "Objetivo de jubilación: $2,000,000. Cartera actual: $850,000. 42.5% financiado con 15 años restantes."

### Buenas prácticas de visualización
Los gráficos comunican más rápido que las tablas. Elige el gráfico adecuado para el mensaje.

**Gráfico de crecimiento de $10,000:** muestra el crecimiento acumulado del patrimonio de la cartera frente al índice de referencia a lo largo del tiempo. Es intuitivo para cualquier público. Usa escala logarítmica para periodos largos, para evitar la distorsión visual que provoca la capitalización compuesta.

**Gráfico de rentabilidad móvil:** muestra las rentabilidades móviles a 12 o 36 meses a lo largo del tiempo. Revela la consistencia y los cambios de régimen. Es más informativo que una única cifra anualizada.

**Gráfico de caída:** muestra las caídas de pico a valle a lo largo del tiempo. Comunica el riesgo de forma visceral, algo que las cifras de volatilidad no logran.

**Gráfico de tarta o de barras de asignación de activos:** asignación actual frente a objetivo/índice de referencia. Usa un gráfico de barras agrupadas para mostrar ambas en paralelo.

**Diagrama de dispersión riesgo-rentabilidad:** sitúa la cartera y el índice de referencia (y posiblemente el grupo de comparación) en un plano de rentabilidad anualizada frente a volatilidad anualizada. Son deseables las posiciones en la parte superior izquierda (rentabilidad alta, riesgo bajo).

### Frecuencia y estructura de los informes
- **Resumen mensual:** 1 página — rentabilidad destacada, comparación con el índice de referencia, principales motores de atribución y cualquier acontecimiento relevante.
- **Detallado trimestral:** 3-5 páginas — tabla completa de rentabilidades, atribución, panel de riesgo, avance hacia los objetivos, comentario de mercado y perspectivas.
- **Anual exhaustivo:** 8-15 páginas — todo lo del informe trimestral más el repaso del año, el resumen de información fiscal, las actualizaciones de planificación y la revisión de la IPS (declaración de política de inversión).

### Comunicación en lenguaje llano
La habilidad más importante a la hora de informar es traducir las cifras a significado.

- No te limites a decir "la cartera rentó un 8.1% en lo que va de año". Añade contexto: "la cartera rentó un 8.1% en lo que va de año, superando a su índice de referencia en 0.6 puntos porcentuales, impulsada principalmente por una sólida selección de valores en el sector tecnológico".
- Explica si el rendimiento es bueno o malo en relación con las expectativas y el plan.
- Usa analogías y comparaciones que el público entienda.
- Define los términos técnicos la primera vez que los uses o incluye un glosario.
- Empieza por la conclusión y después aporta el detalle de apoyo para quien quiera profundizar.

## Ejemplos resueltos

### Ejemplo 1: resumen de informe de rendimiento trimestral
**Datos:** una cartera equilibrada (60% renta variable / 40% renta fija) rentó un 3.2% en el tercer trimestre (índice de referencia: 2.8%). En lo que va de año, la cartera rentó un 8.1% frente al 7.5% del índice de referencia. El ratio de Sharpe de la cartera es 0.85 en los últimos 12 meses. La selección de valores de renta variable en tecnología (+0.3%) y una infraponderación en energía (-0.1%) fueron los principales motores de atribución.

**Análisis:**

**Titular:** la cartera superó a su índice de referencia en 0.4 puntos porcentuales en el tercer trimestre y en 0.6 puntos porcentuales en lo que va de año, impulsada por una sólida selección de valores en tecnología.

**Tabla resumen de rentabilidades:**

| Periodo | Cartera | Índice de referencia | Rentabilidad activa |
|--------|-----------|-----------|---------------|
| 3T     | +3.2%     | +2.8%     | +0.4%         |
| YTD    | +8.1%     | +7.5%     | +0.6%         |

**Aspectos destacados de la atribución:**
- La selección de valores tecnológicos contribuyó con +0.3% — el mayor motor individual de la rentabilidad superior.
- La infraponderación en energía restó -0.1%, ya que los precios de la energía repuntaron en el trimestre.
- Una rentabilidad activa neta de +0.4% demuestra una selección de valores ascendente (bottom-up) disciplinada.

**Contexto de riesgo:**
- Un ratio de Sharpe de 0.85 en los últimos 12 meses indica que la cartera está generando una rentabilidad excedente ajustada al riesgo significativa.
- La volatilidad de la cartera se mantiene en línea con la del índice de referencia, de modo que la rentabilidad superior no proviene de asumir más riesgo.

**Resumen en lenguaje llano para el cliente:** "Su cartera ganó un 3.2% este trimestre, superando al índice de referencia en alrededor de medio punto porcentual. En lo que va de año, va por delante del índice de referencia por un margen similar. El principal motor fueron nuestras selecciones de valores tecnológicos, que superaron al sector tecnológico en su conjunto. Seguimos por buen camino respecto a su plan financiero a largo plazo."

### Ejemplo 2: avance hacia el objetivo — financiación de la jubilación
**Datos:** un cliente tiene un objetivo de jubilación de $2,000,000 en dólares de hoy. El valor actual de la cartera es $850,000. El horizonte temporal es de 15 años. La aportación anual actual es de $30,000 (con un aumento del 3% anual). La rentabilidad esperada de la cartera es del 7% nominal y la volatilidad esperada, del 12%. El supuesto de inflación es del 2.5%.

**Análisis:**

**Situación actual:**
- Objetivo: $2,000,000 (en dólares de hoy)
- Activos actuales: $850,000
- Ratio de financiación: 42.5%
- Tiempo restante: 15 años

**Proyección (determinista):**
- Valor futuro de los activos actuales al 4.5% de rentabilidad real en 15 años: $850,000 x (1.045)^15 = aproximadamente $1,636,000
- Valor futuro de las aportaciones ($30,000/año con un aumento del 3%/año) al 4.5% real: aproximadamente $620,000
- Total proyectado (real): aproximadamente $2,256,000
- Evaluación determinista: **por buen camino** — se proyecta superar el objetivo en unos $256,000

**Proyección (Monte Carlo, 10,000 simulaciones):**
- Resultado mediano: $2,180,000
- Percentil 25: $1,650,000
- Percentil 10: $1,320,000
- Probabilidad de alcanzar el objetivo de $2,000,000: **68%**

**Interpretación:** aunque la proyección determinista muestra que el cliente va por buen camino, el análisis de Monte Carlo revela una probabilidad de éxito del 68% — razonable, pero no muy alta. La diferencia entre la visión determinista y la probabilística se debe al riesgo de secuencia de rentabilidades y al lastre de la volatilidad.

**Recomendaciones para mejorar la probabilidad de éxito:**
- Aumentar las aportaciones anuales en $5,000 (eleva la probabilidad a ~78%).
- Plantear una reducción moderada del objetivo de gasto o una fecha de jubilación flexible.
- Mantener la asignación actual — reducir el riesgo en esta etapa bajaría la rentabilidad esperada y reduciría la probabilidad de éxito.

**Resumen para el cliente:** "Tiene $850,000 ahorrados para su objetivo de jubilación de $2,000,000, lo que supone el 42.5% del camino con 15 años por delante. Según nuestras proyecciones, tiene aproximadamente un 68% de probabilidades de alcanzar su objetivo con su plan de ahorro actual. Es una posición razonable, pero podemos mejorar sus probabilidades aumentando su aportación anual o introduciendo cierta flexibilidad en su fecha de jubilación."

## Errores frecuentes
- Seleccionar interesadamente periodos favorables para presentar el rendimiento bajo su mejor luz. Muestra siempre los periodos estándar y las rentabilidades desde el inicio.
- No mostrar el riesgo junto a las rentabilidades. Una rentabilidad del 15% con una volatilidad del 30% es una historia muy distinta de un 15% con una volatilidad del 10%.
- Usar índices de referencia inadecuados para favorecer el rendimiento. Comparar un fondo de renta variable de crecimiento con un índice de valor en mercados favorables al crecimiento es deshonesto.
- Demasiada jerga para públicos no técnicos. Los ratios de Sharpe y el error de seguimiento no significan nada para la mayoría de los clientes si no se explican.
- No dar contexto a las cifras. ¿Un 8% es bueno o malo? Depende del índice de referencia, del riesgo asumido, del entorno de mercado y del objetivo.
- Mostrar rentabilidades de periodos cortos anualizadas. Una rentabilidad del 5% en un mes no es un "60% anualizado" — esto induce a error y nunca debería presentarse.
- Presentar únicamente rentabilidades ponderadas por tiempo cuando el momento de los flujos de efectivo del cliente afectó significativamente a su experiencia real. Muestra rentabilidades ponderadas por dinero junto a la TWR cuando haya flujos grandes o mal cronometrados.
- Sesgo de supervivencia en la elaboración de informes de composites: excluir cuentas canceladas o estrategias de mal comportamiento de los historiales de rentabilidad.
- Ignorar los impuestos: para los inversores sujetos a tributación, lo que realmente importa son las rentabilidades después de impuestos.

## Referencias cruzadas
- **statistics-fundamentals** (plugin core del catálogo original, no incluida en esta biblioteca): distribuciones de rentabilidad, intervalos de confianza para las proyecciones.
- **Valor del dinero en el tiempo** (time-value-of-money): proyecciones de valor futuro, matemáticas de anualización.
- **Métricas de rendimiento ajustado al riesgo** (performance-metrics): detalles del cálculo del Sharpe, el Sortino y el ratio de información.
- **historical-risk** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): cálculo de volatilidad, caída y VaR para los paneles de riesgo.
- **Asignación de activos** (asset-allocation): construcción de índices de referencia para carteras multiactivo.
- **quantitative-valuation** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): supuestos de rentabilidad prospectiva para las proyecciones de objetivos.
- **finance-psychology** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): efectos de encuadre en cómo se presenta el rendimiento a los clientes.
- **client-review-prep** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): los datos de rendimiento se integran en el paquete de la reunión de revisión con el cliente.

## Ejecutar el script
Ejecútalo con `uv run scripts/performance_reporting.py` (la cabecera PEP 723 resuelve numpy/scipy automáticamente) o con `python3 scripts/performance_reporting.py` después de `pip install numpy scipy`. Una ejecución sin argumentos imprime cinco demos: una rentabilidad por Dietz modificado, una TWR encadenada, una TIR resuelta mediante el método de Brent, un resumen de composite GIPS y una tabla de rentabilidades por periodos estándar. Usa `--verify` para comprobar que las salidas de las demos coinciden con los valores esperados (código de salida 0 en PASS) y `--help` para ver una panorámica de las clases. El archivo está pensado principalmente para importarse como módulo (por ejemplo, `from performance_reporting import ModifiedDietz, MoneyWeightedReturn`).

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
