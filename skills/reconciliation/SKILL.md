---
name: reconciliation
description: "Diseña y opera procesos de conciliación entre los sistemas de gestión de carteras, de custodios y de compensación. Úsala al construir un proceso de conciliación diaria de posiciones ('position reconciliation'), de efectivo ('cash reconciliation') o de operaciones ('transaction reconciliation'), al investigar discrepancias entre los registros internos y los registros del custodio, al diagnosticar patrones recurrentes de descuadres ('breaks') procedentes de acciones societarias o de diferencias de precios ('pricing differences'), al fijar umbrales de tolerancia ('tolerance thresholds') para la casación de posiciones, de efectivo o de valor de mercado, al implantar la conciliación a tres bandas ('three-way reconciliation'), al diseñar flujos de investigación de descuadres con antigüedad y escalado ('aging and escalation'), al normalizar flujos multicustodio ('multi-custodian feeds') de Schwab, Fidelity o Pershing, al conciliar la base de coste ('cost basis') o las rentas devengadas ('accrued income'), o al preparar exámenes sobre la exactitud de los libros y registros ('books and records')."
---

# Conciliación

## Conceptos básicos

### 1. Tipos de conciliación y jerarquía

La conciliación es la comparación sistemática de registros entre dos o más sistemas para identificar y resolver discrepancias. En las operaciones de valores, la conciliación garantiza que los registros internos de la firma (el libro de registro de inversiones, o IBOR) coincidan con los registros oficiales del custodio (el libro de registro oficial, u OBOR) y, cuando proceda, con los registros de la firma de compensación. La jerarquía de conciliación avanza desde el elemento de datos más fundamental (las posiciones) hasta elementos de datos cada vez más derivados.

**Conciliación de posiciones.** La conciliación fundacional. Compara el número de acciones o participaciones mantenidas de cada valor en cada cuenta entre el sistema de gestión de carteras (PMS) de la firma y el custodio. La conciliación de posiciones suele ser de tolerancia cero: cualquier diferencia en el número de acciones, por pequeña que sea, constituye un descuadre. También deben identificarse y resolverse las diferencias de acciones fraccionarias (habituales en los planes de reinversión de dividendos). La conciliación de posiciones se realiza a diario, utilizando los ficheros de fin de día del custodio comparados con el libro de posiciones del PMS.

**Conciliación de efectivo.** Compara los saldos de efectivo entre el PMS y el custodio, teniendo en cuenta el efectivo liquidado, las liquidaciones pendientes, las rentas devengadas y los cargos por comisiones pendientes. La conciliación de efectivo es más matizada que la de posiciones porque las diferencias temporales son inherentes: una operación ejecutada el día T liquida en T+1, y el PMS y el custodio pueden registrar el impacto en el efectivo en fechas distintas. Son habituales los umbrales de tolerancia de efectivo, típicamente un importe pequeño en dólares (p. ej., de $0.50 a $5.00) para absorber las diferencias de redondeo entre sistemas. Los saldos fuera de la tolerancia exigen investigación.

**Conciliación de operaciones.** Compara las operaciones individuales (negociaciones, dividendos, pagos de intereses, transferencias, comisiones) registradas en el PMS con el libro de operaciones del custodio. La conciliación de operaciones opera a nivel de operación, casando por valor, cantidad, precio, fecha de negociación y fecha de liquidación. Las operaciones no casadas en cualquiera de las dos partes constituyen descuadres. La conciliación de operaciones suele realizarse con base T+1: se compara la actividad del día anterior una vez recibido el fichero de fin de día del custodio.

**Conciliación de valor de mercado.** Compara el valor de mercado total de cada posición y de cada cuenta entre sistemas. Los descuadres de valor de mercado suelen deberse a diferencias de precios: el PMS y el custodio pueden obtener los precios de proveedores distintos o aplicar jerarquías de precios distintas para valores poco negociados o ilíquidos. La tolerancia de valor de mercado suele expresarse en puntos básicos (p. ej., 5-10 puntos básicos del valor de la cuenta) en lugar de en dólares absolutos, porque una diferencia de $100 en una cuenta de $50,000 es más significativa que una diferencia de $100 en una cuenta de $5,000,000.

**Conciliación de rentas devengadas.** Compara los intereses devengados de las posiciones de renta fija y los dividendos declarados pero no pagados. Las diferencias de rentas devengadas surgen con frecuencia por diferencias en la convención de cómputo de días (actual/actual frente a 30/360), por el desfase entre la fecha ex y la fecha de registro, o por un tratamiento distinto de los bonos en situación de impago. Esta conciliación es especialmente importante en carteras con mucho peso de renta fija, donde las rentas devengadas son un componente material del valor total.

**Conciliación de la base de coste.** Compara la base de coste a nivel de lote fiscal de cada posición entre el PMS y el custodio. Las discrepancias de base de coste están entre las más difíciles de resolver, porque pueden proceder de acciones societarias históricas (splits, fusiones, escisiones, ajustes por devolución de capital) que se tramitaron de forma distinta en cada sistema. Dado que el custodio reporta la base de coste al IRS en el Formulario 1099-B, las discrepancias de base de coste pueden dar lugar a un reporte fiscal incorrecto si no se resuelven. La conciliación de la base de coste suele realizarse con menos frecuencia que la de posiciones —mensual o trimestral—, pero con tolerancia cero a las discrepancias.

### 2. Conciliación a tres bandas

Para las firmas de asesoramiento que utilizan un sistema de gestión de carteras separado tanto del custodio como de cualquier firma de compensación, la conciliación a tres bandas es el estándar de práctica. Los tres registros que se comparan son:

**Sistema del asesor (PMS / contabilidad de cartera).** El libro de registro de inversiones (IBOR) de la firma, mantenido en el sistema de gestión de carteras (Orion, Black Diamond, Tamarac, Addepar o similar). Es el registro que la firma utiliza para los informes de rentabilidad, la facturación, el rebalanceo y las comunicaciones orientadas al cliente. El sistema del asesor refleja el entendimiento de la firma sobre lo que posee cada cliente.

**Registros del custodio.** El libro de registro oficial (OBOR), mantenido por el custodio (Schwab, Fidelity, Pershing o similar). Es el registro legalmente autoritativo de los activos del cliente. El custodio es responsable de la custodia de los activos, de la liquidación de las operaciones y del reporte al IRS. Cuando el sistema del asesor y el custodio discrepan, se presume correcto el registro del custodio salvo que la firma pueda demostrar lo contrario.

**Registros de la firma de compensación.** Para las firmas que compensan a través de una entidad separada (bróker-dealers introductores que compensan a través de una firma de compensación corresponsal), la firma de compensación mantiene su propio registro de posiciones y operaciones. La firma de compensación tramita las liquidaciones, mantiene los cálculos de margen y genera los estados de cuenta de los clientes. En un acuerdo plenamente revelado, los registros de la firma de compensación deberían coincidir con los del custodio, pero pueden surgir discrepancias por el momento temporal, la tramitación de acciones societarias o errores en los flujos de datos.

**Fuente autoritativa por elemento de datos.** Distintos sistemas actúan como fuente autoritativa para distintos elementos de datos:

| Elemento de datos | Fuente autoritativa | Motivo |
|---|---|---|
| Número de acciones/participaciones | Custodio | El custodio mantiene los valores en custodia legal |
| Saldo de efectivo liquidado | Custodio | El custodio controla la cuenta de efectivo |
| Detalles de ejecución de la operación | Bróker ejecutor / custodio | La operación se produjo en su plataforma |
| Base de coste (para el reporte fiscal) | Custodio | El custodio reporta el 1099-B al IRS |
| Rentabilidades de la cartera | Sistema del asesor (PMS) | El PMS mantiene la metodología de cálculo |
| Asignación de modelo y desviación | Sistema del asesor (PMS) | El PMS gestiona el proceso de inversión |
| Baremo de comisiones y facturación | Sistema del asesor (PMS) | El PMS calcula las comisiones según el contrato de asesoramiento |
| Elecciones en acciones societarias | Custodio | El custodio tramita el evento |

**Frecuencia de conciliación.** Las frecuencias estándar son:
- Conciliación de posiciones: diaria (al final de cada día hábil)
- Conciliación de efectivo: diaria
- Conciliación de operaciones: T+1 (un día hábil después de la operación o el evento)
- Conciliación de valor de mercado: diaria
- Conciliación de rentas devengadas: diaria o semanal, según la composición de la cartera
- Conciliación de la base de coste: mensual o trimestral

### 3. Identificación de descuadres

Un descuadre es cualquier discrepancia identificada durante la conciliación entre dos o más registros. La identificación de descuadres es el proceso de detectar, clasificar y priorizar los descuadres para su investigación y resolución.

**Umbrales de tolerancia.** No todas las discrepancias justifican una investigación. Los umbrales de tolerancia definen la discrepancia mínima que constituye un descuadre reportable:

| Tipo de conciliación | Tolerancia típica | Justificación |
|---|---|---|
| Posiciones (acciones/participaciones) | Cero (se exige coincidencia exacta) | Cualquier diferencia de acciones indica una operación omitida o errónea |
| Saldo de efectivo | $0.50 - $5.00 | Se esperan pequeñas diferencias de redondeo entre sistemas |
| Valor de mercado | 5-10 puntos básicos del valor de la cuenta | Las diferencias de fuente de precios crean pequeñas discrepancias de valor |
| Rentas devengadas | $0.01 - $1.00 | Las convenciones de cómputo de días y de redondeo varían entre sistemas |
| Base de coste | Cero (se exige coincidencia exacta) | Cualquier diferencia de base afecta a la exactitud del reporte fiscal |
| Casación de operaciones | Coincidencia exacta en los campos clave | Las operaciones no casadas exigen investigación |

**Categorización de descuadres.** Los descuadres se clasifican por causa raíz para permitir el análisis de patrones y la remediación sistémica:

- **Diferencias temporales.** La categoría más común. Surgen cuando el PMS y el custodio registran el mismo evento en fechas distintas. Ejemplos: una operación ejecutada al final del día puede aparecer en el PMS en la fecha de negociación pero en el fichero del custodio al día siguiente; un dividendo puede registrarse en el custodio en la fecha de pago pero en el PMS en la fecha de registro. Los descuadres temporales suelen resolverse por sí solos en uno o dos días hábiles.
- **Diferencias de precios.** Se producen cuando el PMS y el custodio utilizan fuentes de precios distintas o aplican jerarquías de precios distintas. Son más comunes en renta fija, renta variable internacional (con diferencias de tipo de cambio) y valores ilíquidos o poco negociados.
- **Diferencias por acciones societarias.** Surgen cuando una acción societaria (split de acciones, fusión, escisión, reinversión de dividendos) se tramita en un sistema pero no en el otro, o se tramita con términos distintos (relación de canje distinta, fecha de efecto distinta). Las acciones societarias son la mayor causa individual de descuadres de posición que no se resuelven por sí solos.
- **Operaciones omitidas.** Una operación aparece en un sistema pero no en el otro. Causas habituales: una operación colocada directamente en el custodio sin pasar por el PMS, un asiento manual en un sistema, o un fallo del flujo de datos que descartó una operación.
- **Operaciones duplicadas.** La misma operación se registra dos veces en un sistema. Puede deberse a un reprocesamiento del flujo de datos, a una entrada manual combinada con un flujo automatizado o a errores del sistema durante la tramitación de acciones societarias.
- **Problemas de calidad de datos.** Los identificadores de valores no coinciden entre sistemas (cambios de CUSIP, cambios de ticker), los números de cuenta se mapean incorrectamente o los errores de análisis de los flujos de datos corrompen los valores de los campos.

**Niveles de gravedad de los descuadres.** Los descuadres se priorizan en función de su impacto operativo:

- **Crítico (resolución obligatoria el mismo día).** Descuadres de posición que afectan a los informes dirigidos al cliente o a una facturación inminente, descuadres de efectivo que superan un umbral material (p. ej., $10,000) y cualquier descuadre que afectaría a una operación si se dejara sin resolver.
- **Alto (resolución obligatoria en dos días hábiles).** Descuadres de posición en cualquier valor negociado activamente, descuadres de valor de mercado que superan la tolerancia y operaciones no casadas del día anterior.
- **Medio (resolución obligatoria en cinco días hábiles).** Diferencias de rentas devengadas, discrepancias de base de coste identificadas en la conciliación periódica y descuadres de precios en valores menos líquidos.
- **Bajo (resolución dentro del ciclo mensual en curso).** Diferencias menores de redondeo dentro de la tolerancia, diferencias temporales conocidas que se espera que se resuelvan por sí solas y discrepancias informativas que no afectan a los informes ni a la facturación.

### 4. Flujos de resolución de descuadres

Una vez identificado y categorizado un descuadre, este entra en un flujo de resolución estructurado. Una resolución eficaz de descuadres combina el rigor de la investigación con la eficiencia operativa.

**Procedimientos de investigación.** La secuencia de investigación estándar para un descuadre de posición es:

1. Verificar que el descuadre no es una diferencia temporal conocida, comprobando las operaciones pendientes y la actividad sin liquidar en ambos sistemas.
2. Revisar el historial de operaciones del valor afectado tanto en el PMS como en el custodio para identificar el punto de divergencia: la primera fecha en la que los registros discrepan.
3. Comprobar si hay acciones societarias no tramitadas revisando el calendario de acciones societarias del valor y confirmando que todas las acciones obligatorias se han aplicado en ambos sistemas.
4. Comprobar si hay operaciones omitidas o duplicadas comparando el registro de operaciones del PMS con el fichero de confirmaciones de operaciones del custodio para las fechas relevantes.
5. Verificar el mapeo de identificadores de valores: confirmar que el CUSIP, el ISIN o el ticker del PMS se mapean correctamente al maestro de valores del custodio.
6. Si la causa sigue sin identificarse, presentar una consulta al custodio solicitando su historial de operaciones del valor y de la cuenta durante el periodo en cuestión.

**Causas habituales de descuadre y sus resoluciones.**

| Causa del descuadre | Resolución |
|---|---|
| Split de acciones no tramitado | Aplicar el split en el PMS (ajustar acciones y base de coste) |
| Reinversión de dividendos omitida | Añadir la operación de reinversión en el PMS |
| Operación colocada directamente en el custodio | Introducir la operación retroactivamente en el PMS |
| Fallo del flujo de datos (operación descartada) | Reimportar el fichero del custodio de la fecha afectada |
| Entrada duplicada de una operación | Eliminar el duplicado del PMS |
| Cambio de CUSIP (acción societaria) | Actualizar el mapeo del valor en el PMS |
| Diferencia de precios | Actualizar la fuente de precios del PMS o sobrescribir el precio |
| Momento de registro del efectivo | Confirmar que el descuadre se resuelve al día siguiente; marcar como temporal |

**Antigüedad y escalado de los descuadres.** Los descuadres sin resolver deben seguirse por antigüedad. El reloj de antigüedad comienza en la fecha en que el descuadre se identifica por primera vez. Las reglas de escalado garantizan que los descuadres que envejecen reciban atención de la dirección:

- 0-2 días hábiles: el analista de operaciones investiga y resuelve.
- 3-5 días hábiles: escalar al supervisor de operaciones. El supervisor revisa las notas de investigación y puede reasignar el caso u orientar al analista.
- 6-10 días hábiles: escalar al responsable de operaciones. Se exige una explicación por escrito de por qué el descuadre sigue abierto.
- Más de 10 días hábiles: escalar al director de operaciones (COO) o al director de cumplimiento normativo (CCO). Los descuadres de esta antigüedad pueden indicar un problema sistémico que exige implicar a proveedores o cambiar sistemas.

**Documentación de la resolución.** Todo descuadre resuelto debe documentarse con: la fecha en que se identificó el descuadre, la categoría del descuadre, la determinación de la causa raíz, la acción correctiva adoptada, el sistema en el que se realizó la corrección, la fecha de resolución y la identidad de la persona que lo resolvió. Esta documentación forma parte de los libros y registros de la firma y está sujeta a examen regulatorio.

**Análisis de patrones recurrentes de descuadres.** Los equipos de operaciones deben revisar periódicamente (semanal o mensualmente) los datos de descuadres para identificar patrones recurrentes. Si el mismo tipo de descuadre se produce repetidamente en el mismo valor, la misma cuenta o el mismo flujo de datos, la causa raíz es probablemente sistémica y no transaccional. Las causas sistémicas exigen cambios de proceso o de sistema, no correcciones manuales repetidas. Ejemplos de patrones sistémicos: un flujo de un custodio concreto descarta sistemáticamente las acciones fraccionarias, un tipo de valor específico (p. ej., acciones ordinarias extranjeras) siempre presenta descuadres de precios, o las acciones societarias de un emisor concreto se retrasan de forma sistemática.

### 5. Automatización de la conciliación

La conciliación manual —comparar registros a mano en hojas de cálculo— es propensa a errores, consume mucho tiempo y no escala. La automatización de la conciliación reduce el esfuerzo manual, aumenta la exactitud y permite el procesamiento basado en excepciones, en el que la atención humana se dirige únicamente a los descuadres reales.

**Motores de casación automatizada.** El software de conciliación compara registros de dos o más fuentes mediante reglas de casación configurables. El motor de casación ingiere los ficheros de datos de cada fuente, normaliza los datos a un formato común, aplica las reglas de casación para emparejar registros y marca como excepciones los elementos no casados o fuera de tolerancia.

**Resolución automática basada en reglas.** Más allá de la casación, los sistemas de conciliación avanzados pueden resolver automáticamente ciertas categorías de descuadres sin intervención humana:
- Los descuadres temporales que siguen un patrón conocido (p. ej., una operación aparece en el fichero del custodio un día después de aparecer en el PMS) pueden resolverse automáticamente si el asiento de contrapartida aparece dentro de una ventana definida.
- Las diferencias de redondeo dentro de la tolerancia pueden resolverse automáticamente y quedar registradas.
- Las diferencias conocidas de fuente de precios para tipos de valores específicos pueden resolverse automáticamente aceptando el precio del custodio como autoritativo.

Las reglas de resolución automática deben diseñarse con cuidado y auditarse periódicamente para garantizar que no enmascaran descuadres reales. Cada elemento resuelto automáticamente debe quedar registrado para su revisión.

**Procesamiento basado en excepciones.** El modelo operativo de un programa de conciliación maduro se basa en excepciones: el sistema automatizado se encarga de la casación y la resolución automática de los elementos rutinarios, y los analistas humanos se centran exclusivamente en las excepciones. Este modelo reduce drásticamente el volumen de elementos que requieren revisión manual y permite que los equipos de operaciones escalen sin un crecimiento proporcional de la plantilla.

Un programa de conciliación bien automatizado se fija los siguientes objetivos de referencia:
- Tasa de casación automática (posiciones): 97-99% de los registros de posición casan sin intervención
- Tasa de casación automática (operaciones): 90-95% de las operaciones casan sin intervención
- Tasa de excepciones: 1-5% de los registros requieren revisión humana
- Tasa de resolución en el mismo día: 80%+ de las excepciones resueltas el día en que se identifican
- Antigüedad de descuadres superior a 5 días: menos del 0.5% del total de cuentas

**Normalización de datos entre fuentes.** Un requisito previo crítico para la casación automatizada es la normalización de datos: transformar los registros de distintas fuentes a un formato común. Los retos de normalización incluyen:
- Identificadores de valores: el PMS puede usar CUSIP mientras que el custodio usa ISIN o identificadores propietarios. El sistema de conciliación debe mantener una tabla de referencias cruzadas.
- Identificadores de cuenta: el número de cuenta del PMS puede diferir del número de cuenta del custodio. Se requiere una tabla de mapeo.
- Códigos de tipo de operación: cada sistema usa sus propios códigos para compras, ventas, dividendos, etc. Una tabla de traducción convierte los códigos específicos de cada fuente a una taxonomía estándar.
- Formatos y convenciones de fecha: distintos sistemas pueden usar formatos de fecha distintos (MM/DD/YYYY frente a YYYY-MM-DD) o convenciones de fecha distintas (fecha de negociación frente a fecha de liquidación).
- Convenciones de signo: un sistema puede representar las ventas como cantidades negativas mientras que otro usa cantidades positivas con un indicador de dirección separado.

**Programación de la conciliación.** El ciclo diario de conciliación sigue un calendario predecible:
1. Los ficheros de fin de día del custodio se generan tras el cierre del mercado y el procesamiento de las liquidaciones (normalmente están disponibles entre la medianoche y las 6:00 de la mañana del siguiente día hábil).
2. El sistema de conciliación ingiere los ficheros del custodio y los datos de fin de día del PMS.
3. Se ejecuta la casación automatizada (normalmente se completa a las 7:00-8:00 de la mañana).
4. Se generan los informes de excepciones y se distribuyen a los analistas de operaciones.
5. Los analistas investigan y resuelven las excepciones durante la jornada.
6. Las excepciones resueltas se documentan y se cierran.
7. Se elabora un informe de estado de la conciliación de fin de día para la revisión de la dirección.

**Tasa de STP de la conciliación.** La tasa de procesamiento directo (STP) mide el porcentaje de elementos de conciliación que recorren todo el proceso —desde la ingesta de datos hasta la casación y la resolución— sin intervención manual. Una tasa de STP alta indica una operación de conciliación bien automatizada y bien configurada. Referencias del sector para operaciones maduras: tasa de STP del 95-99% en la conciliación de posiciones, del 85-95% en la conciliación de operaciones y del 90-97% en la conciliación de efectivo.

### 6. Conciliación de acciones societarias

Las acciones societarias son la causa individual más frecuente de descuadres de posición que exigen resolución manual. Una acción societaria es cualquier evento iniciado por el emisor de un valor que afecta a los términos, la estructura o la titularidad del valor, incluyendo splits de acciones, contrasplits, fusiones, adquisiciones, escisiones, ofertas públicas de adquisición, ofertas de derechos, dividendos (en efectivo y en acciones) y distribuciones por devolución de capital.

**Por qué las acciones societarias causan descuadres.** Las acciones societarias son problemáticas para la conciliación porque:
- El custodio y el PMS pueden tramitar la misma acción en fechas distintas, especialmente cuando el evento tiene varias fechas hito (anuncio, registro, fecha ex, fecha de pago, fecha de efecto).
- Las acciones voluntarias (ofertas públicas de adquisición, ofertas de derechos) exigen una elección del titular de la cuenta. Si la elección se registra en un sistema pero no en el otro, la posición diverge.
- Las acciones complejas (fusiones con contraprestación mixta —parte en efectivo, parte en acciones—; escisiones con tratamiento de acciones fraccionarias) exigen una tramitación en varios pasos que puede gestionarse de forma distinta entre sistemas.
- Algunas plataformas de PMS tramitan las acciones societarias automáticamente a partir del flujo de datos del custodio, mientras que otras exigen entrada manual. Si la entrada manual se retrasa o se realiza incorrectamente, se produce un descuadre.

**Momento de tramitación de los eventos de acciones societarias.** El equipo de conciliación debe seguir el ciclo de vida de cada acción societaria:
- **Fecha de anuncio:** el emisor anuncia la acción. El PMS debe registrar el evento pendiente.
- **Fecha de registro:** la fecha en la que se determinan los accionistas registrados. Afecta a quién recibe los beneficios de la acción.
- **Fecha ex:** la primera fecha en la que el valor cotiza sin el beneficio de la acción (p. ej., sin el dividendo o el split). El custodio suele ajustar las posiciones a partir de la fecha ex.
- **Fecha de pago / fecha de efecto:** la fecha en la que la acción surte efecto (se paga el efectivo, se entregan las nuevas acciones, se cierra la fusión).

**Conciliación de acciones voluntarias frente a obligatorias.** Las acciones obligatorias (splits, fusiones, dividendos en efectivo) se aplican automáticamente a todos los titulares y deben tramitarse en ambos sistemas sin intervención a nivel de cuenta. Las acciones voluntarias (ofertas públicas de adquisición, ejercicio de derechos, elecciones de reinversión de dividendos) exigen decisiones por cuenta y son una categoría de mayor riesgo de descuadre, porque la elección debe registrarse de forma coherente en todos los sistemas.

**Conciliación de dividendos y rentas.** Los dividendos en efectivo son la acción societaria más frecuente. La conciliación verifica: que se aplicó el importe correcto por acción, que el número de acciones a la fecha de registro coincide, que el importe total del dividendo (importe por acciones) coincide y que el pago se registró en la fecha correcta. La reinversión de dividendos (DRIP) es una fuente común de descuadres de acciones fraccionarias, porque el PMS y el custodio pueden calcular la reinversión de forma ligeramente distinta según el precio utilizado.

**Verificación de ajustes por split de acciones y por fusión.** Una vez tramitado un split o una fusión, el equipo de conciliación debe verificar: que el nuevo número de acciones es igual al número antiguo multiplicado por la relación del split (o la relación de canje en las fusiones), que la base de coste por acción se ha ajustado de forma inversa al ajuste de acciones y que las acciones fraccionarias o los pagos en efectivo sustitutivo se registran correctamente.

### 7. Conciliación multicustodio

Muchas firmas de asesoramiento custodian los activos de sus clientes en dos o más custodios (p. ej., Schwab y Fidelity, o un custodio principal y una sociedad fiduciaria). Las operaciones multicustodio introducen complejidad adicional en la conciliación.

**Agregación de posiciones entre custodios.** El PMS debe mantener una vista unificada de todas las posiciones en todos los custodios, lo que exige una conciliación separada frente a los registros de cada custodio. Un descuadre de posición en un custodio no afecta a la conciliación en otro, pero el PMS debe atribuir correctamente cada posición al custodio correspondiente.

**Conciliación de activos mantenidos fuera.** Los activos que el asesor supervisa pero no gestiona (p. ej., planes 401(k) del empleador, cuentas de corretaje externas, rentas vitalicias) plantean un reto de conciliación porque: la fuente de datos suele ser un flujo de agregación (Plaid, Yodlee, ByAllAccounts) en lugar de un flujo directo del custodio, los datos pueden llegar con uno a tres días de retraso, los datos de posición pueden carecer de la granularidad necesaria para una conciliación precisa (p. ej., sin base de coste a nivel de lote) y las conexiones de los flujos pueden romperse cuando cambian las credenciales del cliente o la institución actualiza su proceso de acceso. Los activos mantenidos fuera suelen conciliarse con menor frecuencia (semanal o mensual) y con tolerancias más amplias que los activos gestionados, porque la calidad de los datos no permite una casación diaria de tolerancia cero.

**Formatos y horarios de los flujos de datos de los custodios.** Cada custodio entrega los datos en su propio formato y según su propio calendario:

| Custodio | Formato de fichero típico | Hora típica de entrega | Notas |
|---|---|---|---|
| Schwab | CSV, diseño propietario | 2:00-5:00 AM ET | Flujo de Schwab Advisor Center |
| Fidelity | CSV, diseño propietario | 1:00-4:00 AM ET | Flujo de datos de Wealthscape |
| Pershing | Ancho fijo y CSV | 3:00-6:00 AM ET | Flujo de NetX360 |

**Retos de normalización entre custodios.** Al conciliar entre varios custodios, el sistema de conciliación debe normalizar: los identificadores de valores (un custodio puede usar CUSIP mientras que otro usa un ID propietario), los códigos de tipo de operación (cada custodio tiene su propia taxonomía para negociaciones, dividendos, comisiones y transferencias), los formatos de número de cuenta, las representaciones de fecha y hora, y la terminología y las convenciones de tramitación de acciones societarias. Mantener y actualizar estos mapeos de normalización es una tarea operativa continua.

### 8. Requisitos regulatorios y fiduciarios

La conciliación no es solo una buena práctica operativa: se sustenta en requisitos regulatorios y obligaciones fiduciarias concretos.

**Regla 204-2 de la SEC (libros y registros de los asesores).** La Regla 204-2 de la Ley de Asesores de Inversión de 1940 exige que los asesores de inversión registrados ante la SEC mantengan libros y registros exactos, incluidos los registros de todas las operaciones de valores, las posiciones de las cuentas de los clientes y la documentación de respaldo. Aunque la regla no impone explícitamente un proceso de conciliación diaria, la obligación de mantener registros exactos exige de facto una conciliación periódica frente a los registros oficiales del custodio. Un asesor que informa a los clientes de posiciones o rentabilidades basándose en registros internos sin conciliar corre el riesgo de producir comunicaciones inexactas al cliente, lo que constituye un incumplimiento del deber fiduciario del asesor y una posible infracción de las disposiciones antifraude de la Sección 206.

**Deber fiduciario de mantener registros exactos.** Los asesores de inversión tienen un deber fiduciario con sus clientes, que incluye el deber de proporcionar información exacta. La conciliación es el mecanismo operativo que garantiza esa exactitud. Si los registros internos de un asesor divergen de los del custodio y el asesor se apoya en sus registros internos para facturar, informar de rentabilidades o tomar decisiones de inversión, puede estar facturando incorrectamente (cobrando de más o de menos), reportando cifras de rentabilidad incorrectas (induciendo a error al cliente) o tomando decisiones de inversión basadas en datos de posición incorrectos (incumpliendo el deber de cuidado). Los reguladores han iniciado acciones de supervisión contra asesores cuya falta de conciliación dio lugar a informes o facturaciones inexactos para los clientes.

**Requisitos de conciliación de ERISA.** Para los asesores que gestionan activos de planes de jubilación cubiertos por ERISA, el estándar fiduciario es más exigente. Los fiduciarios de ERISA deben mantener registros exactos de los activos del plan y garantizar que todas las operaciones se registren correctamente. Las discrepancias de conciliación que afectan a la valoración de los activos del plan pueden dar lugar a saldos de cuenta de los partícipes incorrectos, a cálculos de prestaciones incorrectos y a un incumplimiento del deber fiduciario de ERISA. Las auditorías del DOL a los proveedores de servicios de planes de jubilación examinan sistemáticamente los procesos de conciliación.

**Obligaciones de exactitud en los informes al cliente.** Los informes al cliente —ya sean estados de cuenta trimestrales, resúmenes de rentabilidad o vistas del portal en línea— deben reflejar datos exactos y conciliados. Las prioridades de examen de la SEC han citado repetidamente la exactitud de los informes al cliente como área de atención. Las firmas que generan informes de clientes a partir de datos sin conciliar corren el riesgo de distribuir información engañosa, lo que puede desencadenar acciones de supervisión al amparo de las disposiciones antifraude de la Ley de Asesores de Inversión.

**Implicaciones de SOC 1 / SOC 2.** Muchas firmas de asesoramiento y sus proveedores de servicios se someten a exámenes SOC (System and Organization Controls). Los informes SOC 1 cubren los controles relevantes para el reporte financiero, y los informes SOC 2 cubren la seguridad, la disponibilidad, la integridad del procesamiento, la confidencialidad y la privacidad. Los procesos de conciliación son un control clave que se prueba tanto en los exámenes SOC 1 como en los SOC 2. El examinador evalúa si la conciliación se realiza con la frecuencia exigida, si los descuadres se investigan y resuelven dentro de los plazos definidos, si se siguen los procedimientos de escalado y si el proceso de conciliación está documentado y es auditable. Un fallo en el control de conciliación puede dar lugar a una opinión SOC con salvedades, lo que puede acarrear consecuencias empresariales posteriores (los clientes y los clientes potenciales pueden exigir un informe SOC sin salvedades).

## Ejemplos resueltos

Tres ejemplos resueltos —un diseño de conciliación diaria multicustodio (calendario de ingesta, reglas de resolución automática, documentación SOC 2 y objetivos de KPI), una investigación de la causa raíz de un patrón de descuadres por acciones societarias (momento de entrega del proveedor, lagunas de efectivo sustitutivo, base de las escisiones) y una implantación de automatización de la conciliación con procesamiento basado en excepciones— están en [references/examples.md](references/examples.md); cárgalo al diseñar o diagnosticar un programa de conciliación concreto.

## Errores frecuentes

- **Aceptar descuadres temporales sin verificación.** Es tentador clasificar todos los descuadres como «temporales» y dar por supuesto que se resolverán por sí solos. Aunque las diferencias temporales son frecuentes, etiquetar un descuadre real como diferencia temporal retrasa su resolución y puede permitir que el descuadre se agrave. Todo descuadre clasificado como temporal debe verificarse para comprobar que se ha resuelto dentro de la ventana esperada (típicamente uno o dos días hábiles). Si no se resuelve, debe reclasificarse e investigarse.
- **Conciliar posiciones pero no efectivo ni operaciones.** Las firmas que solo concilian posiciones pasan por alto los descuadres de efectivo (que pueden indicar dividendos omitidos, cargos por comisiones incorrectos o movimientos de efectivo no autorizados) y los descuadres de operaciones (que pueden indicar operaciones colocadas fuera del PMS o asientos duplicados). Un programa de conciliación completo cubre las tres dimensiones.
- **Apoyarse en el PMS como fuente de la verdad.** El registro legalmente autoritativo de los activos del cliente es el custodio, no el PMS. Cuando se identifica un descuadre, la presunción por defecto debe ser que el custodio tiene razón y que el PMS necesita actualizarse, salvo que la firma tenga pruebas de lo contrario (como un error de tramitación del custodio confirmado por el propio proceso de consulta del custodio).
- **Ignorar la conciliación de la base de coste.** Como los descuadres de base de coste no afectan a los recuentos de posiciones actuales ni a los valores de mercado, pueden postergarse hasta la temporada fiscal, cuando se vuelven urgentes. Para entonces, las discrepancias históricas de base de coste pueden tener meses o años de antigüedad y ser extremadamente difíciles de resolver. Una conciliación periódica de la base de coste (mensual o trimestral) evita este problema.
- **Fijar tolerancias de resolución automática demasiado amplias.** Las reglas de resolución automática demasiado generosas pueden enmascarar descuadres reales. Por ejemplo, resolver automáticamente diferencias de efectivo de hasta $100 puede ocultar un patrón de pagos de dividendos omitidos. Los umbrales de resolución automática deben ser lo más estrechos que sea práctico, y los elementos resueltos automáticamente deben muestrearse periódicamente para comprobar su exactitud.
- **No seguir la evolución de los descuadres a lo largo del tiempo.** Una operación de conciliación que resuelve los descuadres de cada día individualmente pero nunca analiza los patrones a lo largo del tiempo corregirá una y otra vez los mismos tipos de descuadre sin abordar su causa sistémica. El análisis mensual de la tendencia de descuadres es esencial para la mejora continua.
- **Descuidar la tramitación de acciones societarias como dato de entrada de la conciliación.** Las acciones societarias son la principal causa de descuadres no temporales. Las firmas que tratan la tramitación de acciones societarias y la conciliación como funciones separadas pierden la oportunidad de prevenir descuadres garantizando una tramitación oportuna y exacta de las acciones societarias aguas arriba del ciclo de conciliación.
- **Invertir poco en la normalización de datos.** La automatización de la conciliación vale tanto como la capa de normalización de datos que la sustenta. Si los identificadores de valores, los códigos de operación o los mapeos de cuentas están incompletos o son incorrectos, el motor de casación generará falsas excepciones que harán perder tiempo a los analistas y erosionarán la confianza en el sistema.
- **No documentar las resoluciones de descuadres a efectos de auditoría.** Los auditores SOC y los examinadores de la SEC esperan ver documentación de cada descuadre: cuándo se identificó, qué lo causó, qué acción correctiva se adoptó y cuándo se resolvió. Desde la perspectiva del auditor, las resoluciones no documentadas equivalen a descuadres sin resolver.
- **Tratar la conciliación como una función puramente operativa.** Los resultados de la conciliación afectan directamente al cumplimiento normativo (libros y registros exactos), a los informes al cliente (rentabilidades y posiciones exactas) y a los ingresos (facturación exacta). El director de cumplimiento normativo y la dirección de la firma deben recibir informes periódicos de conciliación y participar cuando las tasas de descuadres se deterioren o se identifiquen problemas sistémicos.

## Referencias cruzadas

- **Sistemas de gestión de carteras** (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca): el PMS es uno de los sistemas principales que se concilian. La skill del PMS cubre la contabilidad de cartera, los flujos de datos de los custodios y el proceso de identificación de descuadres desde la perspectiva del PMS. Esta skill cubre el diseño y la operación del programa de conciliación en sentido amplio.
- **Liquidación y compensación** (skill settlement-clearing, de esta biblioteca): los procesos de liquidación y compensación generan las operaciones que después se concilian. Los fallos de liquidación de operaciones y las discrepancias de compensación son una fuente de descuadres de conciliación.
- **Acciones societarias** (plugin corporate-actions del catálogo original, no incluida en esta biblioteca): la tramitación de acciones societarias es la principal causa de descuadres de conciliación no temporales. La skill de acciones societarias cubre la tramitación de los eventos; esta skill cubre la conciliación de los resultados de las acciones societarias entre sistemas.
- **Libros y registros** (skill books-and-records, de esta biblioteca): la Regla 204-2 de la SEC y las Reglas 17a-3/17a-4 establecen las obligaciones de conservación de registros que la conciliación respalda. La documentación de la conciliación es en sí misma parte de los libros y registros de la firma.
- **Mantenimiento de cuentas** (plugin account-maintenance del catálogo original, no incluida en esta biblioteca): los cambios a nivel de cuenta (cambios de nombre, actualizaciones de dirección, cambios de beneficiario, nuevos registros de cuenta) pueden causar discrepancias de datos entre sistemas si no se sincronizan, generando descuadres de conciliación.
- **Informes de rendimiento** (skill performance-reporting, de esta biblioteca): los cálculos de rentabilidad dependen de datos de posiciones y operaciones exactos y conciliados. Los descuadres de conciliación sin resolver pueden producir cifras de rentabilidad incorrectas en los informes al cliente.
- **Riesgo operacional** (skill operational-risk, de esta biblioteca): los fallos de conciliación son una categoría de riesgo operacional. La skill de riesgo operacional cubre el marco de gestión de riesgos en sentido amplio; esta skill cubre los controles de conciliación concretos que mitigan el riesgo de exactitud de los datos.
- **Facturación de comisiones de asesoramiento** (skill fee-billing, de esta biblioteca): la facturación de comisiones de asesoramiento depende de cifras de AUM exactas, que a su vez dependen de datos de posiciones y de valor de mercado conciliados. Facturar sobre datos sin conciliar implica el riesgo de cobrar de más o de menos a los clientes.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
