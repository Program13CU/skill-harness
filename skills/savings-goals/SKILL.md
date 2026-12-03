---
name: savings-goals
description: "Planifica y hace seguimiento del ahorro para objetivos financieros concretos, incluidos la jubilación, la educación y la compra de vivienda. Úsala cuando el usuario pregunte por las tasas de ahorro necesarias, los planes 529, los objetivos de acumulación para la jubilación, la planificación de la entrada de una vivienda o la priorización de objetivos. Actívala también cuando los usuarios mencionen 'how much do I need to save each month', 'am I on track for retirement', 'college savings', 'safe withdrawal rate', '4% rule', 'FIRE savings rate', 'catch-up contributions', 'employer match', o pregunten cómo equilibrar objetivos de ahorro que compiten entre sí."
---

# Objetivos de ahorro

## Conceptos fundamentales

### Ahorro mensual necesario
Para acumular un valor futuro FV en n periodos a una tasa r por periodo:

PMT = FV × r / [(1+r)^n - 1]

Esta es la fórmula del fondo de amortización (valor futuro de una anualidad despejado para PMT).

### Objetivos ajustados por inflación
Calcula siempre los objetivos en dólares futuros (nominales):

FV_nominal = FV_today × (1 + inflation)^years

Después, despeja el ahorro necesario usando la rentabilidad nominal, o usa la rentabilidad real con los dólares de hoy.

### Financiación de la educación
- **Planes 529**: crecimiento libre de impuestos para gastos educativos cualificados, con deducciones fiscales estatales en muchos estados
- **Costes actuales** (2025-26, coste total de asistencia, College Board, *Trends in College Pricing*): de ~$30K/año (universidad pública de cuatro años en el propio estado) a ~$65K/año (privada sin ánimo de lucro), creciendo ~5 %/año
- **Front-loading (concentrar las aportaciones al principio)**: maximiza las aportaciones tempranas para aprovechar el crecimiento compuesto
- **Superfunding**: prorrateo fiscal de donaciones a 5 años (aporta de una vez 5× la exclusión anual)
- **Impacto en la ayuda financiera**: los activos de un plan 529 en titularidad de los padres se computan como máximo al 5.64 % en la fórmula federal del Student Aid Index (SAI) — la FAFSA usa el SAI en lugar de la Expected Family Contribution (EFC) desde el año de adjudicación 2024-25

### Acumulación para la jubilación
- **Patrimonio objetivo (nest egg)**: necesidad de gasto anual / tasa de retirada segura
  - Ejemplo: $80K/año de gasto / 0.04 = $2,000,000
- **Tasa de retirada segura**: tradicionalmente el 4 % (regla de Bengen), ajustada por comisiones, impuestos y longevidad
- **Tasa de ahorro necesaria**: depende de la edad de inicio, los ahorros actuales y las rentabilidades esperadas
- **Aportación del empleador (employer match)**: captura siempre la aportación completa — es una rentabilidad inmediata del 50-100 %
- **Aportaciones de recuperación (catch-up)**: aportaciones adicionales a 401(k)/IRA permitidas a partir de los 50 años

### Ahorro para la entrada de una vivienda
- Objetivo típico: el 20 % del precio de la vivienda (evita el PMI)
- Horizonte temporal: normalmente 2-7 años → asignación conservadora (HYSA, bonos a corto plazo)
- Incluye los gastos de cierre (2-5 % del precio de compra) en el objetivo de ahorro

### Marco de priorización de objetivos
Orden de prioridad recomendado:
1. Fondo de emergencia (3-6 meses de gastos)
2. Aportación del empleador al 401(k) (dinero gratis)
3. Amortización de la deuda de alto interés (tasa >6-8 %)
4. HSA (triple ventaja fiscal si cumple los requisitos)
5. Maximizar las cuentas de jubilación (401k, IRA, Roth)
6. Financiación de la educación (529)
7. Otros objetivos (vivienda, vacaciones, etc.)

### Equilibrio entre múltiples objetivos
- Reparte el ahorro entre los objetivos según la prioridad, el horizonte temporal y la flexibilidad
- Los objetivos no negociables (la jubilación) tienen prioridad sobre los objetivos flexibles
- Los horizontes más cortos exigen asignaciones de inversión más conservadoras
- Usa inversión basada en objetivos: subcarteras separadas por objetivo, con el riesgo adecuado

### Referencias de tasa de ahorro
- Mínimo: 15 % del ingreso bruto para la jubilación (incluida la aportación del empleador)
- Agresivo: 25-50 %+ para la jubilación anticipada / FIRE
- Tasa de ahorro = ahorro total / ingreso bruto

## Fórmulas clave

| Fórmula | Expresión | Caso de uso |
|---------|-----------|----------|
| Ahorro necesario (PMT) | PMT = FV × r / [(1+r)^n - 1] | Ahorro mensual para un objetivo |
| Valor futuro con aportaciones | FV = PV(1+r)^n + PMT×[(1+r)^n - 1]/r | Proyectar el saldo del objetivo |
| Ajuste por inflación | FV_real = FV_today × (1+π)^t | Convertir los dólares de hoy a futuros |
| Objetivo de jubilación | Nest egg = annual spend / SWR | Dimensionar el objetivo de jubilación |
| Años hasta el objetivo | n = ln(FV×r/PMT + 1) / ln(1+r) | Cuánto falta para financiar el objetivo |
| Tasa de ahorro | SR = total savings / gross income | Seguir la disciplina de ahorro |

## Ejemplos resueltos

### Ejemplo 1: ahorro para la universidad (529)
**Datos:** Se necesitan $200,000 en 18 años, con una rentabilidad anual esperada del 7 %, partiendo de $0
**Calcula:** El ahorro mensual necesario
**Solución:**
- Tasa mensual: r = 0.07/12 = 0.005833
- Meses: n = 18 × 12 = 216
- PMT = $200,000 × 0.005833 / [(1.005833)^216 - 1]
- PMT = $1,166.67 / [3.5125 - 1]
- PMT = $1,166.67 / 2.5125 = **$464.34/mes**

### Ejemplo 2: acumulación para la jubilación
**Datos:** 30 años, $50,000 ahorrados actualmente, quiere $2,000,000 a los 65 años, espera una rentabilidad anual del 8 %
**Calcula:** El ahorro mensual necesario
**Solución:**
- Tasa mensual: r = 0.08/12 = 0.006667; meses: n = 35 × 12 = 420
- VF de los ahorros actuales (capitalización mensual): $50,000 × (1.006667)^420 = $50,000 × 16.2925 = $814,627
- Restante necesario: $2,000,000 - $814,627 = $1,185,373
- PMT = $1,185,373 × 0.006667 / [(1.006667)^420 - 1]
- PMT = $7,902.49 / [16.2925 - 1]
- PMT = $7,902.49 / 15.2925 = **$517/mes**
- Con una aportación del empleador de $200/mes: aportación personal = **$317/mes**

## Errores frecuentes
- No ajustar por inflación los objetivos futuros (la universidad dentro de 18 años costará mucho más que hoy)
- Ignorar la aportación del empleador — es la rentabilidad garantizada más alta disponible
- Una asignación demasiado conservadora para objetivos de horizonte largo (20+ años pueden tolerar riesgo de renta variable)
- Ahorrar para la universidad antes de financiar adecuadamente la jubilación (la jubilación no tiene ayuda financiera)
- No revisar la tasa de ahorro a medida que crecen los ingresos (la expansión del estilo de vida se come los aumentos)
- Usar rentabilidades medias sin considerar el riesgo de secuencia cerca de la fecha del objetivo

## Referencias cruzadas
- **Valor del dinero en el tiempo** (time-value-of-money, en esta biblioteca; originalmente en el plugin *core*): cálculos de VF/VP, fórmulas de anualidades
- **Planificación del fondo de emergencia** (emergency-fund, en esta biblioteca; originalmente en el plugin wealth-management): debe estar financiado antes que los demás objetivos
- **Gestión de deudas** (debt-management, en esta biblioteca; originalmente en el plugin wealth-management): la amortización de la deuda de alto interés compite con el ahorro
- **Inversión fiscalmente eficiente** (tax-efficiency, en esta biblioteca; originalmente en el plugin wealth-management): ventajas fiscales de los planes 529, Roth frente a tradicional, HSA
- **Política de inversión** (investment-policy, en esta biblioteca; originalmente en el plugin wealth-management): la asignación basada en objetivos se alinea con las restricciones de la IPS
- **Asignación de activos** (asset-allocation, en esta biblioteca; originalmente en el plugin wealth-management): trayectorias de deslizamiento (glide paths) para el ahorro de jubilación con fecha objetivo
- **Psicología financiera** (finance-psychology, en esta biblioteca; originalmente en el plugin wealth-management): contabilidad mental, sesgo de presente, dispositivos de compromiso
- **Flujo de trabajo de planificación financiera** (financial-planning-workflow, en esta biblioteca; originalmente en el plugin advisory-practice): los objetivos de ahorro son datos de entrada clave del proceso de planificación financiera integral
- **Planificación de seguros** (insurance-planning, en esta biblioteca; originalmente en el plugin wealth-management): los objetivos de educación y de renta para los supervivientes alimentan el cálculo de necesidades de capital para dimensionar el seguro de vida
- **Planificación de patrimonio y donaciones** (estate-gifting, en esta biblioteca; originalmente en el plugin wealth-management): el superfunding de los planes 529 (la elección de prorrateo fiscal de donaciones a 5 años) permite a los abuelos adelantar objetivos educativos dentro de las exclusiones anuales
- **Desacumulación para la jubilación** (retirement-decumulation, en esta biblioteca; originalmente en el plugin wealth-management): la contraparte del lado de la retirada —tasas de retirada seguras y reglas de gasto para el patrimonio acumulado aquí

## Ejecutar el script
Ejecuta la implementación de referencia directamente:

```
uv run scripts/savings_goals.py      # la cabecera PEP 723 resuelve las dependencias automáticamente
python3 scripts/savings_goals.py     # solo biblioteca estándar — no requiere instalaciones
```

Una ejecución sin argumentos imprime una demo que cubre el ahorro mensual necesario, la acumulación para la jubilación, el tiempo hasta el objetivo, el ajuste por inflación, el análisis de déficit, la financiación de la educación, la tasa de ahorro y las rentabilidades reales. Usa `--verify` para recalcular las cifras de la demo y comprobar que coinciden con los ejemplos resueltos de esta skill (imprime PASS/FAIL y sale con código distinto de cero si no coinciden), y `--help` para listar las clases y funciones disponibles. El archivo está pensado principalmente para importarse como módulo (`from savings_goals import SavingsGoals`) más que para ejecutarse de forma independiente.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
