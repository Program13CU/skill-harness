---
name: currencies-and-fx
description: "Analiza el mercado de divisas, la mecánica del tipo de cambio y la gestión del riesgo cambiario en carteras internacionales. Úsala cuando pregunten por tipos de cambio, cobertura de divisas, paridad de tipos de interés, carry trade, primas a plazo, tipos cruzados o programas de cobertura de divisa. También cuando mencionen 'dólar fuerte', 'euro débil', 'cubrir acciones extranjeras', 'paridad de poder adquisitivo', 'riesgo cambiario en mi cartera', 'EUR/USD', 'carry trade del yen' o pregunten si conviene cubrir inversiones internacionales."
---

# Divisas y tipo de cambio

## Conceptos fundamentales

### Tipo de cambio al contado (spot)
El precio de una divisa expresado en otra para entrega inmediata (liquidación T+2). Convención de cotización: EUR/USD = 1,10 significa que 1 euro cuesta 1,10 dólares. Algunos pares se cotizan como unidades de divisa extranjera por dólar (USD/JPY = 150), mientras que otros se cotizan como dólares por unidad extranjera (EUR/USD = 1,10; GBP/USD = 1,27).

### Tipo de cambio a plazo (forward)
El tipo de cambio acordado para una operación futura, determinado por el diferencial de tipos de interés entre las dos divisas. Los tipos a plazo **no** son previsiones del tipo al contado futuro: son precios fijados por arbitraje que reflejan el coste de financiación.

### Paridad cubierta de tipos de interés (CIP)
Condición de arbitraje que debe cumplirse (y que, empíricamente, se cumple de cerca):

F/S = (1 + r_d) / (1 + r_f)

donde F = tipo a plazo, S = tipo al contado, r_d = tipo de interés nacional y r_f = tipo de interés extranjero (para el mismo periodo). Si la CIP se incumpliera, sería posible un arbitraje sin riesgo: endeudarse en una divisa, convertir, invertir y fijar la rentabilidad con un forward.

### Paridad no cubierta de tipos de interés (UIP)
Condición teórica (no impuesta por arbitraje):

E(S_t) / S_0 = (1 + r_d) / (1 + r_f)

La UIP predice que el tipo al contado futuro esperado se ajusta para compensar los diferenciales de tipos. Empíricamente es débil: las divisas con tipos altos tienden a apreciarse en lugar de depreciarse como predice la UIP, y por eso los carry trades pueden ser rentables.

### Prima o descuento a plazo
Prima a plazo = (F − S) / S = (r_d − r_f) / (1 + r_f)

Si el tipo nacional supera al extranjero, el tipo a plazo cotiza con prima respecto al contado (la divisa extranjera es más cara a plazo). Si el tipo nacional es menor, el plazo cotiza con descuento.

### Carry trade
Endeudarse en una divisa de tipo bajo e invertir en una de tipo alto, aprovechando el diferencial. Es rentable cuando falla la UIP (es decir, cuando la divisa de tipo alto no se deprecia lo suficiente para compensar el diferencial). Los carry trades rinden positivamente de media, pero con riesgo de cola importante: las deshacer súbitas en episodios de aversión al riesgo provocan pérdidas severas (asimetría negativa, colas gruesas).

### Tipo cruzado
Deducir el tipo de cambio entre dos divisas usando sus cotizaciones frente a una tercera común:

EUR/GBP = (EUR/USD) / (GBP/USD)

Por ejemplo, si EUR/USD = 1,10 y GBP/USD = 1,27, entonces EUR/GBP = 1,10 / 1,27 = 0,8661.

### Cobertura de divisa
Usar contratos a plazo para eliminar el riesgo cambiario en inversiones internacionales. Un inversor en dólares con activos en euros puede vender euros a plazo para fijar el tipo de conversión. El coste de la cobertura equivale al diferencial de tipos entre ambas divisas (según la CIP). Cuando el tipo nacional supera al extranjero, cubrir genera rentabilidad positiva; cuando es menor, cubrir tiene un coste.

### Tipo de cambio real
Ajusta el tipo nominal por los niveles de precios relativos:

Tipo real = Tipo nominal × (Nivel de precios extranjero / Nivel de precios nacional)

Los cambios del tipo real reflejan cambios de competitividad. Si el tipo real se aprecia, los bienes nacionales se encarecen frente a los extranjeros.

### Paridad de poder adquisitivo (PPA)
El ancla de largo plazo de los tipos de cambio. La PPA sostiene que los tipos deben ajustarse para que bienes idénticos cuesten lo mismo en distintos países. Empíricamente se cumple mal a corto plazo, pero es una guía razonable de valor razonable a lo largo de décadas. Las desviaciones de la PPA pueden persistir años.

### Gestión de cobertura de cartera (currency overlay)
Programa sistemático de cobertura para carteras internacionales, gestionado al margen de la asignación de activos. Los gestores de overlay aplican ratios de cobertura (por ejemplo, cubrir el 50 % de la exposición extranjera) y pueden hacer ajustes tácticos según valoración, carry y momento.

## Fórmulas clave

| Fórmula | Expresión | Uso |
|---|---|---|
| Forward por CIP | F = S × (1+r_d)/(1+r_f) | Tipo a plazo fijado por arbitraje |
| Contado esperado por UIP | E(S_t) = S_0 × (1+r_d)/(1+r_f) | Tipo futuro teórico |
| Prima a plazo | (F−S)/S = (r_d−r_f)/(1+r_f) | Diferencial plazo vs contado |
| Tipo cruzado | A/B = (A/C) / (B/C) | Deducir desde una divisa común |
| Tipo de cambio real | q = e × (P*/P) | Medida de competitividad |
| Coste de cobertura | ≈ r_d − r_f (anualizado) | Coste de cubrir la exposición |

## Ejemplos resueltos

### Ejemplo 1: cálculo del tipo a plazo
**Datos:** USD/JPY al contado = 150; tipo a 1 año en EE. UU. = 5 %; tipo a 1 año en Japón = 0,5 %.
**Calcular:** el tipo a plazo a 1 año.
**Solución:**
```
F = S × (1 + r_JPY) / (1 + r_USD)
F = 150 × (1 + 0,005) / (1 + 0,05)
F = 150 × 1,005 / 1,05
F = 150 × 0,95714 = 143,57
```

El tipo a plazo es 143,57 JPY/USD. El yen cotiza con prima a plazo (menos yenes por dólar a plazo que al contado) porque los tipos japoneses son más bajos. Un inversor estadounidense que cubra activos en yenes a dólares recibirá ese tipo a plazo favorable, ganando efectivamente el diferencial de tipos.

### Ejemplo 2: coste de cobertura para un inversor en euros
**Datos:** EUR/USD al contado = 1,10; tipo a 1 año en euros = 3 %; tipo a 1 año en dólares = 5 %.
**Calcular:** coste o beneficio anual de cubrir la exposición en dólares a euros.
**Solución:**
```
Tipo a plazo: F = 1,10 × (1,03)/(1,05) = 1,10 × 0,98095 = 1,0790
```

Un inversor en euros que cubra activos en dólares vende dólares a plazo a 1,0790 EUR/USD.
```
Beneficio de la cobertura = (S − F) / S = (1,10 − 1,079) / 1,10 = 1,91 %
```

Como los tipos en euros (3 %) son menores que los tipos en dólares (5 %), el inversor en euros obtiene una rentabilidad positiva de cobertura de aproximadamente el 2 % (el diferencial de tipos). La rentabilidad cubierta de los activos en dólares para un inversor en euros es la rentabilidad en dólares más aproximadamente un 2 % aportado por la cobertura.

## Errores frecuentes
- **Convenciones de cotización**: EUR/USD y USD/JPY usan convenciones opuestas; aclara siempre qué divisa es base y cuál es cotizada.
- **Confundir diferenciales nominales y reales**: la CIP usa tipos nominales; los diferenciales reales afectan al tipo de cambio real de otra forma.
- **Riesgo de desplome del carry trade**: las estrategias de carry tienen asimetría negativa y colas gruesas; el beneficio se acumula despacio y las pérdidas pueden ser súbitas y severas.
- **CIP frente a UIP**: la CIP se cumple por arbitraje; la UIP es una teoría que falla a menudo en los datos. No supongas que el tipo a plazo predice el contado futuro.

## Referencias cruzadas
Estas skills pertenecen al plugin *wealth-management* del catálogo original y **no forman parte de esta biblioteca**:
- **historical-risk**: medición de rentabilidad en carteras multidivisa.
- **equities**: inversión internacional en renta variable y efecto divisa.
- **fixed-income-sovereign**: inversión internacional en bonos y diferenciales de tipos.
- **asset-allocation**: decisiones de cobertura de divisa en el contexto de cartera.

Dentro de esta biblioteca, la skill relacionada es **return-calculations**, que cubre la descomposición de rentabilidades y el efecto divisa en la rentabilidad total.

## Ejecutar el script

```bash
uv run scripts/currencies_and_fx.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/currencies_and_fx.py --verify   # comprueba la demo contra los ejemplos (sale con 1 si no coincide)
python3 scripts/currencies_and_fx.py           # alternativa (solo stdlib, sin instalar nada)
```

La demo imprime los cálculos de arriba y sus valores coinciden con los ejemplos resueltos. Usa `--help` para ver las clases y funciones disponibles. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta al lanzar el archivo directamente.