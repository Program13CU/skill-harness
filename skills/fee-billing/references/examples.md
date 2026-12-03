# Ejemplos resueltos — Facturación de comisiones

## Índice

1. [Cálculo trimestral de comisiones para un hogar con precios por tramos](#ejemplo-1-cálculo-trimestral-de-comisiones-para-un-hogar-con-precios-por-tramos) — hogar con cinco cuentas, matemática de tramos, reparto pro rata, asignación del redondeo, salida con adeudo dividido y factura
2. [Hechos a mitad de trimestre — traspasos, aportaciones y cancelaciones](#ejemplo-2-hechos-a-mitad-de-trimestre--traspasos-aportaciones-y-cancelaciones) — matemática del prorrateo para la facturación por anticipado con ajustes en el ciclo siguiente
3. [Migración del sistema de facturación de hoja de cálculo a plataforma automatizada](#ejemplo-3-migración-del-sistema-de-facturación-de-hoja-de-cálculo-a-plataforma-automatizada) — migración en cinco fases con ejecución en paralelo y controles de corte

### Ejemplo 1: Cálculo trimestral de comisiones para un hogar con precios por tramos

**Escenario:** el hogar Harrison tiene cinco cuentas bajo un programa de comisiones por tramos. La firma factura trimestralmente por anticipado con base en los valores del cierre del trimestre anterior. El programa de comisiones es:

| Tramo | Rango de AUM | Tasa anual |
|------|-----------|-------------|
| 1 | Primeros $500,000 | 1.00% |
| 2 | Siguientes $500,000 | 0.85% |
| 3 | Siguientes $2,000,000 | 0.65% |
| 4 | Más de $3,000,000 | 0.50% |

Valoraciones de las cuentas al cierre del trimestre anterior (31 de diciembre):

| Cuenta | Tipo | Valor de mercado |
|---------|------|-------------|
| Harrison Joint | Sujeta a tributación | $1,200,000 |
| Harrison IRA (Sr.) | IRA | $650,000 |
| Harrison IRA (Sra.) | IRA | $480,000 |
| Harrison Trust | Fideicomiso irrevocable | $850,000 |
| Harrison 529 | Plan 529 | $120,000 |

**Consideraciones de diseño:**
- El plan 529 se mantiene fuera, en un custodio distinto. El contrato de asesoramiento especifica que se incluye en el AUM facturable a efectos de la determinación del tramo, pero las comisiones del 529 se facturan por factura, no por adeudo directo.
- El hogar prefiere que las comisiones por adeudo directo salgan de la cuenta conjunta sujeta a tributación, no de los IRA ni del fideicomiso.
- La firma aplica redondeo al céntimo más próximo y asigna las diferencias de redondeo a la cuenta mayor.

**Análisis:**

Paso 1 — Agregar el AUM del hogar:
$1,200,000 + $650,000 + $480,000 + $850,000 + $120,000 = $3,300,000

Paso 2 — Aplicar el programa por tramos:
- Tramo 1: $500,000 al 1.00% = $5,000.00
- Tramo 2: $500,000 al 0.85% = $4,250.00
- Tramo 3: $2,000,000 al 0.65% = $13,000.00
- Tramo 4: $300,000 al 0.50% = $1,500.00
- Comisión anual: $23,750.00
- Tasa efectiva: $23,750 / $3,300,000 = 0.7197%

Paso 3 — Comisión trimestral:
$23,750.00 / 4 = $5,937.50

Paso 4 — Repartir entre las cuentas pro rata por valor de mercado:

| Cuenta | Valor de mercado | Peso | Comisión asignada |
|---------|-------------|--------|---------------|
| Harrison Joint | $1,200,000 | 36.3636% | $2,159.09 |
| Harrison IRA (Sr.) | $650,000 | 19.6970% | $1,170.01 |
| Harrison IRA (Sra.) | $480,000 | 14.5455% | $863.64 |
| Harrison Trust | $850,000 | 25.7576% | $1,529.36 |
| Harrison 529 | $120,000 | 3.6364% | $215.91 |
| **Total** | **$3,300,000** | **100%** | **$5,938.01** |

El reparto bruto suma $5,938.01 por efecto del redondeo, lo que supone $0.51 por encima de la comisión trimestral de $5,937.50. El ajuste de redondeo de -$0.51 se aplica a la cuenta mayor (Harrison Joint), reduciendo su comisión a $2,158.58.

Salida de facturación final:
- Adeudo directo en la cuenta Harrison Joint: $5,721.59 (cubre Joint $2,158.58 + IRA Sr. $1,170.01 + IRA Sra. $863.64 + Trust $1,529.36)
- Factura a Harrison por el plan 529: $215.91

Nota: como el hogar prefiere que todas las comisiones por adeudo directo salgan de la cuenta conjunta, la instrucción de adeudo al custodio es un único adeudo de $5,721.59 sobre la cuenta conjunta. Sin embargo, el informe de detalle de facturación sigue mostrando el reparto por cuenta para mayor transparencia y para la exactitud de los informes de rendimiento.

### Ejemplo 2: Hechos a mitad de trimestre — traspasos, aportaciones y cancelaciones

**Escenario:** el hogar Martinez factura trimestralmente por anticipado (T2: del 1 de abril al 30 de junio, 91 días). Al inicio del T2, el hogar tiene dos cuentas:

| Cuenta | Valor de mercado (31 de marzo) | Comisión del T2 asignada |
|---------|----------------------|-----------------|
| Martinez Taxable | $800,000 | $1,000.00 |
| Martinez IRA | $400,000 | $500.00 |
| **Total** | **$1,200,000** | **$1,500.00** |

Durante el T2 se producen tres hechos:
1. El 20 de abril (día 20 de 91), se realiza una aportación de $200,000 a la cuenta sujeta a tributación.
2. El 15 de mayo (día 45 de 91), se abre un nuevo Roth IRA con un traspaso de $50,000 desde la cuenta sujeta a tributación.
3. El 10 de junio (día 71 de 91), se cancela el IRA y el saldo se traspasa a otra firma.

**Consideraciones de diseño:**
- La política de la firma es prorratear las aportaciones superiores a $25,000 y todas las aperturas y cierres de cuentas.
- Dado que la facturación es por anticipado, la comisión del T2 ya se adeudó el 1 de abril. Los ajustes aparecerán en la ejecución de facturación del T3.
- Los traspasos internos (hecho 2) deberían ser neutros en ingresos a nivel de hogar.

**Análisis:**

Hecho 1 — Aportación de $200,000 el 20 de abril:
Días facturables adicionales: quedan 71 días de 91 (del 20 de abril al 30 de junio).
Comisión anual adicional sobre $200,000 al tipo efectivo del hogar (1.00% fijo en este caso): $2,000.
Comisión trimestral adicional: $2,000 / 4 = $500.
Comisión adicional prorrateada: $500 * (71 / 91) = $390.11.
Esto se cobrará como ajuste en la ejecución de facturación del T3.

Hecho 2 — Roth IRA abierto el 15 de mayo mediante traspaso interno:
Los $50,000 pasan de la cuenta sujeta a tributación al nuevo Roth IRA. Como es un traspaso dentro del hogar, el AUM del hogar no cambia y no hace falta ningún ajuste de comisión. El reparto por cuenta se actualizará para la nueva cuenta en adelante, pero la comisión a nivel de hogar sigue siendo la misma.

Hecho 3 — IRA cancelado el 10 de junio:
Al IRA se le facturaron $500 por el trimestre completo. Días activo: 71 de 91 (del 1 de abril al 10 de junio).
Días no utilizados: 20 de 91.
Devolución: $500 * (20 / 91) = $109.89.
Esta devolución se aplica como crédito en la ejecución de facturación del T3.

Ajuste neto del T3 para el hogar Martinez:
- Cargo adicional por la aportación: +$390.11
- Devolución por la cancelación anticipada: -$109.89
- Ajuste neto: +$280.22 añadidos a la comisión del T3

El informe de detalle de facturación del T3 mostrará la comisión estándar del T3 más una línea por el ajuste del T2 con referencia a cada hecho subyacente.

### Ejemplo 3: Migración del sistema de facturación de hoja de cálculo a plataforma automatizada

**Escenario:** un RIA con 15 asesores que gestiona $2.1 mil millones en 1,800 hogares calcula actualmente las comisiones con una serie de libros de Excel mantenidos por dos personas de operaciones. La firma está migrando a un módulo de facturación integrado en su sistema de gestión de carteras. El sistema de hojas de cálculo ha funcionado durante años, pero es propenso a errores, está mal documentado y depende de personal clave.

**Consideraciones de diseño:**
- La firma tiene 14 programas de comisiones distintos (incluidos 6 programas heredados que se aplican a menos de 50 hogares cada uno).
- Aproximadamente 120 hogares tienen tipos negociados que difieren del programa estándar.
- La firma factura trimestralmente por anticipado, adeudando de cuentas de custodio en Schwab y Fidelity.
- La migración no debe interrumpir el siguiente ciclo de facturación trimestral.

**Análisis:**

Fase 1 — Extracción y documentación de datos (semanas 1-3):
- Exporta todos los programas de comisiones de las hojas de cálculo existentes a un formato estructurado (nombre del programa, umbrales de tramo, tipos, fecha de efecto).
- Documenta cada excepción de tipo negociado con el hogar asociado, la fecha de efecto y el asesor que la autorizó.
- Cataloga todas las excepciones de facturación: exenciones, topes, mínimos especiales, acuerdos de facturación dividida, cuentas facturadas por factura.
- Extrae dos años de datos históricos de facturación (hogar, cuenta, AUM, comisión cobrada, periodo) para la comparación en la ejecución en paralelo.

Fase 2 — Configuración del sistema (semanas 3-6):
- Configura los 14 programas de comisiones en el nuevo módulo de facturación con las estructuras de tramos y las fechas de efecto correctas.
- Introduce los tipos negociados por hogar.
- Configura las preferencias de facturación por hogar: método de cobro, designación de la cuenta de facturación, reglas de prorrateo.
- Configura los formatos de archivo de adeudo de los custodios Schwab y Fidelity.
- Configura el flujo de aprobación (vista previa, revisión, aprobación, presentación).

Fase 3 — Ejecución en paralelo (semanas 6-9, coincidiendo con un ciclo de facturación):
- Ejecuta el nuevo sistema en paralelo con el proceso de hojas de cálculo durante un ciclo trimestral completo.
- Compara los resultados a nivel de hogar. Acepta una tolerancia de $0.01 por hogar por diferencias de redondeo.
- Investiga y resuelve toda variación que supere la tolerancia.
- Fuentes habituales de variación: métodos de redondeo distintos, convenciones de cómputo de días distintas para el prorrateo, errores de introducción de datos de los programas de comisiones, tipos negociados omitidos.

Fase 4 — Corte (semana 10):
- Tras la firma de la ejecución en paralelo, el nuevo sistema pasa a ser el sistema de registro.
- El proceso de hojas de cálculo se conserva como referencia, pero deja de usarse para la facturación de producción.
- El primer ciclo de facturación real se ejecuta con una revisión reforzada (se comprueba por muestreo cada hogar, no solo las excepciones).

Fase 5 — Monitorización posterior a la migración (semanas 10-22, dos ciclos de facturación):
- Revisión intensificada de la salida de facturación durante dos ciclos adicionales.
- Vigila las consultas o quejas de los clientes relacionadas con los importes de las comisiones.
- Valida que los archivos de adeudo de los custodios se aceptan sin errores.
- Confirma que los asientos de reconocimiento de ingresos del sistema contable coinciden con la metodología anterior.

Métricas clave de éxito:
- Cero ciclos de facturación perdidos durante la migración.
- Tasa de variación inferior al 0.5% de los hogares en el primer ciclo real.
- Reducción del tiempo de procesamiento de la facturación de aproximadamente 40 horas-persona por trimestre a menos de 8 horas-persona.
- Eliminación del riesgo de dependencia de personas clave (punto único de fallo).