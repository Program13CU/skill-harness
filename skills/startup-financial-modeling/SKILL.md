---
name: startup-financial-modeling
description: "Construye modelos financieros a 3-5 años para startups: ingresos por cohortes (MRR y ARR), estructura de costes COGS/S&M/I+D/G&A, caja, burn y runway, plan de plantilla, escenarios conservador-base-optimista y encaje de la ronda con hitos. Incluye ratios de referencia por modelo de negocio y validaciones de cordura. Úsala con 'arma el modelo financiero', 'cuánta caja nos queda', 'prepara el modelo para inversores' o 'modela la ronda semilla'."
category: negocios
tags: ["finanzas", "startups", "modelo-financiero", "runway", "saas", "fundraising", "escenarios", "unit-economics"]
---

# Modelo financiero de startup

El modelo es la base cuantitativa de la estrategia, la ronda y el plan operativo.
Sirve para decidir, no para decorar el deck: si una hipótesis no cambia ninguna
decisión, sobra del modelo.

## Cuándo usar

- Hay que proyectar ingresos, costes y caja a 3-5 años.
- Se necesita saber el burn rate, el runway y cuándo se acaba el dinero.
- Toca modelar una ronda: cuánto, a qué valoración, con qué dilución y para qué.
- Hay que preparar financieros para una semilla o una Serie A.
- Se quiere comparar el plan base con un escenario conservador antes de contratar.
- Frases que la activan: "modelo financiero", "cuánto runway tenemos", "modela la
  ronda", "prepara los números para inversores", "cuánto burn aguantamos".

Si el encargo son estados financieros históricos, pasa a `financial-statements`;
si es valorar la oportunidad de inversión, a `estudios-factibilidad-inversiones`.

## Ingresos por cohortes

Se construye el ingreso desde la adquisición y la retención, no desde una tasa de
crecimiento inventada.

```
MRR = suma sobre cohortes de (tamano de cohorte x retencion del mes x ARPU)
ARR = MRR x 12
```

Entradas que hay que dejar explícitas:

- Altas nuevas por mes.
- Retención por mes de cada cohorte.
- ARPU y supuestos de precios y empaquetado.
- Ingreso de expansión (upsell, venta cruzada) y de contracción.

## Estructura de costes

| Bloque | Qué incluye |
|---|---|
| COGS | Hosting e infraestructura, comisiones de pago, soporte variable, servicios de terceros por cliente |
| S&M | CAC, programas de marketing y publicidad, compensación del equipo de ventas, herramientas |
| I+D | Ingeniería, producto, diseño y UX, herramientas y entornos de desarrollo |
| G&A | Dirección, finanzas, legal, personas, oficina, seguros y cumplimiento |

## Caja, burn y runway

```
Runway (meses) = caja disponible / burn mensual
Burn mensual = ingresos del mes - gastos del mes
```

Componentes del estado de caja: saldo inicial, entradas (ingresos y ronda),
salidas (gastos operativos y CapEx), saldo final, burn mensual y runway.

## Plantilla y horizonte

- Coste fully-loaded por persona, ingresos por empleado y peso de cada
  departamento sobre el total.
- Ratios típicos en SaaS temprano: ingeniería 40-50 %, S&M 25-35 %, G&A 10-15 %,
  customer success 5-10 %.
- Horizonte: año 1 y año 2 con detalle mensual, año 3 trimestral, años 4-5 anual
  y solo métricas clave.

## Escenarios

| Escenario | Supuestos | Uso |
|---|---|---|
| Conservador (P10) | Menos altas, precios o conversión más bajos, más churn, ciclos de venta largos | Gestión de caja |
| Base (P50) | Resultado más probable, supuestos realistas | Reporte al consejo y planificación |
| Optimista (P90) | Más crecimiento, mejor unit economics, menos churn | Planificación de upside |

Un solo escenario nunca acierta. El conservador es obligatorio, no opcional.

## Plantillas por modelo de negocio

**SaaS.** Motores: MRR nuevo, de expansión, de contracción y perdido. Ratios:
margen bruto 75-85 %, S&M sobre ingresos 40-60 % en etapa temprana, payback de CAC
menor de 12 meses, retención neta 100-120 %. Ejemplo: año 1 con 500 K de ARR y 50
clientes; año 2 con 2,5 M de ARR y 200 clientes; año 3 con 8 M de ARR y 600
clientes.

**Marketplace.** Motores: GMV, take rate y ingreso neto = GMV × take rate. Ratios:
take rate 10-30 % según categoría, CAC separado para compradores y vendedores,
margen de contribución 60-70 %. Ejemplo: 5 M de GMV al 15 % en el año 1, 20 M en
el año 2 y 60 M en el año 3.

**E-commerce.** Motores: tráfico, tasa de conversión, ticket medio y frecuencia de
compra. Ratios: margen bruto 40-60 %, margen de contribución 20-35 %, payback de
CAC de 3-6 meses.

**Servicios o agencia.** Motores: horas facturables o proyectos, tarifa, tasa de
utilización y capacidad del equipo. Ratios: margen bruto 50-70 %, utilización
70-85 %, ingresos por empleado como referencia de escala.

## Ronda e hitos

```
Post-money = pre-money + inversion
Dilucion % = inversion / post-money
```

Ejemplo: ronda de 5 M con 20 M de pre-money, post-money 25 M y 20 % de dilución.
Reparto: producto 2 M (40 %), S&M 2 M (40 %), G&A y operaciones 0,5 M (10 %),
capital circulante 0,5 M (10 %).

El importe se dimensiona por hitos, no por deseo: producto lanzado, primer millón
de ARR, break-even de CAC, Serie A. La ronda debe cubrir el siguiente hito más
seis meses de colchón.

## Validación del modelo

- Crecimiento alcanzable: 3x en el año 2 y 2x en el año 3 como referencia.
- Unit economics: LTV/CAC mayor de 3 y payback menor de 18 meses.
- Burn multiple razonable: por debajo de 2,0 en los años 2-3.
- Plantilla que escala con ingresos: ingresos por empleado crecientes.
- Margen bruto coherente con el modelo de negocio.
- Gasto de S&M alineado con el CAC y con el objetivo de crecimiento.
- Comparación con empresas parecidas en la misma etapa y revisión con asesores.

## Errores típicos

- Proyectar ingresos agresivos porque "el mercado es enorme".
- Olvidar el 20 % de colchón en gastos y quedarse corto en todas las líneas.
- Confundir ingreso con caja e ignorar los plazos de cobro.
- Plantilla estática: sin tiempo de contratación ni de rampa.
- Un único escenario presentado como plan.
- Calcular el runway con el burn del mejor mes.
- Sumar ingresos de expansión sin modelar antes la retención.
- No incluir el coste fully-loaded de cada contratación.
- Ignorar la dilución al comparar rondas.
- Entregar el modelo sin hoja de supuestos legible.

## Checklist antes de entregar

1. ¿Están todos los supuestos en una hoja propia y con fuente?
2. ¿Los ingresos se construyen por cohortes con retención y ARPU?
3. ¿Los costes están separados en COGS, S&M, I+D y G&A?
4. ¿La caja cuadra mes a mes y el runway sale del burn real?
5. ¿Hay escenario conservador, base y optimista?
6. ¿El horizonte tiene detalle mensual, trimestral y anual según el año?
7. ¿La plantilla incluye tiempo de contratación, rampa y rotación (10-15 % anual)?
8. ¿LTV/CAC, payback y burn multiple están dentro de rango o justificados?
9. ¿La ronda cubre el siguiente hito más seis meses?
10. ¿Se calculó dilución y post-money?
11. ¿El modelo se contrastó con benchmarks de la etapa?
12. ¿Alguien ajeno al modelo puede leerlo y discutir las hipótesis?

## Continuar el trabajo

- `estudios-factibilidad-inversiones` para evaluar el proyecto completo.
- `financial-statements` cuando toca ordenar los estados históricos.
- `time-value-of-money` para descontar flujos y comparar alternativas.
- `proposal-generation` si el modelo alimenta una propuesta comercial.
- `market-research-intelligence` para sostener los supuestos de mercado.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `startup-financial-modeling` del repositorio
**wshobson/agents** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/wshobson/agents/HEAD/plugins/startup-business-analyst/skills/startup-financial-modeling/SKILL.md