---
name: fixed-income-corporate
description: "Analiza bonos corporativos e instrumentos de crédito, incluida la deuda con grado de inversión y la de alto rendimiento. Úsala cuando el usuario pregunte por bonos corporativos, diferenciales de crédito (OAS, Z-spread, G-spread), calificaciones crediticias, probabilidades de impago, bonos rescatables o crédito privado. Actívala también cuando se mencionen 'junk bonds', 'fallen angel', 'yield-to-worst', 'covenant analysis', 'CDS spreads', 'recovery rates', 'direct lending', 'mezzanine debt', 'BBB downgrade risk', o cuando pregunten cómo evaluar el riesgo de crédito corporativo."
---

# Renta fija — Corporativa

## Conceptos fundamentales

### Diferenciales de crédito
Compensación por el riesgo de impago, el riesgo de liquidez y el riesgo de degradación por encima del tipo libre de riesgo. Existen varias medidas de diferencial, de precisión creciente:

**G-spread (diferencial frente al Tesoro):** rentabilidad del bono menos la rentabilidad del Tesoro interpolada del mismo vencimiento. Es sencillo, pero presupone una estructura temporal plana entre los vencimientos de referencia.

**Z-spread (diferencial de volatilidad cero):** el diferencial constante que se añade a cada punto de la curva de tipos al contado libre de riesgo, de modo que la suma de los flujos de caja descontados iguala el precio de mercado del bono. Es superior al G-spread porque tiene en cuenta la forma completa de la estructura temporal.

**OAS (diferencial ajustado por opciones):** para bonos con opciones implícitas, OAS = Z-spread menos el valor de la opción implícita. La OAS representa la compensación crediticia "verdadera" una vez eliminado el componente de opción. Requiere un modelo de tipos de interés para su cálculo.

### Calificaciones crediticias
AAA/AA/A/BBB son grado de inversión. BB/B/CCC/CC/C/D son alto rendimiento (grado especulativo). La frontera BBB/BB es el umbral más determinante: muchos mandatos institucionales prohíben las posiciones por debajo del grado de inversión. Una degradación que cruza esta frontera ("fallen angel", ángel caído) obliga a vender a los inversores sujetos a restricciones.

### Matriz de migración
Una matriz de transición muestra la probabilidad de pasar de una calificación a otra en un horizonte de 1 año. Un emisor con calificación BBB tiene aproximadamente un 85-90 % de probabilidad de seguir siendo BBB, un 4-5 % de probabilidad de mejora, un 4-5 % de probabilidad de degradación y una pequeña probabilidad (~0,2 %) de impago. Las agencias de calificación publican matrices de migración anualmente.

### Probabilidad de impago, pérdida en caso de impago y tasa de recuperación
- PD = Probability of Default (probabilidad de impago) en un horizonte dado
- LGD = Loss Given Default (pérdida en caso de impago; porcentaje de la exposición que se pierde)
- Tasa de recuperación (RR) = 1 - LGD
- Pérdida esperada: EL = PD × LGD × EAD (Exposure at Default, exposición en el momento del impago)

Las tasas de recuperación varían según la prelación: deuda sénior garantizada (60-65 %), sénior no garantizada (40-50 %), subordinada (20-30 %).

### Bonos rescatables
El emisor puede reembolsar el bono anticipadamente. Los calendarios de rescate especifican precios y fechas. La rentabilidad al rescate (YTC) se calcula utilizando la fecha de rescate y el precio de rescate. La rentabilidad al peor escenario (YTW) es el mínimo entre la YTM y todas las YTC posibles. Para los bonos rescatables, la OAS es la medida de diferencial apropiada (no el G-spread ni el Z-spread).

### Cláusulas (covenants)
**Cláusulas de mantenimiento (maintenance covenants):** se comprueban periódicamente (p. ej., cada trimestre). El emisor debe mantener los ratios financieros en todo momento. Son habituales en los préstamos bancarios.

**Cláusulas de incurrencia (incurrence covenants):** se comprueban solo cuando el emisor realiza una acción concreta (p. ej., emitir nueva deuda). Son habituales en los contratos de emisión de bonos (bond indentures). Entre las cláusulas clave figuran el ratio de apalancamiento (Deuda/EBITDA), la cobertura de intereses (EBITDA/Intereses) y los pagos restringidos.

### Crédito privado
Concesión directa de préstamos por prestamistas no bancarios a empresas de mediana capitalización. Ofrece una prima de iliquidez de 150-400 pb sobre préstamos sindicados comparables. Normalmente incluye una protección mediante cláusulas más sólida que las operaciones de los mercados públicos. Las valoraciones se basan en precios de referencia (marks) trimestrales, lo que suaviza la volatilidad declarada.

### CDS (Credit Default Swaps, permutas de incumplimiento crediticio)
Un derivado en el que el comprador de protección paga un diferencial periódico y recibe un pago cuando se produce un evento de crédito. Los diferenciales de los CDS pueden utilizarse para derivar probabilidades de impago implícitas de mercado. Los diferenciales de los CDS suelen reaccionar más que los diferenciales de los bonos ante un deterioro crediticio.

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|-------------|
| G-spread | Rentabilidad del bono - Rentabilidad del Tesoro interpolada | Medida de diferencial sencilla |
| Z-spread | Diferencial constante s: P = suma CF_t / (1+s_t+s)^t | Diferencial de la curva completa |
| OAS | Z-spread - Coste de la opción | Diferencial para bonos rescatables |
| Pérdida esperada | EL = PD × LGD × EAD | Estimación de la pérdida crediticia |
| Tasa de recuperación | RR = 1 - LGD | Recuperación en caso de impago |
| Rentabilidad al peor escenario | min(YTM, YTC_1, YTC_2, ...) | Medida de rentabilidad conservadora |

## Ejemplos resueltos

### Ejemplo 1: Comparar el Z-spread con el G-spread
**Datos:** un bono corporativo a 7 años ofrece una rentabilidad del 5,8 %. La rentabilidad del Tesoro interpolada a 7 años es del 4,5 %. El Z-spread (calculado con la curva al contado completa) es de 118 pb.
**Calcula:** el G-spread y compáralo con el Z-spread
**Solución:**
G-spread = 5,8 % - 4,5 % = 1,30 % = 130 pb
Z-spread = 118 pb
El G-spread (130 pb) supera al Z-spread (118 pb) en 12 pb. Esta diferencia surge porque el G-spread utiliza un único punto de referencia interpolado, mientras que el Z-spread tiene en cuenta correctamente la forma de toda la curva de rentabilidades. En un entorno de curva pronunciada, el G-spread tiende a sobreestimar el diferencial verdadero.

### Ejemplo 2: Cálculo de la pérdida esperada
**Datos:** PD = 2 % (anual), LGD = 60 %, EAD = 1.000.000 $
**Calcula:** la pérdida anual esperada
**Solución:**
EL = PD × LGD × EAD
EL = 0,02 × 0,60 × 1.000.000 $
EL = 12.000 $

La pérdida crediticia anual esperada es de 12.000 $, es decir, el 1,2 % de la exposición. Representa el coste actuarial del riesgo de crédito: el diferencial debe cubrir al menos esta pérdida esperada, con una compensación adicional por las pérdidas inesperadas y por la aversión al riesgo.

## Errores frecuentes
- Utilizar el G-spread para bonos rescatables: usa en su lugar la OAS, que elimina el componente de opción
- Ignorar la prima de liquidez en el análisis del diferencial: parte del diferencial compensa la falta de liquidez, no solo el riesgo de impago
- El desfase de las agencias de calificación frente a la calidad crediticia implícita de mercado: los diferenciales de los CDS suelen moverse antes que las acciones de calificación
- Suponer que las tasas de recuperación son constantes: varían notablemente según la prelación y el ciclo económico (son más bajas en las recesiones)

## Referencias cruzadas
- **fixed-income-sovereign** (plugin fixed-income-sovereign del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): la curva del Tesoro utilizada como referencia libre de riesgo
- **fixed-income-structured** (plugin fixed-income-structured del catálogo original, no incluida en esta biblioteca; originalmente en el plugin wealth-management): los CLO y los productos de crédito estructurado
- **Inversiones alternativas** (alternatives, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): el crédito privado como inversión alternativa
- **Asignación de activos** (asset-allocation, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): la asignación de crédito en carteras multiactivo

## Ejecución del script

```bash
uv run scripts/fixed_income_corporate.py            # ejecuta la demo (usa dependencias en línea PEP 723)
uv run scripts/fixed_income_corporate.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/fixed_income_corporate.py            # alternativa (requiere: pip install numpy scipy)
```

La demo imprime los cálculos cubiertos más arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para obtener una lista de las clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python fixed_income_corporate.py`.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
