---
name: fee-billing
description: "Diseña y gestiona las operaciones de facturación de comisiones de asesoramiento, desde el diseño del programa de comisiones hasta el cálculo, el cobro, el reconocimiento de ingresos y la revelación de cumplimiento. Úsala cuando el usuario pregunte por programas de comisiones por tramos o con umbrales de saldo, por la configuración del ciclo de facturación, por la valoración del AUM a efectos de facturación, por el cobro mediante adeudo directo frente a factura, por el reconocimiento de ingresos de las comisiones conforme a GAAP, por la revelación de comisiones del Formulario ADV Parte 2A o de la Reg BI, por el diagnóstico de excepciones de facturación o devoluciones, por la migración de una facturación en hojas de cálculo a sistemas automatizados, o por la previsión de ingresos por asesoramiento. Actívala también cuando los usuarios mencionen 'fee calculation', 'billing engine', 'effective fee rate', 'household billing aggregation', 'mid-period adjustment', 'billing in advance vs arrears', 'fee compression' o 'ERISA 408(b)(2)'."
---

# Facturación de comisiones de asesoramiento

## Conceptos fundamentales

### 1. Estructuras de programas de comisiones

Las firmas de asesoramiento emplean diversas estructuras de comisiones y a menudo combinan varias dentro de una misma práctica.

**Comisión fija (importe fijo en dólares).** Un importe predeterminado que se cobra por periodo con independencia del tamaño de la cuenta. Habitual en encargos de planificación financiera o en el asesoramiento bajo iguala (retainer). Es sencilla de facturar, pero está desconectada del crecimiento de los activos.

**Basada en AUM (porcentaje de los activos).** El modelo más extendido entre los asesores de inversión registrados. Se aplica un único porcentaje (p. ej., 1.00%) al valor de mercado de los activos gestionados. Es simple de comunicar, pero puede resultar caro para carteras grandes y barato para las pequeñas.

**Por tramos / con umbrales de saldo (tarifa decreciente).** Una escala gradual en la que los sucesivos tramos de activos se facturan a tipos progresivamente menores. Por ejemplo:

| Tramo | Rango de AUM | Tasa anual |
|------|-----------|-------------|
| 1 | Primeros $500,000 | 1.00% |
| 2 | Siguientes $500,000 | 0.80% |
| 3 | Siguientes $1,000,000 | 0.60% |
| 4 | Más de $2,000,000 | 0.40% |

En una escala por tramos verdadera, cada dólar se factura al tipo del tramo en el que cae. En una escala con umbrales de saldo (breakpoint), el saldo completo se factura al tipo correspondiente al tramo más alto alcanzado. La distinción es muy relevante para las cuentas grandes y debe definirse con claridad en el contrato de asesoramiento.

**Híbrida de fija más AUM.** Combina una comisión fija de planificación con un porcentaje de AUM más bajo. Útil para firmas que quieren cobrar por el trabajo de planificación con independencia del tamaño de la cartera.

**Por horas.** Cobra en función del tiempo del asesor. Rara vez se usa como único método de facturación en relaciones continuadas, pero es habitual en encargos de planificación basados en proyectos.

**Comisiones de planificación financiera.** Comisiones puntuales o recurrentes por la creación y actualización del plan, a menudo facturadas por separado de las comisiones de gestión de inversiones.

**Comisiones basadas en el rendimiento.** Solo se permiten para «clientes cualificados» conforme a la Regla 205-3 de la SEC. Con el ajuste por inflación de 2026 de la SEC (orden de abril de 2026, efectiva el 29 de junio de 2026), un cliente cualificado debe tener al menos $1.4 millones en AUM con el asesor o un patrimonio neto superior a $2.7 millones, frente a los umbrales de $1.1 millones / $2.2 millones fijados en 2021. La SEC ajusta estos umbrales por inflación cada cinco años, y los umbrales anteriores suelen seguir aplicándose a los contratos preexistentes; verifica los valores vigentes. Requiere una marca de agua alta (high-water mark) o un mecanismo similar para evitar el doble cobro después de las caídas. Rara vez la utilizan los RIA típicos por su complejidad y sus restricciones regulatorias.

**Agregación de facturación por hogar / familia.** Los activos de cuentas relacionadas (cónyuges, fideicomisos, cuentas de custodia, IRA) se combinan para determinar el tramo de comisión y, después, la comisión calculada se reparte de nuevo entre las cuentas individuales. Esto da al hogar el beneficio del precio por umbrales. La definición de la agregación (quién cuenta como «hogar») debe documentarse en el contrato de asesoramiento.

### 2. Valoración del AUM para la facturación

La exactitud y la coherencia de la valoración del AUM determinan directamente la exactitud de la facturación.

**Elección de la fecha de valoración.** Los enfoques más habituales son:
- **Valor de cierre de trimestre:** activos valorados a la última fecha hábil del trimestre de facturación. Simple y ampliamente utilizado.
- **Valor del cierre del trimestre anterior:** activos valorados al final del trimestre precedente. Evita facturar sobre las plusvalías o minusvalías no realizadas del periodo que acaba de cerrarse. Habitual en la facturación por anticipado.
- **Media del periodo:** la media de los valores diarios o de cierre de mes a lo largo del periodo de facturación. Suaviza la volatilidad, pero es operativamente compleja.

**Valor de mercado frente a coste de adquisición.** Casi todos los contratos de asesoramiento especifican el valor de mercado. El coste de adquisición infravaloraría el valor real gestionado y casi nunca se utiliza.

**Activos fuera del custodio principal.** Activos que el asesor monitoriza pero que no están custodiados en el custodio principal (p. ej., planes 401(k), cuentas de corretaje externas, rentas vitalicias). Que se incluyan en el AUM facturable depende del contrato de asesoramiento. Si se incluyen, obtener valoraciones oportunas y exactas es un reto operativo permanente.

**Rentas devengadas.** Los intereses devengados de bonos y los dividendos declarados pero no pagados pueden incluirse o excluirse. La mayoría de los flujos de custodios incluyen los intereses devengados en el valor de mercado total, por lo que lo habitual es incluirlos salvo que el programa de comisiones especifique lo contrario.

**Tratamiento del saldo deudor por margen.** Si un cliente utiliza margen, surge la cuestión de si facturar sobre los activos brutos o sobre el patrimonio neto. El contrato de asesoramiento debería especificarlo. La mayoría de las firmas factura sobre el patrimonio neto (valor de mercado bruto menos saldo de margen).

**Inclusión o exclusión del efectivo.** Algunos contratos excluyen el efectivo o las posiciones en fondos del mercado monetario del AUM facturable, sobre todo si el asesor no gestiona activamente esos saldos. Es poco habitual, pero debe gestionarse cuando se da.

**Prorrateo de cuentas nuevas.** Las cuentas abiertas a mitad de periodo exigen prorrateo. El método estándar consiste en calcular la comisión según el número de días que la cuenta estuvo abierta respecto al total de días del periodo de facturación. Algunas firmas usan un enfoque más simple y solo facturan el trimestre parcial si la cuenta se abrió antes de la mitad del periodo.

### 3. Mecánica del ciclo de facturación

**Facturación trimestral.** El ciclo dominante entre los RIA. Los trimestres de facturación suelen alinearse con los trimestres naturales (ene-mar, abr-jun, jul-sep, oct-dic), aunque algunas firmas usan trimestres fiscales.

**Facturación mensual.** Menos habitual en gestión de inversiones, pero se usa en igualas de planificación financiera o en firmas que quieren suavizar los ingresos. Exige más carga operativa.

**Facturación anual.** Se emplea ocasionalmente en acuerdos de comisión fija o exclusivamente de planificación financiera. Puede facturarse como pago único o dividirse en plazos.

**Facturación por anticipado frente a vencido.**
- **Anticipado:** las comisiones se facturan al inicio del periodo por servicios que se prestarán. Genera un pasivo por ingresos diferidos en el balance de la firma. Exige calcular devoluciones para las cuentas canceladas a mitad de periodo. Es lo más habitual entre los RIA.
- **Vencido:** las comisiones se facturan al final del periodo por servicios ya prestados. Más simple desde el punto de vista del reconocimiento de ingresos (el ingreso se devenga cuando se factura), pero retrasa el cobro. Gana popularidad por su alineación con el calendario de prestación del servicio.

**Reglas de prorrateo.** Los hechos que exigen prorrateo incluyen:
- Aperturas de cuentas a mitad de periodo
- Cierres o cancelaciones de cuentas a mitad de periodo
- Aportaciones importantes (algunas firmas aplican un umbral de materialidad, p. ej., prorratear solo las aportaciones que superen $10,000 o el 10% del valor de la cuenta)
- Reembolsos importantes (la misma lógica de umbral de materialidad)
- Traspasos entre cuentas dentro del mismo hogar (deberían ser neutros en ingresos)

La fórmula estándar de prorrateo es:

```
Prorated Fee = Full-Period Fee * (Days in Period Account Was Active / Total Days in Period)
```

**Alineación del periodo de facturación.** Cuando una firma cambia de ciclo de facturación (p. ej., de trimestral a mensual), se necesita un periodo de transición. Los clientes no deberían recibir doble facturación ni facturación insuficiente durante el cambio. Es esencial un cálculo de conciliación que compare lo facturado con el ciclo antiguo con lo adeudado con el ciclo nuevo.

### 4. Motor de cálculo de comisiones

Un cálculo sistemático de comisiones sigue estos pasos:

**Paso 1: Determinar la composición del hogar.** Identifica todas las cuentas vinculadas al hogar de facturación. Incluye todos los tipos de cuenta según el contrato de asesoramiento (individual, conjunta, IRA, Roth IRA, fideicomiso, UGMA/UTMA, cuentas de entidades).

**Paso 2: Obtener las valoraciones de las cuentas.** Extrae los valores de mercado a la fecha de valoración desde el custodio o el sistema de gestión de carteras. Aplica las exclusiones que correspondan (exclusión de efectivo, inclusión de activos fuera del custodio, neteo del saldo deudor por margen).

**Paso 3: Agregar el AUM del hogar.** Suma los valores de mercado facturables de todas las cuentas del hogar para determinar el AUM a nivel de hogar a efectos de la determinación del tramo.

**Paso 4: Aplicar el programa de comisiones.** Con el programa de comisiones asignado al hogar, calcula la comisión anual. Para un programa por tramos:

```
Household AUM: $1,800,000
Tier 1: $500,000 * 1.00% = $5,000
Tier 2: $500,000 * 0.80% = $4,000
Tier 3: $800,000 * 0.60% = $4,800
Annual Fee: $13,800
Effective Rate: 0.767%
```

**Paso 5: Convertir al periodo de facturación.** Divide la comisión anual entre el número de periodos de facturación (4 para trimestral, 12 para mensual).

```
Quarterly Fee: $13,800 / 4 = $3,450
```

**Paso 6: Aplicar excepciones y ajustes.** Comprueba si hay tipos negociados, mínimos de comisión, topes, exenciones o créditos. Aplícalos en el orden correcto (habitualmente: calcular la comisión estándar, aplicar después el tipo negociado, después el mínimo, después el tope y por último las exenciones).

**Paso 7: Repartir entre las cuentas.** Distribuye la comisión del hogar entre las cuentas individuales, normalmente pro rata por valor de mercado:

```
Account A ($900,000 / $1,800,000) = 50% * $3,450 = $1,725.00
Account B ($500,000 / $1,800,000) = 27.78% * $3,450 = $958.33
Account C ($400,000 / $1,800,000) = 22.22% * $3,450 = $766.67
```

**Paso 8: Aplicar el prorrateo.** En las cuentas abiertas o cerradas a mitad de periodo, prorratea la comisión asignada.

**Paso 9: Redondeo.** Aplica reglas de redondeo coherentes (habitualmente, redondear al céntimo más próximo). Asegúrate de que las diferencias de redondeo se asignan a una cuenta designada (normalmente la mayor) para que la suma de las comisiones a nivel de cuenta iguale exactamente la comisión del hogar.

**Paso 10: Generar la salida de facturación.** Produce el archivo de instrucciones de adeudo del custodio o la factura, el informe de detalle de facturación y el registro de la pista de auditoría.

**Aplicación de la comisión mínima.** Muchas firmas fijan una comisión mínima trimestral o anual (p. ej., $250/trimestre). Si la comisión calculada queda por debajo del mínimo, se cobra el mínimo. Debe aplicarse a nivel de hogar, no a nivel de cuenta.

**Aplicación del tope de comisión.** Menos habitual, pero a veces se ofrece para atraer cuentas grandes. Un tope garantiza que la comisión en dólares no supere un máximo con independencia del crecimiento del AUM.

**Tipos negociados.** Clientes u hogares concretos pueden tener tipos distintos del programa de comisiones publicado. El sistema de facturación debe admitir excepciones de tipo por hogar o por cuenta, manteniendo a la vez una pista de auditoría de quién autorizó la desviación y cuándo.

**Reglas de redondeo.** Define y documenta la convención de redondeo. La práctica típica redondea cada comisión de cuenta al céntimo más próximo. Asigna cualquier resto (positivo o negativo) del redondeo a la cuenta mayor del hogar.

### 5. Métodos de cobro

**Adeudo directo en la cuenta del custodio.** El método más habitual entre los RIA. El asesor envía instrucciones de adeudo de comisiones al custodio (Schwab, Fidelity, Pershing, etc.) y el custodio adeuda directamente la cuenta del cliente. Requiere:
- Autorización por escrito en el contrato de asesoramiento o en un formulario de autorización de facturación aparte
- Un formato de archivo específico de cada custodio (varía según el custodio; normalmente CSV o de ancho fijo)
- La presentación dentro de la ventana de facturación del custodio (a menudo los primeros 10-15 días hábiles del trimestre)
- El custodio envía al cliente un extracto que muestra la deducción de la comisión, lo que aporta una capa de supervisión independiente

**Facturación por factura.** El asesor envía una factura y el cliente paga con cheque, transferencia o ACH. Es más habitual en clientes institucionales, en comisiones de planificación financiera o en clientes que prefieren no autorizar adeudos directos. Aumenta la carga de gestión de las cuentas a cobrar.

**Facturación dividida entre cuentas.** Cuando un hogar tiene varias cuentas, la comisión puede adeudarse de cada cuenta en proporción a su peso en el AUM del hogar (el enfoque más común) o adeudarse íntegramente de una cuenta designada.

**Facturación desde cuentas concretas.** Algunos clientes designan una cuenta específica para el pago de comisiones. Es habitual cuando los clientes prefieren que las comisiones salgan de una cuenta sujeta a tributación (por su posible deducibilidad fiscal) y no de una cuenta de jubilación.

**Consideraciones de facturación en cuentas con ventajas fiscales.** Las comisiones pueden adeudarse de IRA y de otras cuentas con ventajas fiscales, pero hay consideraciones:
- Los adeudos de comisiones en un IRA no se tratan como distribuciones si la comisión corresponde a la gestión de inversiones de los activos del IRA
- Si la comisión cubre servicios más allá del IRA (p. ej., planificación financiera para el hogar), el adeudo puede tratarse como una distribución
- Algunos profesionales recomiendan pagar las comisiones desde cuentas sujetas a tributación cuando sea posible, porque el pago desde un IRA reduce el saldo con ventajas fiscales, mientras que el pago desde una cuenta sujeta a tributación puede ser deducible (con limitaciones)
- Las cuentas de planes ERISA tienen reglas adicionales según la guía del DOL

**Facturación por terceros.** Cuando el asesor factura a través de un TAMP (Turnkey Asset Management Platform, plataforma de gestión de activos llave en mano) o de un acuerdo de subasesoramiento, el TAMP puede encargarse de la facturación y remitir la parte del asesor. El asesor debe conciliar los ingresos recibidos con el cálculo esperado.

### 6. Excepciones y ajustes de facturación

**Exenciones de comisiones.** Las categorías habituales incluyen:
- Cuentas de empleados y de familiares de empleados (exención total o parcial)
- Cuentas de organizaciones benéficas (tipo reducido o exención total)
- Cuentas pro bono o con beca
- Cuentas por debajo de un umbral de tamaño durante un periodo inicial de puesta en marcha

Todas las exenciones deben documentarse con su autorización y su fecha de expiración (si procede).

**Tipos negociados.** Los clientes grandes o con relaciones de larga data pueden recibir tipos personalizados por debajo del programa estándar. El sistema de facturación debe almacenar la fecha de efecto, el programa negociado y la autoridad que lo aprobó.

**Programas de comisiones heredados.** Cuando una firma actualiza su programa de comisiones publicado, los clientes existentes pueden conservar el programa antiguo (grandfathering). El sistema de facturación debe admitir varios programas de comisiones activos de forma simultánea. Con el tiempo, los programas heredados generan complejidad operativa y deben revisarse periódicamente para consolidarlos.

**Ajustes retroactivos.** Se producen cuando se descubre un error después de haber procesado la facturación. El ajuste debe aplicarse en el siguiente ciclo de facturación (crédito o adeudo adicional) con documentación clara del error original, el cálculo corregido y el ajuste neto.

**Disputas de facturación.** Cuando un cliente impugna una comisión, el proceso debe incluir:
1. Acuse de recibo inmediato de la disputa
2. Recálculo y documentación detallados
3. Resolución en un plazo definido (p. ej., 30 días)
4. Si el cliente tiene razón, emitir un crédito o una devolución
5. Mantener un registro de disputas para la revisión de cumplimiento

**Devoluciones por cuentas canceladas.** En las cuentas facturadas por anticipado, calcula la parte no devengada de la comisión desde la fecha de cancelación hasta el final del periodo de facturación y emite una devolución. El contrato de asesoramiento debe especificar la metodología de devolución.

```
Refund = Quarterly Fee * (Remaining Days / Total Days in Quarter)
```

**Anulaciones de comisiones.** Anulación completa de un adeudo de comisión a nivel del custodio. Suele usarse cuando se detecta un error de facturación dentro de la ventana de anulación del custodio (a menudo el mismo día o el siguiente). Pasada la ventana de anulación, la corrección debe tramitarse como un ajuste retroactivo.

### 7. Reconocimiento de ingresos

**Tratamiento GAAP: facturación por anticipado.** Cuando las comisiones se facturan al inicio de un trimestre, la firma reconoce un pasivo (ingresos diferidos o comisiones no devengadas) en la fecha de facturación. Después, el ingreso se reconoce de forma lineal a lo largo del periodo de servicio (el trimestre). Al final del trimestre, todos los ingresos diferidos de ese periodo se han devengado y reconocido.

**Tratamiento GAAP: facturación a vencido.** El ingreso se devenga a lo largo del periodo de servicio. Al final de cada mes del trimestre, la firma reconoce un tercio de la comisión trimestral estimada como ingreso devengado. Cuando la comisión se factura y se cobra al cierre del trimestre, se revierte el devengo y se sustituye por el ingreso reconocido.

**Métricas de ingresos por cliente.** Las métricas clave incluyen:
- Ingreso medio por hogar
- Ingreso medio por cuenta
- Ingreso por asesor
- Tasa efectiva de comisión (comisiones totales / AUM total) como medida agregada

**Análisis de concentración de ingresos.** Los reguladores y la prudencia empresarial exigen ser conscientes del riesgo de concentración. Si un solo cliente o un grupo reducido de clientes representa una proporción desproporcionada de los ingresos, la firma afronta riesgo de negocio. Umbrales habituales que vigilar: ningún hogar debería superar el 5-10% de los ingresos totales.

**Previsión de ingresos.** Prevé los ingresos por asesoramiento usando:
- El AUM actual multiplicado por la tasa efectiva de comisión agregada
- Ajustes por la apreciación o depreciación esperada del mercado
- Ajustes por los activos netos nuevos esperados (crecimiento orgánico) o por la pérdida de clientes
- Ajustes por los cambios conocidos en los programas de comisiones o por renegociaciones
- Análisis de sensibilidad en escenarios de mercado alcista, base y bajista

### 8. Cumplimiento y revelación

**Revelación de comisiones en el Formulario ADV Parte 2A (folleto).** El Punto 5 del Formulario ADV Parte 2A exige revelar con claridad:
- Los programas de comisiones y cómo se calculan las comisiones
- Si las comisiones son negociables
- La frecuencia de facturación y el método de cobro
- Si las comisiones se facturan por anticipado o a vencido
- La política de devoluciones para cuentas canceladas
- Otros costes que puede soportar el cliente (comisiones de transacción del custodio, gastos de los fondos, etc.)

La revelación debe ser lo bastante detallada para que un cliente pueda entender el coste total de la relación de asesoramiento.

**Problemas de comisión sobre comisión.** Cuando un asesor cobra una comisión basada en el AUM sobre una cartera que incluye fondos de inversión o ETF, el cliente paga tanto la comisión de asesoramiento como el ratio de gastos del fondo subyacente. Esta «comisión sobre comisión» debe revelarse. Algunos asesores compensan los gastos del fondo contra la comisión de asesoramiento o utilizan las clases de participaciones de menor coste disponibles para mitigar esta cuestión.

**Revelación del coste total de propiedad.** La buena práctica (y una expectativa creciente de los reguladores) es presentar al cliente una visión completa de todos los costes: comisiones de asesoramiento, gastos de los fondos, comisiones del custodio, costes de transacción y cualquier otro cargo. Esto se alinea con la guía de la SEC sobre el deber fiduciario del asesor.

**Consideraciones de coste de la Regulación Best Interest (Reg BI).** En las firmas con doble registro, la Reg BI exige revelar las comisiones y los costes materiales y su impacto en la inversión del cliente. La comparación de costes entre cuentas de asesoramiento y cuentas de corretaje es un elemento clave.

**Revelación de comisiones de ERISA 408(b)(2).** Para los asesores que atienden planes de jubilación, la Sección 408(b)(2) de ERISA exige revelar con detalle toda la remuneración directa e indirecta recibida en relación con los servicios al plan. La revelación debe facilitarse antes de que comience el encargo y actualizarse en un plazo de 60 días desde cualquier cambio.

**Documentación de la razonabilidad de las comisiones.** Los asesores deben mantener documentación que respalde la razonabilidad de sus comisiones. Esto incluye la comparación periódica con estudios del sector (p. ej., los estudios anuales de referencia para RIA de Schwab, Fidelity o InvestmentNews), la documentación de los servicios prestados a cambio de la comisión y la consideración del coste total del cliente.

### 9. Arquitectura del sistema de facturación

**Componentes principales:**

- **Repositorio de programas de comisiones.** Una base de datos de todos los programas de comisiones (estándar y negociados), incluidas las fechas de efecto, las estructuras de tramos y los metadatos asociados. Debe admitir versiones para poder reconstruir los cálculos históricos.

- **Maestro de cuentas y hogares.** Vincula las cuentas con los hogares de facturación, asigna programas de comisiones y almacena las preferencias de facturación (método de cobro, designación de la cuenta de facturación, reglas de prorrateo).

- **Motor de valoración.** Obtiene o calcula los valores de mercado de las cuentas a la fecha de facturación. Las fuentes incluyen los archivos de posiciones del custodio, los sistemas de gestión de carteras y las entradas manuales de activos fuera del custodio.

- **Motor de cálculo.** La lógica central que ejecuta el proceso de diez pasos descrito en la sección 4. Debe gestionar todos los tipos de programa de comisiones, el prorrateo, las excepciones, los mínimos, los topes y el redondeo.

- **Generador de instrucciones de adeudo del custodio.** Produce el formato de archivo específico de cada custodio para los adeudos de comisiones. Cada custodio (Schwab, Fidelity, Pershing, el legado de TD Ameritrade, etc.) tiene sus propios requisitos de formato, plazos de presentación y procedimientos de anulación.

- **Generador de facturas.** Para los clientes facturados por factura, produce extractos con el detalle de las comisiones.

**Puntos de integración:**

- **Sistema de gestión de carteras (PMS).** El sistema de facturación extrae las valoraciones y la estructura de cuentas del PMS. En algunas plataformas (p. ej., Orion, Black Diamond, Tamarac), el motor de facturación está integrado en el PMS.
- **Custodio.** Bidireccional: el sistema de facturación envía instrucciones de adeudo al custodio y recibe de vuelta archivos de confirmación (o de rechazo).
- **CRM.** Las asignaciones de programas de comisiones y los tipos negociados pueden gestionarse en el CRM y sincronizarse con el sistema de facturación.
- **Sistema contable.** La salida de facturación alimenta los asientos de ingresos del libro mayor de la firma.

**Flujo de vista previa y aprobación de la facturación.**
1. El motor de facturación se ejecuta en modo de vista previa y produce un informe de vista previa de la facturación.
2. El personal de operaciones revisa la vista previa en busca de anomalías (comisiones inusualmente grandes, comisiones negativas, comisiones de cero dólares, comisiones que se desvían de forma significativa del periodo anterior).
3. Las excepciones se investigan y se resuelven.
4. Una persona autorizada aprueba la ejecución de facturación.
5. El motor genera las instrucciones de adeudo o las facturas definitivas.
6. Las instrucciones se presentan a los custodios.

**Pista de auditoría.** Cada ejecución de facturación debe producir una pista de auditoría completa que incluya:
- La fecha y la fuente de la valoración
- El programa de comisiones aplicado (con identificador de versión)
- El AUM del hogar y el AUM por cuenta
- El detalle del cálculo paso a paso
- Cualquier excepción, exención o ajuste aplicado
- La identidad de la persona que aprobó la ejecución de facturación
- La marca temporal de la presentación al custodio

**Informes de facturación.** Los informes estándar incluyen:
- Resumen de facturación por hogar (comisión, tasa efectiva, AUM)
- Detalle de facturación por cuenta
- Comparación periodo a periodo (variación de la comisión respecto al trimestre anterior)
- Informe de excepciones (cuentas nuevas, cuentas canceladas, variaciones grandes)
- Resumen de ingresos por asesor, equipo o sucursal
- Antigüedad de las cuentas a cobrar (para los clientes facturados por factura)

## Ejemplos resueltos

Consulta [references/examples.md](references/examples.md) para ver tres ejemplos resueltos de principio a fin: el cálculo trimestral de una comisión por tramos para un hogar con cinco cuentas, el prorrateo a mitad de trimestre por aportaciones, traspasos y cancelaciones, y la migración de la facturación en hoja de cálculo a una facturación automatizada. Cárgalo cuando el usuario necesite un recorrido numérico completo.

## Errores frecuentes

- **Confundir el precio por tramos con el precio por umbrales de saldo.** Un programa por tramos cobra cada dólar al tipo de su tramo. Un programa por umbrales de saldo cobra el saldo completo al tipo del tramo más alto alcanzado. Mezclar ambos produce errores de facturación importantes, sobre todo en cuentas grandes.
- **No prorratear los hechos a mitad de periodo.** No ajustar las comisiones por aportaciones, reembolsos o aperturas y cierres de cuentas materiales provoca sobrefacturación o infrafacturación e invita a las quejas de los clientes.
- **Ignorar la asignación del redondeo.** Cuando las comisiones por cuenta se redondean de forma independiente, la suma puede no igualar la comisión del hogar. Sin una asignación sistemática del redondeo, las pequeñas discrepancias se acumulan y crean problemas de conciliación.
- **Facturar a cuentas de jubilación por servicios que no son de jubilación.** Adeudar de un IRA comisiones de asesoramiento que cubren planificación financiera o servicios ajenos a los activos del IRA puede desencadenar una distribución sujeta a tributación. Confirma siempre que las comisiones adeudadas de cuentas con ventajas fiscales corresponden a servicios para esas cuentas.
- **Descuidar la actualización de los tipos negociados.** Cuando se actualiza un programa de comisiones pero se olvidan los clientes con tipos negociados, esos clientes pueden seguir pagando tipos obsoletos de forma indefinida. Mantén una cadencia de revisión para todos los acuerdos no estándar.
- **Revelación inadecuada de los costes de comisión sobre comisión.** No revelar que los clientes pagan tanto la comisión de asesoramiento como los gastos de los fondos subyacentes es una conclusión recurrente en las inspecciones de la SEC. Asegúrate de que el Formulario ADV Parte 2A y las comunicaciones al cliente abordan el coste total con claridad.
- **Perder la ventana de facturación del custodio.** Cada custodio tiene una ventana definida para aceptar instrucciones de adeudo de comisiones. Perderla retrasa el cobro de comisiones un trimestre entero y desordena la tesorería.
- **No conciliar las confirmaciones de los custodios.** Tras presentar las instrucciones de adeudo, el custodio devuelve un archivo de confirmación que indica qué adeudos se procesaron y cuáles se rechazaron (fondos insuficientes, cuenta cerrada, etc.). No revisar ese archivo significa que los adeudos rechazados quedan sin cobrar.
- **Errores de devolución en la facturación por anticipado al cancelar una cuenta.** Cuando una cuenta facturada por anticipado se cancela a mitad de trimestre, la firma debe una devolución prorrateada. Los cálculos de días incorrectos o el hecho de no emitir la devolución generan riesgo de cumplimiento y mala voluntad del cliente.
- **Complicar en exceso la definición de hogar.** Una agregación de hogar demasiado amplia (p. ej., incluir familiares extensos que no forman parte de la relación de asesoramiento) puede inflar los beneficios de los tramos. Una definición demasiado estrecha priva a los clientes de una agregación legítima. La definición debe coincidir con el contrato de asesoramiento.
- **Falta de pista de auditoría de la facturación.** Sin un registro detallado de cada dato de entrada y salida del cálculo, la firma no puede defender su facturación ante una disputa del cliente o una inspección regulatoria.
- **Errores de momento de reconocimiento de ingresos.** Reconocer las comisiones facturadas por anticipado como ingreso de inmediato, en lugar de diferirlas y reconocerlas de forma lineal, sobrestima los ingresos del periodo de facturación y los subestima en los periodos siguientes.

## Referencias cruzadas

- **Revelación de comisiones** (fee-disclosure): requisitos detallados de revelación de comisiones en los documentos dirigidos al cliente y en las presentaciones regulatorias.
- **portfolio-management-systems** (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca): integración entre los motores de facturación y las plataformas PMS para los datos de valoración y de cuentas.
- **Paneles de control del asesor** (advisor-dashboards): métricas de ingresos, estado de la facturación y analítica de comisiones mostradas en los paneles orientados al asesor.
- **Informes y entrega para clientes** (client-reporting-delivery): inclusión de resúmenes de comisiones y de cifras de rentabilidad neta de comisiones en los informes al cliente.
- **Política de inversión** (investment-policy): términos del programa de comisiones especificados en la declaración de política de inversión o en el contrato de asesoramiento.
- **Regulation Best Interest (Reg BI) de la SEC** (reg-bi): obligaciones de revelación de costes de la Reg BI para las firmas con doble registro.
- **Estándares fiduciarios** (fiduciary-standards): deber fiduciario de cobrar comisiones razonables y de actuar en el mejor interés del cliente en materia de costes.
- **Inversión fiscalmente eficiente** (tax-efficiency): implicaciones fiscales de la fuente de pago de las comisiones (cuentas sujetas a tributación frente a cuentas con ventajas fiscales) y consideraciones de deducibilidad.
- **Informes de rendimiento** (performance-reporting): cálculo de la rentabilidad bruta frente a neta de comisiones y el papel de unos datos de comisiones exactos.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.