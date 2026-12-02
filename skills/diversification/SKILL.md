---
name: diversification
description: "Construye carteras diversificadas usando análisis de correlaciones, construcción de la frontera eficiente y diversificación por factores. Úsala cuando pregunten por varianza de cartera, efecto de las correlaciones, frontera eficiente, carteras de mínima varianza, ratios de diversificación o diversificación por factores. También cuando mencionen 'no poner todos los huevos en la misma cesta', 'cuántas acciones necesito', 'las correlaciones se rompen en una crisis', '¿está realmente diversificada mi cartera?', 'contribuciones al riesgo' o pregunten por qué la diversificación falla en los desplomes del mercado."
---

# Diversificación

## Conceptos fundamentales

### Varianza de cartera (2 activos)
Para una cartera de dos activos con pesos w_1 y w_2, volatilidades sigma_1 y sigma_2 y correlación rho_12:

sigma^2_p = w_1^2 * sigma_1^2 + w_2^2 * sigma_2^2 + 2 * w_1 * w_2 * sigma_1 * sigma_2 * rho_12

El beneficio de la diversificación aparece siempre que rho_12 < 1, porque la volatilidad de la cartera será menor que la media ponderada de las volatilidades individuales.

### Varianza de cartera (n activos)
En notación matricial, para n activos con vector de pesos w y matriz de covarianzas Sigma:

sigma^2_p = w' * Sigma * w

Generaliza a cualquier número de activos y recoge todas las correlaciones por pares.

### Beneficio de la diversificación
La volatilidad de la cartera es estrictamente menor que la media ponderada de las volatilidades individuales siempre que alguna correlación por pares sea inferior a 1:

sigma_p < Sigma(w_i * sigma_i)  cuando rho_ij < 1 para algún i,j

Cuanto menor sea la correlación media, mayor es el beneficio de la diversificación.

### Frontera eficiente
La frontera eficiente es el conjunto de carteras que ofrecen la máxima rentabilidad esperada para cada nivel de riesgo (o, equivalentemente, el mínimo riesgo para cada nivel de rentabilidad). Las carteras por debajo de la frontera son subóptimas: se pueden mejorar reasignando pesos.

### Cartera de mínima varianza
La cartera con la menor volatilidad posible, con independencia de las rentabilidades esperadas:

w_mv = Sigma^(-1) * 1 / (1' * Sigma^(-1) * 1)

donde 1 es un vector de unos. Esta cartera depende solo de la matriz de covarianzas y no de las rentabilidades esperadas, lo que la hace más robusta frente al error de estimación.

### Regímenes de correlación
Las correlaciones no son constantes. En las crisis de mercado, las correlaciones entre activos de riesgo tienden a subir bruscamente ("ruptura" o "apretamiento" de correlaciones), lo que reduce el beneficio de la diversificación justo cuando más se necesita. Implicaciones clave:
- Somete las carteras a pruebas de estrés con matrices de correlación de periodos de crisis.
- La diversificación entre clases de activo (acciones, bonos, materias primas, activos reales) es más robusta que la diversificación dentro de una misma clase.

### Ratio de diversificación
Medida de cuánta diversificación logra una cartera:

DR = (Sigma(w_i * sigma_i)) / sigma_p

Una cartera de activos perfectamente correlacionados tiene DR = 1. Un DR más alto indica una diversificación más eficaz. Una cartera totalmente diversificada con volatilidades iguales y correlaciones nulas tiene DR = sqrt(n).

### Cartera de máxima diversificación
La cartera que maximiza el ratio de diversificación. Es una alternativa a la optimización media-varianza que no necesita rentabilidades esperadas: se apoya solo en volatilidades y correlaciones.

### Diversificación por factores
Diversificar de verdad significa estar expuesto a varios factores de riesgo independientes, no solo tener muchos activos. Los activos que comparten las mismas exposiciones a factores (por ejemplo, varias tecnológicas movidas por el factor crecimiento) aportan menos diversificación de lo que sugiere su número. Factores clave:
- Mercado, tamaño, valor, momento, calidad, baja volatilidad.
- Tipos de interés, crédito, inflación.
- Geografía, sector, divisa.

### Contribución al riesgo
Contribución de riesgo del activo i a la volatilidad de la cartera:

RC_i = w_i * (Sigma * w)_i / sigma_p

donde (Sigma * w)_i es el i-ésimo elemento del vector Sigma * w. La suma de todas las contribuciones al riesgo es igual a la volatilidad de la cartera. Esta descomposición revela qué activos impulsan de verdad el riesgo.

### Contribución marginal al riesgo
La tasa de cambio de la volatilidad de la cartera respecto al peso del activo i:

MRC_i = (Sigma * w)_i / sigma_p

Contribución al riesgo = peso × contribución marginal: RC_i = w_i * MRC_i

### Diversificación marginal decreciente
El beneficio de añadir activos disminuye con rapidez. Empíricamente:
- Entre 15 y 20 activos sin correlación capturan la mayor parte del beneficio.
- Más allá de 30 activos, la reducción adicional de riesgo es mínima.
- La varianza asintótica de la cartera tiende a la covarianza media (el riesgo sistemático no se puede diversificar).

## Fórmulas clave

| Fórmula | Expresión | Uso |
|---|---|---|
| Varianza con 2 activos | sigma^2_p = w_1^2*sigma_1^2 + w_2^2*sigma_2^2 + 2*w_1*w_2*sigma_1*sigma_2*rho_12 | Riesgo de dos activos |
| Varianza con n activos | sigma^2_p = w' * Sigma * w | Riesgo general de cartera |
| Pesos de mínima varianza | w_mv = Sigma^(-1)*1 / (1'*Sigma^(-1)*1) | Cartera de menor riesgo |
| Ratio de diversificación | DR = Sigma(w_i*sigma_i) / sigma_p | Medida de diversificación |
| Contribución al riesgo | RC_i = w_i * (Sigma*w)_i / sigma_p | Atribución de riesgo por activo |
| Contribución marginal al riesgo | MRC_i = (Sigma*w)_i / sigma_p | Sensibilidad del riesgo al peso |
| Varianza asintótica | sigma^2_p → media(cov_ij) cuando n → infinito | Límite de la diversificación |

## Ejemplos resueltos

### Ejemplo 1: volatilidad de una cartera de dos activos
**Datos:**
- Acción: sigma = 20 %, peso = 60 %.
- Bono: sigma = 5 %, peso = 40 %.
- Correlación: rho = 0,2.

**Calcular:** la volatilidad de la cartera.

**Solución:**

```
sigma^2_p = (0,60)^2 * (0,20)^2 + (0,40)^2 * (0,05)^2 + 2 * (0,60) * (0,40) * (0,20) * (0,05) * (0,20)
sigma^2_p = 0,36 * 0,04 + 0,16 * 0,0025 + 2 * 0,60 * 0,40 * 0,20 * 0,05 * 0,20
sigma^2_p = 0,0144 + 0,0004 + 0,00096
sigma^2_p = 0,01576
sigma_p = sqrt(0,01576) = 0,1255 = 12,55 %
```

Volatilidad media ponderada = 0,60 · 20 % + 0,40 · 5 % = 14,0 %

Beneficio de la diversificación = 14,0 % − 12,55 % = **1,45 puntos porcentuales** de reducción de riesgo.

### Ejemplo 2: ratio de diversificación de una cartera de cuatro activos
**Datos:**
- Activos: A (sigma=15 %, w=25 %), B (sigma=20 %, w=25 %), C (sigma=10 %, w=25 %), D (sigma=18 %, w=25 %).
- Volatilidad de la cartera (calculada con la matriz de covarianzas completa): sigma_p = 10,5 %.

**Calcular:** el ratio de diversificación.

**Solución:**

```
Volatilidad media ponderada = 0,25*15 % + 0,25*20 % + 0,25*10 % + 0,25*18 %
= 3,75 % + 5,0 % + 2,5 % + 4,5 % = 15,75 %

Ratio de diversificación = 15,75 % / 10,5 % = 1,50
```

Interpretación: la cartera logra una diversificación notable; la volatilidad media ponderada es un 50 % superior a la volatilidad real de la cartera. Un DR de 1,50 indica beneficios de correlación relevantes. Como comparación, una cartera de activos perfectamente correlacionados tendría DR = 1,0.

## Errores frecuentes
- Diversificar no es solo tener más activos: lo que importa es la estructura de correlaciones. 50 acciones muy correlacionadas diversifican menos que 10 sin correlación.
- Las correlaciones son inestables y tienden a subir en momentos de tensión, lo que reduce el beneficio de la diversificación justo cuando más falta hace.
- Sobrediversificación: mantener demasiadas posiciones diluye las ideas de alta convicción y garantiza rentabilidades mediocres después de costes.
- Sesgo doméstico: los inversores asignan sistemáticamente de menos a activos internacionales y pierden una fuente importante de diversificación.
- Confundir diversificación de activos con diversificación de factores: una cartera de 20 acciones de crecimiento no está diversificada aunque tenga muchos nombres.
- Usar correlaciones históricas sin probar la sensibilidad a cambios de régimen.

## Referencias cruzadas
Estas skills pertenecen al catálogo original (plugin *wealth-management*) y **no forman parte de esta biblioteca**: **historical-risk** (volatilidad, correlación y fundamentos del riesgo sistemático frente al idiosincrático), **bet-sizing** (el tamaño de posición interactúa con la diversificación), **equity-compensation** (el stock concentrado del empleador procedente de RSU, opciones y ESPP es una fuente habitual de concentración que exige diversificar por etapas) y **factor-investing** (diversificar entre primas de factores como capa distinta de la diversificación por clases de activo).

Dentro de esta biblioteca, las skills relacionadas son **asset-allocation** (los principios de diversificación alimentan directamente la construcción y optimización de carteras) y **rebalancing** (mantener los objetivos de diversificación en el tiempo mediante rebalanceo).

## Ejecutar el script

```bash
uv run scripts/diversification.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/diversification.py --verify   # comprueba la demo contra los ejemplos (sale con 1 si no coincide)
python3 scripts/diversification.py           # alternativa (requiere: pip install numpy)
```

La demo imprime los cálculos de arriba y sus valores coinciden con los ejemplos resueltos. Usa `--help` para ver las clases y funciones disponibles. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta al lanzar el archivo directamente.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.