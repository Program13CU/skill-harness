---
name: asset-allocation
description: "Determina cómo repartir el capital entre clases de activo con marcos de asignación estratégica y táctica. Úsala cuando pregunten por asignación de cartera, optimización media-varianza, Black-Litterman, paridad de riesgo, trayectorias de transición (glide path) o estrategias de fecha objetivo. También cuando mencionen 'cuánto en acciones y cuánto en bonos', 'cartera 60/40', 'cartera de política', 'núcleo-satélite', 'inversión basada en pasivos', 'casación de activos y pasivos' o pregunten cómo repartir su dinero entre inversiones."
---

# Asignación de activos

## Conceptos fundamentales

### Asignación estratégica de activos (SAA)
La cartera de política de largo plazo, basada en la tolerancia al riesgo del inversor, sus objetivos de rentabilidad, su horizonte temporal y sus restricciones. La SAA fija los pesos objetivo de partida (por ejemplo, 60 % renta variable / 30 % bonos / 10 % alternativos) y es el factor dominante de la rentabilidad de largo plazo. Debe revisarse cuando cambian las circunstancias del inversor, no en reacción a los movimientos del mercado.

### Asignación táctica de activos (TAA)
Desviaciones de corto y medio plazo respecto a la SAA basadas en opiniones de mercado, valoraciones o señales de momento. La TAA exige un proceso disciplinado para no convertirse en *market timing* improvisado. Puntos clave:
- Definir bandas de desviación permitidas (por ejemplo, ±10 % sobre la SAA).
- Tener un marco de señales claro (valoración, momento, macro).
- Fijar reglas de reversión: cuándo se vuelve a los pesos de la SAA.

### Optimización media-varianza (MVO)
El marco de Markowitz para encontrar los pesos óptimos de cartera que maximizan la rentabilidad ajustada al riesgo:

max w'*mu - (lambda/2) * w'*Sigma*w

sujeto a: suma(w_i) = 1, w_i >= 0 (si solo posiciones largas) y cualquier restricción adicional.

Donde:
- w = vector de pesos
- mu = vector de rentabilidades esperadas
- Sigma = matriz de covarianzas
- lambda = parámetro de aversión al riesgo

La MVO necesita tres entradas: rentabilidades esperadas, matriz de covarianzas y aversión al riesgo. La solución es muy sensible a las rentabilidades esperadas.

### Modelo Black-Litterman
Combina las rentabilidades de equilibrio del mercado con las opiniones del inversor para producir pesos más estables e intuitivos. Proceso en dos pasos:

**Paso 1 — Rentabilidades implícitas de equilibrio:**
Pi = lambda * Sigma * w_mkt

donde w_mkt es el vector de pesos por capitalización, lambda es el parámetro de aversión al riesgo y Sigma la matriz de covarianzas. Son las rentabilidades que el mercado espera implícitamente dados los precios actuales.

**Paso 2 — Mezcla con las opiniones:**
E(R) = [(tau*Sigma)^(-1) + P'*Omega^(-1)*P]^(-1) * [(tau*Sigma)^(-1)*Pi + P'*Omega^(-1)*Q]

donde:
- tau = escalar (incertidumbre del equilibrio, típicamente 0,025–0,05)
- P = matriz de selección (identifica los activos de cada opinión)
- Q = vector de opiniones (rentabilidades esperadas de las opiniones)
- Omega = matriz diagonal de incertidumbres de las opiniones

El resultado es un vector de rentabilidades esperadas a posteriori que se inclina desde el equilibrio hacia las opiniones del inversor, en proporción a la confianza.

### Paridad de riesgo
Iguala la contribución al riesgo de cada activo (o factor) en lugar de igualar el capital asignado:

RC_i = w_i * (Sigma*w)_i / sigma_p

Se impone RC_i = RC_j para todo i, j.

En el caso simple de dos activos sin correlación:
w_i es proporcional a 1/sigma_i

Las carteras de paridad de riesgo asignan más capital a los activos de menor volatilidad (normalmente bonos) y a menudo necesitan apalancamiento para alcanzar objetivos de rentabilidad competitivos.

### Trayectoria de transición (glide path)
Asignación basada en la edad o en el tiempo que desplaza sistemáticamente el peso desde activos de crecimiento hacia activos defensivos a medida que el inversor cumple años o se acerca la fecha objetivo:

Regla habitual: % en renta variable = 110 − edad

Las trayectorias de los fondos de fecha objetivo suelen:
- Empezar en torno al 90 % de renta variable para inversores jóvenes.
- Reducirse un 1–2 % anual.
- Llegar al 30–40 % de renta variable en la jubilación.
- Continuar con asignación "through" (incluso más defensiva) después de jubilarse.

### Núcleo-satélite
Enfoque híbrido que combina:
- **Núcleo (60–80 %)**: fondos indexados o ETF de bajo coste y amplia diversificación.
- **Satélites (20–40 %)**: estrategias activas, inclinaciones por factores, alternativos o posiciones concentradas.

Esta estructura captura eficientemente la rentabilidad del mercado (núcleo) y a la vez permite generar alfa o exposiciones concretas (satélites).

### Casación de activos y pasivos
Para inversores con pasivos definidos (pensiones, seguros, dotaciones con reglas de gasto):
- Casación de la duración y los flujos de los activos con la duración y el calendario de los pasivos.
- Optimización del excedente: optimizar la cartera respecto a los pasivos, no la rentabilidad absoluta.
- Inversión basada en pasivos (LDI): cubrir el riesgo de pasivo con bonos de duración casada e invertir el excedente en activos que buscan rentabilidad.

## Fórmulas clave

| Fórmula | Expresión | Uso |
|---|---|---|
| Objetivo MVO | max w'*mu - (lambda/2)*w'*Sigma*w | Pesos óptimos de cartera |
| Rentabilidades de equilibrio | Pi = lambda * Sigma * w_mkt | Punto de partida de Black-Litterman |
| Posterior BL | E(R) = [(tau*Sigma)^(-1) + P'*Omega^(-1)*P]^(-1) * [(tau*Sigma)^(-1)*Pi + P'*Omega^(-1)*Q] | Rentabilidades esperadas mezcladas |
| Contribución al riesgo | RC_i = w_i * (Sigma*w)_i / sigma_p | Objetivo de paridad de riesgo |
| Condición de paridad de riesgo | RC_i = RC_j para todo i, j | Igual contribución al riesgo |
| Regla de trayectoria | % RV = 110 − edad | Asignación por edad |

## Ejemplos resueltos

### Ejemplo 1: optimización media-varianza con tres activos
**Datos:**
- Activos: renta variable EE. UU. (mu=8 %, sigma=16 %), renta variable internacional (mu=7 %, sigma=18 %), bonos EE. UU. (mu=3 %, sigma=4 %).
- Correlaciones: RV EE. UU./internacional = 0,75; RV EE. UU./bonos = 0,10; RV internacional/bonos = 0,05.
- Aversión al riesgo: lambda = 4.
- Restricciones: solo posiciones largas, totalmente invertido.

**Calcular:** los pesos óptimos.

**Solución:**

Matriz de covarianzas:
- Cov(EEUU,EEUU) = 0,16² = 0,0256
- Cov(Intl,Intl) = 0,18² = 0,0324
- Cov(Bono,Bono) = 0,04² = 0,0016
- Cov(EEUU,Intl) = 0,75 · 0,16 · 0,18 = 0,0216
- Cov(EEUU,Bono) = 0,10 · 0,16 · 0,04 = 0,00064
- Cov(Intl,Bono) = 0,05 · 0,18 · 0,04 = 0,00036

MVO con lambda=4 (resolviendo numéricamente o por programación cuadrática):

Pesos óptimos (solo largos):
- Renta variable EE. UU.: 51,9 %
- Renta variable internacional: 0 %
- Bonos EE. UU.: 48,1 %

Cartera: rentabilidad esperada = 5,60 %, volatilidad = 8,71 %

Nota: la renta variable internacional queda en cero porque está muy correlacionada con la estadounidense (0,75) y tiene menor rentabilidad esperada, así que el optimizador no ve motivo para mantenerla. Es el comportamiento clásico de la MVO: pequeñas diferencias en las entradas producen soluciones de esquina. Añadir una restricción de peso máximo o de asignación mínima forzaría la diversificación. El elevado peso en bonos refleja la fuerte penalización por varianza (lambda=4); reducir lambda desplaza la cartera hacia la renta variable.

### Ejemplo 2: Black-Litterman con una opinión relativa
**Datos:** los mismos tres activos y la misma matriz de covarianzas del ejemplo 1.
- Pesos por capitalización: RV EE. UU. 55 %, RV internacional 30 %, bonos EE. UU. 15 %.
- Aversión al riesgo lambda = 2,5; tau = 0,05.
- Opinión del inversor: la renta variable internacional superará a los bonos estadounidenses en 3 puntos (incertidumbre de la opinión Omega = [0,001]; menos valor = más confianza).

**Calcular:** las rentabilidades esperadas de equilibrio y a posteriori.

**Solución:**

Paso 1 — rentabilidades de equilibrio, Pi = lambda × Sigma × w_mkt:
- RV EE. UU.: 5,16 %
- RV internacional: 5,41 %
- Bonos EE. UU.: 0,18 %

Paso 2 — especificación de la opinión: P = [0, 1, −1], Q = [3 %].

El equilibrio ya implica que la internacional supera a los bonos en 5,23 %, así que una opinión del 3 % es **bajista** respecto al equilibrio. Aplicando la fórmula del posterior de Black-Litterman:
- RV EE. UU.: 4,28 % (arrastrada por su correlación de 0,75 con la internacional)
- RV internacional: 4,07 % (baja desde 5,41 %)
- Bonos EE. UU.: 0,23 % (sube ligeramente)

El posterior inclina las rentabilidades hacia la opinión en proporción a la confianza. Al introducirlas en la MVO, esos valores desplazan los pesos desde la renta variable hacia los bonos respecto a los pesos por capitalización, y lo hacen de forma moderada, evitando las soluciones de esquina extremas que produce la MVO pura (compárese con el ejemplo 1). Conviene recordar que las opiniones siempre se evalúan respecto a lo que el equilibrio ya implica, nunca de forma aislada.

## Errores frecuentes
- La MVO es muy sensible a las rentabilidades esperadas y se la ha llamado "maximizadora de errores": pequeños cambios en las rentabilidades producen grandes cambios en los pesos.
- La MVO sin restricciones suele producir posiciones extremas y concentradas; añade siempre restricciones (solo largos, peso máximo, límites de rotación).
- Black-Litterman exige que el analista especifique su confianza en las opiniones (Omega), que es en sí misma incierta.
- Las carteras de paridad de riesgo necesitan apalancamiento para lograr rentabilidades similares a la renta variable, lo que introduce costes de financiación y riesgo de apalancamiento.
- Ignorar los costes de implementación: comisiones, horquillas y impuestos pueden erosionar de forma significativa la rentabilidad teórica óptima.
- Ignorar las restricciones de liquidez: algunas clases de activo (capital privado, inmobiliario) no se pueden rebalancear con rapidez.
- Las trayectorias de transición suponen un inversor genérico; cada caso concreto puede necesitar ajustes.
- Confiar en exceso en matrices de covarianzas históricas que quizá no reflejen las relaciones futuras.

## Referencias cruzadas
Estas skills pertenecen al catálogo original (plugin *wealth-management*) y **no forman parte de esta biblioteca**: **historical-risk** (volatilidad y correlaciones para la MVO), **forward-risk** (previsiones de rentabilidad y análisis de escenarios), **bet-sizing** (tamaño de posición dentro de cada clase de activo), **quantitative-valuation** (señales de valoración para la TAA), **retirement-decumulation** (trayectorias en la fase de retirada y riesgo de secuencia de rentabilidades) y **factor-investing** (dimensionar inclinaciones por factores como desviaciones deliberadas y asumibles de la cartera de política).

Dentro de esta biblioteca, las skills relacionadas son **diversification** (los principios de diversificación sostienen todos los marcos de asignación) y **rebalancing** (mantener los objetivos de asignación en el tiempo).

## Ejecutar el script

```bash
uv run scripts/asset_allocation.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/asset_allocation.py --verify   # comprueba la demo contra los ejemplos (sale con 1 si no coincide)
python3 scripts/asset_allocation.py           # alternativa (requiere: pip install numpy scipy)
```

La demo imprime los cálculos de arriba y sus valores coinciden con los ejemplos resueltos. Usa `--help` para ver las clases y funciones disponibles. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta al lanzar el archivo directamente.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.