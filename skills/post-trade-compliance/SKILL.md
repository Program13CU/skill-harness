---
name: post-trade-compliance
description: "Guía el diseño de la monitorización del cumplimiento posterior a la operación y de los sistemas de vigilancia de operaciones. Úsala cuando haya que construir lógica de alertas para detectar 'churning', 'front-running', 'cherry-picking', 'layering', 'spoofing', 'wash trading' o 'marking the close', implantar la revisión de la mejor ejecución posterior a la operación, evaluar la equidad en la asignación con verificación a prorrata o análisis de dispersión, diseñar flujos de monitorización basados en excepciones con rutas de escalado, correlacionar la negociación con eventos de MNPI para la detección del uso de información privilegiada, construir la vigilancia de la negociación personal para la autorización previa y la aplicación de los periodos de bloqueo, determinar los disparadores de reporte de SAR, blue sheet o CAT, o ajustar los umbrales de vigilancia para reducir los falsos positivos. También cubre los ratios de rotación, los ratios de coste sobre patrimonio y la gestión de casos de investigación."
---

# Cumplimiento posterior a la operación

## Conceptos fundamentales

### Marco de vigilancia de operaciones
La vigilancia de operaciones es la monitorización sistemática y continua de las transacciones ejecutadas para detectar posibles infracciones de las leyes de valores, las políticas de la firma y las normas regulatorias. Un programa de vigilancia opera en múltiples horizontes temporales:

- **Monitorización T+0 (mismo día)** — Revisiones en tiempo real o de fin de día dirigidas a patrones sensibles al tiempo, como el front-running (negociar por delante de una orden bloque de un cliente), el late trading (órdenes de fondos de inversión cursadas después del corte de valoración del NAV de las 16:00 hora del Este) y el marking the close (órdenes cursadas para influir en el precio de cierre). Las alertas T+0 exigen investigación inmediata porque el daño regulatorio está en curso o la ventana de evidencia es estrecha.
- **Monitorización de T+1 a T+3** — Revisiones del día siguiente y de la ventana de liquidación para patrones que emergen a lo largo de una secuencia corta de eventos: equidad en la asignación de operaciones bloque, distribución de ejecuciones parciales y fallos de liquidación. Estas alertas se alinean con el ciclo de liquidación de operaciones y con las ventanas de corrección de errores del CAT.
- **Monitorización de ventana móvil T+N** — Revisiones de horizonte más largo (semanales, mensuales, trimestrales) para patrones que solo se hacen visibles con el tiempo: churning y negociación excesiva (ratios de rotación medidos a lo largo de meses), negociación coordinada entre cuentas, favoritismo sistemático en las asignaciones y correlaciones de uso de información privilegiada (patrones de negociación en torno a anuncios de resultados o eventos de fusiones y adquisiciones). Las ventanas móviles deben calibrarse para el patrón concreto: la detección de churning suele requerir de 3 a 12 meses de datos, mientras que las ventanas de correlación del uso de información privilegiada pueden abarcar de 30 a 90 días en torno a un evento material.

**El alcance de la vigilancia** varía según el tipo de firma y la actividad de negocio. Una casa de bolsa de servicio completo que negocia renta variable, renta fija y derivados debe mantener vigilancia en todas las clases de activos. Un asesor de inversiones registrado (RIA) que gestiona carteras modelo puede centrar la vigilancia en la equidad en la asignación, la mejor ejecución y la negociación personal. El programa de vigilancia debe cubrir tanto las cuentas de clientes como las cuentas propias o de la firma.

**La generación de alertas** es el proceso de aplicar umbrales cuantitativos, reglas de coincidencia de patrones o modelos de puntuación a los datos de transacciones para producir alertas que requieran revisión humana. Una generación de alertas eficaz requiere datos limpios y normalizados de múltiples fuentes: sistemas de gestión de órdenes, sistemas de gestión de ejecución, datos maestros de cuentas, datos de mercado y —para la detección del uso de información privilegiada— calendarios de eventos corporativos y listas de restricción.

**El flujo de trabajo de investigación** sigue un ciclo de vida estándar:

1. Generación de la alerta
2. Triaje inicial y priorización
3. Investigación y recopilación de hechos
4. Resolución (cierre sin hallazgos, cierre con hallazgos, escalado)
5. Escalado a cumplimiento sénior o al departamento jurídico
6. Presentación regulatoria si procede (SAR, STR o autorreporte)

Cada etapa debe documentarse en un sistema de gestión de casos con marcas temporales, notas del analista, evidencia y aprobación del supervisor.

**Las decisiones de resolución y escalado** están entre las más trascendentales de un programa de cumplimiento. Una resolución de «sin hallazgos» debe sustentarse en un análisis documentado: los reguladores revisarán las alertas cerradas durante los exámenes. Los criterios de escalado deben definirse en procedimientos escritos: escalar cuando el patrón sea consistente con una infracción de las leyes de valores, cuando la actividad implique a una persona sénior o a una cuenta de alto riesgo, cuando el importe en dólares supere un umbral definido o cuando un patrón se repita tras una advertencia previa.

**Disparadores de presentación regulatoria** — La vigilancia posterior a la operación puede identificar actividad que exija presentar un SAR (para las casas de bolsa; la regla de FinCEN de 2024 que extendía a los asesores de inversión cubiertos las obligaciones de programa AML y de presentación de SAR, originalmente efectiva el 1 de enero de 2026, fue aplazada al 1 de enero de 2028 por una regla final emitida en diciembre de 2025), un STR (informe de transacción sospechosa, el equivalente internacional conforme a los estándares del FATF) o un autorreporte a FINRA o a la SEC. La decisión de presentar un SAR a partir de hallazgos de vigilancia debe tomarla el responsable de cumplimiento de AML en coordinación con el equipo de vigilancia. Se aplica la prohibición de revelación del SAR (31 U.S.C. sección 5318(g)(2)): no debe informarse al sujeto de la alerta de vigilancia de la presentación de un SAR.

### Detección de patrones
Los sistemas de vigilancia deben diseñarse para detectar patrones de negociación prohibidos específicos. Cada patrón tiene requisitos de datos, lógica de detección y estándares probatorios distintos:

**Churning / negociación excesiva** — Las métricas cuantitativas incluyen el ratio de rotación (compras agregadas divididas por el patrimonio medio, considerándose presuntamente excesivos los ratios superiores a 6), el ratio de coste sobre patrimonio (costes anualizados como porcentaje del patrimonio medio, considerándose generalmente excesivos los ratios superiores al 20 %) y la frecuencia de negociación de entrada y salida (in-and-out). La detección requiere el historial de transacciones a nivel de cuenta, datos de comisiones y gastos, y los objetivos de inversión declarados por el cliente. La vigilancia de churning suele ejecutarse sobre una ventana móvil de 3 a 12 meses.

**Front-running** — Negociar en una cuenta de la firma o personal por delante de una orden de cliente pendiente que previsiblemente moverá el mercado. La detección requiere correlacionar la actividad de negociación propia o personal con las marcas temporales de recepción y ejecución de la orden del cliente. Elementos de datos clave: hora de recepción de la orden (del CAT o del sistema de gestión de órdenes), hora de ejecución, titularidad de la cuenta y dirección y tamaño de la orden del cliente. Las alertas de front-running son sensibles al tiempo y deben generarse en T+0 o T+1.

**Cherry-picking (asignaciones favorables)** — Un patrón en el que un asesor o un operador asigna las operaciones rentables a cuentas favorecidas y las no rentables a cuentas desfavorecidas. La detección implica comparar el rendimiento de las asignaciones entre cuentas dentro de una operación bloque o entre operaciones a lo largo del tiempo. Los métodos estadísticos incluyen comparar la rentabilidad media por cuenta con la distribución esperada bajo una asignación equitativa. El cherry-picking es una forma de fraude que infringe el deber fiduciario y la sección 10(b) de la Ley de Bolsa (Exchange Act).

**Uso de información privilegiada (insider trading)** — Negociación por personas con acceso a información material no pública (MNPI) por delante de eventos corporativos como anuncios de resultados, operaciones de fusión y adquisición, aprobaciones de la FDA o actuaciones regulatorias. La detección requiere correlacionar la actividad de negociación con un calendario de eventos e identificar operaciones inusuales por su momento, su tamaño o su rentabilidad en relación con el patrón histórico del operador. La vigilancia del uso de información privilegiada se apoya a menudo en la monitorización de listas de restricción y listas de seguimiento (watch lists), en las que los valores de las compañías sobre las que la firma posee MNPI se incluyen en listas de restricción o de seguimiento y se monitoriza o prohíbe la actividad de negociación.

**Layering / spoofing** — Colocar órdenes no genuinas en un lado del libro de órdenes para crear una impresión falsa de oferta o demanda, ejecutar después en el lado opuesto y cancelar las órdenes apiladas. La detección requiere datos a nivel de orden (no solo de ejecuciones), incluidas las entradas, modificaciones y cancelaciones de órdenes con sus marcas temporales. Indicadores clave: ratios elevados de órdenes sobre ejecuciones, patrones de cancelación rápida y rentabilidad consistente en el lado de la ejecución cuando hay órdenes apiladas presentes.

**Wash trading** — Comprar y vender simultáneamente o casi simultáneamente el mismo valor sin cambio en la titularidad efectiva, creando la apariencia de actividad de mercado. La detección implica identificar transacciones compensatorias en el mismo valor, la misma cuenta (o cuentas relacionadas), dentro de una ventana temporal estrecha. El wash trading también puede producirse entre cuentas controladas por el mismo titular efectivo.

**Marking the close** — Cursar órdenes cerca del final de la sesión de negociación para influir en el precio de cierre. La detección requiere analizar las marcas temporales de las órdenes en relación con el cierre del mercado, en particular para valores en los que el precio de cierre afecta a valoraciones de cartera, liquidaciones de opciones o cálculos de rentabilidad. Indicador clave: órdenes de última hora de la sesión en valores en los que la firma o sus clientes tienen un interés de valoración.

**Negociación coordinada** — Varias cuentas negociando los mismos valores en la misma dirección dentro de una ventana temporal estrecha, lo que sugiere coordinación o dirección común. La detección implica análisis de agrupamiento (clustering) entre cuentas por valor, dirección y tiempo, en particular cuando las cuentas comparten un asesor, un operador o un titular efectivo común.

**Late trading** — Presentar órdenes de fondos de inversión después del corte de valoración del NAV de las 16:00 hora del Este pero recibiendo el NAV del día en curso. La detección requiere comparar las marcas temporales de entrada de órdenes con el corte de las 16:00, prestando atención a las diferencias de huso horario, la exactitud del reloj del sistema y cualquier proceso manual de entrada de órdenes que pudiera permitir el antedatado (backdating).

### Revisión de la mejor ejecución
La mejor ejecución es la obligación de procurar las condiciones más favorables razonablemente disponibles para las transacciones de los clientes. La revisión de la mejor ejecución posterior a la operación mide la calidad de la ejecución a posteriori e identifica deficiencias sistemáticas.

**Comparación con referencias (benchmarks)** — Cada ejecución se compara con una o varias referencias para medir la calidad. Las referencias habituales incluyen:

- **VWAP (precio medio ponderado por volumen)** — El precio medio ponderado por el volumen durante un periodo definido (normalmente la jornada de negociación). Las ejecuciones por debajo del VWAP (en compras) o por encima del VWAP (en ventas) indican una ejecución favorable.
- **Precio de llegada (arrival price)** — La cotización media en el momento en que se recibió la orden. Mide el coste de la ejecución en relación con el precio de decisión, capturando tanto el impacto de mercado como el coste de oportunidad temporal.
- **Precio de cierre** — Se utiliza principalmente para órdenes referenciadas a precios de fin de día, como el rebalanceo de fondos índice.
- **Diferencial de implementación (implementation shortfall)** — La diferencia entre la rentabilidad teórica de la cartera (usando los precios de decisión) y la rentabilidad real (usando los precios de ejecución), que captura todos los costes explícitos e implícitos de la ejecución.

**Detección de valores atípicos** — Identificar ejecuciones que se desvían significativamente de la referencia. Enfoques habituales: marcar las ejecuciones que se alejan más de un número definido de desviaciones estándar de la desviación media respecto a la referencia, o marcar las ejecuciones cuya desviación supere un umbral en puntos básicos (p. ej., más de 50 puntos básicos peor que el VWAP). Los umbrales de valores atípicos deben calibrarse por clase de activo, tamaño de orden y condiciones de mercado: una desviación de 50 pb puede ser normal en una acción de pequeña capitalización pero alarmante en un valor líquido de gran capitalización.

**Análisis de centros de negociación** — Comparar la calidad de ejecución entre centros (bolsas, ATS, creadores de mercado, dealers OTC) para determinar si el encaminamiento de órdenes de la firma está logrando sistemáticamente la mejor ejecución. Las métricas incluyen el diferencial efectivo, la tasa de ejecución, la velocidad de ejecución y la mejora de precio. El análisis de centros debe tener en cuenta las características del flujo de órdenes: encaminar las órdenes difíciles a un centro y las fáciles a otro distorsionará las estadísticas a nivel de centro.

**Programa de revisión y comité** — El programa sistemático de revisión de la mejor ejecución y el marco del comité de mejor ejecución (revisiones trimestrales, composición del comité, actas, evaluación de los acuerdos de encaminamiento) son competencia de la skill trade-execution (de esta biblioteca). La vigilancia posterior a la operación aporta las entradas del lado de la vigilancia: ejecuciones atípicas señaladas frente a las referencias, estadísticas de excepciones a nivel de centro y datos de tendencia que alimentan la revisión del comité.

### Equidad en la asignación
Cuando una única orden se ejecuta por cuenta de múltiples cuentas (una operación bloque), las ejecuciones resultantes deben asignarse de forma equitativa. La monitorización de la equidad en la asignación detecta patrones sistemáticos de favoritismo.

**Verificación de la asignación a prorrata** — El método estándar para la asignación de operaciones bloque es a prorrata, donde cada cuenta participante recibe acciones en proporción a su participación prevista. La monitorización posterior a la operación verifica que las asignaciones reales coincidan con la metodología a prorrata comparando el porcentaje de asignación de cada cuenta con su porcentaje de participación previsto. Las desviaciones deben documentarse y justificarse (p. ej., redondeos, tamaños de lote mínimos, evitación de lotes irregulares).

**Análisis de dispersión** — Mide la distribución de los precios de ejecución entre las cuentas dentro de una operación bloque. En una asignación equitativa, todas las cuentas deberían recibir aproximadamente el mismo precio medio de ejecución. El análisis de dispersión señala las operaciones bloque en las que determinadas cuentas recibieron precios sistemáticamente mejores que otras. El análisis debe tener en cuenta motivos legítimos de dispersión, como distintos métodos de asignación (precio medio frente a ejecución secuencial) y restricciones a nivel de cuenta.

**Detección de favoritismo sistemático** — Amplía el análisis de cherry-picking a lo largo del tiempo para detectar patrones en los que cuentas concretas reciben de forma consistente asignaciones más favorables. Los enfoques estadísticos incluyen:

1. Comparar la calidad media de la asignación de cada cuenta (medida como desviación respecto a la referencia) con la media del grupo a lo largo de un periodo móvil
2. Ordenar las cuentas por calidad de asignación y comprobar si la clasificación está correlacionada con el tipo de cuenta (p. ej., cuentas propias, cuentas con comisión de éxito o cuentas de socios de la firma)
3. Análisis de regresión que comprueba si las características de la cuenta predicen la calidad de la asignación una vez controladas las características de la orden

**Reglas de asignación de OPV** — Las Reglas 5130 y 5131 de FINRA restringen la asignación de nuevas emisiones (OPV, ofertas secundarias) a determinadas personas, incluidos el personal de la casa de bolsa, los gestores de carteras y sus familiares directos. La vigilancia posterior a la operación debe verificar que las asignaciones de OPV no fluyan a personas restringidas. La Regla 5131 también prohíbe las asignaciones quid pro quo (condicionar las asignaciones a la recepción de una compensación excesiva) y el spinning (asignar OPV atractivas a directivos de clientes de banca de inversión).

**Monitorización de la rotación de operaciones** — Para las firmas que utilizan un sistema de rotación (en el que la primera cuenta en recibir una asignación va rotando entre operaciones), la monitorización posterior a la operación verifica que se respeta la rotación. Las desviaciones del calendario de rotación deben señalarse e investigarse.

**Asignación de ejecuciones parciales** — Cuando una orden bloque solo se ejecuta parcialmente, la ejecución parcial debe asignarse de forma equitativa. La monitorización posterior a la operación verifica que las ejecuciones parciales se asignen a prorrata (o conforme a la metodología declarada por la firma) en lugar de concentrarse en cuentas favorecidas. La asignación de ejecuciones parciales es un área habitual de cherry-picking, porque las ejecuciones parciales de operaciones rentables son especialmente valiosas.

### Monitorización basada en excepciones
La monitorización basada en excepciones es el marco operativo para gestionar el volumen de alertas que generan los sistemas de vigilancia.

**Ajuste de alertas** — Los sistemas de vigilancia generan alertas a partir de umbrales y reglas. El ajuste de alertas es el proceso continuo de modificar esos parámetros para optimizar el equilibrio entre sensibilidad (detectar infracciones reales) y especificidad (minimizar los falsos positivos). Un sistema que genera demasiados falsos positivos desborda a los investigadores y provoca fatiga de alertas, lo que hace que se pasen por alto infracciones reales. Un sistema demasiado conservador deja escapar infracciones. El ajuste implica analizar los datos históricos de alertas: revisar los resultados de las resoluciones (¿qué porcentaje de alertas acabó en hallazgos?), ajustar los umbrales a partir del análisis estadístico e implantar modelos de aprendizaje automático o de puntuación para priorizar las alertas por riesgo.

**Priorización de alertas** — No todas las alertas son igual de urgentes o significativas. Los marcos de priorización asignan puntuaciones de riesgo en función de factores como:

- La gravedad de la posible infracción (el uso de información privilegiada es más grave que una desviación menor en la asignación)
- El importe en dólares implicado
- El tipo de cuenta (cliente, propia, empleado)
- La persona implicada (personal sénior, reincidentes)
- La sensibilidad temporal (el front-running exige revisión inmediata)

Las alertas de alta prioridad deben encaminarse a investigadores sénior con SLA de tiempo de respuesta definidos.

**Flujo de trabajo de investigación** — El ciclo de vida estándar de una investigación es:

1. **Recepción de la alerta** — se genera la alerta y se asigna a un investigador.
2. **Triaje inicial** — el investigador revisa los detalles de la alerta y determina si merece una investigación completa o puede cerrarse como falso positivo conocido. Las decisiones de triaje deben documentarse.
3. **Investigación completa** — el investigador recopila evidencia adicional: registros de transacciones, comunicaciones (correo electrónico, chat, registros telefónicos), documentación de la cuenta, datos de mercado y cualquier contexto relevante (¿estaba el valor en una lista de restricción? ¿había un evento corporativo pendiente?).
4. **Resolución** — el investigador documenta los hallazgos y propone una resolución: cierre sin hallazgos, cierre con hallazgos y acción correctiva, o escalado.
5. **Revisión del supervisor** — un responsable de cumplimiento sénior revisa la investigación y aprueba la resolución.
6. **Escalado** — si procede, el asunto se escala al CCO, al asesor jurídico o a la alta dirección para determinar si se requiere un reporte regulatorio o una acción disciplinaria.

**Gestión de la antigüedad y de los SLA** — Las alertas deben investigarse dentro de plazos definidos. Los SLA deben escalonarse por prioridad:

- Alertas de alta prioridad: en un plazo de 2 a 5 días hábiles
- Alertas de prioridad media: en un plazo de 10 días hábiles
- Alertas de baja prioridad: en un plazo de 20 días hábiles

Un panel de antigüedad (aging dashboard) hace seguimiento de las alertas abiertas frente a los SLA y señala los elementos vencidos. Los incumplimientos persistentes de los SLA indican falta de personal, un ajuste deficiente de las alertas o problemas sistémicos de flujo de trabajo. Los reguladores esperan que las firmas puedan demostrar la resolución oportuna de las alertas: un hallazgo de examen con cientos de alertas antiguas sin revisar es una deficiencia supervisora grave.

**Documentación de alertas** — Toda alerta debe documentarse desde su generación hasta su resolución. La documentación debe incluir: los detalles de la alerta (disparador, umbral, datos), el análisis del investigador, la evidencia revisada, la justificación de la resolución, la aprobación del supervisor y las acciones de seguimiento. La documentación sirve a dos propósitos: crea una pista de auditoría lista para exámenes y proporciona datos para el ajuste de alertas y la evaluación del programa.

### Vigilancia de la negociación personal
Las firmas deben monitorizar la negociación personal de valores de empleados, directivos y personas con acceso para prevenir conflictos de interés y uso de información privilegiada.

**Monitorización de la negociación de empleados** — Las firmas deben recibir y revisar informes de transacciones personales de valores de las personas con acceso. Conforme a la Regla 204A-1 de la SEC (para asesores de inversión) y a las reglas de FINRA (para casas de bolsa), las personas con acceso deben informar de sus posiciones y transacciones. Los sistemas de vigilancia comparan la negociación de los empleados con las listas de restricción, las listas de seguimiento y la actividad de negociación de los clientes para detectar posibles casos de front-running o de negociación con MNPI.

**Verificación de la autorización previa (preclearance)** — Muchas firmas exigen a los empleados obtener autorización previa antes de ejecutar operaciones personales. La vigilancia posterior a la operación verifica que todas las operaciones personales contaron con autorización previa comparando las operaciones ejecutadas con los registros de autorización previa. Las operaciones ejecutadas sin autorización previa —o las que difieren de las condiciones autorizadas (otro valor, mayor tamaño, otra dirección)— deben señalarse e investigarse.

**Cumplimiento del periodo de mantenimiento** — Los códigos de ética de las firmas suelen imponer periodos mínimos de mantenimiento (p. ej., 30 o 60 días) para desincentivar la negociación especulativa a corto plazo que podría entrar en conflicto con los intereses de los clientes. La vigilancia posterior a la operación monitoriza los intervalos entre compra y venta en las cuentas personales y señala las infracciones.

**Aplicación de los periodos de bloqueo (blackout)** — Durante los periodos de bloqueo (normalmente en torno a anuncios de resultados, rebalanceos de carteras de fondos o cuando la firma posee MNPI sobre un valor), los empleados tienen prohibido negociar los valores afectados. Los sistemas de vigilancia deben cruzar la negociación personal con los periodos de bloqueo activos y las listas de restricción.

**Monitorización de plazos de reporte** — Las personas con acceso deben presentar:

- Informes iniciales de posiciones en un plazo de 10 días desde que se convierten en personas con acceso
- Informes anuales de posiciones en un plazo de 45 días desde el final del periodo de reporte
- Informes trimestrales de transacciones en un plazo de 30 días desde el final del trimestre

Los sistemas de vigilancia hacen seguimiento del cumplimiento de la presentación y señalan los informes tardíos o faltantes.

### Disparadores de reporte regulatorio
Las actividades de vigilancia posterior a la operación pueden identificar condiciones que activan obligaciones específicas de reporte regulatorio.

**Umbrales de presentación de SAR** — Las casas de bolsa deben presentar SAR por transacciones de 5.000 dólares o más que la firma sepa, sospeche o tenga motivos para sospechar que implican actividad ilegal, evasión de la BSA o no tienen un propósito lícito aparente (31 CFR sección 1023.320). Los hallazgos de la vigilancia posterior a la operación —como el wash trading, el layering o patrones de negociación inusuales sin justificación económica— pueden satisfacer el elemento de sospecha. La decisión de presentar corresponde al responsable de cumplimiento de AML, y se aplica la prohibición de revelación del SAR. La regla de AML de FinCEN para asesores de inversión, que extiende a los asesores de inversión cubiertos las obligaciones de presentación de SAR, tiene una fecha de entrada en vigor aplazada al 1 de enero de 2028 (retrasada desde el 1 de enero de 2026 por la regla final de FinCEN de diciembre de 2025).

**Reporte de grandes operadores (Formulario 13H)** — El análisis posterior a la operación puede identificar cuentas o personas cuya actividad de negociación agregada alcanza los umbrales de gran operador (2 millones de acciones o 20 millones de dólares en un solo día, o 20 millones de acciones o 200 millones de dólares en un mes natural). Las casas de bolsa deben monitorizar a los clientes que alcanzan el umbral pero no se han identificado por sí mismos con un LTID, y deben mantener registros de transacciones de todas las cuentas de grandes operadores.

**Solicitudes de blue sheet** — Aunque las solicitudes de blue sheet parten de la SEC, el sistema de vigilancia posterior a la operación de una firma debe ser capaz de extraer y producir los datos de transacciones exigidos (identidad del cliente, cuenta, valor, fecha, precio, cantidad, capacidad) dentro del plazo especificado por la SEC. Las firmas que descubren posibles problemas durante la preparación de una blue sheet (p. ej., negociación por personas restringidas, actividad de gran operador no reportada) deben evaluar si procede el autorreporte.

**Obligaciones de reporte al CAT** — Todos los eventos reportables del ciclo de vida de la orden —origen, encaminamiento, modificación, cancelación, ejecución y asignación— deben reportarse al CAT antes de las 8:00 hora del Este del día T+1. Los procesos de cumplimiento posterior a la operación deben verificar que las presentaciones al CAT son exactas y completas, y que los errores se corrigen dentro del plazo T+3.

**Reporte TRACE (renta fija)** — Las transacciones OTC en valores de renta fija elegibles para TRACE deben reportarse en un plazo de 15 minutos desde la ejecución. La monitorización posterior a la operación debe verificar que los informes TRACE son oportunos y exactos, y señalar los informes tardíos para su subsanación.

**Reporte de posiciones cortas** — La Regla 4560 de FINRA exige el reporte quincenal de las posiciones cortas. Los sistemas posteriores a la operación deben rastrear y reportar con exactitud las posiciones cortas a las fechas de liquidación designadas.

### Tecnología de vigilancia
Un cumplimiento posterior a la operación eficaz requiere una infraestructura tecnológica sólida.

**Requisitos de datos** — Los sistemas de vigilancia consumen datos de múltiples fuentes:

- Sistemas de gestión de órdenes (detalles de la orden, marcas temporales, identificadores de cuenta)
- Sistemas de gestión de ejecución (precios de ejecución, cantidades, centros)
- Datos maestros de cuentas (perfiles de clientes, objetivos de inversión, tipo de cuenta, relaciones)
- Datos de mercado (precios, volúmenes, referencias)
- Datos de eventos corporativos (fechas de resultados, anuncios de fusiones y adquisiciones, actuaciones de la FDA)
- Datos de comunicaciones (correo electrónico, chat, voz)
- Datos de referencia (listas de restricción, listas de seguimiento, plantillas de empleados)

La integridad y la puntualidad de los datos son fundamentales: la analítica de vigilancia vale tanto como los datos de entrada.

**Normalización de datos** — Los datos de transacciones procedentes de múltiples sistemas de origen deben normalizarse a un esquema común:

- Identificadores de valores coherentes (mapeo entre CUSIP, ISIN, tickers e identificadores internos)
- Marcas temporales estandarizadas (UTC o un único huso horario de referencia con precisión de milisegundos)
- Identificadores de cuenta uniformes (mapeo entre sistemas que pueden usar numeraciones de cuenta distintas)
- Clasificaciones coherentes de los tipos de operación (compra, venta, venta en corto, cobertura)

Los fallos de normalización son una de las principales causas de falsos positivos y de detecciones omitidas en los sistemas de vigilancia.

**Analítica y modelos de puntuación** — Los sistemas de vigilancia modernos combinan alertas basadas en reglas (incumplimientos de umbrales, coincidencias de patrones) con modelos estadísticos y de aprendizaje automático (detección de anomalías, puntuación de comportamiento). Las alertas basadas en reglas son transparentes y auditables, pero rígidas. Los modelos estadísticos pueden detectar patrones novedosos, pero exigen una validación y una explicabilidad cuidadosas a efectos regulatorios. El enfoque híbrido —usar modelos para puntuar y priorizar las alertas generadas por reglas— es cada vez más habitual. Todos los modelos deben documentarse, validarse y someterse a revisión periódica.

**Gestión de casos** — Un sistema de gestión de casos hace seguimiento de cada alerta a lo largo de su ciclo de vida: asignación, investigación, adjunción de evidencia, resolución, revisión del supervisor y cierre. El sistema debe admitir encaminamiento de flujos de trabajo, seguimiento de SLA, escalado, pistas de auditoría y reporte. Los datos de gestión de casos son el principal artefacto que se revisa en los exámenes regulatorios del programa de vigilancia de una firma.

**Apoyo a los exámenes regulatorios** — Los sistemas de vigilancia deben ser capaces de producir informes listos para examen: volúmenes de alertas y estadísticas de resolución, cronologías y resultados de las investigaciones, historial de ajustes y su justificación, análisis de cobertura (qué patrones se monitorizan, cuáles no y por qué) y expedientes de casos de muestra que demuestren la calidad de las investigaciones. Los reguladores —en particular la División de Exámenes de la SEC y el departamento de Regulación de Mercados de FINRA— evalúan no solo si la firma tiene un programa de vigilancia, sino si es eficaz, cuenta con personal adecuado y responde a los problemas identificados.

## Ejemplos resueltos

Hay dos ejemplos resueltos en [references/examples.md](references/examples.md): cárgalos para ver un escenario de extremo a extremo: (1) construir un programa de vigilancia de operaciones para una casa de bolsa de tamaño medio, (2) implantar la monitorización de la equidad en la asignación para un RIA que gestiona carteras modelo. Para ver un ejemplo de marco de comité de mejor ejecución, consulta la skill trade-execution (de esta biblioteca).

## Errores frecuentes
- Ejecutar la vigilancia de churning con un único umbral de rotación fijo para todos los tipos de cuenta: los umbrales deben calibrarse según los objetivos de inversión del cliente, con umbrales más bajos para las cuentas conservadoras y orientadas a rentas
- Monitorizar las asignaciones solo a nivel de operación bloque sin ejecutar un análisis longitudinal de favoritismo sistemático: una firma puede producir asignaciones individuales equitativas y aun así favorecer sistemáticamente a determinadas cuentas con el tiempo mediante una selección sutil de qué cuentas participan en qué bloques
- Confiar en la vigilancia por lotes de fin de día para patrones sensibles al tiempo como el front-running y el marking the close: estos patrones exigen detección en T+0 o casi en tiempo real para permitir una investigación e intervención oportunas
- No integrar la vigilancia de comunicaciones (correo electrónico, chat, voz) con la vigilancia de operaciones: los casos de uso de información privilegiada y de negociación coordinada casi siempre requieren evidencia de comunicaciones; los sistemas en silos pierden estas conexiones
- Fijar umbrales de alerta demasiado conservadores para minimizar los falsos positivos, lo que genera una infradetección de infracciones reales: los reguladores consideran la infradetección una deficiencia más grave que una tasa elevada de falsos positivos, siempre que la firma pueda demostrar una resolución oportuna de las alertas
- Tratar las estadísticas de resolución de alertas como la medida de la eficacia del programa: un programa que cierra el 99 % de las alertas «sin hallazgos» puede indicar una mala calibración más que una cartera de negocio limpia
- Permitir que se acumule un atraso de alertas antiguas sin investigar: los reguladores consideran que un gran atraso de alertas abiertas es evidencia de un programa de vigilancia inadecuado, con independencia de la explicación que dé la firma
- Excluir del alcance de la vigilancia las cuentas de negociación propia y las cuentas de empleados: estas cuentas son de mayor riesgo y deben recibir un escrutinio reforzado, no reducido
- Realizar revisiones de mejor ejecución utilizando solo estadísticas agregadas sin examinar las ejecuciones atípicas individuales: las métricas agregadas pueden enmascarar problemas sistemáticos con tipos de orden, valores o centros concretos
- Documentar las resoluciones de las investigaciones con afirmaciones concluyentes («no se encontró infracción») en lugar de con un análisis sustantivo: los examinadores regulatorios esperan ver el trabajo analítico que sustenta la resolución
- No actualizar la evaluación de riesgos de la vigilancia cuando la firma entra en nuevas líneas de negocio, lanza nuevos productos o experimenta un crecimiento significativo: el programa de vigilancia debe evolucionar con el perfil de riesgo de la firma
- Descuidar la vigilancia de la negociación personal del personal no dedicado a inversiones que, no obstante, puede tener acceso a MNPI (p. ej., personal de operaciones que procesa órdenes bloque, personal tecnológico con acceso a los sistemas de gestión de órdenes)

## Referencias cruzadas
- **pre-trade-compliance** (skill pre-trade-compliance, de esta biblioteca): las comprobaciones previas a la operación (cribado de listas de restricción, límites de posición, requisitos de margen) son la primera línea de defensa; la vigilancia posterior a la operación detecta lo que los controles previos pasan por alto y valida que esos controles están funcionando
- **trade-execution** (skill trade-execution, de esta biblioteca): los datos de calidad de ejecución alimentan directamente la revisión de la mejor ejecución; el cumplimiento posterior a la operación evalúa si la función de ejecución está cumpliendo sus obligaciones
- **order-lifecycle** (skill order-lifecycle, de esta biblioteca): la vigilancia posterior a la operación depende de datos completos y exactos del ciclo de vida de la orden, desde su origen hasta su ejecución y asignación; las lagunas en los datos del ciclo de vida de la orden crean puntos ciegos de vigilancia
- **sales-practices** (plugin sales-practices del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): el churning, la negociación no autorizada y el abuso de breakpoints son infracciones de prácticas de venta que se detectan mediante la vigilancia posterior a la operación; la skill sales-practices cubre las reglas sustantivas, mientras que esta skill cubre la metodología de detección
- **anti-money-laundering** (skill anti-money-laundering, de esta biblioteca): los hallazgos de la vigilancia posterior a la operación pueden activar obligaciones de presentación de SAR; la skill de AML cubre el marco sustantivo de cumplimiento, mientras que esta skill cubre la detección mediante vigilancia que identifica la actividad reportable
- **books-and-records** (skill books-and-records, de esta biblioteca): los expedientes de casos de vigilancia, la documentación de alertas, los registros de investigaciones y las actas del comité son libros y registros sujetos a requisitos de conservación conforme a las Reglas 17a-3/17a-4 y a la Regla 204-2 de la SEC
- **regulatory-reporting** (skill regulatory-reporting, de esta biblioteca): la vigilancia posterior a la operación puede activar obligaciones de reporte regulatorio (SAR, presentaciones 13H, correcciones TRACE, subsanación de errores del CAT); la skill regulatory-reporting cubre la mecánica de presentación
- **conflicts-of-interest** (skill conflicts-of-interest, de esta biblioteca): la equidad en la asignación, el cherry-picking y la vigilancia de la negociación personal abordan conflictos de interés; la skill conflicts-of-interest cubre el marco de identificación y mitigación, mientras que esta skill cubre la metodología de detección posterior a la operación

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
