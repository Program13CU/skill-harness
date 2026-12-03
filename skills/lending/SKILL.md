---
name: lending
description: "Analiza productos de préstamo, incluidas hipotecas, HELOC y préstamos personales, con herramientas de amortización y comparación. Úsala cuando pregunten por comparación de hipotecas, tipos fijos frente a ARM, cualificación de préstamos, cuadros de amortización, pagos extra o compra de puntos. Actívala también cuando mencionen 'monthly payment calculation', '15-year vs 30-year mortgage', 'PMI', 'APR vs interest rate', 'HELOC', 'home equity', 'should I buy down the rate', 'biweekly payments', o pregunten cuánta casa pueden permitirse."
---

# Análisis de préstamos

## Conceptos fundamentales

### Hipoteca de tipo fijo
El tipo de interés y la cuota mensual permanecen constantes durante toda la vida del préstamo:

- **Ventajas:** cuotas predecibles, protección frente a subidas de tipos, presupuestación más sencilla
- **Inconvenientes:** tipo inicial más alto que una ARM, sin beneficio si los tipos bajan (hay que refinanciar)
- Plazos más habituales: fijo a 30 años y a 15 años

### Hipoteca de tipo variable (ARM)
El tipo es fijo durante un periodo inicial y después se ajusta periódicamente en función de un índice más un margen:

- **Notación:** ARM 5/1 = fija durante 5 años y con ajuste anual a partir de entonces; 7/1 y 10/1 de forma similar
- **Tipo totalmente indexado:** índice (por ejemplo, SOFR, Treasury a 1 año) + margen (por ejemplo, 2,75 %)
- **Los topes de tipo** protegen frente a ajustes extremos:
  - Tope del primer ajuste (por ejemplo, 2 %): ajuste máximo la primera vez
  - Tope periódico (por ejemplo, 2 %): variación máxima por cada periodo de ajuste
  - Tope de por vida (por ejemplo, 5 %): incremento total máximo sobre el tipo inicial
- **Cuándo puede ser apropiada una ARM:** si se planea vender o refinanciar antes de que acabe el periodo fijo, si se espera que los tipos bajen o si se está cómodo con la variabilidad del tipo

### Cálculo de la cuota mensual
La fórmula estándar de amortización para un préstamo a tipo fijo:

- PMT = P × [r(1+r)^n] / [(1+r)^n - 1]
- Donde: P = principal (importe del préstamo), r = tipo de interés mensual (tipo anual / 12), n = número total de pagos (plazo en meses)
- Cada cuota se divide en una parte de intereses (decreciente) y otra de principal (creciente):
  - Parte de intereses: saldo pendiente × tipo mensual
  - Parte de principal: PMT - parte de intereses

### Total de intereses pagados
- Total de intereses = (n × PMT) - P
- Para un préstamo de 400.000 $ a 30 años al 6,5 %: PMT = 2.528 $, total de pagos = 910.178 $, total de intereses = 510.178 $

### Pagos extra
Los pagos adicionales de principal reducen el saldo pendiente, acortan el plazo del préstamo y reducen el total de intereses:

- Cada dólar extra se destina íntegramente a reducir principal
- El impacto se acumula: los pagos extra más tempranos ahorran más intereses que los tardíos
- Métodos: pago único, pago extra mensual fijo, pagos quincenales (26 medias cuotas = 13 cuotas completas al año)

### Puntos hipotecarios
Intereses pagados por adelantado que reducen el tipo de interés del préstamo:

- **1 punto = 1 % del importe del préstamo** (por ejemplo, 1 punto sobre 400.000 $ = 4.000 $)
- Normalmente reduce el tipo aproximadamente 0,25 % (varía según el prestamista y el mercado)
- **Cálculo del punto de equilibrio:** coste de los puntos / ahorro mensual = meses para recuperarlo
- Los puntos tienen sentido cuando: se planea mantener el préstamo más allá del punto de equilibrio o se desglosan las deducciones (los puntos pueden ser deducibles fiscalmente en el año de la compra)

### APR frente a tipo de interés
- **Tipo de interés:** el coste de tomar prestado el principal, expresado en términos anuales
- **APR (tasa anual equivalente):** incluye el tipo de interés más determinadas comisiones y costes (comisiones de apertura, puntos, PMI), anualizados a lo largo del plazo del préstamo
- **APR > tipo de interés** (siempre, cuando hay comisiones)
- La APR es la mejor métrica para comparar ofertas de préstamo con estructuras de comisiones distintas

### HELOC (línea de crédito con garantía hipotecaria)
Una línea de crédito revolvente garantizada por el patrimonio neto de la vivienda:

- **CLTV combinado (combined LTV):** (saldo de la primera hipoteca + límite del HELOC) / valor de la vivienda
  - La mayoría de los prestamistas exigen CLTV ≤ 80-90 %
- **Periodo de disposición** (normalmente 10 años): se dispone y se devuelve el dinero con flexibilidad, a menudo con pagos solo de intereses
- **Periodo de amortización** (normalmente 20 años): no se permiten nuevas disposiciones y los pagos son totalmente amortizables
- **Tipo variable:** normalmente tipo preferencial (prime) + margen; el tipo fluctúa con el mercado
- **Casos de uso:** reformas del hogar, consolidación de deudas, reserva de emergencia (pero no como fondo de emergencia principal)
- **Riesgo:** la vivienda es la garantía; el impago conlleva la ejecución hipotecaria

### Criterios de cualificación del préstamo
- **Puntuación FICO:** 620+ para convencional, 580+ para FHA, 700+ para los mejores tipos
- **DTI:** front-end ≤ 28 %, back-end ≤ 36-43 % (varía según el programa)
- **LTV (loan-to-value, relación préstamo-valor):** importe del préstamo / valor de la propiedad; un LTV más bajo = menos riesgo = mejores condiciones
- **Reservas:** meses de cuotas mantenidos en activos líquidos después del cierre (2-6 meses es lo habitual)
- **Empleo/ingresos:** historial de ingresos estable, normalmente con 2 años de documentación

### PMI (seguro hipotecario privado)
Obligatorio cuando el LTV de un préstamo convencional supera el 80 %:

- **Coste:** 0,5-1,5 % del importe del préstamo al año, añadido a la cuota mensual
- **Eliminación:** automática al 78 % de LTV (según la amortización original), solicitable al 80 % de LTV
- **Estrategias para evitarlo:** entrada del 20 %, préstamo piggyback (80/10/10), PMI pagado por el prestamista (tipo más alto), préstamo VA (sin PMI)
- El PMI beneficia al prestamista, no al prestatario: es un coste puro para el prestatario

### Comparación entre 15 años y 30 años
- **15 años:** cuota mensual más alta, tipo de interés más bajo (normalmente 0,5-0,75 % menos), muchísimos menos intereses totales, genera patrimonio más rápido
- **30 años:** cuota obligatoria más baja, más flexibilidad, mayor coste total de intereses
- **Enfoque híbrido:** contratar a 30 años por flexibilidad y hacer pagos extra como si fuera a 15 años

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|-------------|
| Cuota mensual | PMT = P × [r(1+r)^n] / [(1+r)^n - 1] | Cuota de un préstamo a tipo fijo |
| Total de intereses | n × PMT - P | Coste total del préstamo |
| Saldo pendiente tras k pagos | B_k = P × [(1+r)^n - (1+r)^k] / [(1+r)^n - 1] | Saldo en cualquier momento |
| Punto de equilibrio de los puntos | Coste de los puntos / ahorro mensual | Meses para recuperar los puntos |
| LTV | Importe del préstamo / valor de la propiedad | Evaluación del riesgo y del PMI |
| CLTV | (Primera hipoteca + HELOC) / valor de la vivienda | Apalancamiento combinado |
| Tipo totalmente indexado de una ARM | Índice + margen | Tipo tras el periodo fijo |

## Ejemplos resueltos

### Ejemplo 1: comparación entre hipoteca a 30 años y a 15 años
**Datos:** precio de la vivienda 500.000 $, entrada 100.000 $, importe del préstamo 400.000 $. Tipo a 30 años: 6,5 %. Tipo a 15 años: 5,9 %.
**Calcula:** las cuotas mensuales, el total de intereses y el ahorro de intereses.
**Solución:**
1. **Cuota mensual a 30 años:** PMT = 400.000 $ × [0,005417 × (1,005417)^360] / [(1,005417)^360 - 1]
   - r = 6,5 %/12 = 0,005417, n = 360
   - PMT = **2.528 $/mes**
2. **Total de intereses a 30 años:** 360 × 2.528 $ - 400.000 $ = **510.178 $**
3. **Cuota mensual a 15 años:** PMT = 400.000 $ × [0,004917 × (1,004917)^180] / [(1,004917)^180 - 1]
   - r = 5,9 %/12 = 0,004917, n = 180
   - PMT = **3.354 $/mes**
4. **Total de intereses a 15 años:** 180 × 3.354 $ - 400.000 $ = **203.694 $**
5. **Diferencia de cuota:** 3.354 $ - 2.528 $ = **826 $/mes más** por el plazo de 15 años.
6. **Ahorro de intereses:** 510.178 $ - 203.694 $ = **306.484 $ ahorrados** al elegir 15 años.
7. El plazo de 15 años cuesta un 33 % más al mes, pero ahorra un 60 % del total de intereses.

### Ejemplo 2: impacto de un pago extra
**Datos:** hipoteca de 300.000 $ a 30 años al 6,5 % (cuota = 1.896,20 $/mes). El prestatario añade 200 $/mes extra a principal, con lo que la cuota total pasa a 2.096,20 $/mes.
**Calcula:** el tiempo ahorrado y los intereses ahorrados.
**Solución:**
1. **Sin pagos extra:** 360 meses, total de intereses = 360 × 1.896,20 $ - 300.000 $ = **382.633 $**.
2. **Nuevo plazo (estimación en forma cerrada):** n = -ln(1 - P × r / PMT_total) / ln(1+r) con r = 0,065/12 = 0,005417:
   - n = -ln(1 - 300.000 $ × 0,005417 / 2.096,20 $) / ln(1,005417) ≈ 276,3 pagos.
3. **Amortización exacta** (simulación mes a mes, con la última cuota parcial): liquidación en **277 meses = 23 años y 1 mes** (~23,1 años), total de intereses = **279.185 $**. La forma cerrada y el cuadro exacto coinciden estrechamente.
4. **Intereses ahorrados:** 382.633 $ - 279.185 $ = **103.449 $**.
5. **Tiempo ahorrado:** 360 - 277 = 83 meses ≈ **6,9 años**.
6. Principal extra total pagado ≈ 276 × 200 $ = **55.200 $**. Intereses ahorrados por cada dólar de pago extra: 103.449 $ / 55.200 $ ≈ **1,87 $**.

## Errores frecuentes
- Comparar el tipo de interés en lugar de la APR: la APR recoge las comisiones y ofrece una comparación de costes más fiel
- Los tipos gancho de las ARM generan un shock de cuota cuando acaba el periodo fijo y los tipos se ajustan al alza
- Punto de equilibrio de los puntos: comprar puntos no merece la pena si se vende o se refinancia antes del punto de equilibrio
- Riesgo del tipo variable del HELOC en entornos de tipos al alza: presupuestar las subidas de tipo
- Los costes del PMI hacen que los préstamos con LTV alto sean más caros de lo que parecen: incluir el PMI en el coste mensual total
- Ignorar el coste de oportunidad: pagos hipotecarios extra al 3-4 % frente a invertir con una rentabilidad esperada del 7-10 %
- No comparar varios prestamistas: las ofertas de tipo pueden variar 0,5 % o más para el mismo prestatario
- Volver a un plazo de 30 años al refinanciar: alarga la fecha total de liquidación aunque el tipo sea más bajo
- Ignorar los costes de cierre en las decisiones de refinanciación (véase el punto de equilibrio de la refinanciación en Gestión de deudas)

## Referencias cruzadas
- **Gestión de deudas** (en esta biblioteca): análisis de refinanciación, decisiones de liquidar deuda frente a invertir, cálculos de DTI
- **Planificación del fondo de emergencia** (en esta biblioteca): reservas adecuadas exigidas para la cualificación del préstamo y la seguridad financiera
- **Inversión fiscalmente eficiente** (en esta biblioteca): deducibilidad de los intereses de la hipoteca, deducción de los puntos
- **savings-goals** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): ahorrar para la entrada es un objetivo de ahorro habitual basado en metas
- **liquidity-management** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): los pagos de la hipoteca son la mayor obligación fija en la mayoría de los planes de flujo de caja de los hogares

## Ejecutar el script
Ejecuta la implementación de referencia directamente:

```
uv run scripts/lending.py          # la cabecera PEP 723 resuelve las dependencias automáticamente
python3 scripts/lending.py         # alternativa (requiere: pip install numpy scipy)
```

Una ejecución sin argumentos imprime una demo que cubre el cálculo de cuotas, el impacto de los pagos extra, LTV/PMI, DSCR, pagos globo (balloon), análisis de refinanciación, punto de equilibrio de los puntos y reinicios de ARM. Usa `--verify` para recalcular las cifras de la demo y comprobar que coinciden con los ejemplos resueltos de esta skill (imprime PASS/FAIL y sale con código distinto de cero si no coinciden), y `--help` para listar las clases y funciones disponibles. El archivo está pensado principalmente para importarse como módulo (`from lending import LendingAnalysis`) en lugar de ejecutarse por sí solo.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.