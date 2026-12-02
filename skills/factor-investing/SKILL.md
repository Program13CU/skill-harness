---
name: factor-investing
description: "Aplica modelos de factores a la construcción de carteras y a la evaluación de fondos, desde el CAPM hasta los modelos Fama-French de 3 y 5 factores más el momentum (\"momentum\"). Úsala cuando el usuario pregunte por \"Fama-French\", el \"value factor\", el \"smart beta\", el \"factor tilt\", la \"momentum exposure\" o el \"factor zoo\"; quiera ejecutar o interpretar una regresión de factores (\"loadings\", alfa tras controlar por factores, \"R-squared\", \"t-stats\"), descomponer la rentabilidad de un gestor en exposiciones a factores frente a habilidad, o pregunte \"is my fund closet indexing\". Actívala también con \"SMB\", \"HML\", \"RMW\", \"CMA\", \"UMD\", las primas de tamaño/valor/calidad/rentabilidad/baja volatilidad, la evaluación de ETF de factores o productos smart beta (\"factor purity\", rotación, capacidad, comisiones), la ciclicidad de los factores y el peligro del \"factor timing\", el \"factor crowding\", los factores académicos largo-corto (\"long-short\") frente a las inclinaciones implementables solo largas (\"long-only\"), y el deterioro de los factores tras su publicación (\"post-publication factor decay\")."
---

# Inversión por factores

## Conceptos clave

### Del CAPM a los modelos multifactoriales

El CAPM valora una única fuente de riesgo: `E(R_i) - R_f = beta * (E(R_m) - R_f)`. Las anomalías persistentes —las small caps, las acciones baratas (con una relación valor contable/mercado alta) y los ganadores recientes que ganan más de lo que predice la beta— motivaron la incorporación de factores. Fama-French (1993) añadieron tamaño y valor al factor de mercado (modelo de 3 factores); Carhart (1997) añadió momentum; Fama-French (2015) añadieron rentabilidad e inversión (modelo de 5 factores):

```
R_i - R_f = alpha + b_MKT*MKT + b_SMB*SMB + b_HML*HML [+ b_RMW*RMW + b_CMA*CMA] [+ b_UMD*UMD] + epsilon
```

La reinterpretación clave: el alfa CAPM de un gestor puede no ser más que exposición estática a factores. El alfa solo significa habilidad *después* de controlar por los factores que un inversor podría comprar baratos. La mecánica de la MCO (OLS) de un solo factor, los estadísticos t y la propia regresión CAPM se tratan en la skill **statistics-fundamentals** (plugin statistics-fundamentals del catálogo original, no incluida en esta biblioteca; originalmente en el plugin *core*); esta skill generaliza a K regresores e interpreta la salida.

### Los factores canónicos

| Factor | Construcción (largo-corto) | Justificación: basada en riesgo | Justificación: conductual | Prima aprox.* |
|--------|---------------------------|----------------------|----------------------|------------------|
| MKT | Mercado menos tipo libre de riesgo | Riesgo macro no diversificable | — | 6-7%/año |
| SMB (tamaño) | Small caps menos big caps | Iliquidez, sensibilidad a las dificultades financieras | Desatención de las empresas pequeñas | 1.5-2%/año |
| HML (valor) | Relación valor contable/mercado alta menos baja | Riesgo de dificultades financieras, flujos de caja cíclicos | Sobreextrapolación del crecimiento | 2.5-3%/año |
| RMW (rentabilidad) | Rentabilidad operativa robusta menos débil | Compensación por el riesgo de flujos de caja | Infrarreacción a la calidad | ~3%/año |
| CMA (inversión) | Crecimiento de activos conservador menos agresivo | Teoría q: una inversión elevada implica una rentabilidad esperada baja | Sobreinversión por construcción de imperios | ~3%/año |
| UMD (momentum, Carhart) | Ganadores de los últimos 12-1 meses menos perdedores | Riesgo de desplome (reversiones violentas) | Infrarreacción, comportamiento de rebaño | 6-7%/año |

*Primas largo-corto estadounidenses anualizadas aproximadas en la muestra 1963-2024, biblioteca de datos de Ken French, a fecha de 2026. Medias de largo plazo, no previsiones; los tramos realizados de una década se desvían enormemente (véase la ciclicidad más abajo).

La justificación importa para la durabilidad: las primas basadas en riesgo deberían persistir (alguien tiene que asumir el riesgo); las primas conductuales sobreviven solo mientras los límites al arbitraje impiden que la competencia las elimine, y son más vulnerables al crowding.

### Cómo leer una regresión de factores

Ejecuta una MCO (OLS) de las rentabilidades *excedentes* del fondo sobre la serie de rentabilidades de los factores. Interpreta:

- **Cargas factoriales (b_k):** exposición por unidad de factor. b_HML = 0.45 significa que el fondo se comporta como si mantuviera una posición de peso 0.45 en la cartera largo-corto de valor. Juzga cada una por su estadístico t (|t| por encima de aproximadamente 2 para una significación del 5%).
- **Alfa:** rentabilidad media no explicada por los factores; la única pretensión defendible de habilidad. Un alfa positivo con |t| < 2 no es evidencia de habilidad (véase statistics-fundamentals —plugin statistics-fundamentals del catálogo original, no incluida en esta biblioteca— sobre los estadísticos t); el alfa de la mayoría de los fondos deja de ser significativo en cuanto se añaden cargas de valor o de momentum.
- **R cuadrado:** fracción de la varianza de la rentabilidad que explican los factores. Los fondos de renta variable diversificados suelen mostrar un R cuadrado de 0.90-0.99 frente a 3-4 factores. Usa el R cuadrado ajustado al comparar modelos con distinto número de factores: el R cuadrado sube mecánicamente con cada regresor añadido.
- **Estabilidad:** ejecuta ventanas móviles; unas cargas que se desplazan señalan deriva de estilo o timing de factores, más que una inclinación estable.

### Descomposición del alfa y detección de indexación encubierta

Dos usos complementarios de la misma regresión:

1. **Descomposición de la rentabilidad esperada:** `E(R) = R_f + sum(b_k * lambda_k)`, donde lambda_k son las primas de factores asumidas. Esto indica lo que el fondo *debería* ganar solo por sus exposiciones; la rentabilidad excedente realizada menos el exceso implicado por los factores es el alfa implícito del gestor. Si el alfa implícito es cercano a cero, el fondo es una cartera de factores que podrías replicar con ETF de factores baratos.
2. **Cribado de indexación encubierta (closet index):** un fondo que cobra comisiones activas mientras se pega a su índice de referencia. Señales de alarma basadas en rentabilidades: R cuadrado de la regresión contra el índice >= 0.98 y tracking error anualizado <= 2%. El equivalente basado en posiciones es un active share por debajo de ~60% (Cremers y Petajisto 2009). Después calcula el Information Ratio de equilibrio: `IR_breakeven = (fund fee - index fee) / tracking error`. Un indexador encubierto necesita un IR implausiblemente alto con un presupuesto de riesgo activo minúsculo solo para recuperar su diferencia de comisiones (el propio Information Ratio se trata en la skill **performance-metrics**, plugin performance-metrics del catálogo original, no incluida en esta biblioteca; originalmente en el plugin *wealth-management*).

### Evaluación de productos smart beta

Trata todo producto smart beta como una cartera de factores (la regla de la skill **Renta variable** (equities), incluida en esta biblioteca) y evalúa la implementación, no el nombre comercial:

- **Pureza de factores:** regresa el producto sobre los factores académicos. Un ETF "de valor" con b_HML = 0.15 y b_MKT = 1.0 es beta caro; busca que la carga objetivo sea significativa y dominante, y que las cargas no intencionadas (por ejemplo, la exposición negativa al momentum de un fondo de valor) sean moderadas.
- **Rotación:** el momentum necesita una rotación elevada para existir (~100%+/año); el valor necesita poca (~15-25%/año). Una rotación muy superior a la que exige el factor es un lastre de costes; muy inferior significa exposición obsoleta.
- **Capacidad:** el tamaño y el momentum se degradan más rápido con los activos (valores pequeños e ilíquidos; rotación elevada). El valor y la calidad de mega capitalización escalan mejor.
- **Comisiones frente a calidad de implementación:** la pregunta nunca es "¿es barato un 0.25%?", sino "¿qué carga por punto básico?". Un fondo del 0.15% que entrega b_HML = 0.20 ofrece peor valor que un fondo del 0.30% que entrega b_HML = 0.50.

### Factores académicos largo-corto frente a inclinaciones solo largas

Las primas publicadas se miden sobre carteras largo-corto, a menudo sin restricciones de apalancamiento ni de ventas en corto y rebalanceadas sin costes. Una inclinación implementable solo larga:

- captura aproximadamente la mitad de la prima teórica (el lado corto, donde la mala valoración suele ser mayor, no está disponible; el solapamiento con la cartera de mercado diluye la inclinación);
- tiene cargas muy por debajo de 1.0 en el factor académico (los fondos de valor solo largos suelen mostrar un b_HML de 0.3-0.5, no 1.0);
- paga costes de transacción e impuestos reales que el backtest ignoró.

Ajusta las expectativas en consecuencia: una inclinación de valor solo larga con b_HML = 0.4 frente a una prima de 2.5-3% vale aproximadamente 1.0-1.35%/año antes de costes, no la cifra titular largo-corto.

### Ciclicidad de los factores y el peligro del timing de factores

Todos los factores sufren sequías de varios años: el valor estadounidense se quedó por detrás del crecimiento aproximadamente en el tramo 2017-2020, con una caída relativa lo bastante profunda como para acabar con carreras profesionales, antes de repuntar con fuerza en 2021-2022. El momentum se desploma violentamente en las reversiones bruscas (2009). Como las sequías son largas y los puntos de inflexión no son previsibles, el *timing* de factores —rotar hacia factores "baratos"— tiene un mal historial en vivo y añade rotación. Los usos defendibles de la ciclicidad son (a) diversificar entre factores con baja correlación mutua (valor y momentum son complementos naturales) y (b) dimensionar las inclinaciones de modo que el inversor pueda sobrevivir a una sequía de una década sin capitular en el mínimo.

### El zoo de factores, el crowding y la replicación

Se han publicado cientos de factores "significativos": el "zoo de factores" de Cochrane. Trata ese zoo con escepticismo:

- **Contraste múltiple:** con cientos de investigadores explotando los mismos datos, t = 2 es demasiado débil; Harvey, Liu y Zhu (2016) sostienen que los factores propuestos recientemente deberían superar t > 3.
- **Deterioro tras la publicación:** McLean y Pontiff (2016) encuentran que las rentabilidades de las anomalías son aproximadamente un tercio menores fuera de muestra y la mitad menores tras la publicación: en parte por minería de datos, en parte porque los inversores se amontonan y arbitran la prima hasta eliminarla.
- **Crowding:** las operaciones populares de factores se deshacen juntas bajo tensión (el "terremoto cuantitativo" de agosto de 2007). Unos diferenciales de valoración de un factor que se amplían o se comprimen bruscamente indican entrada o salida masiva (crowding in o crowding out).
- Quédate por defecto con el puñado de factores que cuentan con décadas de evidencia fuera de muestra y fuera del país y con una justificación económica (mercado, valor, momentum, rentabilidad, tamaño, aproximadamente en ese orden de robustez); asume que cualquier factor comercializado recientemente entrega bastante menos que su backtest.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Modelo de 3 factores | R_i - R_f = alpha + b_MKT*MKT + b_SMB*SMB + b_HML*HML + eps | Atribución de renta variable de referencia |
| Carhart de 4 factores | 3 factores + b_UMD*UMD | Añadir el control de momentum |
| Modelo de 5 factores | 3 factores + b_RMW*RMW + b_CMA*CMA | Control de rentabilidad e inversión |
| Descomposición de la rentabilidad esperada | E(R) = R_f + sum(b_k * lambda_k) | Rentabilidad implicada por los factores a partir de cargas y primas |
| Alfa implícito | media excedente realizada - sum(b_k * lambda_k) | Habilidad después de la exposición a factores |
| Regla de significación | t = coeficiente / SE; la habilidad exige \|t(alpha)\| > ~2 | Separar la suerte de la habilidad |
| Volatilidad residual (activa) | sigma_resid = sigma_fund * sqrt(1 - R^2) | Descomposición del tracking error |
| IR de equilibrio | (fund fee - index fee) / tracking error | Test de comisiones de la indexación encubierta |

## Ejemplos resueltos

### Ejemplo 1: ¿El "fondo de valor" aporta habilidad o solo exposición a factores?

**Datos:** 60 rentabilidades excedentes mensuales de un fondo estadounidense de valor de gran capitalización regresadas sobre MKT, SMB y HML (todas en % mensual):

```
alpha = 0.037  (t = 0.60)     -> 0.037 x 12 = 0.44% per year
b_MKT = 0.98   (t = 58.1)
b_SMB = 0.12   (t = 4.6)
b_HML = 0.45   (t = 23.1)
R^2   = 0.986   (residual vol 0.457% per month)
```

**Análisis:** Los tres factores explican el 98.6% de la varianza de la rentabilidad del fondo. La carga de valor de 0.45 es fuerte y muy significativa (t = 23.1 >> 2): es una inclinación al valor genuina y estable, típica de un fondo de valor solo largo (muy por debajo del 1.0 de la cartera académica largo-corto HML). La carga de mercado de 0.98 es una exposición ordinaria a renta variable totalmente invertida, y la pequeña carga positiva de SMB muestra un leve sesgo hacia la pequeña capitalización. El alfa es del 0.44% anual con t = 0.60 < 2: estadísticamente indistinguible de cero.

**Veredicto:** exposición a factores, no habilidad. Todo lo que entrega este fondo podría replicarse con un fondo de mercado más un fondo indexado con inclinación al valor. Si conviene tenerlo pasa a ser una cuestión de comisiones (Ejemplo 3), no de habilidad.

### Ejemplo 2: Descomposición de la rentabilidad esperada a partir de cargas y primas

**Datos:** las cargas del Ejemplo 1, primas prospectivas asumidas de MKT 6.5%, SMB 2.0% y HML 3.0% anuales, un tipo libre de riesgo del 4.0% (supuesto a mediados de 2026) y una rentabilidad excedente realizada del fondo del 8.4% anual.

```
MKT contribution = 0.98 x 6.5% = 6.37%
SMB contribution = 0.12 x 2.0% = 0.24%
HML contribution = 0.45 x 3.0% = 1.35%
Factor-implied excess return   = 6.37 + 0.24 + 1.35 = 7.96%
Total expected return          = 4.0% + 7.96% = 11.96%
Implied alpha                  = 8.4% - 7.96% = 0.44% per year
```

**Análisis:** De la rentabilidad excedente realizada del 8.4% del fondo, 7.96 puntos procedieron de las exposiciones a factores y solo 0.44 de algo no explicado, en consonancia con el alfa de regresión no significativo del Ejemplo 1. Obsérvese también el descuento por implementabilidad: la inclinación al valor del fondo vale 1.35%/año (0.45 x 3.0%), aproximadamente la mitad de la prima HML titular largo-corto, exactamente como predice el análisis solo largo anterior.

### Ejemplo 3: Cribado de indexación encubierta con Information Ratio de equilibrio

**Datos:** un fondo con volatilidad mensual del 4.30%, un R cuadrado de 0.99 frente a su índice de referencia, una ratio de gastos del 0.85% y un fondo indexado comparable del 0.05%.

```
Residual vol   = 4.30% x sqrt(1 - 0.99) = 4.30% x 0.10 = 0.43% per month
Tracking error = 0.43% x sqrt(12) = 1.49% annualized
Fee gap        = 0.85% - 0.05% = 0.80% per year
Breakeven IR   = 0.80 / 1.49 = 0.54
```

**Análisis:** Un R cuadrado de 0.99 (>= 0.98) y un tracking error del 1.49% (<= 2%) activan ambos el cribado de indexación encubierta. Peor aún: con un presupuesto de riesgo activo del 1.49%, el gestor debe sostener un Information Ratio de 0.54 *solo para cubrir las comisiones*, un IR que se situaría entre los gestores activos del decil superior, exigido aquí únicamente para igualar al fondo indexado neto de costes. **Veredicto:** indexador encubierto; las posiciones racionales son el fondo indexado, o un fondo genuinamente activo cuyo tracking error sea lo bastante grande como para que su diferencia de comisiones sea recuperable.

## Errores frecuentes

- **Llamar "habilidad" al alfa del CAPM:** la mayor parte del alfa de un solo factor es exposición estática a tamaño, valor o momentum; controla siempre por los factores que un inversor puede comprar baratos antes de atribuir mérito a un gestor.
- **Confiar en un alfa positivo con t < 2:** un alfa del 0.5%/año con t = 0.6 (Ejemplo 1) es ruido, no evidencia; la misma regla que statistics-fundamentals (plugin statistics-fundamentals del catálogo original, no incluida en esta biblioteca) aplica al alfa del CAPM.
- **Esperar la prima académica de un producto solo largo:** las inclinaciones solo largas cargan 0.3-0.5 en el factor y capturan aproximadamente la mitad de la prima teórica, antes de los costes que los backtests ignoran.
- **Hacer timing de factores:** las sequías de una década (valor, 2017-2020) más unos puntos de inflexión impredecibles convierten la rotación de factores en una forma fiable de comprar caro y vender barato; diversifica entre factores y dimensiona las inclinaciones para la supervivencia.
- **Ir de compras al zoo de factores:** cientos de factores publicados no superan el listón de contraste múltiple t > 3; espera un deterioro de entre un tercio y la mitad tras la publicación (McLean y Pontiff 2016) y quédate por defecto con el puñado que tiene evidencia fuera de muestra y fuera del país.
- **Juzgar el smart beta solo por la comisión:** compara la carga entregada por punto básico de comisión; un fondo barato con una carga de 0.15 en el factor objetivo es beta caro disfrazado.
- **Comparar el R cuadrado entre modelos con distinto número de factores:** el R cuadrado sube mecánicamente con cada regresor; usa el R cuadrado ajustado (statistics-fundamentals —plugin statistics-fundamentals del catálogo original, no incluida en esta biblioteca— cubre las salvaguardas contra el sobreajuste).

## Referencias cruzadas

- **statistics-fundamentals** (plugin statistics-fundamentals del catálogo original, no incluida en esta biblioteca; originalmente en el plugin *core*): mecánica de la regresión MCO (OLS), estadísticos t, R cuadrado y la regresión CAPM de un solo factor que los modelos multifactoriales de esta skill amplían
- **performance-metrics** (plugin performance-metrics del catálogo original, no incluida en esta biblioteca; originalmente en el plugin *wealth-management*): Information Ratio y tracking error, usados aquí en el test de equilibrio de la indexación encubierta; las ratios ajustadas al riesgo complementan la atribución por factores
- **Renta variable** (equities, skill incluida en esta biblioteca; originalmente en el plugin *wealth-management*): construcción de índices de estilo y de factores; la regla de esa skill de evaluar los productos smart beta como carteras de factores se ejecuta aquí mediante las cargas
- **Asignación de activos** (asset-allocation, skill incluida en esta biblioteca; originalmente en el plugin *wealth-management*): dimensionar las inclinaciones por factores como desviaciones deliberadas y asumibles de la cartera de política
- **Diversificación** (diversification, skill incluida en esta biblioteca; originalmente en el plugin *wealth-management*): la baja correlación mutua entre las primas de factores (por ejemplo, valor y momentum) es una capa de diversificación distinta de las clases de activo
- **fund-vehicles** (plugin fund-vehicles del catálogo original, no incluida en esta biblioteca; originalmente en el plugin *wealth-management*): envoltorios de ETF, fondos de inversión y SMA para la exposición a factores; mecánica de comisiones, rotación y capacidad de los vehículos

## Ejecución del script

```bash
uv run scripts/factor_investing.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/factor_investing.py --verify   # comprueba las salidas contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/factor_investing.py           # alternativa (requiere: pip install numpy scipy)
```

`scripts/factor_investing.py` ofrece una clase `FactorInvesting` con métodos estáticos `multifactor_regression` (MCO de K factores mediante mínimos cuadrados con numpy, que devuelve alfa, cargas, estadísticos t, p-valores, R cuadrado y volatilidad residual), `expected_return_decomposition` (cargas x primas, con alfa implícito) y `closet_index_diagnostics` (volatilidad residual, tracking error, IR de equilibrio y marca de indexación encubierta). Una ejecución sin argumentos (o con `--verify`) imprime la demo sobre un conjunto de datos determinista con semilla **y** verifica los valores de los ejemplos resueltos anteriores (cargas/estadísticos t/R cuadrado del Ejemplo 1, descomposición del Ejemplo 2 y diagnósticos del Ejemplo 3), saliendo con código distinto de cero si algo no coincide. Ejecuta `--help` para ver la lista de métodos. Para uso programático, importa en lugar de ejecutar: `from factor_investing import FactorInvesting`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
