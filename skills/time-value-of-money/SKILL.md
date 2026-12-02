---
name: time-value-of-money
description: "Calcula valor presente, valor futuro, VAN y TIR de proyectos y préstamos, cuotas de préstamo y tablas de amortización con todas las convenciones de capitalización. Úsala cuando pregunten por descuento de flujos de caja, valoración de una anualidad o perpetuidad, comparar inversiones con distinto calendario, construir una tabla de amortización de hipoteca, evaluar si un proyecto merece la pena u obtener la tasa que iguala los flujos (TIR del proyecto, TIR de un préstamo, rentabilidad de una inversión). También cuando mencionen 'cuánto vale hoy', 'cuánto tendré en 20 años', 'cuota mensual de un préstamo', 'tasa de descuento', 'modelo de Gordon', 'tasa anual efectiva', 'capitalización continua' o pregunten cómo comparar un pago único con una corriente de pagos. Para rentabilidad ponderada por dinero de una cartera (IRR sobre aportaciones y retiradas de un inversor), usa return-calculations."
---

# Valor del dinero en el tiempo

## Conceptos fundamentales

### Valor futuro (VF)
El valor de una suma presente tras generar intereses durante `n` periodos a una tasa `r` por periodo.

$$VF = VP \times (1 + r)^n$$

El valor futuro crece exponencialmente con el tiempo: es la base matemática del interés compuesto.

### Valor presente (VP)
El valor actual de una suma futura, descontada a la tasa `r` durante `n` periodos. Es la operación inversa del valor futuro.

$$VP = \frac{VF}{(1 + r)^n}$$

El valor presente es la piedra angular de toda valoración: un euro hoy vale más que un euro mañana por el coste de oportunidad del capital.

### Convenciones de capitalización
El interés puede capitalizarse con distintas frecuencias. La tasa nominal anual `r_nom` capitalizada `m` veces al año produce rendimientos efectivos distintos.

**Capitalización discreta (m veces al año):**

$$VF = VP \times \left(1 + \frac{r_{nom}}{m}\right)^{m \times t}$$

**Capitalización continua:**

$$VF = VP \times e^{r \times t}$$

**Tasa anual efectiva (TAE):**

$$TAE = \left(1 + \frac{r_{nom}}{m}\right)^m - 1$$

Para capitalización continua: `TAE = e^(r_nom) - 1`

Frecuencias habituales:
| Frecuencia | m |
|---|---|
| Anual | 1 |
| Semestral | 2 |
| Trimestral | 4 |
| Mensual | 12 |
| Diaria | 365 |
| Continua | infinito |

### Anualidad ordinaria
Serie de pagos iguales realizados al **final** de cada periodo durante `n` periodos.

**Valor presente:**

$$VP = PMT \times \frac{1 - (1 + r)^{-n}}{r}$$

**Valor futuro:**

$$VF = PMT \times \frac{(1 + r)^n - 1}{r}$$

### Anualidad anticipada
Serie de pagos iguales realizados al **principio** de cada periodo. Cada flujo está un periodo más cerca que en una anualidad ordinaria, así que los valores se multiplican por `(1 + r)`.

**Valor presente:**

$$VP = PMT \times \frac{1 - (1 + r)^{-n}}{r} \times (1 + r)$$

**Valor futuro:**

$$VF = PMT \times \frac{(1 + r)^n - 1}{r} \times (1 + r)$$

### Anualidad creciente
Serie finita de pagos que crecen a una tasa constante `g` por periodo, con `g != r`.

**Valor presente:**

$$VP = \frac{PMT}{r - g} \times \left[1 - \left(\frac{1 + g}{1 + r}\right)^n\right]$$

Se usa mucho en valoración de acciones (por ejemplo, modelos de descuento de dividendos por etapas) y en proyecciones de salarios y pensiones.

### Perpetuidad
Corriente infinita de pagos iguales.

$$VP = \frac{PMT}{r}$$

### Perpetuidad creciente
Corriente infinita de pagos que crecen a tasa constante `g`, con `g < r` para que converja.

$$VP = \frac{PMT}{r - g}$$

Es el modelo de crecimiento de Gordon aplicado a dividendos.

### Valor actual neto (VAN)
La suma de todos los flujos descontados, incluida la inversión inicial. Un VAN positivo indica creación de valor.

$$VAN = \sum_{t=0}^{T} \frac{CF_t}{(1 + r)^t}$$

Normalmente `CF_0` es una salida negativa (inversión inicial) y los `CF_t` posteriores son entradas.

### Tasa interna de rentabilidad (TIR)
La tasa de descuento `r` que hace que el VAN de todos los flujos sea exactamente cero.

$$0 = \sum_{t=0}^{T} \frac{CF_t}{(1 + r)^t}$$

La TIR se resuelve numéricamente (Newton-Raphson o bisección) porque no existe solución cerrada para corrientes de flujos generales. Para flujos convencionales (un solo cambio de signo) existe una TIR única.

### Amortización
Cada pago de un préstamo amortizable se divide en una parte de interés y otra de principal:

- **Parte de interés:** `Interés_t = Saldo_{t-1} * r`
- **Parte de principal:** `Principal_t = PMT - Interés_t`
- **Saldo restante:** `Saldo_t = Saldo_{t-1} - Principal_t`

Con el tiempo, la parte de interés baja y la de principal sube.

## Fórmulas clave

| Fórmula | Expresión | Uso |
|---|---|---|
| Valor futuro | `VF = VP * (1 + r)^n` | Capitalizar una suma única |
| Valor presente | `VP = VF / (1 + r)^n` | Descontar una suma futura |
| TAE | `(1 + r_nom/m)^m - 1` | Comparar tasas con distinta frecuencia |
| VF continuo | `VF = VP * e^(r*t)` | Capitalización continua |
| VP anualidad ordinaria | `PMT * [1 - (1+r)^(-n)] / r` | Cuotas de préstamo, valoración de arrendamientos |
| VP anualidad anticipada | `PMT * [1 - (1+r)^(-n)] / r * (1+r)` | Alquileres, seguros pagados por adelantado |
| VP anualidad creciente | `PMT/(r-g) * [1 - ((1+g)/(1+r))^n]` | Corrientes salariales, dividendos crecientes |
| VP perpetuidad | `PMT / r` | Acciones preferentes, bonos perpetuos |
| VP perpetuidad creciente | `PMT / (r - g)` | Modelo de crecimiento de Gordon |
| VAN | `sum(CF_t / (1+r)^t)` | Evaluación de proyectos e inversiones |
| TIR | `resolver: sum(CF_t / (1+r)^t) = 0` | Métrica de rentabilidad con flujos irregulares |

## Ejemplos resueltos

### Ejemplo 1: cuota mensual de una hipoteca
**Datos:** hipoteca de 300.000 $ al 6,5 % anual, fija a 30 años, con pagos mensuales (anualidad ordinaria).

**Calcular:** el importe de la cuota mensual.

**Solución:**

Primero convierte la tasa anual a mensual y los años a meses:
```
r_mensual = 0,065 / 12 = 0,00541667
n = 30 * 12 = 360 meses
```

Con la fórmula del valor presente de la anualidad ordinaria, despeja PMT:
```
VP = PMT * [1 - (1 + r)^(-n)] / r

300.000 = PMT * [1 - (1,00541667)^(-360)] / 0,00541667
```

Calcula el factor de anualidad:
```
(1,00541667)^360 = 6,99179
(1,00541667)^(-360) = 0,143010
1 - 0,143010 = 0,856990
0,856990 / 0,00541667 = 158,2108
```

Despeja PMT:
```
PMT = 300.000 / 158,2108 = 1.896,20 $
```

La cuota mensual es **1.896,20 $**.

En 30 años, el total pagado es `360 * 1.896,20 $ = 682.632 $`, así que los intereses totales son `682.632 $ - 300.000 $ = 382.632 $`.

### Ejemplo 2: VAN de un proyecto con flujos irregulares
**Datos:** el proyecto exige una inversión inicial de 50.000 $ y genera estos flujos:
- Año 1: 12.000 $
- Año 2: 15.000 $
- Año 3: 18.000 $
- Año 4: 22.000 $
- Año 5: 25.000 $

La rentabilidad exigida (tasa de descuento) es del 10 %.

**Calcular:** el VAN y si debe aceptarse el proyecto.

**Solución:**

Descuenta cada flujo a valor presente:
```
VP(CF_0) = -50.000 / (1,10)^0 = -50.000,00
VP(CF_1) =  12.000 / (1,10)^1 =  10.909,09
VP(CF_2) =  15.000 / (1,10)^2 =  12.396,69
VP(CF_3) =  18.000 / (1,10)^3 =  13.523,67
VP(CF_4) =  22.000 / (1,10)^4 =  15.026,30
VP(CF_5) =  25.000 / (1,10)^5 =  15.523,03
```

Suma todos los valores presentes:
```
VAN = -50.000,00 + 10.909,09 + 12.396,69 + 13.523,67 + 15.026,30 + 15.523,03
VAN = +17.378,78 $
```

Como el VAN es **positivo (17.378,78 $)**, el proyecto crea valor y debe aceptarse: rinde más que el 10 % exigido.

Para hallar la TIR se resuelve la tasa que hace VAN = 0. Numéricamente, la TIR de esta corriente es aproximadamente **21,2 %** (21,18 %), muy por encima del 10 % exigido.

## Errores frecuentes
- **No coincidir tasa y periodo**: si los pagos son mensuales, la tasa debe ser mensual. Divide la tasa nominal anual entre 12; no tomes la raíz 12 de `(1 + tasa anual)` salvo que estés convirtiendo desde la TAE.
- **Olvidar el convenio de signos en la TIR**: las salidas (inversiones) deben ser negativas y las entradas (retornos) positivas, o al revés, pero de forma consistente. Signos incorrectos producen TIR sin sentido.
- **Confundir tasas nominales y efectivas**: un 12 % nominal capitalizado mensualmente da una TAE del 12,68 %, no del 12 %. Aclara siempre la base de capitalización.
- **Errores de un periodo en anualidades**: la anualidad anticipada adelanta todos los pagos un periodo. Olvidar el factor `(1 + r)` infravalora las corrientes anticipadas.
- **Múltiples TIR con flujos no convencionales**: cuando los flujos cambian de signo más de una vez (por ejemplo, salida inicial, entradas y una gran salida final), la regla de Descartes permite tantas TIR reales positivas como cambios de signo. En esos casos usa el perfil de VAN o la TIR modificada (TIRM).

## Ejecutar el script
`scripts/time_value_of_money.py` implementa todas las fórmulas anteriores como métodos estáticos de una clase `TimeValueOfMoney` (`present_value`, `future_value`, `npv`, `irr`, `annuity_pv`, `annuity_fv`, `growing_annuity_pv`, `perpetuity_pv`, `fisher_rate`, `continuous_compounding`) y una clase `AmortizationSchedule`.

- Ejecutar: `uv run scripts/time_value_of_money.py` (metadatos en línea de PEP 723; solo stdlib, sin dependencias externas), o simplemente `python3 scripts/time_value_of_money.py`.
- La ejecución sin argumentos (o con `--verify`) imprime una demo de todos los métodos **y** comprueba los valores de los ejemplos (cuota del ejemplo 1 = 1.896,20 $; VAN del ejemplo 2 = 17.378,78 $ y TIR = 21,18 %), saliendo con código distinto de cero si algo no coincide.
- `--help` lista los métodos disponibles y el uso como importación.
- Para uso programático, importa en lugar de ejecutar: `from time_value_of_money import TimeValueOfMoney, AmortizationSchedule`, y llama por ejemplo a `TimeValueOfMoney.npv(...)`.

## Referencias cruzadas
- **return-calculations** (en esta biblioteca): el CAGR es un caso particular del crecimiento compuesto, y la rentabilidad ponderada por dinero de una cartera usa el mismo marco VAN = 0.
- **statistics-fundamentals** (plugin *core* del catálogo original, no incluida aquí): la estimación de la tasa de descuento suele apoyarse en regresión (beta del CAPM) y supuestos de distribución.