---
name: proposal-generation
description: "Genera propuestas de inversión de extremo a extremo que abarcan el perfilado de riesgo, la recomendación de una cartera modelo, la ilustración de comisiones, las proyecciones y la revisión de cumplimiento. Úsala cuando el usuario pregunte sobre cómo crear una propuesta para un posible cliente, cómo asignar las puntuaciones del cuestionario de riesgo a carteras modelo, cómo construir ilustraciones de comisiones con costes escalonados, cómo producir proyecciones Monte Carlo o por escenarios, cómo analizar la cartera actual de un posible cliente para detectar oportunidades de mejora, cómo revisar propuestas para que cumplan la Regla de Marketing de la SEC o cómo diseñar plantillas de propuestas para una firma con varios asesores. Actívala también cuando los usuarios mencionen 'investment proposal', 'proposal generation', 'risk profiling', 'Riskalyze', 'Nitrogen', 'fee illustration', 'transition analysis', 'current vs proposed portfolio' o 'proposal compliance review'."
---

# Generación de propuestas

## Conceptos clave

### Arquitectura del flujo de trabajo de propuestas
La propuesta de inversión es la pieza central del proceso de venta asesorada. Traduce la situación financiera y los objetivos de un posible cliente en una recomendación de inversión concreta y accionable. El flujo de trabajo de extremo a extremo avanza por etapas definidas:

1. **Reunión de descubrimiento** — el asesor se reúne con el posible cliente para entender su situación financiera, sus objetivos, sus preocupaciones y sus expectativas. El asesor recopila los extractos de cuentas actuales, las declaraciones de la renta y cualquier plan financiero existente. La reunión de descubrimiento marca el tono de la relación de asesoramiento y fija las expectativas sobre la propuesta.
2. **Recopilación y organización de datos** — el asesor o el equipo de operaciones introduce los datos del posible cliente en el sistema de propuestas: información personal, posiciones actuales (manualmente o mediante agregación de cuentas), objetivos financieros, horizontes temporales, ingresos, gastos, situación fiscal y cualquier circunstancia singular (posiciones concentradas, acciones restringidas, necesidades de planificación patrimonial).
3. **Perfilado de riesgo** — el posible cliente completa un cuestionario de tolerancia al riesgo. El sistema puntúa las respuestas y genera un perfil de riesgo que se corresponde con una posición en el espectro riesgo-rentabilidad de la firma. El perfil de riesgo es el puente entre las preferencias subjetivas del cliente y la construcción objetiva de la cartera.
4. **Selección de la cartera modelo** — la puntuación del perfil de riesgo se asigna a una cartera modelo concreta del catálogo de la firma. El asesor revisa esa asignación, tiene en cuenta cualquier factor específico del cliente que pudiera justificar un ajuste (sensibilidad fiscal, necesidades de ingresos, preferencias ESG, posiciones concentradas) y confirma el modelo recomendado.
5. **Análisis de la cartera actual** — si el posible cliente tiene inversiones existentes, el sistema analiza sus posiciones actuales: asignación de activos, métricas de riesgo, ratios de gastos, lotes fiscales, posiciones concentradas, solapamientos y deriva de estilo. Este análisis cuantifica la diferencia entre la cartera actual y el modelo recomendado.
6. **Generación del documento de propuesta** — el sistema ensambla el documento de propuesta a partir de plantillas y lo rellena con los datos específicos del cliente, la cartera recomendada, el cuadro de comisiones, las proyecciones y las advertencias legales. El documento de propuesta es el entregable que el posible cliente revisa y utiliza para tomar su decisión.
7. **Revisión de cumplimiento** — antes de presentar la propuesta, esta pasa por una revisión de supervisión para verificar la documentación de idoneidad, el cumplimiento en la presentación de rentabilidades, la suficiencia de la revelación de comisiones y la presencia de las advertencias legales correspondientes. En las firmas sujetas a la Regla de Marketing de la SEC, las propuestas que incluyen datos de rentabilidad exigen un escrutinio adicional.
8. **Presentación y debate** — el asesor presenta la propuesta al posible cliente, recorre el análisis y la recomendación, responde a las preguntas y aborda las preocupaciones. La reunión de presentación es donde se demuestra la propuesta de valor del asesoramiento.
9. **Revisión y finalización** — a partir de los comentarios del posible cliente, el asesor puede modificar la recomendación (otro modelo, una asignación ajustada, una estructura de comisiones modificada) y regenerar la propuesta.
10. **Aceptación y alta del cliente** — el posible cliente acepta la propuesta firmando el contrato de asesoramiento (IMA o similar). Los datos de la propuesta fluyen hacia el proceso de alta: apertura de la cuenta, aportación de fondos e inversión inicial en el modelo recomendado.

El flujo de trabajo es iterativo, no estrictamente lineal. Los posibles clientes pueden solicitar varias revisiones, pedir comparaciones entre distintos modelos o incorporar activos adicionales al alcance después de la propuesta inicial. El sistema de propuestas debe permitir el control de versiones y la regeneración eficiente.

### Perfilado de riesgo y asignación al modelo
El perfilado de riesgo es la base de la recomendación de la propuesta. El cuestionario de riesgo produce una puntuación cuantitativa que determina qué cartera modelo es adecuada para el posible cliente.

**Diseño del cuestionario de riesgo:**
- Los cuestionarios suelen contener entre 10 y 25 preguntas que evalúan tanto la disposición (tolerancia conductual/emocional a las pérdidas) como la capacidad (habilidad financiera para absorber pérdidas sin poner en peligro los objetivos).
- Los formatos de pregunta habituales incluyen: tolerancia a la pérdida basada en escenarios ("Si su cartera perdiera un 20% en un mes, ¿vendería, mantendría o compraría más?"), evaluación del horizonte temporal, evaluación de la estabilidad de los ingresos y autoevaluación de la experiencia inversora.
- La puntuación produce un resultado numérico (por ejemplo, 1-100) o una clasificación categórica (Conservador, Conservador moderado, Moderado, Moderadamente agresivo, Agresivo).
- Las herramientas de perfilado de riesgo de terceros (Riskalyze/Nitrogen, Tolerisk, FinaMetrica) ofrecen cuestionarios validados y probados estadísticamente, con metodologías de puntuación defendibles. Se prefieren a los cuestionarios caseros porque han pasado una validación psicométrica y están ampliamente aceptados por los reguladores.

**Diseño del catálogo de carteras modelo:**
Una firma de asesoramiento típica mantiene entre 5 y 10 carteras modelo que cubren todo el espectro riesgo-rentabilidad:

| Rango de puntuación de riesgo | Nombre del modelo | Renta variable/renta fija | Rango de rentabilidad esperada | Caída máxima esperada |
|-----------------|------------|--------------------|-----------------------|----------------------|
| 1-20 | Renta conservadora (Conservative Income) | 20/80 | 3-5% | -8 a -12% |
| 21-35 | Conservador moderado (Moderate Conservative) | 35/65 | 4-6% | -12 a -18% |
| 36-50 | Moderado (Moderate) | 50/50 | 5-7% | -18 a -25% |
| 51-65 | Crecimiento moderado (Moderate Growth) | 65/35 | 6-8% | -25 a -32% |
| 66-80 | Crecimiento (Growth) | 80/20 | 7-9% | -32 a -40% |
| 81-100 | Crecimiento agresivo (Aggressive Growth) | 95/5 | 8-11% | -40 a -50% |

Cada modelo se define mediante una asignación estratégica de activos con pesos objetivo y rangos permitidos para cada clase de activo, junto con selecciones concretas de fondos o ETF que implementan esa asignación. Los modelos deben revisarse y rebalancearse según un calendario definido (normalmente trimestral o semestral).

**Alineación con la idoneidad:**
El perfil de riesgo por sí solo no determina la recomendación. El asesor también debe considerar:
- **Horizonte temporal** — un inversor joven con un horizonte largo puede tener un perfil moderado, pero razonablemente podría situarse en un modelo de crecimiento, mientras que un jubilado con la misma puntuación de riesgo necesita un posicionamiento más conservador debido al riesgo de secuencia de rentabilidades.
- **Necesidades de ingresos** — un posible cliente que necesite rentas de la cartera puede requerir un modelo inclinado hacia activos generadores de ingresos, sea cual sea su puntuación de riesgo.
- **Sensibilidad fiscal** — una cuenta sujeta a impuestos puede justificar una versión del modelo con gestión fiscal (bonos municipales, una capa de cosecha de pérdidas fiscales, estrategias de renta variable con baja rotación).
- **Posiciones concentradas** — un posible cliente con una posición grande en un único valor puede necesitar una estrategia de transición en lugar de una asignación inmediata al modelo completo.
- **Preferencias ESG** — si el posible cliente tiene preferencias ambientales, sociales o de gobernanza, la firma puede ofrecer variantes con cribado ESG de sus modelos estándar.

**Documentación de la justificación de la recomendación:**
La propuesta debe articular por qué este modelo concreto es adecuado para este posible cliente. La justificación debe referirse a la puntuación del perfil de riesgo, a las características riesgo-rentabilidad del modelo y a cómo encaja la recomendación con los objetivos declarados, el horizonte temporal y las restricciones del posible cliente. Esta documentación sirve tanto de herramienta de comunicación con el cliente como de registro de idoneidad a efectos de cumplimiento.

### Componentes del documento de propuesta
Una propuesta de inversión completa suele incluir las siguientes secciones:

**Resumen ejecutivo** — una visión general de una página de la recomendación: quién es el cliente, qué se recomienda, por qué es adecuado y el resultado esperado. El resumen ejecutivo suele ser la única página que algunos responsables de la decisión leen con detalle; debe ser claro y convincente.

**Recapitulación del perfil del cliente** — un resumen de la situación financiera del posible cliente tal como la entiende el asesor: información personal, objetivos financieros, horizonte temporal, puntuación e interpretación del perfil de riesgo, resumen de ingresos y gastos, situación fiscal y cualquier circunstancia especial. Esta sección demuestra que el asesor escuchó durante el descubrimiento y que entiende correctamente las necesidades del posible cliente.

**Análisis de la cartera actual (si procede)** — para los posibles clientes con inversiones existentes, esta sección ofrece:
- Lista de posiciones con sus valores de mercado actuales
- Desglose de la asignación de activos (gráfico circular y tabla) comparado con la asignación recomendada
- Métricas de riesgo: desviación estándar de la cartera, beta, ratio de Sharpe, estimación de la caída máxima
- Análisis de gastos: ratio de gastos medio ponderado, coste anual total en dólares
- Identificación de posiciones concentradas: cualquier posición individual que supere el 5-10% de la cartera
- Análisis de estilo: ubicación en el estilo de Morningstar (style box), exposiciones a factores
- Análisis de ingresos: rentabilidad actual, proyección de ingresos
- Resumen de lotes fiscales: plusvalías y minusvalías latentes, corto plazo frente a largo plazo, impacto fiscal estimado de la liquidación

**Cartera recomendada** — el núcleo de la propuesta:
- Objetivos de asignación de activos con representación visual (gráfico circular, gráfico de barras)
- Lista de posiciones: cada fondo o ETF, su papel en la clase de activo, su ratio de gastos, su peso objetivo y su importe en dólares
- Perfil riesgo-rentabilidad de la cartera recomendada: rentabilidad esperada, desviación estándar, ratio de Sharpe, estimación de la caída máxima
- Tabla comparativa: cartera actual frente a cartera recomendada en las métricas clave
- Proyección de ingresos: rentabilidad esperada e ingresos anuales de la cartera recomendada

**Cuadro de comisiones** — una revelación completa de todos los costes que soportará el cliente (véase la sección Ilustración de comisiones más abajo).

**Contexto de rentabilidad histórica** — cómo se ha comportado históricamente el modelo recomendado o una asignación similar. Esta sección exige una atención cuidadosa al cumplimiento (véanse las secciones Proyecciones de rentabilidad y advertencias legales, más abajo). Las presentaciones habituales incluyen:
- Rentabilidades históricas de la cartera modelo (si existe un historial) o de un índice de referencia combinado que represente la asignación objetivo
- Rentabilidades por año natural que muestren tanto años positivos como negativos
- Gráfico de crecimiento de $1 millón en un periodo retrospectivo (por ejemplo, 10 o 20 años)
- Comportamiento durante acontecimientos de mercado concretos (crisis de 2008-2009, caída por la COVID de 2020, shock de tipos de 2022)

**Proyecciones por escenarios** — análisis prospectivo que muestra resultados potenciales:
- Resultados de simulación Monte Carlo: probabilidad de alcanzar el objetivo del cliente, resultado mediano, percentil 10 (mal escenario), percentil 90 (buen escenario)
- Proyecciones lineales a la rentabilidad esperada (con la advertencia explícita de que son solo ilustrativas)
- Escenarios de pruebas de estrés: cómo se comportaría la cartera si se repitieran crisis históricas

**Advertencias legales y revelaciones** — el lenguaje legal exigido (véase la sección Revisión de cumplimiento más abajo).

**Próximos pasos** — una llamada a la acción clara: firmar el contrato de asesoramiento, aportar fondos a la cuenta y empezar a invertir. Incluye un calendario de implementación.

### Ilustración de comisiones
La sección de ilustración de comisiones de la propuesta debe presentar los costes de forma clara, completa y conforme a los requisitos de revelación de comisiones. Los posibles clientes toman decisiones basándose en las comisiones; una revelación de comisiones incompleta o engañosa socava la confianza y genera riesgo regulatorio.

**Presentación de la comisión de asesoramiento:**
- Presenta el cuadro de comisiones de la firma con todos los tramos y puntos de ruptura. En un cuadro escalonado, muestra tanto el tipo marginal de cada tramo como el tipo combinado (efectivo) para el nivel de activos concreto del posible cliente.
- Ejemplo de ilustración de un cuadro de comisiones escalonado para una cartera de $2M:

| Tramo | Tipo | Activos en el tramo | Comisión del tramo |
|------|------|---------------|-------------|
| Primeros $500K | 1.00% | $500,000 | $5,000 |
| Siguientes $500K | 0.85% | $500,000 | $4,250 |
| Siguientes $1M | 0.75% | $1,000,000 | $7,500 |
| **Total** | **Combinado: 0.8375%** | **$2,000,000** | **$16,750/año** |

- Muestra la comisión tanto en porcentaje como en dólares. Los importes en dólares son más tangibles para los posibles clientes. (La Reg BI exige revelar las comisiones y costes materiales, pero no prescribe ilustraciones en importes; presentar cifras en dólares es una buena práctica para que la revelación sea concreta.)
- Especifica la frecuencia de facturación (trimestral por anticipado o vencido) y el importe en dólares por trimestre.

**Revelación de gastos a nivel de fondo (comisión sobre comisión):**
- Revela el ratio de gastos medio ponderado de los fondos de la cartera recomendada.
- Muestra el coste anual total que combina las comisiones de asesoramiento y los gastos de los fondos.
- Ejemplo: comisión de asesoramiento de 0.84% + ratio de gastos medio ponderado de los fondos de 0.12% = coste anual total de 0.96%, o $19,200 sobre una cartera de $2M.
- En las propuestas que recomiendan fondos de fondos o programas envolventes (wrap) con costes de fondos subyacentes, la estructura de comisiones en capas debe hacerse transparente.

**Coste total de propiedad:**
- Más allá de las comisiones de asesoramiento y los gastos de los fondos, revela cualquier otro coste: comisiones del custodio, costes de transacción (si procede), comisiones de mantenimiento de cuenta, comisiones por transferencias y cualquier otro cargo.
- Presenta una única cifra de coste anual "todo incluido" y su porcentaje, para que el posible cliente pueda compararla con alternativas.

**Análisis de puntos de ruptura:**
- Si los activos del posible cliente están cerca de un punto de ruptura de tramo de comisión, muestra el impacto de consolidar activos adicionales para alcanzar el siguiente tipo más bajo.
- Ejemplo: "Con sus $475,000 actuales, su tipo combinado es de 1.00%. Si consolida $25,000 adicionales, su tipo combinado baja a 0.985%, lo que supone un ahorro de aproximadamente $75 al año. Con $1,000,000, su tipo combinado es de 0.925%."

**Comparación de comisiones frente a alternativas:**
- Los posibles clientes suelen comparar las comisiones de asesoramiento con las de los robo-advisors, la correduría autogestionada u otras firmas de asesoramiento. La propuesta puede incluir una comparación que muestre los servicios adicionales que se prestan a cambio de la comisión de asesoramiento (planificación financiera, gestión fiscal, acompañamiento conductual, rebalanceo).
- Sé objetivo y evita desacreditar a los competidores. Céntrate en el valor aportado y no en las carencias de los competidores.

**Requisitos de revelación de costes de la Reg BI:**
- Para las casas de bolsa que formulan recomendaciones, la Reg BI exige que la revelación de costes sea específica para la recomendación, no genérica. El posible cliente debe poder entender el coste total de los valores concretos y del tipo de cuenta que se recomiendan.
- La Obligación de Revelación de la Reg BI exige revelar por escrito todas las comisiones y costes materiales, incluida la remuneración indirecta (comisiones 12b-1, reparto de ingresos).

### Proyecciones de rentabilidad y advertencias legales
La presentación de rentabilidades en las propuestas es una de las áreas más sensibles al cumplimiento en el negocio del asesoramiento. La Regla de Marketing de la SEC (Regla 206(4)-1 de la Advisers Act, en vigor desde noviembre de 2022) regula de forma sustancial cómo presentan las rentabilidades los asesores de inversión.

**¿Es una propuesta "publicidad"?**
Según la Regla de Marketing, "publicidad" incluye cualquier comunicación dirigida a más de una persona (o diseñada para ese uso) que ofrezca o promueva servicios de asesoramiento. Una propuesta individual a un posible cliente concreto generalmente no es publicidad si está realmente adaptada a esa persona. Sin embargo, si la firma utiliza una plantilla de propuesta estandarizada que se distribuye ampliamente con solo pequeñas personalizaciones, los reguladores pueden considerarla publicidad. Buena práctica: tratar todas las presentaciones de rentabilidades en propuestas como si la Regla de Marketing se aplicara, incluso en presentaciones individuales.

**Presentación de rentabilidades históricas:**
- Si se presentan historiales reales de carteras modelo, la Regla de Marketing exige: rentabilidad bruta y neta de comisiones mostradas con idéntica prominencia, revelación de si la rentabilidad refleja cuentas reales de clientes o un modelo/hipotético, el periodo cubierto y las condiciones o supuestos materiales.
- Si se presentan rentabilidades de índices o de referencia como aproximación de la asignación recomendada, etiquétalas claramente como rentabilidades de referencia y no como rentabilidad de la firma. Revela que el índice de referencia no es directamente invertible y que no refleja comisiones, costes de negociación ni impuestos.

**Rentabilidad hipotética:**
- La Regla de Marketing permite la rentabilidad hipotética (incluidas carteras modelo con backtest) en presentaciones individuales, siempre que el asesor adopte políticas y procedimientos razonablemente diseñados para asegurar que la rentabilidad es relevante para la situación financiera y los objetivos de inversión del destinatario, y que el asesor facilite información suficiente para que el destinatario entienda los supuestos y las limitaciones.
- Revelaciones exigidas para la rentabilidad hipotética: los resultados no representan operaciones reales, los resultados se obtuvieron mediante la aplicación retroactiva de un modelo, los resultados reales pueden diferir materialmente, y la metodología y los supuestos concretos utilizados.
- La rentabilidad con backtest debe revelar los supuestos materiales (frecuencia de rebalanceo, reinversión de dividendos, fechas de selección de fondos y cualquier corrección del sesgo de supervivencia).

**Proyecciones Monte Carlo:**
- Las simulaciones Monte Carlo generan una distribución de resultados potenciales ejecutando miles de escenarios de rentabilidad aleatorizados basados en la rentabilidad esperada de la cartera, su desviación estándar y los supuestos de correlación.
- Resultados clave: probabilidad de alcanzar el objetivo del cliente (por ejemplo, "85% de probabilidad de mantener sus ingresos hasta los 95 años"), valor mediano proyectado de la cartera en la fecha objetivo, rango de resultados (gráfico de abanico del percentil 10 al 90).
- Revelaciones exigidas: las simulaciones Monte Carlo son hipotéticas, se basan en supuestos que pueden no reflejar las condiciones futuras de mercado, no garantizan resultados y son sensibles a los supuestos de partida (pequeños cambios en la rentabilidad esperada o en la volatilidad pueden alterar significativamente el resultado).
- No presentes los resultados Monte Carlo como predicciones. Usa expresiones como "según los supuestos descritos, el análisis sugiere..." en lugar de "su cartera crecerá hasta...".

**Rangos de rentabilidad esperada:**
- Al presentar rentabilidades esperadas de una cartera recomendada, presenta siempre un rango en lugar de una estimación puntual única. Una cifra única de rentabilidad esperada implica una falsa precisión.
- Revela la metodología: ¿se basan las rentabilidades esperadas en supuestos de mercado de capitales de un proveedor externo (por ejemplo, BlackRock, J.P. Morgan, Vanguard), en la investigación interna de la firma o en medias históricas? Cada enfoque tiene limitaciones que deben reconocerse.

**Advertencias legales exigidas (como mínimo):**
- "La rentabilidad pasada no es indicativa de resultados futuros."
- "Invertir conlleva riesgo, incluida la posible pérdida del capital."
- "Los resultados de rentabilidad hipotética tienen muchas limitaciones inherentes. No se declara ni garantiza que ninguna cuenta vaya a obtener, o sea probable que obtenga, beneficios o pérdidas similares a los mostrados."
- "Las proyecciones u otra información sobre la probabilidad de distintos resultados de inversión son de naturaleza hipotética, no reflejan resultados reales de inversión y no son garantía de resultados futuros."
- Para proyecciones de naturaleza fiscal: "Este análisis no constituye asesoramiento fiscal. Consulte a un profesional fiscal cualificado sobre su situación concreta."

### Análisis de la cartera actual
Cuando un posible cliente tiene una cartera existente en otra firma, el análisis de la cartera actual es una de las secciones más persuasivas de la propuesta. Cuantifica las mejoras concretas que el posible cliente experimentará al pasar a la cartera recomendada.

**Revisión de posiciones:**
- Importa las posiciones actuales del posible cliente desde los extractos de cuentas, una exportación CSV o una herramienta de agregación de cuentas (ByAllAccounts, Plaid —que absorbió Quovo en 2019— o Yodlee).
- Clasifica cada posición por clase de activo, subclase de activo y estilo para construir una imagen completa de la asignación actual.
- Identifica las posiciones que no son transferibles en especie (fondos propietarios, rentas vitalicias con cargos de rescate, alternativos ilíquidos).

**Evaluación del riesgo:**
- Calcula las métricas de riesgo de la cartera actual: desviación estándar anualizada, beta respecto a un índice de referencia combinado, caída máxima en el periodo histórico y valor en riesgo (VaR) con un 95% de confianza.
- Compara estas métricas en paralelo con la cartera recomendada. Si la cartera actual tiene más riesgo para una rentabilidad esperada igual o inferior, es un argumento convincente para la transición.
- Utiliza herramientas de visualización del riesgo (Risk Number de Riskalyze/Nitrogen, gráfico de dispersión riesgo/rentabilidad de Morningstar) para que la comparación sea accesible a posibles clientes no técnicos.

**Análisis de lotes fiscales:**
- En cuentas sujetas a impuestos, identifica las plusvalías y minusvalías latentes por posición y por lote fiscal.
- Clasifica las ganancias y pérdidas como de corto o de largo plazo, ya que el impacto fiscal difiere sustancialmente (las ganancias a corto plazo tributan como renta ordinaria, frente a las ganancias a largo plazo, que tributan a los tipos preferentes de plusvalías).
- Calcula el coste fiscal estimado de una liquidación total frente a una transición por fases.
- Identifica las posiciones con grandes plusvalías latentes que puedan ser candidatas a mantenerse o a disponerse gradualmente.

**Estimación de los costes de transición:**
- La transición de la cartera actual a la cartera recomendada conlleva costes: impuestos sobre plusvalías (en cuentas sujetas a impuestos), costes de transacción (comisiones o diferenciales) y un posible impacto de mercado en posiciones grandes o ilíquidas.
- Presenta un análisis del coste de transición: pasivo fiscal estimado, costes de transacción estimados y el beneficio neto de la transición (menores comisiones recurrentes, mejor rentabilidad ajustada al riesgo, mejor diversificación) frente al coste puntual de la transición.
- En caso de grandes plusvalías latentes, propone un plan de transición por fases: vender de inmediato los lotes a corto plazo y las posiciones con pérdidas, trasladar a lo largo de 12-24 meses las posiciones con ganancias a largo plazo y mantener posiciones concretas que encajen dentro de la asignación recomendada.

**Identificación de posiciones concentradas:**
- Señala cualquier valor individual que represente más del 5% de la cartera (o un umbral inferior según la política de la firma).
- Para cada posición concentrada, revela el riesgo concreto: riesgo de un único valor (específico de la empresa, específico del sector), falta de diversificación y posibles restricciones regulatorias o de uso de información privilegiada.
- Propón estrategias para gestionar la concentración: venta directa (con análisis fiscal), fondos de intercambio (exchange funds), trusts residuales benéficos (charitable remainder trusts), opciones de venta protectoras (protective puts) y diversificación sistemática a lo largo del tiempo.

**Cuantificación de las mejoras:**
La propuesta debe cuantificar con claridad las mejoras que experimentará el posible cliente:
- Ahorro en comisiones: coste total actual frente a coste total propuesto, en dólares al año
- Reducción del riesgo: métricas de riesgo de la cartera actual frente a las de la propuesta, expresadas en términos que el posible cliente entienda ("Su cartera actual podría perder hasta X $ en una recesión severa; la cartera propuesta lo limita a aproximadamente Y $")
- Mejora de la diversificación: número de posiciones, cobertura de clases de activo, diversificación geográfica, reducción de la concentración sectorial
- Mejora de los ingresos: rentabilidad actual frente a rentabilidad propuesta y diferencia de ingresos anuales

### Revisión de cumplimiento de las propuestas
Toda propuesta debe pasar una revisión de cumplimiento antes de presentarse al posible cliente. La revisión garantiza que la documentación de idoneidad, la presentación de rentabilidades, la revelación de comisiones y las advertencias legales cumplen los requisitos regulatorios.

**Requisitos de revisión de supervisión:**
- La Regla 3110 de FINRA (casas de bolsa) y las directrices de la SEC para los RIA exigen una revisión de supervisión de las comunicaciones con el público. Aunque una propuesta individual puede no ser técnicamente "correspondencia" ni "publicidad" según las definiciones de FINRA, la mayoría de los manuales de cumplimiento de las firmas exigen la aprobación del supervisor para las propuestas, especialmente las que contienen datos de rentabilidad o proyecciones.
- La revisión del supervisor debe verificar: (1) que la recomendación es idónea dado el perfil documentado del cliente, (2) que los datos de rentabilidad se presentan conforme a la Regla de Marketing o a las reglas de publicidad de FINRA, (3) que la revelación de comisiones es completa y exacta, (4) que están presentes todas las advertencias legales exigidas y (5) que cualquier afirmación sobre la firma o sus servicios está fundamentada.

**Aplicabilidad de la regla de publicidad:**
- Según la Regla de Marketing de la SEC, una propuesta individual a un posible cliente concreto generalmente no es publicidad. Sin embargo, la propuesta se convierte en publicidad si se utiliza con más de una persona o si está diseñada para una distribución amplia. Las propuestas de plantilla con rentabilidades estandarizadas y lenguaje de marketing deben tratarse como publicidad.
- La Regla 2210 de FINRA clasifica las comunicaciones en institucionales, minoristas o correspondencia. Una propuesta a un posible cliente minorista es normalmente una comunicación minorista, que exige la aprobación previa del principal si incluye afirmaciones de rentabilidad o recomendaciones.

**Reglas de presentación de rentabilidades:**
- Si la propuesta incluye rentabilidades reales de los modelos o composites de la firma, la Regla de Marketing exige rentabilidad bruta y neta con idéntica prominencia, el periodo cubierto y los supuestos materiales.
- Si la propuesta incluye rentabilidad hipotética o con backtest, debe incluir revelaciones sobre las limitaciones de los resultados hipotéticos y la metodología empleada.
- Las firmas que cumplen GIPS deben presentar la rentabilidad de forma coherente con los estándares GIPS si declaran dicho cumplimiento; mezclar presentaciones GIPS y no GIPS genera confusión y posibles infracciones.

**Suficiencia de la revelación de comisiones:**
- Verifica que la ilustración de comisiones incluya todas las capas de coste: comisiones de asesoramiento, gastos de los fondos, costes de transacción, comisiones del custodio y cualquier otro cargo.
- Confirma que los cálculos de los tramos de comisión son exactos para el nivel de activos concreto del posible cliente.
- Asegúrate de que cualquier comparación de comisiones con alternativas es justa y no induce a error.

**Documentación de la idoneidad:**
- El revisor de cumplimiento debe verificar que el perfil de riesgo, los objetivos de inversión, el horizonte temporal y la situación financiera del posible cliente están documentados y que la recomendación es coherente con ese perfil.
- Si la recomendación se aparta de la asignación estándar del modelo (por ejemplo, la puntuación de riesgo corresponde a Moderado pero el asesor recomienda Crecimiento moderado), la justificación de la desviación debe documentarse y aprobarse.

### Tecnología y automatización de propuestas
La generación moderna de propuestas se apoya en plataformas tecnológicas que integran datos, automatizan el ensamblaje de documentos y agilizan el flujo de trabajo desde el descubrimiento hasta la entrega.

**Principales plataformas de generación de propuestas:**

- **Orion Portfolio Solutions** — ofrece generación de propuestas integrada con su plataforma de gestión de carteras y reporting. Sus funciones incluyen comparación de carteras modelo, ilustración de comisiones, análisis de riesgo y ensamblaje automatizado de documentos. Fuerte integración con el ecosistema de negociación y reporting de Orion.
- **Black Diamond (SS&C Advent)** — ofrece herramientas de propuestas como parte de su plataforma de patrimonio, incluidas el seguimiento del pipeline de posibles clientes, la generación de documentos de propuesta, la comparación de rentabilidades y la integración con sus sistemas de reporting y facturación.
- **Riskalyze/Nitrogen** — está especializada en el perfilado de riesgo y en propuestas alineadas con el riesgo. El sistema Risk Number ofrece una forma intuitiva de mostrar a los posibles clientes el riesgo de su cartera actual frente al de la cartera propuesta. Las propuestas incluyen la visualización "95% Historical Range", que conecta bien con los posibles clientes. Nitrogen ha ampliado su alcance desde la evaluación de riesgo hacia un flujo de trabajo más amplio de propuestas y planificación financiera.
- **MoneyGuidePro (Envestnet)** — es principalmente una herramienta de planificación financiera, pero sus capacidades de propuesta incluyen proyecciones basadas en objetivos, análisis Monte Carlo e integración con la plataforma de cuentas gestionadas de Envestnet. Las propuestas enmarcan la recomendación de inversión dentro del contexto del plan financiero global del cliente.
- **RightCapital** — plataforma de planificación financiera con generación de propuestas que incluye proyecciones con consideración fiscal, visualizaciones de planificación patrimonial y una interfaz moderna orientada al cliente. Destaca entre firmas de asesoramiento jóvenes y RIA centrados en la planificación integral.
- **Orion Risk Intelligence (antes HiddenLevers, adquirida por Orion en 2021)** — capacidad de pruebas de estrés y análisis de escenarios que genera informes listos para propuestas, mostrando cómo se comportarían las carteras actual y propuesta en diversos escenarios económicos.
- **Advyzon** — plataforma todo en uno que combina CRM, gestión de carteras, reporting, facturación y portal de clientes con capacidades de generación de propuestas.

**Gestión de plantillas:**
- Las firmas deben mantener una biblioteca de plantillas de propuesta aprobadas que cubran los escenarios habituales: nuevo posible cliente sin cartera actual, posible cliente con cuenta de corretaje existente, posible cliente con traspaso de un plan de jubilación del empleador, posible cliente institucional y posible cliente de trust/entidad.
- Las plantillas deben estar bajo control de versiones y requerir la aprobación de cumplimiento antes de su despliegue. Cuando cambien los datos de rentabilidad o las posiciones de las carteras modelo, deben actualizarse todas las plantillas afectadas.
- La personalización de las plantillas debe limitarse a los campos de datos específicos del cliente; las secciones narrativas, las advertencias legales y el lenguaje de cumplimiento deben bloquearse para evitar que los asesores introduzcan inadvertidamente modificaciones no conformes.

**Integración de datos:**
- Los sistemas de propuestas deben extraer datos de múltiples fuentes: CRM (información del posible cliente), herramienta de perfilado de riesgo (puntuación de riesgo), sistema de gestión de carteras (detalles de la cartera modelo), proveedor de datos de mercado (precios actuales, rentabilidades históricas) y custodio (datos de cuentas existentes para el análisis de la cartera actual).
- Las herramientas de agregación de cuentas (Plaid, Yodlee, ByAllAccounts) pueden importar los datos de cuentas externas del posible cliente para el análisis de la cartera actual, eliminando la introducción manual de datos desde los extractos de cuentas.

**Entrega digital:**
- Las propuestas deben poder entregarse digitalmente a través de un portal de cliente seguro o de correo cifrado, además de copias impresas para presentaciones presenciales.
- Las propuestas digitales interactivas permiten al posible cliente explorar distintos escenarios, ajustar supuestos y comparar modelos, lo que aumenta la implicación y reduce el número de ciclos de revisión.
- La entrega digital crea un rastro de auditoría: cuándo recibió el posible cliente la propuesta, cuánto tiempo la consultó y con qué secciones interactuó. Estos datos ayudan a los asesores a preparar la reunión de presentación.

**Firma electrónica de los contratos de asesoramiento:**
- Cuando el posible cliente acepta la propuesta, el contrato de asesoramiento (Investment Management Agreement o similar) debe estar disponible para su firma electrónica inmediata dentro de la plataforma de propuestas o mediante integración con un proveedor de firma electrónica (DocuSign, Adobe Sign).
- El contrato de asesoramiento firmado activa el flujo de trabajo de alta: apertura de la cuenta, aportación de fondos e inversión inicial en el modelo recomendado.
- Capturar la aceptación digitalmente reduce el tiempo entre la aceptación de la propuesta y la primera inversión, algo crítico porque el compromiso del posible cliente puede decaer con la demora.

## Ejemplos resueltos

Consulta [references/examples.md](references/examples.md) para ver tres ejemplos resueltos de extremo a extremo: una propuesta de traspaso de un 401(k) de $2M (incluidas consideraciones sobre NUA), una comparación entre la cartera actual y la propuesta frente a una cartera de una casa de bolsa, y un sistema de plantillas de propuestas para una firma con 25 asesores. Cárgalo cuando el usuario necesite un recorrido completo de un escenario.

## Errores frecuentes
- Presentar rentabilidad hipotética o con backtest sin las revelaciones exigidas sobre limitaciones, metodología y el hecho de que los resultados no representan operaciones reales
- Mostrar solo la rentabilidad bruta de comisiones sin la rentabilidad neta con idéntica prominencia, lo que infringe la Regla de Marketing de la SEC
- Utilizar proyecciones Monte Carlo sin revelar los supuestos de partida (rentabilidad esperada, desviación estándar, matriz de correlaciones) ni las limitaciones de la simulación
- Asignar las puntuaciones de riesgo a los modelos de forma mecánica, sin considerar el horizonte temporal, las necesidades de ingresos y otros factores de idoneidad que podrían justificar una recomendación distinta
- Omitir los gastos a nivel de fondo en la ilustración de comisiones y presentar solo la comisión de asesoramiento como coste total
- No revelar los cargos de rescate, las consecuencias fiscales u otros costes de transición al recomendar un cambio desde una cartera existente
- Generar propuestas con datos obsoletos de carteras modelo (posiciones o asignaciones que han cambiado desde el último rebalanceo)
- Permitir que los asesores personalicen el lenguaje de las advertencias legales o eliminen revelaciones exigidas de las plantillas de propuesta
- Presentar un análisis de la cartera actual que selecciona interesadamente métricas desfavorables para hacer que la cartera actual parezca peor de lo que es: las comparaciones deben ser justas y equilibradas
- No documentar la justificación de recomendar un modelo que se aparta de la asignación estándar del perfil de riesgo
- Tratar la propuesta como un documento puntual en lugar de versionarlo: cuando cambian los supuestos o el posible cliente solicita modificaciones, la firma debe registrar qué versión se presentó y se aceptó
- Descuidar el tratamiento de las posiciones concentradas, las acciones restringidas o las posiciones ilíquidas existentes del posible cliente en el plan de transición
- Utilizar rentabilidades proyectadas sin etiquetarlas claramente como hipotéticas y sujetas a los requisitos de la Regla de Marketing para la rentabilidad hipotética

## Referencias cruzadas
- **Asignación de activos** (asset-allocation, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): marcos de asignación estratégica y táctica de activos que sustentan la construcción de la cartera modelo y la asignación recomendada en las propuestas
- **Política de inversión** (investment-policy, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): la construcción de la IPS define el marco de política que debe satisfacer la recomendación de la propuesta; la propuesta suele ser el precursor de una IPS formal
- **Informes de rendimiento** (performance-reporting, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): el reporting continuo de rentabilidades sigue los mismos estándares de presentación que se establecen en la propuesta; la coherencia entre las proyecciones de la propuesta y el reporting real genera credibilidad
- **Métricas de rendimiento ajustado al riesgo** (performance-metrics, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): métricas riesgo-rentabilidad (ratio de Sharpe, desviación estándar, caída máxima) utilizadas en las propuestas para comparar la cartera actual con la recomendada
- **Revelación de comisiones** (fee-disclosure, skill incluida en esta biblioteca; originalmente en el plugin compliance): requisitos regulatorios de presentación de comisiones que debe satisfacer la sección de ilustración de comisiones de la propuesta
- **Regulation Best Interest (Reg BI) de la SEC** (reg-bi, skill incluida en esta biblioteca; originalmente en el plugin compliance): las Obligaciones de Cuidado y de Revelación de la Reg BI rigen cómo las casas de bolsa presentan las recomendaciones y los costes en las propuestas
- **Revelación de información al cliente** (client-disclosures, skill incluida en esta biblioteca; originalmente en el plugin compliance): el Formulario ADV, el Formulario CRS y otras revelaciones exigidas que deben acompañar a la propuesta o entregarse junto con ella
- **Idoneidad de las inversiones** (investment-suitability, skill incluida en esta biblioteca; originalmente en el plugin compliance): estándares de idoneidad que debe satisfacer la recomendación de la propuesta; el perfil de riesgo y la asignación al modelo deben alinearse con los requisitos de idoneidad documentados
- **Cumplimiento publicitario de inversiones** (advertising-compliance, skill incluida en esta biblioteca; originalmente en el plugin compliance): la Regla de Marketing de la SEC y las reglas de publicidad de FINRA que rigen la presentación de rentabilidades, los testimonios y las afirmaciones promocionales en las propuestas
- **Integración de la planificación financiera** (financial-planning-integration, skill incluida en esta biblioteca; originalmente en el plugin advisory-practice): las propuestas incorporan cada vez más elementos de planificación financiera (proyecciones de jubilación, análisis de financiación de objetivos); la skill de integración de la planificación cubre cómo conectar las propuestas con planes financieros integrales
- **Valoración cuantitativa** (quantitative-valuation, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): marcos de valoración relevantes cuando las propuestas incluyen el análisis de valores individuales de la cartera actual del posible cliente
- **Diversificación** (diversification, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): principios de diversificación utilizados para evaluar la concentración de la cartera actual y demostrar la mejora que ofrece el modelo recomendado

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
