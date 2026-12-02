---
name: commodities
description: "Analiza los mercados de materias primas, incluida la dinámica de la curva de futuros, el roll yield y los fundamentos de oferta y demanda. Úsala cuando pregunten por inversión en materias primas, ETF de materias primas, contango, backwardation, roll yield, índices de materias primas (GSCI, BCOM) o las materias primas como cobertura frente a la inflación. También cuando mencionen 'oil prices', 'gold as a safe haven', 'agricultural futures', 'convenience yield', 'storage costs', 'natural gas', 'copper demand' o pregunten por qué la rentabilidad de un ETF de materias primas difiere de la variación del precio al contado."
---

# Materias primas

## Conceptos fundamentales

### Precio al contado frente a precio de futuros
El precio de futuros se relaciona con el precio al contado a través del modelo de coste de acarreo (cost-of-carry):

F = S × e^((r + u - y) × t)

donde S = precio al contado, r = tipo libre de riesgo, u = coste de almacenamiento, y = rendimiento de conveniencia (convenience yield), t = tiempo hasta el vencimiento. El rendimiento de conveniencia representa el beneficio de mantener la materia prima física (por ejemplo, evitar paradas de producción).

### Contango
Cuando F > S, la curva de futuros tiene pendiente positiva. Los costes de almacenamiento y de financiación superan el rendimiento de conveniencia. El contango genera un roll yield negativo porque los inversores deben vender contratos que vencen más baratos y comprar contratos posteriores más caros. El contango es habitual en mercados bien abastecidos y en materias primas almacenables como el petróleo y el gas natural.

### Backwardation
Cuando F < S, la curva de futuros tiene pendiente negativa. El rendimiento de conveniencia supera los costes de almacenamiento y de financiación, a menudo debido a la escasez de oferta a corto plazo. La backwardation genera un roll yield positivo porque los inversores venden contratos que vencen caros y compran contratos posteriores más baratos. La backwardation es habitual en entornos de oferta ajustada.

### Fuentes de rentabilidad de las materias primas
La rentabilidad total de las materias primas tiene tres componentes:

1. **Rentabilidad al contado (spot return):** variación del precio al contado de la materia prima
2. **Roll yield:** ganancia o pérdida al renovar los futuros que vencen al siguiente contrato
3. **Rentabilidad del colateral (collateral yield):** intereses devengados por el margen/colateral depositado para mantener las posiciones de futuros

Rentabilidad total = Rentabilidad al contado + Roll yield + Rentabilidad del colateral

### Roll yield
Ganancia o pérdida que se realiza cuando un contrato de futuros que vence se sustituye por otro con vencimiento más lejano. En contango (curva ascendente), el roll yield es negativo. En backwardation (curva descendente), el roll yield es positivo. El roll yield puede ser un lastre o un impulso significativo para la rentabilidad total: en contango profundo, el roll yield puede eliminar e incluso superar las ganancias del precio al contado.

### Sectores de las materias primas
- **Energía:** petróleo crudo, gas natural, gasolina, gasóleo de calefacción — el sector más grande por valor de producción
- **Metales preciosos:** oro, plata, platino, paladio — refugio seguro y usos industriales
- **Metales industriales:** cobre, aluminio, zinc, níquel — ligados a la actividad económica mundial
- **Agricultura:** maíz, trigo, soja, café, azúcar, algodón — dependientes del clima y de la cosecha
- **Ganado:** ganado bovino vivo, cerdos magros — impulsados por la demanda

### Índices de materias primas
- **S&P GSCI:** ponderado por producción, muy inclinado hacia la energía (~60% o más a fecha de 2024-2025; las ponderaciones se rebalancean anualmente, así que conviene comprobar la composición actual). Representa la producción mundial de materias primas.
- **Bloomberg Commodity Index (BCOM):** diversificado, con límites por sector (33%) y límites por materia prima individual (15%). Exposición más equilibrada.
- La construcción del índice afecta significativamente a la rentabilidad: los índices con mucho peso del sector energético se comportan de forma muy distinta a los índices diversificados.

### Propiedades como cobertura frente a la inflación
Las materias primas tienden a correlacionarse positivamente con la inflación inesperada, lo que las convierte en una posible cobertura. El mecanismo es directo: la subida de los precios de las materias primas es un componente de la inflación. Sin embargo, la cobertura es imperfecta y funciona mejor frente a una inflación impulsada por la oferta que frente a una inflación impulsada por la demanda o de origen monetario.

### Estacionalidad
Las materias primas agrícolas muestran patrones ligados a la cosecha (la oferta aumenta en la cosecha y deprime los precios). La energía muestra patrones de demanda de calefacción/refrigeración (el gas natural alcanza su máximo en invierno y la gasolina en la temporada de conducción de verano). La estacionalidad es bien conocida y está parcialmente descontada en los precios, pero los patrones estacionales aún pueden afectar a la forma de la curva de futuros.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Coste de acarreo | F = S × e^((r+u-y)×t) | Precio teórico de los futuros |
| Roll yield (aprox.) | (F_near - F_far) / F_near | Rentabilidad por la renovación de contratos |
| Rentabilidad total | Rentabilidad al contado + Roll yield + Rentabilidad del colateral | Rentabilidad completa de la materia prima |
| Roll yield anualizado | ((F_near/F_far)^(365/days_between) - 1) | Impacto anualizado de la renovación |
| Rendimiento de conveniencia | y = r + u - (1/t) × ln(F/S) | Rendimiento de conveniencia implícito |

## Ejemplos resueltos

### Ejemplo 1: Roll yield en contango
**Datos:** futuro de petróleo crudo del primer mes a $50, del mes siguiente a $52 (contango), periodo de renovación de 1 mes
**Calcula:** el roll yield anualizado
**Solución:**
Roll yield mensual = (F_near - F_far) / F_near = ($50 - $52) / $50 = -4.0%
Se trata de una pérdida mensual del 4.0%.
Roll yield anualizado ≈ -4.0% × 12 = -48% (anualización simple)
Compuesto a lo largo de 12 renovaciones mensuales: (50/52)^12 - 1 = (0.9615)^12 - 1 = -37.5%
Usando la fórmula de cómputo de días anterior con una renovación de 30 días: (50/52)^(365/30) - 1 = -37.9%

Esto ilustra cómo un contango severo puede generar un lastre enorme por roll yield. En la práctica, el contango entre el primer y el segundo mes rara vez es tan pronunciado, pero el ejemplo muestra por qué la forma de la curva importa enormemente para los inversores en materias primas.

### Ejemplo 2: Descomposición de la rentabilidad total de un ETF de materias primas
**Datos:** a lo largo de un año, el petróleo crudo al contado sube de $70 a $77 (+10%). Roll yield = -6%. Rentabilidad del colateral (tipo de las letras del Tesoro) = 5%.
**Calcula:** la rentabilidad total de un ETF de materias primas basado en futuros
**Solución:**
Rentabilidad total = Rentabilidad al contado + Roll yield + Rentabilidad del colateral
Rentabilidad total = 10% + (-6%) + 5% = 9%

A pesar de una subida del 10% en el precio al contado, el inversor basado en futuros solo ganó un 9% debido al lastre del 6% del roll yield, compensado parcialmente por un 5% de rentabilidad del colateral. Un tenedor físico (sin coste de renovación y sin rentabilidad del colateral) habría ganado un 10%.

## Errores comunes
- Confundir la rentabilidad al contado con la rentabilidad basada en futuros — la mayoría de los inversores acceden a las materias primas a través de futuros, donde el roll yield importa
- Ignorar el lastre del roll yield en mercados en contango — el contango puede erosionar sustancialmente la rentabilidad con el tiempo
- Los ETF de materias primas siguen futuros, no precios al contado — la rentabilidad de un ETF puede divergir significativamente de los movimientos del precio al contado
- Los costes de almacenamiento importan a los inversores físicos, pero no a los financieros — los inversores financieros se enfrentan al roll yield, no a los costes de almacenamiento

## Referencias cruzadas
- **historical-risk** (plugin historical-risk del catálogo original, no incluida en esta biblioteca): fundamentos de medición de rentabilidad y riesgo
- **real-assets** (plugin real-assets del catálogo original, no incluida en esta biblioteca): propiedad física y coleccionable de materias primas (lingotes, tierras de cultivo, tierras forestales). División del trabajo: esta skill se ocupa del oro al que se accede mediante futuros y de la cuestión de la asignación del oro como refugio seguro; real-assets se ocupa de la propiedad física/coleccionable del oro y de su almacenamiento
- **Divisas y tipo de cambio** (currencies-and-fx, en esta biblioteca): relaciones entre las materias primas y las divisas
- **Asignación de activos** (asset-allocation, en esta biblioteca): las materias primas como diversificador de cartera

## Ejecutar el script

```bash
uv run scripts/commodities.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/commodities.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/commodities.py            # alternativa (requiere: pip install numpy)
```

La demo imprime los cálculos cubiertos arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para ver la lista de clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python commodities.py`.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
