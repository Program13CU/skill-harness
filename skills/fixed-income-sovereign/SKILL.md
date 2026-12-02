---
name: fixed-income-sovereign
description: "Analiza los valores del Tesoro de Estados Unidos y el riesgo de tipos de interés: valoración de bonos, construcción de la curva de rendimientos, duración, convexidad, TIPS y análisis de tipos forward/spot. Úsala cuando el usuario pregunte por bonos del Tesoro, construcción de la curva de rendimientos, riesgo de tipos de interés, duración, convexidad, TIPS o tasas de inflación de equilibrio. Actívala también cuando el usuario mencione 'T-bills', 'T-notes', 'bond pricing', 'yield to maturity', 'inverted yield curve', 'forward rates', 'spot rates', 'DV01', 'real yields', o pregunte cómo reaccionan los bonos ante los cambios en los tipos de interés."
---

# Renta fija — Soberana

Alcance: valores del Tesoro de EE. UU. y analítica de tipos. El riesgo *de crédito* soberano —deuda de mercados emergentes, análisis de impago, diferenciales de riesgo país— queda fuera del alcance de esta skill.

## Conceptos clave

### Valoración de bonos
El precio de un bono es el valor presente de sus flujos de caja futuros:

P = sum(t=1 to n) [C / (1+y)^t] + F / (1+y)^n

donde C = pago del cupón por periodo, y = rentabilidad hasta el vencimiento por periodo, F = valor nominal, n = número total de periodos. Para bonos con cupón semestral, divide el cupón anual entre 2 y el rendimiento anual entre 2, y duplica el número de años para obtener n.

### Rentabilidad hasta el vencimiento (YTM)
La tasa de descuento y que resuelve la ecuación de valoración del bono: la única tasa que iguala el precio de mercado del bono con el valor presente de todos los flujos de caja futuros. Supone la reinversión de los cupones a la tasa YTM. Es la medida de rendimiento estándar para los bonos.

### Rendimiento corriente
Rendimiento corriente = Cupón anual / Precio. Una medida sencilla de ingresos que ignora las plusvalías y minusvalías y el valor temporal del dinero.

### Curva de rendimientos: tipos spot, tipos forward y curva par
La curva spot proporciona los rendimientos de cupón cero para cada vencimiento. La curva par proporciona los tipos de cupón a los que los bonos se valorarían a la par. Los tipos forward son tipos futuros implícitos derivados de los tipos spot. Las tres curvas contienen información equivalente y pueden derivarse unas de otras.

### Bootstrapping de la curva spot
Extrae los tipos spot (cupón cero) a partir de los rendimientos par empezando por el vencimiento más corto y avanzando hacia fuera. Cada paso utiliza los tipos spot ya derivados para resolver el siguiente tipo spot.

### Tipo forward
El tipo implícito entre dos fechas futuras derivado de los tipos spot:

f(t1,t2) = [(1+s_t2)^t2 / (1+s_t1)^t1]^(1/(t2-t1)) - 1

donde s_t1 y s_t2 son los tipos spot para los vencimientos t1 y t2.

### Duración (Macaulay)
El tiempo medio ponderado hasta recibir los flujos de caja, donde las ponderaciones son el valor presente de cada flujo de caja como proporción del precio del bono:

D_mac = (1/P) × sum(t × CF_t / (1+y)^t)

Se mide en años. Un mayor vencimiento, un cupón más bajo y un rendimiento más bajo aumentan la duración.

### Duración modificada
D_mod = D_mac / (1 + y/m)

donde m = número de periodos de cupón por año. Proporciona el cambio porcentual aproximado del precio ante un cambio de 1 punto porcentual en el rendimiento: dP/P ≈ -D_mod × dy.

### Duración en dólares (DV01)
El cambio en dólares del precio ante un cambio de 1 punto básico en el rendimiento:

DV01 ≈ -D_mod × P × 0.0001

Se utiliza para las coberturas: igualar las exposiciones DV01 para inmunizar una cartera frente a desplazamientos paralelos de los tipos.

### Convexidad
Mide la curvatura de la relación precio-rendimiento (segunda derivada):

C = (1/P) × sum(t(t+1) × CF_t / (1+y)^(t+2))

Para los bonos sin opciones, la convexidad es siempre positiva: la duración por sí sola sobreestima las pérdidas y subestima las ganancias.

### Aproximación del cambio de precio
ΔP/P ≈ -D_mod × Δy + 0.5 × Convexidad × (Δy)2

El término de convexidad es una corrección que cobra importancia ante cambios grandes en el rendimiento.

### TIPS (valores del Tesoro protegidos contra la inflación)
El principal se ajusta con el IPC. El tipo de cupón es fijo, pero se aplica al principal ajustado por inflación. Rendimiento real = rendimiento del TIPS. Inflación de equilibrio = rendimiento del Tesoro nominal - rendimiento real del TIPS. Los TIPS tienen un suelo de deflación que protege el valor nominal al vencimiento.

### Duración por tipo clave
Sensibilidad a puntos concretos de la curva de rendimientos (p. ej., 2 años, 5 años, 10 años, 30 años). Permite analizar desplazamientos no paralelos de la curva de rendimientos, como el empinamiento, el aplanamiento o los movimientos mariposa. La suma de las duraciones por tipo clave es igual a la duración efectiva.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Precio del bono | P = sum C/(1+y)^t + F/(1+y)^n | Precio a partir del rendimiento |
| Rendimiento corriente | Cupón anual / Precio | Medida sencilla de ingresos |
| Tipo forward | f(t1,t2) = [(1+s_t2)^t2 / (1+s_t1)^t1]^(1/(t2-t1)) - 1 | Tipo futuro implícito |
| Duración de Macaulay | (1/P) × sum(t × CF_t / (1+y)^t) | Tiempo medio ponderado hasta los flujos de caja |
| Duración modificada | D_mac / (1 + y/m) | Sensibilidad porcentual del precio al rendimiento |
| DV01 | D_mod × P × 0.0001 | Cambio del precio en dólares por 1 pb |
| Convexidad | (1/P) × sum(t(t+1) × CF_t / (1+y)^(t+2)) | Curvatura de la curva precio-rendimiento |
| Cambio de precio | ΔP/P ≈ -D_mod×Δy + 0.5×Convexidad×(Δy)2 | Estima el impacto en el precio de un movimiento de tipos |

## Ejemplos resueltos

### Ejemplo 1: Valorar un bono a 5 años con cupón semestral del 4% a una YTM del 5%
**Datos:** Nominal = $1,000, cupón = 4% (semestral), YTM = 5%, vencimiento = 5 años
**Calcular:** Precio del bono
**Solución:**
Cupón semestral = $1,000 × 4% / 2 = $20
Rendimiento semestral = 5% / 2 = 2.5%
Número de periodos = 5 × 2 = 10
P = $20 × [(1 - (1.025)^(-10)) / 0.025] + $1,000 / (1.025)^10
P = $20 × 8.7521 + $1,000 × 0.7812
P = $175.04 + $781.20 = $956.24

El bono cotiza con descuento ($956.24 < $1,000) porque el tipo de cupón (4%) está por debajo del rendimiento de mercado (5%).

### Ejemplo 2: Duración modificada y estimación del cambio de precio
**Datos:** Un bono con duración de Macaulay = 4.5 años, YTM = 5% (semestral), precio = $956.24, convexidad = 22.5
**Calcular:** Cambio de precio estimado para una subida de tipos de +50 pb
**Solución:**
D_mod = 4.5 / (1 + 0.05/2) = 4.5 / 1.025 = 4.39 años
ΔP/P ≈ -4.39 × 0.005 + 0.5 × 22.5 × (0.005)2
ΔP/P ≈ -0.02195 + 0.000281 = -0.02167 = -2.167%
ΔP ≈ -2.167% × $956.24 = -$20.72
Precio nuevo ≈ $956.24 - $20.72 = $935.52

La duración por sí sola estimaría -2.195%; la corrección por convexidad reduce la pérdida estimada en unos 3 pb.

## Errores frecuentes
- Confundir la duración de Macaulay con la duración modificada: la de Macaulay se expresa en años y la modificada da la sensibilidad del precio
- Ignorar la convexidad ante cambios grandes en el rendimiento: la duración por sí sola sobreestima las pérdidas y subestima las ganancias
- Convenciones de recuento de días (30/360 frente a actual/actual): los Treasuries usan actual/actual y los corporativos, 30/360
- Precio limpio frente a precio sucio (intereses devengados): los precios cotizados excluyen los intereses devengados, pero la liquidación exige pagarlos

## Referencias cruzadas
- **Valor del dinero en el tiempo** (plugin core): fundamentos de descuento y valor presente
- **Renta fija corporativa** (plugin wealth-management): diferenciales de crédito sobre la curva soberana
- **Renta fija municipal** (plugin fixed-income-municipal del catálogo original, no incluida en esta biblioteca): ratios de rendimiento entre bonos municipales y Treasuries
- **Asignación de activos** (plugin wealth-management): los bonos como clase de activo en la construcción de carteras

## Ejecución del script

```bash
uv run scripts/fixed_income_sovereign.py            # ejecuta la demo (usa dependencias en línea PEP 723)
uv run scripts/fixed_income_sovereign.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (exit 1 si no coinciden)
python3 scripts/fixed_income_sovereign.py            # alternativa (requiere: pip install numpy scipy)
```

La demo imprime los cálculos cubiertos más arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para obtener una lista de las clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python fixed_income_sovereign.py`.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
