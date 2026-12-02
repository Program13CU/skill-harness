---
name: rebalancing
description: "Mantiene la asignación de la cartera en el tiempo con estrategias de rebalanceo por calendario, por umbrales y fiscalmente eficientes. Úsala cuando pregunten cuándo rebalancear, bandas de rebalanceo, equilibrio entre costes de transacción, rebalanceo eficiente en impuestos o la prima de rebalanceo. También cuando mencionen 'mi cartera se ha desviado', 'cada cuánto debo rebalancear', 'rebalancear entre cuenta sujeta a impuestos e IRA', 'cosecha de volatilidad', 'comprar bajo y vender alto automáticamente' o pregunten si conviene usar los flujos de caja para rebalancear."
---

# Rebalanceo

## Conceptos fundamentales

### Rebalanceo por calendario
Rebalancear en intervalos fijos de tiempo, con independencia de la magnitud de la desviación:

- **Mensual**: el seguimiento más fiel a los objetivos; los mayores costes de transacción.
- **Trimestral**: frecuencia institucional habitual; buen equilibrio entre seguimiento y costes.
- **Anual**: el menor coste; puede permitir desviaciones importantes entre fechas.

Es sencillo de implementar y programar, pero puede dejar pasar dislocaciones grandes entre fechas o provocar operaciones innecesarias cuando la desviación es mínima.

### Rebalanceo por umbral (bandas)
Rebalancear cuando el peso de algún activo se desvía más allá de una banda de tolerancia definida alrededor de su objetivo:

- Vigilar los pesos de forma continua (o a intervalos regulares).
- Disparar el rebalanceo cuando |w_real − w_objetivo| > tolerancia.
- Bandas típicas: ±3 % a ±5 % (absolutas) o ±20 % a ±25 % (relativas).

Responde mejor a las dislocaciones del mercado y evita operaciones innecesarias cuando el mercado está tranquilo, pero exige una vigilancia más frecuente.

### Anchura óptima de banda (modelo de Leland)
Leland (2000) dedujo la anchura óptima de la zona de no operar en función de los costes de transacción, la aversión al riesgo y la varianza del activo:

Anchura de banda proporcional a (3 * coste_transacción / (2 * aversión_al_riesgo * varianza))^(1/3)

Intuición clave:
- Más costes de transacción → bandas más anchas (operar menos).
- Más aversión al riesgo → bandas más estrechas (mantener el objetivo más pegado).
- Más varianza → bandas más estrechas (la desviación ocurre más rápido y el riesgo de alejarse es mayor).

### Prima de rebalanceo
El rebalanceo sistemático genera una "cosecha de volatilidad" o "prima de rebalanceo" mediante el mecanismo de comprar bajo y vender alto:

- Cuando un activo sube, su peso aumenta → el rebalanceo vende una parte (vender alto).
- Cuando un activo baja, su peso disminuye → el rebalanceo compra una parte (comprar bajo).

Este efecto se conoce a veces como **demonio de Shannon**: en una cartera de dos activos con la misma rentabilidad esperada pero volatilidad independiente, la cartera rebalanceada de forma constante supera a la de comprar y mantener. La prima de rebalanceo es mayor cuando:
- Las volatilidades de los activos son más altas.
- Las correlaciones son más bajas.
- Los activos tienen rentabilidades esperadas parecidas (de modo que la reversión a la media domina sobre la tendencia).

Aviso: la prima de rebalanceo no es un almuerzo gratis; queda por debajo en mercados con tendencia, donde los ganadores siguen ganando.

### Costes de transacción
Costes que aparecen al rebalancear y reducen la rentabilidad neta:

- **Comisiones**: por operación o por título (cada vez cero en el minorista).
- **Horquilla (bid-ask)**: el coste de cruzar el precio; mayor en activos menos líquidos.
- **Impacto de mercado**: el movimiento de precio provocado por la propia operación; relevante para posiciones grandes en mercados poco líquidos.
- **Coste de oportunidad**: el coste de retrasar el rebalanceo para evitar costes de transacción.

Coste total de implementación = comisiones + media horquilla + impacto de mercado + coste de oportunidad

### Rebalanceo fiscalmente eficiente
Estrategias para minimizar el impacto fiscal al rebalancear cuentas sujetas a impuestos:

1. **Usar los flujos de caja**: dirigir las aportaciones nuevas a los activos infraponderados y las retiradas desde los sobreponderados.
2. **Redirigir dividendos e intereses**: reinvertir los ingresos de los activos sobreponderados en los infraponderados.
3. **Rebalancear con aportaciones nuevas**: el método más eficiente fiscalmente, porque no exige vender.
4. **Localización de activos**: mantener los activos fiscalmente ineficientes (bonos, REIT) en cuentas con ventaja fiscal y rebalancearlos con libertad.
5. **Identificación selectiva de lotes**: al vender, elegir los lotes con la base de coste más alta (menor plusvalía) o los mantenidos más de un año (tipo de plusvalía a largo plazo).

### Coordinación con la cosecha de pérdidas (TLH)
El rebalanceo y la TLH deben planificarse juntos, no como dos listas de operaciones separadas:

- **Combinar las ventas de TLH con las del rebalanceo** para reducir el número total de operaciones y sus costes.
- **Una posición sobreponderada con pérdidas es la operación ideal de doble uso**: la cosecha y el rebalanceo son la misma venta.
- **Comprobar las ventanas de pérdida por venta y recompra (wash sale) abiertas** antes de recomprar o de que el rebalanceo compre en cualquier cuenta (incluidas IRA y cuentas del cónyuge).

Beneficio fiscal = pérdida realizada * tipo marginal. Para la ventana de 61 días, la compensación de 3.000 $ contra rentas ordinarias, la elección del sustituto y toda la mecánica de la TLH, consulta la skill **tax-loss-harvesting**.

### Rebalanceo entre tipos de cuenta
Cuando el inversor tiene varias cuentas (sujeta a impuestos, IRA, 401k), conviene optimizar así:

- **Cuentas con ventaja fiscal (IRA, 401k)**: rebalancear con libertad; no hay consecuencias fiscales.
- **Cuentas sujetas a impuestos**: minimizar las ventas; usar flujos de caja, TLH y ventas selectivas de lotes.
- **Rebalanceo entre cuentas**: considerar la cartera agregada de todas las cuentas y rebalancear dentro de la cuenta fiscalmente más eficiente.

### Cómo fijar la tolerancia de desviación
Factores que determinan la anchura óptima de banda:

- **Bandas estrechas (por ejemplo ±2 %)**: mejor control del riesgo, más costes; adecuadas en contextos institucionales o de bajo coste.
- **Bandas anchas (por ejemplo ±10 %)**: menos costes, más riesgo de desviación; adecuadas en cuentas sujetas a impuestos con impacto fiscal alto.
- **Bandas por activo**: los activos más volátiles pueden necesitar bandas absolutas más anchas pero relativas más estrechas.

### Rebalanceo con flujos de caja
Usar los ingresos o retiradas periódicas para acercarse a los pesos objetivo sin operaciones explícitas de rebalanceo:

- Calcular los pesos actuales frente a los objetivo.
- Dirigir el 100 % de las aportaciones nuevas a los activos más infraponderados.
- Procesar las retiradas desde los activos más sobreponderados.
- Este "rebalanceo natural" es el enfoque más rentable y más eficiente fiscalmente.

### Flujo de trabajo del rebalanceo

Los conceptos anteriores describen el *qué* y el *porqué*. Esta sección cubre el *cómo* operativo: el proceso paso a paso que sigue un asesor para ejecutar un rebalanceo en el patrimonio de un cliente.

**Paso 1: visión agregada del hogar**
Reúne la foto completa de todas las cuentas (corretaje sujeto a impuestos, IRA tradicional, Roth IRA, 401(k), 529, fideicomiso). Calcula la asignación a nivel de hogar sumando posiciones de todas las cuentas, no solo cuenta por cuenta. Muchos problemas de desviación son invisibles a nivel de cuenta y evidentes a nivel de hogar.

**Paso 2: revisión de la localización de activos**
Antes de proponer operaciones, documenta qué tipo de cuenta aloja cada clase de activo:
- Los activos fiscalmente ineficientes (bonos, REIT, fondos con alta rotación) van en cuentas con ventaja fiscal.
- Los eficientes (ETF indexados de renta variable, bonos municipales) van en cuentas sujetas a impuestos.
- Los de mayor crecimiento van en cuentas Roth (crecimiento libre de impuestos de forma permanente).

Si la localización es subóptima, el rebalanceo es una oportunidad para mejorarla, pero solo si el coste fiscal de recolocar se justifica por el ahorro fiscal de largo plazo.

**Paso 3: análisis de desviación y generación de operaciones**
Para cada clase de activo, calcula la desviación respecto al objetivo y compárala con las bandas de tolerancia (del IPS o del valor por defecto de la firma):
- Genera una lista preliminar de operaciones: vender lo sobreponderado, comprar lo infraponderado.
- Prioriza por magnitud de la desviación: aborda primero las mayores.
- Comprueba si los flujos de caja (aportaciones pendientes, retiradas, dividendos) pueden cerrar total o parcialmente la desviación sin operaciones explícitas.

**Paso 4: estimación del impacto fiscal**
Para cada venta propuesta en cuenta sujeta a impuestos, estima la consecuencia fiscal:
- Identifica los lotes disponibles y su periodo de mantenimiento (corto o largo plazo).
- Calcula la plusvalía o pérdida estimada de cada lote con identificación específica (se prefiere HIFO, el de mayor base de coste primero).
- Suma la carga fiscal estimada de todas las ventas propuestas.
- Compara el coste fiscal con el beneficio de reducción de riesgo del rebalanceo: aplaza las operaciones cuyo coste fiscal supere la reducción del error de seguimiento.
- Coordina con las oportunidades de cosecha de pérdidas pendientes (ver la skill **tax-loss-harvesting**).

**Paso 5: optimización entre cuentas**
Minimiza el impacto fiscal total del hogar eligiendo *dónde* ejecutar cada operación:
- Ejecuta las ventas de posiciones con plusvalía en cuentas con ventaja fiscal cuando sea posible (sin consecuencias fiscales).
- Ejecuta las ventas de posiciones con pérdida en cuentas sujetas a impuestos (así cosechas la pérdida).
- Usa el rebalanceo entre cuentas: si la renta variable está sobreponderada en la cuenta sujeta a impuestos e infraponderada en la IRA, vende renta variable y compra bonos en la IRA en lugar de vender renta variable en la cuenta sujeta a impuestos.
- Comprueba conflictos de pérdida por venta y recompra: si cosechas una pérdida en la cuenta sujeta a impuestos, asegúrate de que no se compre un valor sustancialmente idéntico en 30 días en ninguna cuenta (incluidas IRA, 401(k) y cuentas del cónyuge).

**Paso 6: comparación antes/después**
Genera una comparación de asignación antes y después para la revisión del asesor y la comunicación al cliente:
- Asignación actual vs. objetivo vs. posterior al rebalanceo (tres columnas).
- Costes de transacción estimados (comisiones, horquillas).
- Impacto fiscal estimado (ganancias o pérdidas netas realizadas).
- Reducción esperada del error de seguimiento.
- Número de operaciones y cuentas afectadas.

Esta comparación sirve a la vez como herramienta de decisión (¿justifica el rebalanceo sus costes?) y como documento de cumplimiento (deja constancia del motivo de las operaciones).

**Paso 7: ejecución y confirmación**
- Envía la lista aprobada a través del sistema de gestión de órdenes.
- En operaciones en bloque para varias cuentas, garantiza un reparto equitativo según la política de asignación de la firma.
- Confirma las ejecuciones y concilia los pesos reales posteriores con los previstos.
- Documenta el evento de rebalanceo: fecha, motivo (programado, umbral disparado o puntual), operaciones ejecutadas y asignación resultante.

## Fórmulas clave

| Fórmula | Expresión | Uso |
|---|---|---|
| Disparo por umbral | \|w_real − w_objetivo\| > tolerancia | Condición de disparo del rebalanceo |
| Anchura óptima de banda | banda ~ (3*tc / (2*lambda*sigma^2))^(1/3) | Zona óptima de no operar de Leland |
| Beneficio de la cosecha | Beneficio = Pérdida * Tipo impositivo | Valor de las pérdidas cosechadas |
| Coste de transacción | TC = comisión + horquilla/2 + impacto | Coste total del rebalanceo |
| Desviación | Desv_i = w_real_i − w_objetivo_i | Alejamientodel peso respecto al objetivo |
| Tamaño de la operación | Operación_i = (w_objetivo_i − w_real_i) * Valor de la cartera | Importe a operar |
| Prima de rebalanceo | PR ~ (1/2) * Σ w_i * sigma_i^2 − (1/2) * sigma_p^2 | Estimación de la cosecha de volatilidad |

## Ejemplos resueltos

### Ejemplo 1: rebalanceo por umbral en una cartera 60/40
**Datos:**
- Objetivo: 60 % renta variable / 40 % bonos.
- Umbral de rebalanceo: ±5 % (absoluto).
- Valor actual de la cartera: 1.000.000 $.
- Tras el movimiento del mercado: renta variable = 680.000 $ (68 %), bonos = 320.000 $ (32 %).

**Calcular:** si se dispara el rebalanceo y qué operaciones hacen falta.

**Solución:**

Comprobación de la desviación:
- Renta variable: 68 % − 60 % = +8 % → supera el umbral de +5 % → **DISPARA**
- Bonos: 32 % − 40 % = −8 % → supera el umbral de −5 % → **DISPARA**

Importes objetivo:
- Renta variable: 60 % * 1.000.000 $ = 600.000 $
- Bonos: 40 % * 1.000.000 $ = 400.000 $

Operaciones necesarias:
- Vender renta variable: 680.000 $ − 600.000 $ = **80.000 $**
- Comprar bonos: 400.000 $ − 320.000 $ = **80.000 $**

El producto de la venta de renta variable financia la compra de bonos. En una cuenta sujeta a impuestos, revisa la base de coste de los lotes de renta variable que vendes para estimar el impacto fiscal antes de ejecutar.

### Ejemplo 2: beneficio de la cosecha de pérdidas
**Datos:**
- Posición comprada por 50.000 $, valor actual 40.000 $.
- Pérdida latente: 10.000 $.
- Tipo marginal federal del inversor: 37 % (renta ordinaria) / 20 % (plusvalía a largo plazo).
- El inversor tiene 15.000 $ de plusvalías realizadas este año.

**Calcular:** el beneficio fiscal de cosechar la pérdida.

**Solución:**

Pérdida realizada con la venta: **10.000 $**

Cálculo del beneficio fiscal:
- La pérdida de 10.000 $ compensa 10.000 $ de los 15.000 $ de plusvalías realizadas.
- Impuesto ahorrado: 10.000 $ * 20 % = **2.000 $** (suponiendo el tipo de plusvalía a largo plazo).
- Plusvalías restantes: 15.000 $ − 10.000 $ = 5.000 $ (siguen tributando).

Si el inversor no tuviera plusvalías que compensar:
- Los primeros 3.000 $ compensan renta ordinaria: 3.000 $ * 37 % = 1.110 $.
- Los 7.000 $ restantes se arrastran a ejercicios futuros.
- Beneficio inmediato total: 1.110 $; beneficio eventual de hasta 2.000 $ o más según las plusvalías futuras.

Implementación:
1. Vender la posición con pérdida por 40.000 $.
2. Comprar de inmediato un sustituto similar pero no sustancialmente idéntico (por ejemplo, cambiar un ETF de renta variable total de EE. UU. por uno del S&P 500).
3. **No** recomprar el valor original en 30 días (regla de pérdida por venta y recompra).
4. Pasados 31 días, se puede volver al valor original si se prefiere.

Nota: la TLH genera una base de coste más baja en el sustituto, así que los impuestos se difieren, no se eliminan. Aun así, el valor temporal del diferimiento y la posibilidad de compensar ganancias a tipos favorables hacen que la TLH merezca la pena.

## Errores frecuentes
- **Rebalancear de más**: operar con demasiada frecuencia erosiona la rentabilidad por costes y por impuestos, sobre todo en cuentas sujetas a impuestos.
- **Rebalancear de menos**: permitir una desviación excesiva expone la cartera a niveles de riesgo no deseados y a deriva de estilo.
- **Incumplir la regla de pérdida por venta y recompra** al cosechar: comprar un valor sustancialmente idéntico dentro de la ventana de 61 días anula la pérdida.
- **Ignorar el impacto fiscal** del rebalanceo en cuentas sujetas a impuestos: vender ganadores genera plusvalías fiscales.
- El rebalanceo por calendario puede dejar pasar dislocaciones grandes entre fechas (por ejemplo, un desplome del 20 % entre dos fechas trimestrales).
- **No tener en cuenta la prima de rebalanceo** al comparar estrategias: las pruebas históricas de comprar y mantener pueden infravalorar la rentabilidad de una cartera rebalanceada.
- **Olvidar la ventana completa de 61 días** de la regla de pérdida por venta y recompra (30 días antes y después de la venta).
- **Rebalancear en la cuenta equivocada**: vender activos con plusvalía en la cuenta sujeta a impuestos cuando el mismo rebalanceo podría hacerse en una cuenta con ventaja fiscal.

## Referencias cruzadas
Estas skills pertenecen al catálogo original (plugins *wealth-management* y *advisory-practice*) y **no forman parte de esta biblioteca**: **historical-risk** (la desviación cambia el perfil de riesgo de la cartera y el rebalanceo lo controla), **bet-sizing** (los tamaños de posición se desvían y necesitan rebalanceo para mantener la ponderación de convicción), **tax-loss-harvesting** (las operaciones de TLH deben coordinarse con el rebalanceo), **tax-efficiency** (la localización de activos y la selección de lotes afectan directamente a las decisiones de rebalanceo) y **client-review-prep** (el análisis de desviación y las recomendaciones de rebalanceo son puntos fijos de las revisiones periódicas con clientes).

Dentro de esta biblioteca, las skills relacionadas son **asset-allocation** (el rebalanceo mantiene en el tiempo la asignación objetivo), **diversification** (el rebalanceo preserva la estructura de diversificación buscada) y **financial-statements** (las implicaciones fiscales del rebalanceo exigen entender la contabilidad fiscal: base de coste y plusvalías latentes).

## Ejecutar el script
Ejecútalo con `uv run scripts/rebalancing.py` (la cabecera de PEP 723 resuelve las dependencias automáticamente) o con `python3 scripts/rebalancing.py` tras `pip install numpy scipy`. La ejecución sin argumentos imprime una demo que cubre el análisis de desviación, la comprobación de umbrales, la generación de operaciones, el rebalanceo con flujos de caja, los costes de transacción, la selección de lotes con criterio fiscal, las bandas de Leland y la prima de rebalanceo. Pasa `--verify` para comprobar que las salidas de la demo coinciden con los ejemplos de esta skill (imprime OK/FALLO), o `--help` para una visión general de las clases disponibles. El archivo está pensado sobre todo para importarse como módulo (por ejemplo, `from rebalancing import DriftAnalyzer, TradeGenerator, TaxAwareLotSelector`).

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.