---
name: performance-attribution
description: "Descompón las rentabilidades de la cartera en componentes explicables para identificar dónde se añadió o se destruyó valor. Úsala cuando el usuario pregunte por la atribución de Brinson, los efectos de asignación frente a selección, la atribución basada en factores, la atribución de renta fija o la atribución de divisas. Actívate también cuando los usuarios mencionen 'what drove my returns', 'was it stock picking or sector bets', 'alpha decomposition', 'multi-period linking', 'interaction effect', 'active return breakdown', o pregunten por qué su cartera superó o quedó por debajo del índice de referencia."
---

# Atribución de rentabilidad

## Conceptos fundamentales

### Atribución de Brinson-Fachler (un solo periodo)
El modelo clásico de atribución de renta variable descompone la rentabilidad activa (rentabilidad de la cartera menos rentabilidad del índice de referencia) en tres efectos:

- **Efecto de asignación (allocation):** valor añadido por sobreponderar o infraponderar sectores respecto al índice de referencia
  - A_i = (w_p,i - w_b,i) × (R_b,i - R_b)
  - Premia sobreponderar sectores que superan la rentabilidad total del índice de referencia
- **Efecto de selección (selection):** valor añadido por elegir mejores valores dentro de cada sector
  - S_i = w_b,i × (R_p,i - R_b,i)
  - Premia superar el índice de referencia del sector con independencia del peso
- **Efecto de interacción (interaction):** efecto combinado de sobreponderar y a la vez superar (o lo contrario)
  - I_i = (w_p,i - w_b,i) × (R_p,i - R_b,i)
  - Captura el beneficio conjunto de sobreponderar un sector Y seleccionar mejores valores en él
- **Rentabilidad activa total:** R_p - R_b = Σ A_i + Σ S_i + Σ I_i

Donde: w_p,i = peso de la cartera en el sector i, w_b,i = peso del índice de referencia en el sector i, R_p,i = rentabilidad de la cartera en el sector i, R_b,i = rentabilidad del índice de referencia en el sector i, R_b = rentabilidad total del índice de referencia.

### Atribución multiperiodo
La atribución de un solo periodo no se capitaliza a lo largo de varios periodos. Se requieren métodos de enlace geométrico:

- **Método de Carino:** escala los efectos aritméticos de cada periodo por c_t = k_t / K, donde k = [ln(1 + R_p) - ln(1 + R_b)] / (R_p - R_b) se calcula por periodo (k_t) y para las rentabilidades acumuladas (K). Los efectos escalados suman exactamente la rentabilidad activa del periodo completo R_p,cum - R_b,cum
- **Método de Menchero:** utiliza un enfoque logarítmico para lograr una descomposición más suave
- **GRAP (Groupe de Recherche en Attribution de Performance):** multiplica los efectos de cada periodo por la rentabilidad acumulada de la cartera anterior a él y la rentabilidad acumulada del índice de referencia posterior a él
- Principio clave: los efectos enlazados deben sumar la rentabilidad activa del periodo completo sin residuo. Carino, Menchero y GRAP tienen como objetivo la diferencia acumulada R_p,cum - R_b,cum; los métodos de atribución geométrica tienen como objetivo la rentabilidad activa geométrica (1 + R_p,cum) / (1 + R_b,cum) - 1. Indica cuál de ellas utiliza un informe

### Atribución basada en factores
Descompone las rentabilidades en exposiciones a factores de riesgo sistemático:

- **Modelo:** R_p = Σ β_k × F_k + α
  - β_k = exposición (carga) de la cartera al factor k
  - F_k = rentabilidad del factor k durante el periodo
  - α = rentabilidad residual no explicada por los factores (alfa verdadero)
- **Factores habituales:** mercado (MKT), tamaño (SMB), valor (HML), momento (UMD), calidad (QMJ), baja volatilidad (BAB)
- **Contribución del factor:** β_k × F_k para cada factor
- **Contribución activa del factor:** (β_p,k - β_b,k) × F_k
- El modelo elegido (Fama-French 3, Carhart 4, Fama-French 5, Barra, Axioma) afecta a los resultados

### Atribución de renta fija
Descompone las rentabilidades de una cartera de bonos en sus fuentes componentes:

- **Rentabilidad por rendimiento (income):** ingreso de cupones devengado durante el periodo (rendimiento × tiempo)
- **Rentabilidad por rodamiento (roll):** apreciación del precio a medida que los bonos "ruedan" por la curva de tipos hacia el vencimiento
- **Rentabilidad por cambio de curva:** impacto de los desplazamientos paralelos y no paralelos de la curva de tipos
  - Efecto duración: -D × Δy (desplazamiento paralelo)
  - Remodelación de la curva (curve reshaping): contribuciones de la duración por tipo clave (key rate duration)
- **Rentabilidad por cambio de diferencial (spread):** impacto de los cambios en el diferencial de crédito: -spread_duration × Δspread
- **Rentabilidad por crédito/impago:** pérdidas por impagos o eventos de crédito
- **Residual:** rentabilidad no explicada (efectos de convexidad, error de modelo)

### Atribución de divisas
En carteras internacionales, las rentabilidades se descomponen en:

- **Rentabilidad local:** rentabilidad del activo en su divisa local
- **Rentabilidad de la divisa:** ganancia/pérdida por los movimientos del tipo de cambio
- **Producto cruzado:** interacción entre la rentabilidad local y la rentabilidad de la divisa
- **Rentabilidad total (divisa base):** R_base ≈ R_local + R_currency + R_local × R_currency
- **Rentabilidad cubierta:** rentabilidad local + coste de cobertura (prima/descuento a plazo)
- Atribución de las decisiones activas de divisa: exposición cambiaria real frente a la exposición cambiaria del índice de referencia

### Atribución basada en posiciones frente a basada en rentabilidades
- **Basada en posiciones:** utiliza las posiciones reales de la cartera; es más precisa, pero requiere datos detallados de posiciones en cada punto de valoración
- **Basada en rentabilidades (análisis de estilo):** regresa las rentabilidades de la cartera contra un conjunto de índices de estilo (p. ej., el análisis de estilo de Sharpe); es menos precisa, pero solo requiere series de rentabilidades
- **Basada en transacciones:** es la más precisa; tiene en cuenta la operativa dentro del periodo utilizando los registros reales de transacciones

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Efecto de asignación (sector i) | A_i = (w_p,i - w_b,i) × (R_b,i - R_b) | Decisiones de ponderación por sector |
| Efecto de selección (sector i) | S_i = w_b,i × (R_p,i - R_b,i) | Selección de valores dentro del sector |
| Efecto de interacción (sector i) | I_i = (w_p,i - w_b,i) × (R_p,i - R_b,i) | Efecto conjunto de asignación y selección |
| Rentabilidad activa total | R_p - R_b = Σ(A_i + S_i + I_i) | La suma de todos los efectos es igual a la rentabilidad activa |
| Contribución de rentabilidad del factor | C_k = β_k × F_k | Rentabilidad procedente de la exposición al factor k |
| Efecto duración | ΔP/P ≈ -D × Δy | Cambio del precio del bono por un desplazamiento del rendimiento |
| Rentabilidad de la divisa | R_fx = (S_end - S_start) / S_start | Impacto del tipo de cambio |

## Ejemplos resueltos

### Ejemplo 1: atribución de renta variable de Brinson-Fachler
**Datos:** cartera de dos sectores (tecnología y sanidad). Cartera: 35 % tecnología (rentabilidad del 15 %), 65 % sanidad (rentabilidad del 8 %). Índice de referencia: 25 % tecnología (rentabilidad del 12 %), 75 % sanidad (rentabilidad del 6 %). Rentabilidad total del índice de referencia: 0,25×12 % + 0,75×6 % = 7,5 %.
**Calcular:** los efectos de asignación, selección e interacción de cada sector, y la rentabilidad activa total.
**Solución:**
1. **Rentabilidad total de la cartera:** 0,35×15 % + 0,65×8 % = 5,25 % + 5,20 % = 10,45 %.
2. **Rentabilidad activa total:** 10,45 % - 7,50 % = **2,95 %**.
3. **Efecto de asignación en tecnología:** (0,35 - 0,25) × (12 % - 7,5 %) = 0,10 × 4,5 % = **+0,45 %** (sobreponderar un sector que superó al índice de referencia).
4. **Efecto de selección en tecnología:** 0,25 × (15 % - 12 %) = 0,25 × 3 % = **+0,75 %** (los valores elegidos en tecnología superaron el índice de referencia de tecnología).
5. **Efecto de interacción en tecnología:** (0,35 - 0,25) × (15 % - 12 %) = 0,10 × 3 % = **+0,30 %** (sobreponderado Y con mejor comportamiento).
6. **Efecto de asignación en sanidad:** (0,65 - 0,75) × (6 % - 7,5 %) = -0,10 × -1,5 % = **+0,15 %** (infraponderar un sector que quedó por detrás del índice de referencia).
7. **Efecto de selección en sanidad:** 0,75 × (8 % - 6 %) = 0,75 × 2 % = **+1,50 %** (los valores elegidos en sanidad superaron el índice de referencia de sanidad).
8. **Efecto de interacción en sanidad:** (0,65 - 0,75) × (8 % - 6 %) = -0,10 × 2 % = **-0,20 %** (infraponderado pero con mejor comportamiento — la interacción es negativa).
9. **Totales:** asignación = 0,45 + 0,15 = **0,60 %**. Selección = 0,75 + 1,50 = **2,25 %**. Interacción = 0,30 + (-0,20) = **0,10 %**. Suma = 0,60 + 2,25 + 0,10 = **2,95 %** ✓.

### Ejemplo 2: atribución basada en factores
**Datos:** un fondo tiene las siguientes cargas factoriales: β_mkt = 1,1, β_smb = 0,3, β_hml = -0,2. Durante el periodo: MKT = 5 %, SMB = 2 %, HML = -1 %. Tasa libre de riesgo = 1 %. Rentabilidad excedente del fondo = 7 %.
**Calcular:** las contribuciones de los factores y el alfa.
**Solución:**
1. **Contribución del mercado:** 1,1 × 5 % = **5,50 %**.
2. **Contribución del tamaño (SMB):** 0,3 × 2 % = **0,60 %**.
3. **Contribución del valor (HML):** -0,2 × (-1 %) = **+0,20 %**.
4. **Rentabilidad total explicada por los factores:** 5,50 + 0,60 + 0,20 = **6,30 %**.
5. **Alfa (residual):** 7,00 % - 6,30 % = **+0,70 %**.
6. **Interpretación:** la rentabilidad excedente del 7 % del fondo se explica en su mayor parte por una beta superior a la del mercado (5,5 %) y un sesgo hacia pequeña capitalización (0,6 %). La carga negativa en valor ayudó (+0,2 %) porque el valor tuvo un comportamiento peor. Una vez contabilizados todos los factores, el gestor generó 0,70 % de alfa verdadero.

## Errores frecuentes
- El efecto de interacción es difícil de interpretar — algunos modelos de atribución lo integran en la asignación o en la selección, lo que cambia significativamente los resultados comunicados
- La atribución multiperiodo exige un enlace geométrico — la atribución aritmética simple no se capitaliza correctamente y los residuos crecen con el tiempo
- La atribución basada en rentabilidades (análisis de estilo) puede no reflejar las posiciones reales, sobre todo en gestores que operan activamente o cambian de estilo
- Los resultados de la atribución por factores dependen en gran medida del modelo de factores elegido — distintos modelos producen estimaciones de alfa distintas
- La atribución de divisas suele pasarse por alto en carteras internacionales, lo que oculta o infla la habilidad aparente
- Sesgo de supervivencia en la evaluación de gestores: solo se analizan los fondos que sobreviven, lo que sobreestima la habilidad media
- Confundir rentabilidades brutas y netas de comisiones al compararlas con los índices de referencia
- Utilizar índices de referencia inadecuados que no se corresponden con el universo de inversión de la cartera

## Referencias cruzadas
- **Política de inversión** (skill investment-policy, de esta biblioteca): la selección de índices de referencia en la IPS alimenta directamente el análisis de atribución de rentabilidad
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca): la atribución después de impuestos exige ajustar las rentabilidades por el impacto fiscal
- **savings-goals** (plugin savings-goals del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la atribución ayuda a evaluar si la estrategia de inversión va por buen camino para cumplir los objetivos
- **liquidity-management** (plugin liquidity-management del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): el lastre del efectivo procedente de las reservas de liquidez afecta a la atribución a nivel de cartera
- **client-review-prep** (plugin client-review-prep del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): los puntos destacados del análisis de atribución son argumentos clave en las reuniones de revisión con clientes
- **Cosecha de pérdidas fiscales** (skill tax-loss-harvesting, de esta biblioteca): el alfa fiscal procedente del TLH debe seguirse y atribuirse por separado

## Ejecución del script
Ejecútalo con `uv run scripts/performance_attribution.py` (la cabecera PEP 723 resuelve numpy automáticamente) o con `python3 scripts/performance_attribution.py` después de `pip install numpy scipy`. Una ejecución sin argumentos imprime tres demos: la atribución de Brinson-Fachler del Ejemplo resuelto 1, una atribución de factores por MCO (OLS) sobre datos sintéticos con semilla, y el enlace multiperiodo de Carino. Usa `--verify` para comprobar que las salidas coinciden con las cifras del ejemplo resuelto de esta skill (código de salida 0 si PASS) y `--help` para una visión general de las clases. El archivo está pensado principalmente para importarse como módulo (p. ej., `from performance_attribution import BrinsonFachler`).

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
