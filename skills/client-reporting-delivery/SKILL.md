---
name: client-reporting-delivery
description: "Diseña, genera y entrega informes de rendimiento para clientes en todos los canales, cubriendo informes trimestrales, informes fiscales, integración con el portal y revisión de cumplimiento normativo. Úsala cuando el usuario pregunte por crear o rediseñar plantillas de informes, elegir qué incluir en los informes trimestrales o anuales para clientes, pasar de la entrega impresa a la digital, integrar un portal de cliente, presentar el rendimiento neto de comisiones con índices de referencia, gestionar los plazos de producción de los informes o gestionar el consentimiento de entrega electrónica. Actívala también cuando el usuario mencione 'client reporting', 'quarterly performance report', 'report customization', 'tax lot report', '1099 supplement', 'report disclaimers', 'UHNW reporting' o 'report QA process'."
---

# Informes y entrega para clientes

## Conceptos fundamentales

### Arquitectura de los informes para clientes

El pipeline de informes de una firma de asesoramiento va desde las fuentes de datos, pasando por un motor de generación, hasta la entrega al cliente. Las fuentes de datos principales son el sistema de gestión de carteras (PMS, portfolio management system), los feeds de datos del custodio, las herramientas de planificación financiera y el sistema de facturación. Cada fuente aporta elementos de datos distintos: el PMS proporciona las posiciones de la cartera, los cálculos de rendimiento y la asignación de activos; el custodio proporciona los registros oficiales de transacciones, las posiciones liquidadas y los datos de lotes fiscales; la herramienta de planificación financiera proporciona el avance hacia los objetivos y los datos de proyección; y el sistema de facturación proporciona los cálculos de comisiones y el historial de pagos.

Los tipos de informe abarcan toda la relación de asesoramiento:

- **Informes trimestrales de rendimiento** — El entregable fundamental. Resume el rendimiento de la cartera, la asignación, las posiciones y las transacciones del trimestre, con rentabilidades de periodos móviles.
- **Revisiones anuales** — Revisión completa del año que combina rendimiento, avance de la planificación y perspectivas de futuro. A menudo se presenta en persona.
- **Actualizaciones del plan financiero** — Avance hacia los objetivos, proyecciones actualizadas y ajustes recomendados. Pueden ser trimestrales o semestrales.
- **Informes fiscales** — Ganancias y pérdidas realizadas, ganancias y pérdidas no realizadas, informes de base de coste, suplementos del 1099, informes de wash sale (venta y recompra) y resúmenes de compensación de pérdidas fiscales (tax-loss harvesting).
- **Resúmenes de facturación** — Cálculo detallado de las comisiones mostrando los tramos de AUM, las tasas de comisión, los importes cargados y el periodo de facturación.
- **Informes personalizados y puntuales** — Informes solicitados por el cliente fuera del ciclo estándar, como un detalle de posiciones para una solicitud de hipoteca o un informe de rendimiento para un rango de fechas concreto.

Las plataformas de informes se dividen en varias categorías. Las herramientas de informes integradas en el PMS (Orion Portfolio Solutions, Black Diamond, Tamarac Reporting) generan informes directamente desde la base de datos de gestión de carteras, lo que garantiza la coherencia de los datos. Las plataformas de informes independientes (p. ej., Addepar) agregan datos de múltiples fuentes y ofrecen una personalización avanzada, y a menudo son las preferidas por firmas que atienden a clientes UHNW y family offices. (Backstop Solutions, a veces mal clasificada en esta categoría, es una plataforma institucional de gestión de investigación/CRM más que una herramienta de informes para clientes.) La integración con el portal del cliente incorpora la función de informes a una experiencia digital más amplia para el cliente.

Los extractos del custodio y los informes elaborados por el asesor cumplen propósitos complementarios pero distintos. Los extractos del custodio son el registro oficial de la actividad y las posiciones de la cuenta, producidos por el custodio (Schwab, Fidelity, Pershing). Los informes elaborados por el asesor aportan valor mediante visiones consolidadas del hogar, índices de referencia personalizados, un enfoque basado en objetivos, rendimiento combinado entre custodios y comentarios del asesor. Los clientes reciben ambos, y las firmas deben ayudar a los clientes a entender la relación entre los dos, sobre todo cuando surgen pequeñas diferencias de datos por cuestiones de fechas o de metodología.

### Contenido y estructura de los informes

Un informe trimestral de rendimiento bien diseñado sigue una estructura lógica que guía al cliente desde el resumen de alto nivel hasta el detalle de apoyo:

1. **Página de portada** — Marca de la firma, nombre del cliente o del hogar, periodo del informe y métricas principales destacadas (valor total de la cartera, rentabilidad del periodo, variación neta de valor). La portada marca el tono y ofrece los datos más críticos de un vistazo.

2. **Resumen ejecutivo y comentario de mercado** — Una narrativa breve (normalmente una página) que cubre las condiciones de mercado del periodo, los acontecimientos clave que afectaron a las carteras y una perspectiva de futuro. Esta sección puede ser a nivel de firma (igual para todos los clientes) o personalizada por el asesor.

3. **Resumen de la cartera** — Asignación de activos (actual frente a objetivo, mostrada como gráfico circular o de barras y tabla), número total de posiciones, posición de efectivo y aportaciones/retiradas netas del periodo. Visión a nivel de hogar que agrega todas las cuentas.

4. **Resumen de rendimiento** — Rentabilidades del periodo (MTD, QTD, YTD, 1 año, 3 años, 5 años, 10 años, desde el inicio) con comparación frente al índice de referencia. Se muestra tanto en tabla como en gráfico. Rentabilidades netas de comisiones como presentación principal, con las brutas de comisiones disponibles.

5. **Detalle por cuenta** — Resúmenes de cada cuenta individual dentro del hogar, mostrando tipo de cuenta, custodio, valor, asignación y rendimiento. Importante para clientes con varias cuentas de distintos tipos de registro.

6. **Detalle de posiciones** — Listado completo de las posiciones por cuenta o por clase de activo, mostrando el nombre del valor, el ticker, las acciones/unidades, el valor de mercado, el porcentaje de la cartera, la ganancia/pérdida no realizada y el yield.

7. **Resumen de transacciones** — Compras, ventas, ingresos recibidos, aportaciones, retiradas y cargos por comisiones durante el periodo. El nivel de detalle varía según las preferencias del cliente.

8. **Resumen de comisiones** — Comisiones de asesoramiento cobradas durante el periodo, mostrando la metodología de cálculo (AUM, tasa de facturación, prorrateo si procede). Cada vez más importante dado el énfasis regulatorio en la transparencia de las comisiones.

9. **Divulgaciones y avisos legales** — Lenguaje legal exigido, incluidos los avisos sobre rentabilidades pasadas, las descripciones de los índices de referencia, la divulgación del impacto de las comisiones y la información de registro de la firma.

La personalización del contenido por segmento de cliente es esencial. Los clientes de patrimonio medio (mass affluent) suelen preferir informes simplificados que destacan el valor total, la rentabilidad y la asignación, con un detalle mínimo de posiciones. Los clientes de patrimonio alto (HNW) normalmente quieren informes exhaustivos que incluyan todas las posiciones, el detalle de transacciones y las comparaciones con índices de referencia. Los clientes de patrimonio ultraalto (UHNW) y los family offices a menudo requieren informes de nivel institucional con atribución de rendimiento, detalle de inversiones alternativas, consolidación de múltiples entidades y analíticas personalizadas. El reto consiste en equilibrar exhaustividad y legibilidad: un informe de 40 páginas que nadie lee no sirve a nadie.

### Presentación del rendimiento en los informes

El rendimiento es la sección más escrutada de cualquier informe para clientes. Presentar las rentabilidades de forma precisa y clara exige atención a la metodología, los periodos, los índices de referencia y el contexto.

**Metodologías de rentabilidad:** para las definiciones y el cálculo de la TWR frente a la MWR, consulta las skills **Métricas de rendimiento ajustado al riesgo** (performance-metrics) e **Informes de rendimiento** (performance-reporting) del plugin wealth-management. En los informes para clientes: la TWR es el estándar para evaluar estrategias; la MWR responde a «¿cómo le ha ido a mi dinero?» y se presenta cada vez más junto a la TWR. Presentar ambas puede ser muy potente si se acompaña de una breve explicación de la diferencia: cuando las dos divergen de forma significativa, es señal de que el momento de los flujos de efectivo tuvo un impacto material, y abre una conversación productiva.

**Periodos de rentabilidad:**

Los periodos estándar que se muestran en los informes trimestrales incluyen MTD (month-to-date, lo que va de mes), QTD (quarter-to-date, lo que va de trimestre), YTD (year-to-date, lo que va de año), 1 año móvil, 3 años móviles, 5 años móviles, 10 años móviles y desde el inicio. Las convenciones de anualización son críticas: las rentabilidades de periodos superiores a un año deben anualizarse (anualización geométrica), mientras que las rentabilidades de periodos de un año o menos deben presentarse como acumuladas (sin anualizar). Mezclar convenciones sin etiquetarlas con claridad es una fuente habitual de confusión y de posibles problemas de cumplimiento.

**Selección y presentación del índice de referencia:**

Toda cartera debe tener un índice de referencia claramente definido. El índice de referencia principal debe reflejar la asignación estratégica de activos de la cartera y su universo de inversión. Para carteras diversificadas, un índice de referencia combinado (p. ej., 60% MSCI ACWI / 40% Bloomberg US Aggregate) es más apropiado que un único índice. Los informes deben incluir la descripción del índice de referencia, los índices componentes y sus pesos, y una nota de que el índice de referencia no es invertible y no refleja comisiones. Algunas firmas también muestran comparaciones con grupos de pares o métricas ajustadas al riesgo (ratio de Sharpe, ratio de Sortino) para clientes sofisticados.

**Rentabilidades netas frente a brutas de comisiones:**

Las rentabilidades netas de comisiones son la presentación preferida para los informes para clientes, porque representan la experiencia real del cliente después de pagar las comisiones de asesoramiento. Las rentabilidades brutas de comisiones pueden mostrarse junto a las netas por transparencia o para presentaciones conformes con GIPS. El impacto de las comisiones a lo largo de periodos largos es sustancial y no debe ocultarse.

**Consideraciones de cumplimiento de GIPS:**

Las firmas que declaran cumplimiento con los Global Investment Performance Standards deben atenerse a requisitos de presentación específicos en los informes de composites, incluidos los avisos exigidos, las reglas de construcción de composites y las metodologías de cálculo de rentabilidad prescritas. Los informes de clientes individuales no son composites, pero las firmas que declaran cumplimiento con GIPS deben asegurarse de que los informes a nivel de cliente no contradigan ni debiliten sus presentaciones de composites.

**Avisos sobre el rendimiento:**

Todo informe que muestre datos de rendimiento debe incluir avisos que indiquen que las rentabilidades pasadas no son indicativas de resultados futuros, que describan el índice de referencia y sus limitaciones, que revelen si las rentabilidades son netas o brutas de comisiones y que señalen cualquier factor material que afecte a la comparabilidad entre periodos (p. ej., un cambio de estrategia o un cambio de índice de referencia).

### Personalización y adaptación de los informes

La personalización de los informes opera en múltiples niveles, desde el diseño de plantillas para toda la firma hasta las preferencias de cada cliente.

**Nivel de detalle:** algunos clientes quieren un resumen de dos páginas; otros quieren 30 páginas de detalle. El sistema de informes debe permitir incluir secciones de forma configurable, dejando que los asesores activen o desactiven secciones por cliente. Las secciones activables habituales incluyen el detalle de posiciones, el detalle de transacciones, el desglose por cuenta individual y la atribución de rendimiento.

**Agrupación y organización:** los informes pueden organizar los datos de la cartera de varias maneras según las preferencias del cliente y la estructura de la cartera:

- **Por cuenta** — Cada cuenta presentada por separado, útil para clientes centrados en objetivos de cuentas concretas (IRA frente a cuenta sujeta a impuestos).
- **Por clase de activo** — Todas las posiciones agrupadas por clase de activo entre cuentas, útil para clientes centrados en la asignación global.
- **Por objetivo o sleeve** — Posiciones agrupadas por objetivo de inversión (jubilación, educación, legado), útil para relaciones de planificación basadas en objetivos.
- **Por gestor o estrategia** — Posiciones agrupadas por gestor subyacente o cartera modelo, útil para plataformas multigestor.

**Informes a nivel de hogar frente a nivel de cuenta:** la mayoría de los clientes prefieren una visión consolidada del hogar como presentación principal, con el detalle a nivel de cuenta como sección secundaria. La visión del hogar permite la asignación total de la cartera, el rendimiento consolidado y una única perspectiva de patrimonio neto. El detalle a nivel de cuenta sigue siendo importante para la planificación fiscal, las consideraciones sobre beneficiarios y los objetivos específicos de cada cuenta.

**Índices de referencia personalizados:** los clientes con restricciones de cartera singulares (exclusiones ESG, posiciones concentradas en un valor, asignaciones a alternativos) pueden necesitar índices de referencia personalizados que reflejen su universo invertible. El sistema de informes debe permitir índices de referencia combinados definidos por el asesor, con pesos personalizados e índices componentes, actualizados a medida que evoluciona la asignación objetivo.

**Comentarios personalizados:** la personalización de mayor valor son los comentarios escritos por el asesor específicos para la situación del cliente. Pueden tratar cambios recientes en la cartera, el avance hacia los objetivos del plan financiero, próximas acciones de planificación o respuestas a preguntas del cliente. Algunas firmas ofrecen un comentario de mercado a nivel de firma por defecto, con un campo editable para la personalización del asesor. Los asesores que añaden sistemáticamente comentarios personalizados informan de una mayor implicación y retención de los clientes.

**Marca blanca:** las firmas con varios asesores, los agregadores de RIA y las relaciones de subasesoramiento a menudo requieren informes de marca blanca que lleven la imagen de la firma presentadora en lugar de la del proveedor de la plataforma o del TAMP. El sistema de informes debe permitir logotipos, nombres de firma, divulgaciones e información de contacto configurables.

**Idioma y terminología:** los informes deben usar un lenguaje adecuado a la sofisticación financiera del cliente. Un maestro jubilado necesita una terminología distinta a la de un antiguo director financiero. Evita la jerga innecesaria cuando baste un lenguaje llano, pero no simplifiques en exceso para clientes sofisticados que esperan precisión.

### Canales y métodos de entrega

La entrega de informes ha evolucionado desde el modelo exclusivo de imprimir y enviar por correo hasta un entorno multicanal. Las firmas deben gestionar varios métodos de entrega simultáneamente.

**Portal del cliente (canal digital principal):**

El portal del cliente es el eje de la entrega digital. Los informes se publican en el portal, donde los clientes pueden verlos en línea, descargarlos en PDF y acceder a los informes históricos en un archivo. La entrega basada en el portal ofrece varias ventajas: disponibilidad inmediata (sin retraso del correo), acceso permanente (los clientes pueden consultar los informes en cualquier momento), coste reducido (sin impresión ni franqueo), sostenibilidad medioambiental e integración con otras funciones del portal (visión de la cartera en tiempo real, caja fuerte de documentos, mensajería segura). El portal debe enviar una notificación (por correo electrónico o notificación push) cuando haya nuevos informes disponibles.

**Entrega por correo electrónico:**

La entrega por correo electrónico sigue siendo habitual, normalmente como archivo PDF cifrado adjunto o como enlace al portal del cliente. El correo electrónico resulta familiar y no requiere iniciar sesión en el portal, lo que lo hace accesible para clientes con menos conocimientos tecnológicos. Sin embargo, la entrega por correo electrónico plantea problemas de seguridad (datos financieros sensibles en tránsito o en las bandejas de entrada), por lo que las buenas prácticas incluyen el cifrado del PDF con una contraseña específica del cliente, plataformas de correo seguro o enlaces al portal en lugar de archivos adjuntos. Las firmas deben documentar las preferencias de entrega por correo electrónico y las medidas de seguridad.

**Impresión y envío postal:**

Los informes impresos en papel entregados por correo postal están en declive, pero no han desaparecido. Algunos clientes, en particular personas mayores o las sujetas a jurisdicciones con requisitos específicos, prefieren o exigen informes impresos. La entrega impresa implica costes adicionales (impresión, papel, franqueo), más tiempo de entrega (días frente a algo instantáneo) e impacto medioambiental. Las firmas que hacen la transición hacia una entrega digital primero deben mantener la capacidad de imprimir para los clientes que la soliciten y para cualquier requisito regulatorio que exija entrega física.

**Revisión en persona:**

Muchos asesores presentan los informes durante las reuniones con el cliente en lugar de limitarse a entregarlos. El contexto de la reunión permite al asesor repasar los resultados, aportar contexto, responder preguntas en tiempo real y conectar el rendimiento con el avance del plan financiero. La presentación en persona puede usar el mismo informe en PDF, una versión derivada en diapositivas o el uso compartido interactivo de la pantalla del portal. El informe sirve tanto de documento para dejar al cliente como de marco para la reunión.

**Estrategia multicanal:**

El enfoque recomendado es digital primero con opción de impresión. La entrega por defecto es la publicación en el portal con notificación por correo electrónico. Los clientes que prefieren el papel lo solicitan expresamente y reciben copias impresas además de (no en lugar de) el acceso digital. Así se garantiza que todos los clientes tengan acceso por portal a los informes actuales e históricos, a la vez que se atienden las preferencias de impresión.

**Consentimiento de entrega electrónica:**

Las reglas de la SEC sobre entrega electrónica (procedentes principalmente de comunicaciones de orientación y cartas interpretativas de la SEC) exigen que las firmas notifiquen que los documentos están disponibles electrónicamente, se aseguren de que el cliente tiene acceso al formato electrónico y obtengan evidencia de la entrega (o evidencia de la notificación con acceso). Las firmas deben documentar el consentimiento del cliente a la entrega electrónica, proporcionar instrucciones claras para el acceso al portal y mantener sistemas que confirmen la disponibilidad de los informes y el acceso del cliente. Según las reglas de FINRA, los broker-dealers tienen requisitos adicionales sobre el consentimiento implícito y el derecho de exclusión (opt-out).

**Confirmación y seguimiento de la entrega:**

Las firmas deben hacer seguimiento del estado de entrega de los informes: publicado en el portal, correo enviado, correo abierto (si se hace seguimiento), portal accedido, impresión enviada por correo, impresión entregada (mediante número de seguimiento si procede). El seguimiento de la entrega respalda el cumplimiento (evidencia de la entrega), las operaciones (identificar fallos de entrega) y el servicio al cliente (confirmar que los clientes recibieron sus informes).

### Flujo de trabajo de generación de informes

El ciclo de informes trimestrales es el proceso recurrente más intensivo en operaciones de una firma, y normalmente abarca de T+5 a T+15 tras el cierre del trimestre (de 5 a 15 días hábiles después del cierre del trimestre).

**Etapas del flujo de trabajo:**

1. **Finalización de los datos (T+1 a T+5):** los feeds de datos del custodio se asientan, se completa la conciliación entre el PMS y los registros del custodio, se procesan las acciones corporativas y se finalizan los precios. No se pueden generar informes hasta que los datos estén limpios. El retraso más habitual es esperar a que termine la conciliación del custodio, sobre todo en cuentas con inversiones alternativas, colocaciones privadas o valores internacionales con liquidación tardía.

2. **Generación de informes (T+5 a T+7):** se ejecuta la generación por lotes para todas las cuentas y hogares de clientes. El PMS o la plataforma de informes compila los datos en las plantillas de informe, calcula el rendimiento para todos los periodos requeridos, genera gráficos y tablas y produce la salida en PDF. Las ejecuciones por lotes pueden tardar varias horas en firmas grandes (miles de cuentas). Los informes de excepciones señalan las cuentas con problemas de datos que impiden generar informes limpios.

3. **Control de calidad (T+7 a T+9):** el QA es la puerta crítica entre la generación y la entrega. El proceso de QA incluye validación automatizada (rentabilidades dentro de los rangos esperados, totales de AUM que cuadran con el PMS, cálculos de comisiones correctos, ausencia de campos de datos faltantes) y comprobaciones manuales por muestreo (inspección visual del formato, renderizado de gráficos, nombres de cliente y números de cuenta correctos, referencias cruzadas con los extractos del custodio). El QA debe cubrir como mínimo una muestra estadística; muchas firmas revisan todos los informes de los hogares que superan un umbral de materialidad.

4. **Revisión de cumplimiento (T+9 a T+10):** cumplimiento revisa una muestra de informes para verificar que los avisos están presentes y actualizados, que la presentación del rendimiento es exacta y no induce a error, que las descripciones de los índices de referencia están completas y que las divulgaciones de comisiones son apropiadas. Cualquier informe utilizado con fines de marketing (p. ej., compartido con clientes potenciales) activa una revisión adicional conforme a la Regla de Marketing de la SEC.

5. **Revisión del asesor y comentarios (T+8 a T+11):** los asesores revisan los informes de sus relaciones con clientes, añaden comentarios personalizados cuando procede y señalan cualquier problema (datos que saben que son incorrectos, clientes con circunstancias especiales que requieren informes modificados). Esta etapa suele ejecutarse en paralelo con la revisión de cumplimiento.

6. **Aprobación y publicación (T+11 a T+12):** la aprobación final, ya sea por un responsable de operaciones designado, por el director de cumplimiento (Chief Compliance Officer) o mediante un flujo de trabajo automatizado, autoriza la entrega de los informes. Una vez aprobados, los informes quedan bloqueados frente a nuevas ediciones.

7. **Entrega (T+12 a T+15):** los informes se publican en el portal del cliente, se envían las notificaciones por correo electrónico y se despachan los informes impresos. La entrega puede escalonarse (primero los clientes más grandes, o por equipo de asesores) para gestionar el volumen y detectar cualquier problema de última hora antes de que salga el lote completo.

**Gestión de excepciones:**

- Las cuentas con problemas de datos sin resolver reciben informes retrasados, con una comunicación al cliente que explique el retraso.
- Las cuentas nuevas con historial corto (menos de un trimestre completo) pueden recibir un informe modificado o un paquete de bienvenida en lugar de un informe de rendimiento.
- Las cuentas cerradas requieren un informe final que cubra el periodo desde el último informe hasta la fecha de cierre, incluidos el rendimiento final y los detalles de las distribuciones.

**Gestión de plazos:**

El ciclo de informes concentra muchas dependencias en una ventana ajustada. La identificación de cuellos de botella es esencial: los datos tardíos del custodio, una conciliación lenta, los retrasos en los comentarios del asesor y la capacidad de revisión de cumplimiento son las restricciones más habituales. Las firmas deben establecer plazos claros para cada etapa, con procedimientos de escalado cuando se incumplan.

### Integración con el portal del cliente

El portal del cliente se ha convertido en el centro de la estrategia de informes, ya que sirve tanto de canal de entrega como de extensión interactiva del informe estático.

**Modelos de acceso a los informes:**

- **Informes publicados por lotes:** informes en PDF tradicionales generados trimestralmente y publicados en el portal en una fecha programada. Los clientes acceden a ellos como si fuera un archivador digital.
- **Informes bajo demanda:** los clientes pueden generar informes para rangos de fechas personalizados o cuentas específicas directamente desde el portal, sin esperar al ciclo trimestral.
- **Paneles interactivos:** visiones de la cartera en tiempo real o casi en tiempo real que complementan los informes estáticos. Los paneles muestran la asignación actual, el rendimiento, las posiciones y las transacciones con capacidad de profundización (drill-down).

La estrategia de portal más eficaz combina las tres cosas: informes periódicos por lotes para el registro formal, capacidad bajo demanda para necesidades puntuales y paneles interactivos para la interacción diaria.

**Funciones del portal que complementan los informes:**

- **Visión de la cartera en tiempo real** — Posiciones, valores y asignación actuales sin esperar al siguiente ciclo de informes.
- **Historial de transacciones** — Historial consultable de todas las transacciones de todas las cuentas.
- **Caja fuerte de documentos** — Almacenamiento seguro de planes financieros, documentos fiscales, documentos de sucesiones y otros archivos sensibles compartidos entre el asesor y el cliente.
- **Mensajería segura** — Canal de comunicación cifrado entre el cliente y el asesor, que sustituye al correo electrónico no seguro para temas sensibles.
- **Seguimiento de objetivos** — Avance visual hacia los objetivos del plan financiero (porcentaje financiado de la jubilación, objetivo de ahorro para educación, etc.) que contextualiza el rendimiento de la cartera.
- **Transparencia de comisiones** — Historial detallado de comisiones y calendario de comisiones vigente accesible a través del portal.

**Impulsar la adopción del portal:**

Muchas firmas tienen dificultades con las tasas de adopción del portal, que suelen situarse entre el 40% y el 70% de los clientes que lo usan activamente. Las estrategias para mejorar la adopción incluyen convertir el portal en el canal de entrega por defecto, mostrar el portal durante las reuniones con clientes, simplificar el proceso de registro (inicio de sesión único, adaptado a móviles), proporcionar materiales de formación sobre el portal y destacar funciones más allá del acceso a los informes (caja fuerte de documentos, mensajería segura, seguimiento de objetivos). Los clientes más jóvenes y los que tienen carteras más grandes suelen mostrar tasas de adopción más altas.

**Proveedores de portal:**

Las plataformas líderes incluyen Orion Connect (integrada con el PMS de Orion, con una sólida integración de informes y planificación), Black Diamond Client Experience (conocida por la calidad visual de sus informes y su experiencia de cliente), Tamarac Reporting (integrada con el ecosistema de Envestnet), Addepar Client Portal (preferida por firmas de UHNW y family offices por sus analíticas avanzadas) y portales desarrollados a medida (utilizados por firmas más grandes que quieren control total sobre la experiencia del cliente). Los criterios de selección incluyen la integración con el PMS de la firma, la capacidad de personalización de informes, la experiencia móvil, las funciones de seguridad y el coste total de propiedad.

### Informes fiscales y entregables de cierre de año

La elaboración de informes fiscales es una función de informes distinta, con su propio calendario, requisitos de datos y público (el CPA o preparador de impuestos del cliente, además del propio cliente).

**Informes relacionados con impuestos:**

- **Informe de ganancias/pérdidas realizadas** — Enumera todos los valores vendidos durante el ejercicio fiscal con la fecha de compra, la fecha de venta, los ingresos de la operación, la base de coste y la ganancia o pérdida. Se clasifica en corto plazo frente a largo plazo. Es el informe principal que se usa para preparar la declaración de la renta. Debe cuadrar con el 1099-B del custodio.
- **Informe de ganancias/pérdidas no realizadas** — Muestra las ganancias y pérdidas latentes de las posiciones actuales a cierre del ejercicio. Es crítico para la planificación fiscal de fin de año: identificar posiciones que vender para compensar pérdidas fiscales o para realizar ganancias antes del cierre del ejercicio.
- **Suplemento del 1099** — Documento de conciliación que explica cualquier diferencia entre el 1099 emitido por el custodio y los registros de la firma. Las diferencias suelen surgir por métodos de amortización, clasificación de devolución de capital o ajustes por wash sale.
- **Informe de base de coste** — Información detallada de los lotes fiscales de todas las posiciones actuales, mostrando la fecha de compra original, el coste de adquisición, los ajustes (wash sales, acciones corporativas, devolución de capital) y la base fiscal actual.
- **Informe de wash sale** — Identifica los eventos de wash sale en los que se rechazaron pérdidas por la recompra de valores sustancialmente idénticos dentro de la ventana de 30 días anterior o posterior a la venta.
- **Resumen de compensación de pérdidas fiscales** — Para las firmas que compensan pérdidas fiscales de forma activa, un resumen de la actividad de compensación durante el año: pérdidas compensadas, valores de reemplazo adquiridos y beneficio fiscal estimado.

**Entregables de cierre de año más allá de los informes fiscales:**

- **Resumen anual de rendimiento** — Rendimiento de todo el año en todos los periodos estándar, a menudo presentado en un formato más cuidado que el informe del cuarto trimestre.
- **Resumen anual de comisiones** — Total de comisiones pagadas durante el año natural, útil a efectos de deducción fiscal cuando proceda y para que el cliente conozca el coste total.
- **Valoración de la cartera a cierre de año** — Listado completo de posiciones con valores de mercado a 31 de diciembre, que suele usarse como punto de referencia para la planificación patrimonial, las revisiones de seguros y las declaraciones de patrimonio neto.

**Calendario y coordinación:**

La elaboración de informes fiscales sigue un calendario distinto al de los informes de rendimiento. Los informes fiscales preliminares suelen estar disponibles en enero, basados en los mejores datos disponibles. Sin embargo, los custodios emiten 1099 corregidos durante febrero y a veces hasta marzo (en particular para cuentas con participaciones en sociedades, REIT o valores internacionales). Los informes fiscales definitivos solo deben emitirse después de que se cierre el periodo de corrección del 1099 del custodio. Las firmas deben comunicar el calendario con claridad a los clientes y a sus CPA para evitar presentar declaraciones con datos preliminares que luego cambien.

La coordinación con los CPA de los clientes es un servicio de valor añadido. Las firmas proactivas envían los informes fiscales directamente al CPA del cliente (con autorización del cliente), facilitan una carta de presentación que explica los informes y cualquier partida destacable, y se ponen a disposición para responder a las preguntas del CPA durante la temporada de impuestos. Esto reduce la fricción para el cliente y posiciona al asesor como el eje del equipo financiero del cliente.

### Requisitos de cumplimiento normativo de los informes para clientes

Los informes para clientes son comunicaciones dirigidas a clientes y, por tanto, están sujetos al escrutinio regulatorio. Los requisitos de cumplimiento varían según el tipo de registro de la firma (RIA, broker-dealer, registro dual) y según cómo se utilicen los informes.

**Marco regulatorio:**

- **Regla de Marketing de la SEC (Rule 206(4)-1):** si los informes para clientes o extractos de rendimiento se comparten con clientes potenciales, se convierten en publicidad sujeta a la Regla de Marketing. Esto incluye requisitos de presentación del rendimiento (rentabilidades netas, periodos de uno/cinco/diez años, divulgación destacada), prohibiciones de declaraciones engañosas y revisión y aprobación por cumplimiento antes de su uso.
- **FINRA Rule 2210 (comunicaciones con el público):** para los broker-dealers, los informes para clientes son «correspondencia» (comunicación con hasta 25 inversores minoristas en 30 días) o «comunicación minorista» (más de 25). Las comunicaciones minoristas requieren aprobación previa de un responsable; la correspondencia requiere procedimientos de supervisión. Todas las comunicaciones deben ser justas, equilibradas y no engañosas.
- **Regla de Custodia de la SEC:** los informes pueden generar implicaciones de «custodia» si la firma tiene la capacidad de deducir comisiones directamente. Las divulgaciones de comisiones en los informes deben ser coherentes con el cumplimiento de la regla de custodia de la firma.
- **Regulación S-P (privacidad):** los informes contienen información personal no pública y deben entregarse de forma segura. Los métodos de entrega (correo electrónico, portal, correo postal) deben cumplir las políticas y procedimientos de privacidad de la firma.

**Avisos obligatorios:**

- Las rentabilidades pasadas no son indicativas de resultados futuros.
- Descripción de cada índice de referencia utilizado, incluido que el índice no es invertible y no refleja comisiones ni gastos.
- Si las rentabilidades se presentan netas o brutas de comisiones de asesoramiento, y el impacto de las comisiones en las rentabilidades.
- Información de registro de la firma (registro como RIA ante la SEC o el estado, afiliación a FINRA si procede).
- Hechos materiales necesarios para no inducir a error al cliente (p. ej., cambios de estrategia, cambios de índice de referencia, cambios en la metodología de cálculo).

**Revisión de supervisión:**

Las firmas deben establecer procedimientos de supervisión para la revisión de los informes para clientes. El alcance de la revisión de supervisión suele incluir verificar la exactitud del rendimiento (por muestreo), confirmar que los avisos están presentes y actualizados, revisar los comentarios escritos por el asesor en busca de cumplimiento (sin garantías, sin lenguaje promisorio, justos y equilibrados) y comprobar que los informes son coherentes con la cuenta real del cliente y su estrategia de inversión. Cumplimiento debe documentar el proceso de revisión, el revisor, la fecha y cualquier problema identificado y resuelto.

**Conservación de registros:**

Según las reglas de libros y registros de la SEC (Rule 204-2 para las RIA, Rule 17a-4 para los broker-dealers), las firmas deben conservar copias de todas las comunicaciones entregadas a los clientes, incluidos los informes para clientes. Los periodos de conservación suelen ser de cinco años (RIA) o seis años (broker-dealers) desde la fecha de entrega. La copia conservada debe ser la versión exacta entregada al cliente. El archivo digital de los PDF publicados en los portales satisface este requisito cuando está debidamente indexado y respaldado.

**Requisitos de GIPS:**

Las firmas que declaran cumplimiento con GIPS deben presentar el rendimiento a nivel de composite en informes conformes con GIPS a los clientes potenciales. Los informes de clientes individuales no son composites, pero la firma debe asegurarse de que los datos de rendimiento a nivel de cliente no contradigan las presentaciones de composites y de que los avisos exigidos por GIPS aparezcan en cualquier informe utilizado para comercializar las capacidades de inversión de la firma.

### Control de calidad de los informes

El control de calidad es la salvaguarda entre la generación de los informes y su entrega al cliente. Los errores en los informes para clientes dañan la credibilidad, crean riesgo de cumplimiento y generan un costoso trabajo de reemisión.

**Comprobaciones de validación automatizadas:**

- **Razonabilidad de las rentabilidades:** las rentabilidades del periodo de cada cuenta y del hogar caen dentro de los rangos esperados (p. ej., carteras con mucho peso en renta variable durante un trimestre en el que el S&P 500 rindió un 5% deberían mostrar rentabilidades en una banda razonable en torno a esa cifra). Marca los valores atípicos para revisión manual.
- **Conciliación de AUM:** el valor de mercado total del informe coincide con el saldo del PMS y está dentro de la tolerancia respecto al saldo del extracto del custodio. Las diferencias que superan un umbral (p. ej., 0.1%) activan una investigación.
- **Validación del cálculo de comisiones:** las comisiones de asesoramiento mostradas en el informe coinciden con los registros del sistema de facturación. Las tasas de comisión coinciden con el calendario de comisiones del cliente.
- **Comprobaciones de integridad:** no hay campos de datos faltantes (rentabilidades en blanco, AUM cero en cuentas activas, datos de índice de referencia ausentes, avisos ausentes). Todas las cuentas del hogar están incluidas.
- **Coherencia del periodo:** el periodo del informe es correcto (p. ej., el informe del cuarto trimestre cubre del 1 de octubre al 31 de diciembre, no otro rango).

**Inspección visual y manual:**

- **Formato:** los gráficos se renderizan correctamente, las tablas están bien alineadas, los saltos de página caen en puntos lógicos y las fuentes y colores son coherentes con la plantilla.
- **Exactitud específica del cliente:** en el informe aparecen el nombre correcto del cliente, los números de cuenta y el nombre del asesor. Los informes no están cruzados (que el Cliente A reciba los datos del Cliente B).
- **Verificación cruzada de datos:** comprueba por muestreo los datos del informe contra el PMS y el extracto del custodio para una muestra de cuentas. Verifica que las posiciones, las transacciones y el rendimiento son coherentes entre fuentes.

**Errores habituales y causas raíz:**

- **Datos obsoletos:** informes generados antes de que se complete la conciliación del custodio, que reflejan posiciones desactualizadas o transacciones faltantes.
- **Índice de referencia incorrecto:** un error en la asignación del índice de referencia en el PMS hace que aparezca el índice equivocado en el informe, lo que deja sin sentido la comparación de rendimiento.
- **Periodo temporal equivocado:** un error de configuración hace que los informes muestren fechas de periodo incorrectas o rentabilidades del trimestre equivocado.
- **Fallos de formato:** actualizaciones de plantilla que rompen el renderizado de gráficos, provocan desbordamiento de texto o desalinean las columnas.
- **Cuentas ausentes:** una cuenta añadida recientemente al hogar queda excluida del informe consolidado porque no se actualizó la agrupación en el PMS.
- **Errores entre clientes:** el tipo de error más grave: entregar un informe que contiene los datos de otro cliente. Es a la vez una violación de cumplimiento y una brecha de privacidad que requiere notificación.

**Registro y resolución de errores:**

Las firmas deben mantener un registro de errores que documente cada problema identificado: fecha de detección, informe afectado, tipo de error, causa raíz, resolución y acción correctiva para evitar que se repita. Las métricas de tasa de error (errores por cada 1,000 informes generados) deben seguirse en el tiempo e informarse a la dirección. Una tasa de error creciente señala un problema sistémico (calidad de datos, inestabilidad de plantillas, dotación de personal) que requiere intervención.

**Errores comunicados por el cliente:**

Cuando un cliente identifica un error, el flujo de resolución incluye acuse de recibo (respuesta rápida al cliente), investigación (verificar el error e identificar la causa), corrección (generar un informe corregido), reemisión (entregar el informe corregido con una breve explicación) y análisis de causa raíz (determinar si el error es aislado o sistémico). El tono de la comunicación con el cliente debe ser transparente y profesional, tomándose el error en serio pero tranquilizando al cliente de que su cuenta y sus inversiones reales no se ven afectadas si el error se limita al informe.

## Ejemplos resueltos

Consulta [references/examples.md](references/examples.md) para ver tres ejemplos resueltos de principio a fin: rediseñar un paquete de informes trimestrales con plantillas por niveles, pasar de la entrega impresa a la digital primero y remediar errores de cálculo de rendimiento en informes ya entregados. Cárgalo cuando el usuario necesite un recorrido completo de un escenario.

## Errores frecuentes

- **Generar informes antes de que los datos estén cerrados.** Apresurarse para cumplir un plazo de entrega con datos preliminares —en particular para inversiones alternativas, valores internacionales o cuentas con acciones corporativas pendientes— conduce a informes inexactos y a reemisiones costosas. Establece una puerta de preparación de datos que deba superarse antes de comenzar la generación de informes.

- **Diseño de informe único para todos.** Entregar el mismo informe de 25 páginas a todos los clientes, independientemente del tamaño, la complejidad o la sofisticación de la cartera, desperdicia el tiempo del cliente y los recursos de la firma. La personalización por niveles asegura que cada cliente reciba un informe con el alcance adecuado.

- **Descuidar el aviso sobre el rendimiento.** Omitir los avisos sobre el rendimiento o usar avisos desactualizados crea riesgo de cumplimiento. Cumplimiento debe revisar y actualizar los avisos al menos anualmente, cubriendo el lenguaje sobre rentabilidades pasadas, las descripciones de los índices de referencia, el impacto de las comisiones y la metodología de cálculo.

- **Ignorar las preferencias de entrega.** Obligar a todos los clientes a la entrega digital o seguir imprimiendo para clientes que prefieren lo digital desperdicia recursos y frustra a los clientes. Mantén una base de datos precisa de preferencias de entrega y respeta las preferencias declaradas.

- **Presentar rentabilidades anualizadas para periodos inferiores a un año.** Anualizar una rentabilidad de tres meses infla el rendimiento aparente y induce a error. Anualiza únicamente las rentabilidades de periodos superiores a un año y etiqueta con claridad todos los periodos de rentabilidad.

- **No conciliar los informes del asesor con los extractos del custodio.** Cuando los clientes detectan discrepancias entre el informe del asesor y el extracto del custodio, pierden confianza en los datos del asesor. Explica de forma proactiva las diferencias habituales (fechas, metodología, consolidación del hogar) y asegúrate de que el informe incluya una nota sobre la relación entre ambos.

- **Tratar el informe como un documento aislado en lugar de una herramienta de conversación.** Los informes son más valiosos cuando se revisan con el cliente, no cuando simplemente se envían por correo. Los asesores que usan los informes como marco para las reuniones con clientes extraen mucho más valor relacional de la inversión en informes.

- **Invertir poco en control de calidad.** Saltarse o minimizar el QA para acelerar la entrega es un ahorro engañoso. Un solo error entre clientes (entregar los datos del Cliente A al Cliente B) crea una brecha de privacidad, una violación de cumplimiento y un daño reputacional grave que supera con creces el coste de un QA exhaustivo.

- **No hacer seguimiento de las métricas de adopción del portal.** Lanzar un portal de cliente sin medir la adopción lleva a un uso bajo y a desperdiciar la inversión tecnológica. Fija objetivos de adopción específicos y gestiona activamente el embudo de incorporación.

- **Retrasar la entrega de los informes fiscales sin comunicarlo al cliente.** Los clientes y sus CPA esperan los informes fiscales en una fecha determinada. Cuando los 1099 corregidos retrasan el informe fiscal definitivo, una comunicación proactiva sobre el calendario evita frustraciones y demuestra profesionalidad.

## Referencias cruzadas

- **Informes de rendimiento** (performance-reporting): los informes para clientes aplican los estándares de presentación del rendimiento definidos en esta skill. Las plantillas y el contenido de los informes deben alinearse con la política de informes de rendimiento de la firma.
- **Métricas de rendimiento ajustado al riesgo** (performance-metrics): los informes muestran las métricas de rentabilidad y riesgo calculadas según esta skill. Garantiza la coherencia entre la definición de las métricas y su presentación en los informes.
- **Atribución de rentabilidad** (performance-attribution): el análisis de atribución se incluye en los informes detallados para clientes de los segmentos HNW y UHNW. La skill de atribución define la metodología; esta skill aborda cómo presentar los resultados de atribución con claridad.
- **Cumplimiento de GIPS** (gips-compliance): los estándares de presentación de GIPS se aplican a los informes de rendimiento a nivel de composite e influyen en el diseño de los informes a nivel de cliente para las firmas que declaran cumplimiento.
- **Cumplimiento publicitario de inversiones** (advertising-compliance): los informes compartidos con clientes potenciales se convierten en material de marketing sujeto a la Regla de Marketing de la SEC y a los requisitos de cumplimiento publicitario.
- **Libros y registros** (books-and-records): los informes entregados deben conservarse conforme a las normas de conservación de registros de la SEC y FINRA. El canal de entrega y el proceso de archivo deben permitir una conservación de registros conforme.
- **Revelación de información al cliente** (client-disclosures): los avisos y divulgaciones obligatorios que aparecen en los informes para clientes se definen y mantienen según esta skill de cumplimiento.
- **portfolio-management-systems** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): el PMS es la fuente de datos principal para la generación de informes. La calidad de los datos, el estado de la conciliación y la configuración del sistema afectan directamente a la exactitud de los informes.
- **Paneles de control del asesor** (advisor-dashboards): los paneles ofrecen visiones de la cartera en tiempo real que complementan las instantáneas periódicas de los informes para clientes. Juntos forman un ecosistema completo de información del cliente.
- **fee-billing** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): los resúmenes de comisiones incluidos en los informes para clientes toman datos del sistema de facturación. La exactitud del cálculo de comisiones en los informes depende de la integración con el sistema de facturación.
- **financial-planning-integration** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): la presentación del avance del plan financiero se incluye en los informes exhaustivos para clientes, conectando el rendimiento de la cartera con la consecución de los objetivos.
- **client-review-prep** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): la preparación de la revisión alimenta y complementa el flujo de entrega de informes; los informes son un componente clave del paquete de la reunión de revisión.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
