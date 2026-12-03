---
name: retirement-decumulation
description: "Convierte una cartera de jubilación en una renta vitalicia sostenible: riesgo de secuencia de rentabilidades, la regla del 4% y sus supuestos, las salvaguardas (guardrails) al estilo Guyton-Klinger, el cálculo de las RMD a partir de la Tabla Uniforme de Esperanza de Vida, la aritmética de la reclamación del Seguro Social (reducción por anticipo, créditos por demora, edad de equilibrio, prestaciones de supervivencia), el relleno de tramos en los años de brecha con conversiones a Roth, las estrategias de cubos frente al rendimiento total y la anualización mediante SPIA como seguro de longevidad. Úsala cuando el usuario pregunte por una 'safe withdrawal rate', 'when should I claim Social Security', una 'guardrails strategy', el 'sequence of returns risk' o 'how much can I spend in retirement'. Actívala también ante importes de RMD o penalizaciones por RMD no retirada, análisis de equilibrio del Seguro Social, la '4% rule', la 'bucket strategy', el diseño de la nómina de jubilación, la planificación de desacumulación o drawdown y la decisión de comprar o no una renta vitalicia. Para los cálculos de ahorro en la fase de acumulación, véase savings-goals; para la localización de activos y la mecánica fiscal, véase tax-efficiency."
---

# Desacumulación para la jubilación

## Conceptos fundamentales

### Riesgo de secuencia de rentabilidades
Dos jubilados que obtengan rentabilidades medias idénticas pueden terminar con patrimonios muy distintos si las rentabilidades llegan en un orden diferente mientras se retira dinero. Sin retiradas, el orden es irrelevante: la multiplicación es conmutativa. Con retiradas, los dólares vendidos después de una caída desaparecen de forma permanente y nunca participan en la recuperación, por lo que las rentabilidades malas al principio hacen un daño desproporcionado. La zona de peligro son aproximadamente los cinco a diez años a ambos lados de la fecha de jubilación. Mitigantes: reglas de gasto flexibles (salvaguardas), un colchón de efectivo o bonos a corto plazo, menor exposición a renta variable cerca de la jubilación (o una senda de renta variable creciente), e ingresos a tiempo parcial que reduzcan la tasa de retirada en los primeros años.

### Marco de la tasa de retirada segura (SWR)
El estudio de Bengen de 1994 (ampliado por el estudio Trinity de 1998) concluyó que una retirada inicial del 4% de la cartera, ajustada por inflación cada año a partir de entonces, sobrevivió a todos los periodos históricos móviles de 30 años de EE. UU. con un 50-75% en renta variable: la «regla del 4%». Sus supuestos son también sus críticas: se apoya en rentabilidades históricas de EE. UU. (un mercado inusualmente fuerte), un horizonte fijo de 30 años, un gasto rígido ajustado por inflación y sin ninguna flexibilidad, e ignora comisiones e impuestos. Jubilaciones más largas, valoraciones iniciales elevadas o rentabilidades esperadas más bajas aconsejan tasas iniciales del 3-3.5%; las reglas dinámicas (salvaguardas, basadas en amortización, porcentaje del saldo al estilo RMD) permiten tasas iniciales más altas porque el gasto se flexibiliza con la cartera.

### Salvaguardas (reglas de decisión al estilo Guyton-Klinger)
Un conjunto concreto de reglas dinámicas:
- **Tasa inicial:** retira, por ejemplo, el 5.0% de la cartera inicial en el primer año.
- **Regla de inflación:** cada año, incrementa la retirada en dólares del año anterior según la inflación.
- **Salvaguardas:** calcula la tasa de retirada actual = retirada de este año / cartera actual. Fija las salvaguardas en más o menos el 20% de la tasa inicial (para 5.0%: límite superior 6.0%, límite inferior 4.0%).
- **Regla de preservación del capital:** si la tasa actual supera la salvaguarda superior, recorta la retirada un 10%.
- **Regla de prosperidad:** si la tasa actual cae por debajo de la salvaguarda inferior, incrementa la retirada un 10%.

El conjunto completo de reglas de Guyton-Klinger también omite el incremento por inflación después de un año de rentabilidad negativa. El compromiso: una renta inicial más alta que la de la regla del 4%, pagada con un gasto variable; el jubilado debe aplicar realmente los recortes cuando se activen.

### Distribuciones mínimas obligatorias (RMD)
Las RMD de las cuentas con impuesto diferido comienzan a los 73 años según SECURE 2.0, y suben a 75 en 2033 para los nacidos en 1960 o después. Mecánica:
- RMD = saldo a 31 de diciembre del año anterior / periodo de distribución (divisor) de la Tabla Uniforme de Esperanza de Vida del IRS (usa en su lugar la tabla de vidas conjuntas —Joint Life— si el único beneficiario es un cónyuge más de 10 años menor).
- Extracto de la Tabla Uniforme de Esperanza de Vida (tabla vigente desde 2022, actualizada a 2026): edad 73 → 26.5, 75 → 24.6, 80 → 20.2, 85 → 16.0, 90 → 12.2.
- Penalización por RMD no retirada: impuesto especial (excise tax) del 25% sobre el déficit, reducido al 10% si se corrige dentro de la ventana de corrección (SECURE 2.0; antes el 50%).
- La primera RMD puede aplazarse hasta el 1 de abril del año siguiente al primer año de RMD, pero entonces dos RMD caen en un mismo ejercicio fiscal.
- Las Roth IRA no tienen RMD vitalicias; desde 2024, las cuentas Roth 401(k) designadas también están exentas.
- Una RMD es un requisito de distribución, no un requisito de gasto: el exceso puede reinvertirse en una cuenta sujeta a impuestos o donarse mediante una distribución benéfica calificada (QCD, disponible a los 70 años y medio, límite indexado anualmente; verifica la cifra vigente).

### Reclamación del Seguro Social
La edad de jubilación plena (FRA) es 67 para los nacidos en 1960 o después. Los factores de ajuste son legales:
- **Reclamación anticipada:** la prestación se reduce 5/9 del 1% al mes durante los primeros 36 meses antes de la FRA, y 5/12 del 1% al mes a partir de 36. Reclamar a los 62 con FRA 67 (60 meses antes): 36 x 5/9% + 24 x 5/12% = 20% + 10% = reducción del 30% — el jubilado recibe el 70% del importe básico de la prestación (PIA).
- **Créditos por jubilación demorada:** 2/3 del 1% al mes (8% al año) por cada mes posterior a la FRA, hasta los 70 años. Reclamar a los 70 con FRA 67: 36 x 2/3% = aumento del 24% — 124% del PIA.
- **Equilibrio (breakeven):** meses después de la edad de reclamación más tardía = B_early x months_delayed / (B_late - B_early), ignorando los COLA y el descuento (los COLA se aplican proporcionalmente a ambas sendas).
- **Prestación de supervivencia:** el superviviente conserva la mayor de las dos prestaciones, por lo que retrasar la reclamación del perceptor más alto es un seguro de longevidad sobre el segundo fallecimiento; el equilibrio de esa decisión debería usar la esperanza de vida conjunta, que normalmente favorece el retraso.
- Reclamar antes de la FRA estando aún en activo activa la prueba de ingresos (umbral indexado anualmente; verifica la cifra vigente); las prestaciones retenidas se restituyen mediante el recálculo en la FRA.

### Secuencia de retiradas y relleno de tramos en los años de brecha
El orden convencional —primero la cuenta sujeta a impuestos, luego la de impuesto diferido y por último la Roth— preserva el crecimiento libre de impuestos durante más tiempo (véase Inversión fiscalmente eficiente para la mecánica fiscal y los fundamentos de la localización de activos). El refinamiento en la desacumulación son los **años de brecha**: tras jubilarse pero antes de que comiencen el Seguro Social y las RMD, las retiradas únicamente de la cuenta sujeta a impuestos pueden dejar los tramos ordinarios casi vacíos. Rellenar los tramos bajos con conversiones parciales a Roth (o retiradas de cuentas con impuesto diferido) en esos años reduce las RMD futuras, disminuye la exposición del superviviente a los tramos de contribuyente individual y suaviza los tipos impositivos a lo largo de toda la vida, a la vez que se vigilan los umbrales del recargo IRMAA de Medicare (indexados anualmente), que funcionan como acantilados. Retrasar el Seguro Social hasta los 70 genera créditos por demora y amplía la ventana de conversión.

### Estrategias de cubos frente al rendimiento total
Una estrategia de cubos mantiene 1-2 años de gasto en efectivo, varios años más en bonos y el resto en renta variable; el gasto sale del efectivo, que se repone desde los cubos de crecimiento de forma oportunista. Un enfoque de rendimiento total mantiene una única asignación objetivo y financia las retiradas reequilibrando. Matemáticamente, una estructura de cubos mantenida se parece a una asignación fija con disciplina de reequilibrio; su valor real es conductual: los jubilados toleran mejor las caídas de la renta variable sabiendo que el gasto a corto plazo está asegurado. El principal modo de fallo es dejar indefinidas las reglas de reposición.

### Anualización como seguro de longevidad
Una renta vitalicia inmediata de prima única (SPIA) convierte una prima irrevocable en una renta vitalicia. Como los pagos agrupan el riesgo de longevidad entre los rentistas, los créditos de mortalidad permiten que una SPIA sostenga una tasa de pago más alta que una cartera autoasegurada con el mismo nivel de confianza: es un seguro, no una inversión que haya que comparar con las rentabilidades del mercado. Un diseño de suelo más potencial anualiza lo suficiente (junto con el Seguro Social) para cubrir los gastos esenciales e invierte el resto para crecer. Compromisos: las SPIA nominales conllevan riesgo de inflación, se renuncia a la liquidez y a la herencia, y los pagos dependen de la solvencia de la aseguradora (los límites de las asociaciones de garantía estatales varían). Las rentas vitalicias de ingreso diferidas y las QLAC trasladan la renta a edades avanzadas como cobertura de longevidad extrema (límite de prima de las QLAC: base legal de $200,000 según SECURE 2.0, indexado anualmente; verifica el límite vigente).

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Recursión del saldo (retirada a principio de año) | B_t = (B_{t-1} - W_t) x (1 + r_t) | Simular un plan de retiradas / riesgo de secuencia |
| Retirada ajustada por inflación | W_t = W_1 x (1 + i)^(t-1) | Senda de gasto real fijo |
| Tasa de retirada actual | CWR = W / B | Prueba de salvaguarda cada año |
| Bandas de salvaguarda | upper = r_0 x 1.20; lower = r_0 x 0.80 | Umbrales de activación |
| Ajuste de salvaguarda | W' = W x 0.90 (recorte) o W x 1.10 (incremento) | Reglas de preservación del capital / prosperidad |
| RMD | RMD = balance_Dec31 / divisor | Distribución mínima obligatoria |
| Reducción anticipada del Seguro Social | factor = 1 - [min(m,36) x 5/9 + max(m-36,0) x 5/12]/100 | Prestación si se reclama m meses antes de la FRA |
| Crédito por demora del Seguro Social | factor = 1 + m x (2/3)/100 | Prestación si se reclama m meses después de la FRA (hasta 70) |
| Equilibrio del Seguro Social | meses tras la reclamación tardía = B_e x Δm / (B_l - B_e) | Edad a partir de la cual el retraso sale a cuenta |

## Ejemplos resueltos

### Ejemplo 1: riesgo de secuencia de rentabilidades
**Datos:** cartera de $1,000,000, $50,000 retirados al inicio de cada año (sin ajuste por inflación para mayor claridad). Rentabilidades de la secuencia A: -20%, +10%, +25%. Secuencia B: las mismas rentabilidades en orden inverso (+25%, +10%, -20%).
**Calcula:** los saldos finales.
**Solución:**
- **Sin retiradas:** ambos órdenes terminan en $1,000,000 x 0.80 x 1.10 x 1.25 = **$1,100,000** — el orden es irrelevante.
- **Secuencia A (caída primero):** Año 1: (1,000,000 - 50,000) x 0.80 = 760,000. Año 2: (760,000 - 50,000) x 1.10 = 781,000. Año 3: (781,000 - 50,000) x 1.25 = **$913,750**.
- **Secuencia B (caída al final):** Año 1: 950,000 x 1.25 = 1,187,500. Año 2: 1,137,500 x 1.10 = 1,251,250. Año 3: 1,201,250 x 0.80 = **$961,000**.
- Rentabilidades idénticas, retiradas idénticas: el jubilado que sufre la caída al principio termina **$47,250 más pobre**. A lo largo de una jubilación de 30 años, el mismo efecto determina el éxito o el fracaso.

### Ejemplo 2: ajuste de salvaguardas
**Datos:** el jubilado parte de $1,000,000 y una tasa inicial del 5.0% ($50,000). Salvaguardas en más o menos el 20% del 5.0%: superior 6.0%, inferior 4.0%. Los ajustes son del 10%.
**Calcula:** la acción necesaria en un año de mercado malo y en un año de mercado fuerte.
**Solución:**
- **Preservación del capital:** tras un año malo la cartera es de $780,000; el plan ajustado por inflación (3% de inflación) exige $50,000 x 1.03 = $51,500. Tasa actual = 51,500 / 780,000 = **6.60%** > salvaguarda superior del 6.0% → recorte del 10%: nueva retirada = 51,500 x 0.90 = **$46,350** (tasa 5.94%, de nuevo dentro de las bandas).
- **Prosperidad:** más tarde la cartera alcanza $1,400,000 con una retirada prevista de $52,000. Tasa actual = 52,000 / 1,400,000 = **3.71%** < salvaguarda inferior del 4.0% → incremento del 10%: nueva retirada = 52,000 x 1.10 = **$57,200** (tasa 4.09%).

### Ejemplo 3: RMD a los 73 años
**Datos:** el jubilado cumple 73 años en 2026; el saldo de la IRA tradicional a 31 de diciembre del año anterior era de $850,000. Divisor de la Tabla Uniforme de Esperanza de Vida a los 73 = 26.5.
**Calcula:** la RMD y la penalización si se omite por completo.
**Solución:**
- RMD = 850,000 / 26.5 = **$32,075.47** (aproximadamente el 3.77% del saldo).
- Si se omite por completo: impuesto especial del 25% = 32,075.47 x 0.25 = **$8,018.87**; si se corrige dentro de la ventana de corrección, el 10% = **$3,207.55**.

### Ejemplo 4: equilibrio en la reclamación del Seguro Social
**Datos:** PIA = $2,000/mes con FRA 67 (nacido en 1960 o después).
**Calcula:** las prestaciones a los 62 y a los 70, y las edades de equilibrio (ignorando el COLA y el descuento).
**Solución:**
- **Reclamar a los 62** (60 meses antes): reducción = 36 x 5/9% + 24 x 5/12% = 30% → **$1,400/mes**.
- **Reclamar a los 70** (36 meses de retraso): crédito = 36 x 2/3% = 24% → **$2,480/mes**.
- **62 frente a 67:** ventaja inicial = 60 x 1,400 = $84,000; ganancia mensual por esperar = $600. Equilibrio = 84,000 / 600 = 140 meses después de los 67 → edad **78.7**.
- **67 frente a 70:** ventaja inicial = 36 x 2,000 = $72,000; ganancia mensual = $480. Equilibrio = 72,000 / 480 = 150 meses después de los 70 → edad **82.5**.
- Un solicitante individual que espere vivir más allá de unos 80-82 años sale ganando si retrasa; en las parejas, el retraso del perceptor más alto se evalúa con la esperanza de vida conjunta debido a la prestación de supervivencia.

## Errores frecuentes
- Tratar la regla del 4% como una garantía en lugar de un backtest histórico de EE. UU. con supuestos rígidos, y aplicarla sin ajustes a jubilaciones anticipadas de 40 años o a carteras con comisiones altas
- Planificar con rentabilidades medias e ignorar la secuencia: una media de Monte Carlo oculta las sendas de caída temprana que agotan las carteras
- Adoptar salvaguardas pero negarse a aplicar el recorte de gasto cuando se activa la regla de preservación del capital: la tasa inicial más alta solo es segura gracias a los recortes
- Tratar la RMD como una regla de gasto: obliga a una distribución imponible, no a consumir, y es un suelo, no un plan
- Pasar por alto la trampa de las dos RMD en un mismo año al aplazar la primera RMD hasta el 1 de abril
- Reclamar el Seguro Social a los 62 por defecto, ignorando la prestación de supervivencia: la reclamación anticipada del perceptor más alto reduce de forma permanente la renta del viudo o de la viuda
- Hacer conversiones a Roth que activen los acantilados del recargo IRMAA o lleven la renta de la conversión al tramo siguiente
- Dejar indefinidas las reglas de reposición de los cubos, de modo que la estrategia deriva en silencio hacia una asignación ad hoc
- Juzgar una SPIA como inversión por su rentabilidad implícita en lugar de como seguro de longevidad con precios basados en créditos de mortalidad, o anualizar tanto que fallen los objetivos de liquidez y herencia

## Referencias cruzadas
- **savings-goals** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): la contraparte de la fase de acumulación; la tasa de retirada segura dimensiona el objetivo de patrimonio que persiguen los planes de ahorro
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca; originalmente en el plugin wealth-management): localización de activos, equilibrio de la conversión a Roth y la mecánica fiscal que subyace a la secuencia de retiradas y a las RMD
- **Asignación de activos** (skill asset-allocation, de esta biblioteca; originalmente en el plugin wealth-management): las sendas de transición (glide paths) y la mezcla de renta variable y bonos que gobierna la exposición al riesgo de secuencia en la desacumulación
- **Análisis de riesgo histórico** (skill historical-risk, de esta biblioteca; originalmente en el plugin wealth-management): medidas de caída y de volatilidad que cuantifican las secuencias de rentabilidad que los jubilados deben sobrevivir
- **Planificación del fondo de emergencia** (skill emergency-fund, de esta biblioteca; originalmente en el plugin wealth-management): la disciplina de reserva en efectivo que se convierte en el primer cubo de una estrategia de cubos para la jubilación
- **Política de inversión** (skill investment-policy, de esta biblioteca; originalmente en el plugin wealth-management): la IPS documenta la política de gasto, las reglas de salvaguarda y la disciplina de reequilibrio para la desacumulación
- **Flujo de trabajo de planificación financiera** (skill financial-planning-workflow, de esta biblioteca; originalmente en el plugin advisory-practice): la estrategia de desacumulación es un entregable central de la fase de renta de jubilación de un plan integral

## Ejecutar el script
Ejecuta la implementación de referencia directamente:

```
uv run scripts/retirement_decumulation.py      # la cabecera PEP 723 resuelve las dependencias automáticamente
python3 scripts/retirement_decumulation.py     # solo biblioteca estándar — no hace falta instalar nada
```

Una ejecución sin argumentos imprime una demo que cubre la comparación de secuencia de rentabilidades, los ajustes de salvaguardas, el cálculo de la RMD y sus penalizaciones, los factores de reclamación del Seguro Social y las edades de equilibrio. Usa `--verify` para recalcular las cifras de la demo y comprobar que coinciden con los ejemplos resueltos de esta skill (imprime PASS/FAIL y sale con código distinto de cero si no coinciden), y `--help` para listar las clases y funciones disponibles. El archivo está pensado principalmente para importarse como módulo (`from retirement_decumulation import RetirementDecumulation`) en lugar de ejecutarse por separado.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
