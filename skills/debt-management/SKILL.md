---
name: debt-management
description: "Ofrece marcos para gestionar y liquidar deudas personales de forma eficaz. Úsala cuando pregunten por estrategias de liquidación de deuda (avalanche vs snowball), decisiones de refinanciación, consolidación de deuda, ratios deuda-ingresos o el coste de oportunidad de liquidar deuda frente a invertir. Actívala también cuando mencionen 'which debt to pay first', 'should I refinance', 'credit card debt', 'student loan payoff', 'DTI for mortgage', 'balance transfer', 'good debt vs bad debt', o pregunten cómo salir de las deudas más rápido."
---

# Gestión de deudas

## Conceptos fundamentales

### Avalancha de deudas
Paga los mínimos de todas las deudas y destina todo el pago extra a la deuda con el **tipo de interés más alto** primero:

- **Matemáticamente óptima:** minimiza el total de intereses pagados durante la vida de todas las deudas
- Una vez liquidada la deuda de tipo más alto, el pago liberado se redirige al siguiente tipo más alto
- Exige disciplina: la deuda de tipo más alto puede ser también el saldo mayor, lo que implica un avance visible lento al principio
- Siempre ahorra dinero en comparación con la bola de nieve, aunque la diferencia varía según el perfil de deudas

### Bola de nieve de deudas
Paga los mínimos de todas las deudas y destina todo el pago extra a la deuda con el **saldo más pequeño** primero:

- **Psicológicamente eficaz:** las victorias rápidas generan impulso y motivación
- La investigación (Kellogg School) muestra que las personas son más propensas a mantener la bola de nieve y a quedar realmente libres de deudas
- Puede costar más en intereses totales que la avalancha, pero la adherencia es mayor
- Ideal para quienes necesitan victorias motivacionales para mantenerse comprometidos

### Ratio deuda-ingresos (DTI)
Total de los pagos mensuales de deuda expresado como porcentaje de los ingresos brutos mensuales:

- **DTI front-end (ratio de vivienda):** gastos mensuales de vivienda (PITI: principal, intereses, impuestos y seguro) / ingresos brutos mensuales
  - Directriz: < 28 %
- **DTI back-end (ratio de deuda total):** todos los pagos mensuales de deuda (vivienda + coche + préstamos estudiantiles + tarjetas de crédito + otros) / ingresos brutos mensuales
  - Directriz: < 36 % (convencional), hasta 43 % (FHA); algunos prestamistas permiten hasta 50 % para prestatarios cualificados
- El DTI es un factor clave en la cualificación de la hipoteca y en la evaluación general de la salud financiera

### Análisis de refinanciación
Compara el coste total del préstamo existente con el del nuevo préstamo, teniendo en cuenta los gastos de cierre:

- **Ahorro mensual:** pago antiguo - pago nuevo
- **Meses de equilibrio:** gastos de cierre totales / ahorro mensual
- **Comparación de coste total:** suma de todos los pagos restantes (antiguo) frente a la suma de todos los pagos (nuevo) + gastos de cierre
- Si prevés mantener el préstamo más allá del punto de equilibrio, refinanciar ahorra dinero
- Considera: el plazo restante, el reinicio del reloj de amortización y las implicaciones del cash-out

### Consolidación de deudas
Combina varias deudas en un único préstamo, idealmente a un tipo de interés menor:

- **Beneficios potenciales:** tipo más bajo, un solo pago, gestión simplificada
- **Riesgos:** un plazo más largo puede aumentar el interés total incluso con un tipo menor; las líneas de crédito liberadas pueden tentar a un nuevo endeudamiento
- **Evalúa:** compara el interés total pagado (todas las deudas por separado) frente al interés total pagado (préstamo consolidado)
- Las tarjetas de transferencia de saldo (tipo introductorio del 0 %) pueden ser eficaces, pero exigen liquidar antes de que expire el tipo

### Deuda buena frente a deuda mala
- **Deuda buena:** tipo de interés bajo, potencialmente deducible fiscalmente, financia un activo que se aprecia o aumenta la capacidad de ingresos (hipoteca, préstamos estudiantiles, préstamos de negocio)
- **Deuda mala:** tipo de interés alto, financia activos que se deprecian o consumo (tarjetas de crédito, préstamos de día de pago, préstamos de coche para vehículos de lujo)
- La frontera no es absoluta: un préstamo de coche a tipo bajo para un vehículo utilitario fiable puede ser razonable

### Análisis del coste de oportunidad
Cuando la deuda tiene un tipo de interés bajo, liquidarla de forma agresiva puede no ser óptimo:

- **Regla de decisión:** si la rentabilidad esperada de la inversión después de impuestos > el tipo de interés de la deuda después de impuestos, invertir el efectivo extra puede generar más patrimonio
- **Ejemplo:** hipoteca al 3,5 % (2,5 % tras la deducción fiscal) frente a rentabilidades esperadas de la renta variable del 7-10 %: invertir probablemente gana matemáticamente
- **Advertencias:** las rentabilidades de la inversión son inciertas, la liquidación de la deuda es garantizada; el beneficio psicológico de no tener deudas tiene valor real
- Considera la tolerancia al riesgo: rentabilidad garantizada del 3,5 % (liquidar la deuda) frente a una rentabilidad variable del 7-10 % (invertir)

### Calendario de liquidación de deuda
Cálculo de amortización con pagos extra:

- Amortización estándar: n = -ln(1 - (P×r)/PMT) / ln(1+r)
- Con pago extra: sustituye PMT por PMT + extra y recalcula n
- Interés total = (n × PMT) - P (ajustando por los pagos extra)

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| DTI front-end | Pagos de vivienda / ingresos brutos mensuales | Cualificación de la hipoteca |
| DTI back-end | Todos los pagos de deuda / ingresos brutos mensuales | Salud de la deuda en su conjunto |
| Equilibrio de la refinanciación | Gastos de cierre / ahorro mensual | Meses para recuperar los costes de la refinanciación |
| Meses hasta la liquidación | n = -ln(1 - Pr/PMT) / ln(1+r) | Calendario de liquidación de deuda |
| Interés total pagado | (n × PMT) - Principal | Coste del endeudamiento |
| Tipo efectivo (después de impuestos) | r × (1 - marginal_tax_rate) | Comparación de deudas deducibles fiscalmente |

## Ejemplos resueltos

### Ejemplo 1: comparación entre avalancha y bola de nieve
**Datos:** tres deudas con 500 $/mes disponibles para pagos extra (por encima de los mínimos):
- Tarjeta de crédito: 5.000 $ de saldo, 22 % de TAE, mínimo de 100 $
- Préstamo estudiantil: 12.000 $ de saldo, 6 % de TAE, mínimo de 200 $
- Préstamo personal: 3.000 $ de saldo, 15 % de TAE, mínimo de 75 $

**Calcular:** el orden de liquidación, el total de meses y el interés total de cada estrategia (simulación mes a mes; consulta `scripts/debt_management.py`).
**Solución — avalancha (tipo más alto primero: 22 % → 15 % → 6 %):**
1. Paga los mínimos de todas (375 $/mes). Los 500 $ extra van a la tarjeta de crédito (600 $/mes en total para la tarjeta).
2. Tarjeta de crédito (5.000 $ al 22 %, 600 $/mes): liquidada en el mes 10, ~476 $ de intereses.
3. El pago liberado se dirige al préstamo personal (75 $ + 600 $ = 675 $/mes para el préstamo personal): liquidado en el mes 14, ~408 $ de intereses.
4. Todos los pagos se dirigen al préstamo estudiantil (200 $ + 675 $ = 875 $/mes): liquidado en el mes 26, ~1.062 $ de intereses (el préstamo al 6 % devenga intereses sobre todo su saldo de 12.000 $ durante las fases anteriores, no solo al final).
5. **Total: 26 meses, ~1.946 $ de intereses totales.**

**Solución — bola de nieve (saldo más pequeño primero: 3.000 $ → 5.000 $ → 12.000 $):**
1. Los 500 $ extra van al préstamo personal (575 $/mes en total para el préstamo personal).
2. Préstamo personal (3.000 $ al 15 %, 575 $/mes): liquidado en el mes 6, ~123 $ de intereses.
3. El pago liberado se dirige a la tarjeta de crédito (100 $ + 575 $ = 675 $/mes): liquidada en el mes 14, ~911 $ de intereses.
4. Todos los pagos se dirigen al préstamo estudiantil: liquidado en el mes 26, ~1.071 $ de intereses.
5. **Total: 26 meses, ~2.104 $ de intereses totales.**

**Comparación:** la avalancha ahorra unos 158 $ en intereses; ambas terminan en 26 meses. La diferencia es modesta porque la deuda de tipo más alto no es la mayor. La bola de nieve ofrece una primera victoria más rápida (mes 6 frente al mes 10 hasta la primera liquidación); para muchas personas esa diferencia motivacional vale 158 $.

### Ejemplo 2: punto de equilibrio de la refinanciación
**Datos:** hipoteca actual: 300.000 $ pendientes, 6,5 %, 25 años restantes, pago de 2.028 $/mes. Nueva oferta: 5,5 %, 25 años, gastos de cierre de 6.000 $, pago de 1.838 $/mes.
**Calcular:** el periodo de equilibrio y el ahorro total de intereses.
**Solución:**
1. Ahorro mensual: 2.028 $ - 1.838 $ = **190 $/mes**.
2. Equilibrio: 6.000 $ / 190 $ = **31,6 meses ≈ 32 meses (2 años y 8 meses)**.
3. Si te quedas en la vivienda más de 32 meses, refinanciar ahorra dinero.
4. Pagos totales (antiguo): 25 × 12 × 2.028 $ = 608.400 $ → interés total = 608.400 $ - 300.000 $ = 308.400 $.
5. Pagos totales (nuevo): 25 × 12 × 1.838 $ + 6.000 $ = 557.400 $ → interés total = 557.400 $ - 300.000 $ = 257.400 $.
6. **Ahorro total de intereses: 308.400 $ - 257.400 $ = 51.000 $.**

## Errores frecuentes
- Ignorar los factores psicológicos: la bola de nieve funciona mejor para muchas personas pese a costar algo más en intereses
- No incluir todos los gastos de cierre en el análisis de la refinanciación (comisiones de apertura, tasación, seguro de título, puntos)
- Consolidar a un tipo menor pero con un plazo más largo puede costar más en intereses totales: compara siempre el coste total
- Liquidar deuda de tipo bajo en lugar de invertir (coste de oportunidad) sin considerar la tolerancia al riesgo y la diferencia entre rentabilidades garantizadas e inciertas
- No considerar la deducibilidad fiscal de los intereses de la hipoteca o del préstamo estudiantil al comparar los tipos efectivos
- Pagar solo los mínimos de la deuda de alto interés mientras se ahorra en cuentas de bajo rendimiento
- Consolidar liberando líneas de crédito que acaban generando una nueva acumulación de deuda
- Ignorar el reinicio de la amortización: refinanciar a un nuevo plazo de 30 años alarga la fecha de liquidación

## Referencias cruzadas
- **lending** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): análisis de hipotecas, condiciones de los préstamos y cálculos de amortización
- **emergency-fund** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): un fondo de emergencia suficiente evita contraer nueva deuda de alto interés durante las crisis
- **savings-goals** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): la liquidación de deuda compite con los objetivos de ahorro por la asignación del flujo de caja
- **tax-efficiency** (Inversión fiscalmente eficiente, en esta biblioteca): la deducibilidad fiscal de los intereses de determinadas deudas afecta al orden óptimo de liquidación
- **liquidity-management** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): los pagos de deuda son obligaciones fijas en la planificación del flujo de caja
- **financial-planning-workflow** (Flujo de trabajo de planificación financiera, en esta biblioteca): las estrategias de liquidación de deuda se evalúan durante las fases de flujo de caja y de recomendación de la planificación financiera
- **insurance-planning** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): los saldos de deuda pendientes son un dato directo del análisis de necesidades de seguro de vida
## Ejecutar el script

```bash
uv run scripts/debt_management.py            # ejecuta la demo (usa dependencias en línea de PEP 723)
uv run scripts/debt_management.py --verify   # comprueba las salidas de la demo contra los ejemplos resueltos (sale con 1 si no coinciden)
python3 scripts/debt_management.py            # alternativa (requiere: pip install numpy)
```

La demo imprime los cálculos cubiertos arriba; sus valores coinciden con los ejemplos resueltos de esta skill. Ejecuta `--help` para ver la lista de clases y funciones. Para uso programático, importa el módulo en lugar de ejecutarlo: la demo solo se ejecuta con `python debt_management.py`.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.