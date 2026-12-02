---
name: investment-policy
description: "Elabora Declaraciones de Política de Inversión (IPS) completas que rigen los objetivos de rentabilidad, la tolerancia al riesgo y las restricciones de la cartera. Úsala cuando el usuario pregunte sobre cómo construir una IPS ('building an IPS'), fijar objetivos de rentabilidad ('setting return objectives'), evaluar la tolerancia al riesgo ('assessing risk tolerance'), definir restricciones de inversión ('defining investment constraints') o establecer políticas de rebalanceo y de índice de referencia ('rebalancing and benchmark policies'). Actívate también cuando el usuario mencione 'investment plan', 'policy portfolio', 'risk capacity vs willingness', 'spending rate for an endowment', 'foundation payout', 'manager selection criteria', o pregunte cómo documentar su estrategia de inversión."
---

# Elaboración de una Declaración de Política de Inversión

## Conceptos clave

### Declaración de Política de Inversión (IPS)
La IPS es el documento rector de todas las decisiones de inversión. Especifica los objetivos (rentabilidad y riesgo), las restricciones, los rangos de asignación de activos, la política de rebalanceo, la selección del índice de referencia y el calendario de revisión. Toda actuación sobre la cartera debe poder rastrearse hasta alguna disposición de la IPS.

### Objetivo de rentabilidad
La rentabilidad requerida es la tasa que financia todos los pasivos y objetivos futuros.

- **Rentabilidad requerida:** despejar la tasa de descuento que iguala el valor presente de los activos con el valor presente de los pasivos o necesidades de gasto futuros.
- **Tasa de gasto (dotaciones y fundaciones):** normalmente se fija como un porcentaje de una media móvil del valor de la cartera (p. ej., el 5% de un patrimonio medio móvil a 3 años). La rentabilidad nominal requerida debe cubrir el gasto + la inflación + las comisiones.
  - Rentabilidad nominal requerida = tasa de gasto + inflación esperada + comisiones de gestión de inversiones

### Tolerancia al riesgo
La tolerancia al riesgo tiene dos dimensiones que deben evaluarse de forma independiente:

- **Capacidad (capacidad financiera):** determinada por el horizonte temporal, la riqueza en relación con los pasivos, la estabilidad de los ingresos y las necesidades de liquidez. Los horizontes más largos y un mayor excedente aumentan la capacidad.
- **Disposición (comodidad psicológica):** determinada por la evaluación conductual, las respuestas pasadas a las pérdidas y las preferencias declaradas.
- **Regla de resolución de conflictos:** cuando la capacidad y la disposición entran en conflicto, prevalece la menor de las dos. Un cliente con alta capacidad pero baja disposición debería invertir de forma conservadora (con formación para elevar con el tiempo su disposición).

### Restricciones (LLTU+U)
En toda IPS deben abordarse cinco categorías de restricciones:

- **Liquidez (Liquidity):** necesidades de efectivo previstas, reservas de emergencia, exigencias de gasto a corto plazo
- **Legal/Regulatorio (Legal/Regulatory):** normas ERISA, disposiciones de los fideicomisos, requisitos de desembolso de las fundaciones, estándares del inversor prudente
- **Horizonte temporal (Time horizon):** de una sola etapa o de varias etapas; los horizontes más largos suelen permitir más riesgo
- **Fiscalidad (Tax):** situación de sujeto pasivo, de diferimiento fiscal o exenta; impacto en la asignación de activos y en el rebalanceo
- **Circunstancias singulares (Unique circumstances):** restricciones ESG/ISR, posiciones concentradas en acciones, acciones del empleador, participaciones heredadas, preferencias personales

### Política de asignación de activos
La Asignación Estratégica de Activos (SAA) define los rangos objetivo a largo plazo:

- Rangos de ejemplo: renta variable 50-70%, renta fija 20-40%, alternativos 0-15%
- Los rangos permiten desviaciones tácticas dentro de los límites de la política
- La asignación de política es el principal motor de la rentabilidad a largo plazo (se suele citar que explica ~90% de la variabilidad de la rentabilidad a lo largo del tiempo)

### Política de rebalanceo
Especifica cuándo y cómo se devuelve la cartera a los pesos objetivo:

- **Por calendario:** rebalancear a intervalos fijos (trimestral, semestral)
- **Por umbral (porcentaje de la cartera):** rebalancear cuando alguna clase de activo se desvía más allá de una banda especificada (p. ej., ±5% absoluto)
- **Combinado:** comprobar a intervalos de calendario y rebalancear solo si se incumplen los umbrales
- Las bandas más anchas reducen los costes de transacción pero permiten más desviación; las bandas más estrechas mantienen la disciplina pero aumentan los costes

### Selección del índice de referencia
Un índice de referencia adecuado debe ser:

- **Invertible:** representa una alternativa pasiva viable
- **Medible:** su rentabilidad puede calcularse con prontitud
- **Especificado de antemano:** elegido antes del periodo de evaluación, no después
- **Adecuado:** coincide con las clases de activo, el estilo y el perfil de riesgo de la cartera
- **Aceptado por el gestor:** el gestor debe estar de acuerdo en que el índice de referencia es justo

### Criterios de selección de gestores (las cinco P)
- **Filosofía (Philosophy):** sistema de creencias de inversión claro y coherente
- **Proceso (Process):** enfoque sistemático y repetible, coherente con la filosofía
- **Personas (People):** equipo experimentado y estable, con incentivos alineados
- **Rentabilidad (Performance):** historial evaluado frente a un índice de referencia adecuado a lo largo de ciclos de mercado completos
- **Precio (Price):** comisiones competitivas en relación con los pares y con el valor añadido

### Calendario de revisión
- **Revisión anual de la IPS:** reevaluar objetivos, restricciones y circunstancias
- **Revisión trimestral de la rentabilidad:** evaluar rentabilidades, atribución y comparación con el índice de referencia
- **Revisión por eventos desencadenantes:** acontecimientos vitales importantes, dislocaciones del mercado o cambios materiales en las circunstancias

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Rentabilidad nominal requerida | R_nom = spending_rate + inflation + fees | Objetivo de rentabilidad de dotaciones y fundaciones |
| Rentabilidad requerida (basada en objetivos) | Despejar: PV(assets) = Σ [CF_t / (1+R)^t] | Rentabilidad requerida individual |
| Rentabilidad real a partir de la nominal | R_real ≈ R_nom - inflation | Conversión entre real y nominal |
| Importe de gasto (media móvil) | Spend = rate × (1/3)(AUM_t + AUM_{t-1} + AUM_{t-2}) | Distribución anual de una dotación |
| Disparador de rebalanceo | |w_actual - w_target| > threshold | Rebalanceo por umbral |

## Ejemplos resueltos

### Ejemplo 1: IPS para una persona de 45 años próxima a la jubilación
**Datos:** 45 años, cartera actual de $2M, necesita $100K/año (en dólares de hoy) a partir de los 65 años, esperanza de vida 90 años, inflación 2.5%, comisiones de la cartera 0.5%.
**Calcule:** la rentabilidad nominal requerida y la orientación de asignación resultante.
**Solución:**
1. Horizonte temporal: 20 años hasta la jubilación + 25 años de jubilación = horizonte de dos etapas.
2. En la jubilación, necesita $100K × (1.025)^20 = $163,862/año en términos nominales.
3. Capital necesario a los 65 años (25 años de desembolsos, suponiendo que la cartera de jubilación gana ~5% real, aproximadamente 7.5% nominal con una inflación del 2.5%): los retiros que crecen con la inflación son una renta constante en términos reales, así que N = $163,862 × [1 - 1.05^(-25)] / 0.05 = $163,862 × 14.094 ≈ **$2.31M** (en dólares de los 65 años).
4. Rentabilidad requerida (sin aportaciones adicionales): despejar $2M × (1+R)^20 = $2.31M → R = (2.31/2.0)^(1/20) - 1 ≈ **0.7% nominal neto de comisiones** (≈1.2% bruto si se añade la comisión del 0.5%). Eso queda por debajo del supuesto de inflación del 2.5%: la rentabilidad real requerida es de aproximadamente -1.7%.
5. Si el cliente además aporta $30K/año, la rentabilidad requerida cae prácticamente a cero. Las necesidades de rentabilidad por sí solas no obligan a una cartera con mucho peso en renta variable.
6. Lógica de asignación: la capacidad de asumir riesgo es alta (horizonte de acumulación de 20 años, activos elevados en relación con el objetivo), así que la disposición rige la elección dentro de un amplio rango aceptable. La rentabilidad requerida es modesta, pero un horizonte total de 45 años, una longevidad más allá de los 90 años y el riesgo de inflación abogan por una presencia sustancial de renta variable; si la disposición es moderada, una asignación 60/40 resulta cómoda, y el cliente podría reducir el riesgo a 40/60 y aun así esperar cumplir el objetivo. Documente en la IPS que la asignación a renta variable se mantiene por protección frente a la inflación y por riesgo de longevidad, no porque el objetivo de rentabilidad lo exija.

### Ejemplo 2: Política de gasto de una dotación
**Datos:** dotación de $50M, regla de gasto del 5% sobre la media móvil a 3 años, inflación esperada 2.5%, comisiones de inversión 0.5%.
**Calcule:** la rentabilidad nominal requerida para mantener el valor real.
**Solución:**
1. Gasto anual = 5% × $50M = $2.5M (suponiendo un patrimonio estable de $50M).
2. Para mantener el poder adquisitivo, la dotación debe crecer al menos al ritmo de la inflación: 2.5%.
3. Rentabilidad nominal requerida = tasa de gasto + inflación + comisiones = 5.0% + 2.5% + 0.5% = **8.0%**.
4. Esto implica una asignación orientada al crecimiento (p. ej., 70% renta variable, 20% renta fija, 10% alternativos).
5. Si el 8% parece agresivo, el consejo de administración puede necesitar reducir la tasa de gasto o aceptar una erosión real gradual.

## Errores frecuentes
- Fijar objetivos de rentabilidad superiores a lo que permite la tolerancia al riesgo: el objetivo de rentabilidad debe ser alcanzable dentro del presupuesto de riesgo
- Ignorar la inflación en los cálculos de la rentabilidad requerida: subestimar el verdadero listón de rentabilidad
- No revisar la IPS cuando cambian las circunstancias: los acontecimientos vitales, los regímenes de mercado y los cambios normativos exigen actualizaciones
- Confundir la capacidad de riesgo con la disposición al riesgo: son evaluaciones separadas y deben conciliarse
- Fijar restricciones demasiado rígidas (reducen la flexibilidad y aumentan los costes) o demasiado laxas (no aportan disciplina)
- Elegir los índices de referencia a posteriori para que la rentabilidad parezca mejor
- Ignorar la interacción entre restricciones (p. ej., consideraciones fiscales que afectan a los rangos de asignación de activos)

## Referencias cruzadas
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca): la localización de activos y la secuencia de retiradas afectan a la sección de restricciones de la IPS
- **performance-attribution** (plugin performance-attribution del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la selección del índice de referencia en la IPS alimenta directamente la evaluación de la rentabilidad
- **liquidity-management** (plugin liquidity-management del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la restricción de liquidez de la IPS depende del análisis de los flujos de caja
- **savings-goals** (plugin savings-goals del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): los objetivos de rentabilidad suelen derivarse de una planificación basada en metas
- **emergency-fund** (plugin emergency-fund del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): el requisito de reserva de emergencia alimenta la restricción de liquidez de la IPS
- **client-review-prep** (plugin client-review-prep del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): la IPS aporta el marco de referencia para evaluar la desviación y la idoneidad durante las revisiones
- **financial-planning-workflow** (plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): el plan financiero informa y queda codificado en la declaración de política de inversión
- **tax-loss-harvesting** (plugin tax-loss-harvesting del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la IPS puede especificar parámetros de la política de cosecha de pérdidas fiscales (umbral mínimo de pérdida, pares de sustitución aprobados)
- **estate-gifting** (plugin estate-gifting del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): las estructuras fiduciarias y los objetivos de transmisión multigeneracional alimentan las restricciones legal/regulatoria y de horizonte temporal de la IPS
- **retirement-decumulation** (plugin retirement-decumulation del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la política de gasto de la IPS documenta la tasa de retirada, las reglas de salvaguarda y la disciplina de rebalanceo utilizadas en la fase de desacumulación

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
