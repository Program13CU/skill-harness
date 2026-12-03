---
name: portfolio-management-systems
description: "Selecciona, configura y opera sistemas de gestión de carteras para firmas de asesoramiento, abarcando carteras modelo, gestión UMA/sleeve, monitorización de la desviación, rebalanceo y flujos de datos de custodios. Úsala cuando el usuario pregunte sobre cómo elegir una plataforma PMS, crear o distribuir carteras modelo, implementar una gestión UMA o basada en sleeves, fijar umbrales de monitorización de la desviación, agregar activos en custodia externa (held-away), conciliar el PMS con los registros del custodio, configurar la facturación basada en el PMS o resolver problemas en los flujos de datos de custodios. Actívala también cuando los usuarios mencionen 'portfolio management system', 'Orion', 'Black Diamond', 'Tamarac', 'Addepar', 'Advent APX', 'model portfolio', 'sleeve management', 'rebalancing engine', 'custodian feed' o 'PMS migration'."
---

# Sistemas de gestión de carteras

## Conceptos clave

> El detalle ampliado de cada sección numerada a continuación está en
> [references/platform-details.md](references/platform-details.md). Cárgalo cuando la tarea necesite:
> §1 la tabla comparativa de plataformas o las dimensiones de conciliación IBOR/OBOR; §2 la
> especificación completa de los modelos, los pasos de gobernanza o el detalle del mercado de modelos
> de terceros; §3 las reglas de cascada de efectivo en UMA o la tabla comparativa UMA/SMA/wrap; §4 las
> fórmulas de medición de la desviación, las configuraciones de umbrales o la lógica de rebalanceo con
> criterio fiscal; §5 las fuentes de datos de agregación y los modos de fallo de la calidad de los datos;
> §6 el flujo de trabajo de resolución de descuadres, los tipos de acciones corporativas o los métodos de
> base de coste; §8 el detalle del cálculo diario frente al mensual y del seguimiento del índice de
> referencia; §10 la tabla de flujo de datos de custodios, los métodos de integración y los horarios de
> los flujos. (Las referencias §7 de negociación y §9 de facturación remiten a las skills
> order-management-advisor y fee-billing: carga esas skills directamente en su lugar.)

### 1. Arquitectura de un sistema de gestión de carteras

El PMS es el centro neurálgico operativo de un despacho de asesoramiento: orquesta el flujo de datos entre custodios, plataformas de negociación, motores de informes, CRM y herramientas de planificación. Sus funciones principales incluyen la construcción de carteras, la gestión de modelos, el rebalanceo, la negociación, los informes de rendimiento y la facturación. Plataformas principales: Orion, Black Diamond, Tamarac, Addepar, Morningstar Direct, Advent/APX. El PMS actúa como el libro de registro de inversiones (IBOR) de la firma, que debe conciliarse a diario con el libro de registro oficial (OBOR) del custodio.

### 2. Gestión de carteras modelo

Las carteras modelo definen asignaciones objetivo (clases de activos, valores, ponderaciones) que se aplican de forma consistente a todas las cuentas de los clientes. Los tipos incluyen estratégicos (SAA), tácticos (ajustes TAA) y especializados (rentas, ESG, con gestión fiscal). Las firmas suelen usar una jerarquía de dos niveles (nivel de firma + personalización del asesor). Los cambios en los modelos activan el versionado, la identificación de las cuentas afectadas, la generación de propuestas de negociación y una transición con criterio fiscal. Los mercados de modelos de terceros (BlackRock, DFA, Vanguard, PIMCO) permiten a las firmas más pequeñas acceder a una gestión de inversiones de calidad institucional.

### 3. Arquitectura basada en sleeves y UMA

Las cuentas gestionadas unificadas (UMA) dividen una única cuenta de custodia en subcuentas virtuales (sleeves), cada una siguiendo su propia estrategia o gestor. Ventajas: optimización fiscal entre sleeves, informes simplificados, menor proliferación de cuentas y gestión unificada del efectivo. Las reglas de cascada de efectivo gobiernan los ingresos, los reintegros y la asignación de rentas entre sleeves. Las UMA se diferencian de las SMA (una sola estrategia, un solo gestor) y de los programas envolventes de fondos de inversión (propiedad indirecta, personalización limitada). Mínimos típicos: $250K-$1M+.

### 4. Monitorización de la desviación y rebalanceo

La desviación (drift) es la divergencia de las ponderaciones reales respecto a las objetivo, provocada por rentabilidades diferenciales y flujos de caja. Se mide como desviación absoluta (diferencia en puntos porcentuales) o desviación relativa (porcentaje del objetivo). Las configuraciones de umbral van de conservadoras (3 %/15 %) a permisivas (7 %/30 %). Enfoques de rebalanceo: por calendario, por umbral, oportunista (dirigido por flujos de caja) e híbrido. El rebalanceo con criterio fiscal incorpora la minimización de plusvalías, la cosecha de pérdidas, la evitación de la regla de pérdida por venta y recompra (wash sale) y los presupuestos de ganancias.

### 5. Agregación de activos en custodia externa (held-away)

Una imagen completa del cliente exige visibilidad de todos los activos, incluidos los planes de empresa, las opciones sobre acciones, las RSU, las cuentas bancarias y las cuentas en otros custodios. Fuentes de datos: servicios de agregación (Plaid, Yodlee, MX, ByAllAccounts), flujos de custodios, entrada manual e integraciones con planes de empresa. Los retos incluyen datos obsoletos, errores de categorización y conexiones interrumpidas. El PMS debe ofrecer tanto vistas de informes de solo lo gestionado como del hogar en su totalidad.

### 6. Contabilidad de cartera y conciliación

La contabilidad de cartera registra posiciones, operaciones, base de coste, flujos de caja y rentas devengadas. La conciliación diaria compara el PMS con el custodio en tres dimensiones: posiciones, operaciones y efectivo. Los descuadres (breaks) exigen clasificación, diagnóstico de la causa raíz, corrección y documentación. Fuentes habituales de descuadre: acciones corporativas (splits, fusiones, escisiones, DRIP), el momento de liquidación de las operaciones y problemas en los flujos de datos. Métodos de base de coste: identificación específica, FIFO y coste medio.

### 7. Integración con la negociación y la gestión de órdenes

El PMS genera propuestas de negociación a partir de cambios de modelo, disparadores de rebalanceo, flujos de caja e instrucciones puntuales. En las firmas más grandes, las operaciones pasan por un OMS independiente para las comprobaciones de cumplimiento, la agregación de bloques y el encaminamiento de la ejecución. La negociación por bloques agrega órdenes de varias cuentas para lograr la mejor ejecución con asignación prorrateada. Las comprobaciones previas a la negociación cubren valores restringidos, límites de concentración, restricciones del cliente, límites regulatorios y mínimos de efectivo. Métodos de implementación: negociación directa con el custodio, EMS de terceros y plataformas de negociación de fondos de inversión.

### 8. Motor de cálculo de rentabilidad

El PMS calcula rentabilidades en múltiples niveles: valor, sleeve, cuenta, hogar, modelo, composite y firma. La TWR (ponderada por tiempo) elimina el impacto de los flujos de caja para la evaluación del gestor y el cumplimiento de GIPS. La MWR (ponderada por dinero/TIR) refleja la experiencia real del inversor. La rentabilidad diaria proporciona la TWR más precisa; la mensual usa aproximaciones como el Modified Dietz. Los índices de referencia (primarios, combinados, personalizados) deben seguirse con la misma frecuencia que la rentabilidad de la cartera.

### 9. Facturación y cálculo de comisiones

Estructuras de comisiones: sobre el AUM (planas o por tramos/breakpoints), fijas/retainer, ligadas al rendimiento (solo clientes cualificados) y mixtas. Frecuencia de facturación: trimestral (la más común), mensual o anual. La facturación por anticipado exige prorrateo; la facturación vencida retrasa el reconocimiento de ingresos. Determinar el AUM facturable exige políticas claras sobre los activos incluidos y excluidos y sobre la agregación por hogar. La comisión se deduce mediante cargo directo (lo más común) o mediante factura. El seguimiento de ingresos abarca las dimensiones de cliente, asesor, modelo y estrategia.

### 10. Integración con custodios y flujos de datos

La integración con custodios aporta la columna vertebral de los datos: posiciones, operaciones, efectivo, base de coste, acciones corporativas y cuentas nuevas fluyen del custodio al PMS; las instrucciones de negociación y las facturas de comisiones fluyen del PMS al custodio. Métodos de integración: flujos por lotes propietarios (CSV/XML), protocolo FIX, API y agregadores de terceros. Horario de los flujos: lote a fin de día (lo más común), actualizaciones intradía y transmisión en tiempo real. La gestión multicustodio exige normalización de datos, vistas consolidadas, encaminamiento de operaciones específico por custodio y conciliación separada. Las transiciones de custodio (p. ej., de TD Ameritrade a Schwab) exigen mapeo de cuentas, migración de flujos y transferencia de datos históricos.

## Ejemplos resueltos

Consulta [references/examples.md](references/examples.md) para ver tres ejemplos resueltos de extremo a
extremo: una migración de PMS en un RIA en crecimiento, una implementación de UMA/sleeves para clientes
de patrimonio alto (HNW) y una investigación de un descuadre de conciliación. Cárgalo cuando el usuario
necesite el recorrido completo de un escenario.

## Errores frecuentes

1. **Tratar el PMS como el registro oficial.** Es el custodio, y no el PMS, quien
   mantiene el registro legalmente autoritativo de los activos del cliente. Cuando existen
   discrepancias, prevalece el registro del custodio. Las firmas que se apoyan únicamente
   en los datos del PMS sin conciliar se arriesgan a informar posiciones y rentabilidades
   incorrectas.

2. **Descuidar la conciliación diaria.** Las firmas que concilian semanal o mensualmente
   permiten que los descuadres se acumulen, lo que dificulta mucho más el diagnóstico de la
   causa raíz. Una acción corporativa omitida el lunes puede provocar errores en cascada en
   la rentabilidad, la facturación y el rebalanceo durante toda la semana.

3. **Sobredimensionar los umbrales de desviación.** Fijar bandas de desviación demasiado
   estrechas (p. ej., 1 % absoluto) genera un exceso de negociación, lo que aumenta los
   costes y el arrastre fiscal. Fijar bandas demasiado amplias (p. ej., 10 % absoluto)
   permite que las carteras se alejen significativamente del perfil de riesgo previsto.
   Calibra los umbrales según la volatilidad de la clase de activos y la sensibilidad
   fiscal del cliente.

4. **Ignorar las reglas de pérdida por venta y recompra entre cuentas.** Cosechar pérdidas
   fiscales en una cuenta mientras se compran valores sustancialmente idénticos en otra
   cuenta con el mismo número de identificación fiscal (tax ID) invalida la pérdida. El PMS
   debe vigilar las ventanas de pérdida por venta y recompra en todas las cuentas de un
   cliente o hogar.

5. **Datos obsoletos de activos en custodia externa.** Los datos agregados de activos
   held-away que no se han actualizado en semanas o meses pueden dar lugar a vistas de
   asignación del hogar total materialmente incorrectas y a recomendaciones de planificación
   defectuosas. Implanta alertas para las conexiones obsoletas y establece un proceso de
   reautenticación del cliente.

6. **Gobernanza inconsistente de los modelos.** Permitir que los asesores modifiquen
   libremente los modelos de la firma sin supervisión genera deriva de estilo (style drift)
   y riesgo de cumplimiento. Establece políticas claras sobre qué elementos del modelo
   pueden personalizar los asesores y exige documentar las desviaciones.

7. **Discrepancias de base de coste entre el PMS y el custodio.** El PMS y el custodio
   pueden calcular la base de coste de forma distinta, sobre todo tras acciones
   corporativas, transferencias o ajustes por pérdida por venta y recompra. Si la firma se
   apoya en la base de coste del PMS para decidir la cosecha de pérdidas fiscales pero el
   custodio declara una base diferente al IRS (Formulario 1099-B), los clientes pueden
   afrontar consecuencias fiscales inesperadas.

8. **Facturar sobre datos obsoletos o sin conciliar.** Calcular comisiones sobre posiciones
   del PMS que no se han conciliado con el custodio puede dar lugar a una facturación
   excesiva o insuficiente. Concilia siempre antes de ejecutar la facturación.

9. **No probar los cambios en los flujos de datos de los custodios.** Los custodios
   actualizan periódicamente los formatos de sus flujos de datos. Las firmas que no vigilan
   los cambios de formato ni prueban en un entorno de preproducción (staging) antes de
   producción se arriesgan a fallos silenciosos en la importación de datos.

10. **Pasar por alto la metodología de cálculo de la rentabilidad.** Informar con MWR cuando
    corresponde TWR (o viceversa) puede inducir a error a los clientes o infringir los
    estándares GIPS. Comprende cuándo es apropiada cada metodología e indica claramente qué
    método se usa en los informes dirigidos al cliente.

## Referencias cruzadas

- **Asignación de activos** (skill `asset-allocation`, de esta biblioteca): el PMS implementa la
  asignación de activos estratégica y táctica definida en la política de inversión del cliente.
  Las carteras modelo del PMS son la expresión operativa de las decisiones de asignación de
  activos.
- **Rebalanceo de cartera** (skill `rebalancing`, de esta biblioteca): el motor de rebalanceo del
  PMS aplica la teoría del rebalanceo (por umbral, por calendario, oportunista) a las carteras de
  clientes en vivo. La skill de rebalanceo define la teoría; esta skill cubre la implementación en
  el sistema.
- **Inversión fiscalmente eficiente** (skill `tax-efficiency`, de esta biblioteca): la cosecha de
  pérdidas fiscales, la vigilancia de la pérdida por venta y recompra y el rebalanceo con criterio
  fiscal del PMS aplican a los flujos de trabajo operativos los principios de eficiencia fiscal
  definidos en la skill tax-efficiency.
- **Métricas de rendimiento ajustado al riesgo** (skill `performance-metrics`, de esta biblioteca):
  el PMS calcula las métricas de rentabilidad (TWR, MWR, alfa, ratio de Sharpe) definidas en la
  skill performance-metrics. Esa skill define las matemáticas; esta skill cubre cómo implementa el
  PMS los cálculos.
- **Informes de rendimiento** (skill `performance-reporting`, de esta biblioteca): el PMS genera
  los datos de rentabilidad subyacentes que alimentan los informes de rendimiento dirigidos al
  cliente. La skill de informes cubre la presentación y la comunicación; esta skill cubre el
  cálculo y la infraestructura de datos.
- **Cumplimiento de GIPS** (skill `gips-compliance`, de esta biblioteca): la construcción de
  composites y el cálculo de rentabilidad del PMS deben satisfacer los requisitos de GIPS para las
  firmas que declaran cumplimiento. La skill de GIPS define los estándares; esta skill cubre la
  configuración del PMS necesaria para cumplirlos.
- **Gestión de Órdenes — Asesor** (skill `order-management-advisor`, de esta biblioteca): el OMS
  recibe las listas de operaciones generadas por el PMS. Esta skill cubre la generación de la lista
  de operaciones; la skill del OMS cubre el encaminamiento de órdenes, la ejecución y la
  asignación.
- **Integración de la planificación financiera** (skill `financial-planning-integration`, de esta
  biblioteca): la cartera actual del PMS (incluida la agregación de activos en custodia externa)
  alimenta las herramientas de planificación financiera para proyecciones y análisis de escenarios.
- **Facturación de comisiones de asesoramiento** (skill `fee-billing`, de esta biblioteca): el
  motor de comisiones del PMS gestiona los cálculos de facturación aquí descritos. La skill
  fee-billing cubre el flujo de trabajo más amplio de las operaciones de facturación, incluidos la
  emisión de facturas, los cobros y el reconocimiento de ingresos.
- **Informes y entrega para clientes** (skill `client-reporting-delivery`, de esta biblioteca): los
  datos de rentabilidad, las posiciones de la cartera y la asignación de activos del PMS alimentan
  el flujo de trabajo de informes y entrega al cliente.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
