---
name: next-best-action
description: "Diseña e implanta motores de siguiente mejor acción (next-best-action) que presentan a los asesores recomendaciones proactivas y priorizadas a partir de eventos de cartera, de vida, de mercado y de cumplimiento normativo. Úsala cuando el usuario pregunte por la construcción de alertas de asesor basadas en eventos, el diseño de la lógica de disparadores para desviaciones de cartera o grandes movimientos de efectivo, la priorización de acciones que compiten entre sí en toda una cartera de clientes, el enrutamiento de las recomendaciones NBA al miembro del equipo adecuado, la medición de las tasas de aceptación de NBA o la automatización de acciones impulsadas por el cumplimiento normativo, como los recordatorios de revisión anual. Actívala también cuando los usuarios mencionen 'next best action', 'advisor nudges', 'proactive outreach', 'what should I do for this client', 'event-driven triggers', 'action queue', 'client contact gap', 'RMD reminder' o 'advisor productivity tool'."
---

# Siguiente mejor acción — Recomendaciones de asesor basadas en eventos

## Conceptos fundamentales

### Marco de la siguiente mejor acción

La siguiente mejor acción (next-best-action, NBA) es una metodología de productividad del asesor y de servicio al cliente que analiza los datos del cliente repartidos entre distintos sistemas para destacar la única acción más valiosa que un asesor debería emprender con cada cliente en un momento dado. El concepto procede del CRM y de la automatización de marketing —sectores que llevan mucho tiempo utilizando motores de recomendación basados en eventos para orientar al personal de cara al cliente hacia interacciones de alto valor—, pero su aplicación en la gestión de patrimonios responde a un conjunto distinto de retos: los asesores que gestionan cientos de relaciones con clientes no pueden monitorizar manualmente cada cartera, cada acontecimiento vital, cada plazo de cumplimiento normativo y cada punto de contacto de la práctica en toda su cartera de clientes.

La NBA se diferencia radicalmente de la gestión tradicional de tareas. La gestión tradicional de tareas es reactiva y manual: los asesores crean sus propias listas de tareas, responden a las solicitudes entrantes de los clientes y se apoyan en la memoria o en revisiones periódicas para identificar oportunidades de contacto. La NBA es proactiva y basada en datos: el sistema monitoriza de forma continua los datos del cliente a través de los flujos del depositario, los registros del CRM, los planes financieros, los calendarios de cumplimiento y los datos de mercado, identifica automáticamente las situaciones que merecen la atención del asesor y recomienda acciones concretas con el contexto que las respalda.

Los componentes fundamentales de un sistema NBA son:

- **Detección de eventos** — Monitorización continua de las fuentes de datos para identificar eventos desencadenantes (desviación de cartera, gran movimiento de efectivo, hito vital, plazo de cumplimiento normativo, dislocación del mercado).
- **Identificación de acciones** — Correspondencia entre los eventos detectados y un catálogo de acciones recomendadas (programar una revisión, proponer un rebalanceo, plantear la cosecha de pérdidas fiscales, actualizar los beneficiarios).
- **Priorización** — Puntuación y ordenación de las acciones que compiten entre sí en todos los clientes para que los asesores se centren en las actividades de mayor valor dado el tiempo limitado disponible.
- **Enrutamiento** — Dirección de cada acción a la persona adecuada según su rol, su especialización, su relación con el cliente y su disponibilidad.
- **Entrega** — Presentación de las recomendaciones a través de los canales que los asesores realmente utilizan (panel de control, notificación móvil, resumen por correo electrónico, tarea del CRM).
- **Seguimiento** — Registro del resultado de cada acción (aceptada, aplazada, rechazada, completada) para cerrar el bucle de retroalimentación y mejorar las recomendaciones futuras.

### Detección de eventos y tipos de disparador

La calidad de un sistema NBA depende de la amplitud y la fiabilidad de su detección de eventos. Los eventos se agrupan en cinco categorías, y cada una exige fuentes de datos y lógica de detección distintas.

**Los eventos de cartera** se detectan a partir de los flujos de datos del depositario, los sistemas de gestión de carteras y los datos de mercado:

- Desviación por encima del umbral — La asignación real de un cliente se ha apartado del modelo objetivo más allá de la banda de tolerancia de la firma (por ejemplo, una asignación a renta variable del 72% frente a un objetivo del 65% con una tolerancia del 5%). Requiere datos de posiciones en tiempo real o diarios y la asignación de un modelo.
- Gran ingreso o retirada de efectivo — Se ha producido un movimiento significativo de efectivo (definido normalmente por importe absoluto o por porcentaje de la cartera). Se detecta a partir de los flujos de transacciones del depositario. Un ingreso de 200.000 dólares en una cuenta de 1 millón de dólares señala una oportunidad de inversión; una retirada de 200.000 dólares de esa misma cuenta puede señalar un evento de liquidez que exija replantear el plan.
- Posición concentrada — Una única posición ha crecido hasta superar un umbral de concentración (por ejemplo, el 10% o el 15% del valor de la cartera), ya sea por apreciación, por compras adicionales o por el devengo de retribución en acciones. Se detecta a partir de datos de posiciones a nivel de título.
- Oportunidad de cosecha de pérdidas fiscales — Las pérdidas no realizadas en cuentas sujetas a impuestos superan un umbral de relevancia, especialmente cerca del cierre del año o tras caídas del mercado. Requiere datos de base de coste a nivel de lote y precios de mercado.
- Distribución mínima obligatoria (RMD) pendiente — Un cliente con una IRA tradicional o una IRA heredada se acerca al plazo de una RMD o ya lo ha alcanzado. Requiere datos del tipo de cuenta y la fecha de nacimiento del cliente. Los plazos de las RMD son absolutos (31 de diciembre para la mayoría; 1 de abril del año siguiente para el año en que el titular cumple 73 años).
- Llamada de margen — La cuenta de margen de un cliente ha incumplido los requisitos de mantenimiento. Requiere datos de saldo de margen y de patrimonio del depositario. Las llamadas de margen son sensibles al tiempo y suelen exigir resolución el mismo día o al día siguiente.

**Los eventos vitales** se detectan a partir de datos del CRM, información declarada por el cliente y registros públicos:

- Hitos de cumpleaños — Disparadores financieros basados en la edad: 59 años y medio (retiradas de IRA sin penalización), 62 (elegibilidad para el Seguro Social anticipado), 65 (elegibilidad para Medicare), 70 años y medio (distribuciones benéficas cualificadas desde IRA), 73 (edad de inicio de las RMD conforme a SECURE 2.0 para los nacidos entre 1951 y 1959). Se detectan a partir de la fecha de nacimiento del cliente en el CRM.
- Matrimonio, divorcio, fallecimiento del cónyuge — Transiciones vitales importantes que exigen una revisión integral del plan financiero, la actualización de beneficiarios, la retitularización de cuentas y, potencialmente, una estrategia de inversión revisada. Se detectan normalmente a través de actualizaciones del CRM notificadas por el asesor o de contactos iniciados por el cliente.
- Nacimiento de un hijo o nieto — Desencadena conversaciones sobre ahorro para educación (planes 529), revisión del seguro de vida, actualizaciones del plan patrimonial y cambios en la designación de beneficiarios.
- Cambio de empleo o jubilación — Cambios de ingresos, transiciones de prestaciones del empleador (traspaso de 401k), aceleración del devengo de opciones sobre acciones y RSU, y un posible cambio en el horizonte temporal de inversión y en el perfil de riesgo.

**Los eventos de mercado** se detectan a partir de flujos de datos de mercado, analítica de carteras y sistemas de investigación:

- Caída sectorial o de clase de activo que afecta a las posiciones del cliente — Un descenso significativo en un sector o una clase de activo en la que el cliente tiene una exposición relevante. Requiere mapear las posiciones del cliente a sectores y monitorizar las rentabilidades a nivel sectorial.
- Cambio de tipos de interés que afecta a la asignación a renta fija — Movimientos significativos de tipos que afectan al riesgo de duración, al rendimiento o al valor relativo de las posiciones en renta fija de un cliente. Especialmente relevante para clientes con grandes asignaciones a bonos o que se acercan a la fase de distribución de rentas.
- Lanzamiento de un fondo o producto nuevo que sustituye a una posición actual — Una alternativa de menor coste, mejor comportamiento o mayor eficiencia fiscal a un fondo que los clientes tienen actualmente. Se detecta mediante investigación de productos y analítica comparativa.

**Los eventos de cumplimiento normativo** se detectan a partir de los calendarios de cumplimiento, los registros de actividad del CRM y los datos regulatorios:

- Revisión anual vencida — El cliente no ha recibido una revisión formal de cartera o de idoneidad dentro del intervalo exigido por la firma (normalmente 12 meses). Se detecta comparando la fecha de la última revisión en el CRM con la fecha actual.
- Recertificación de idoneidad o de interés superior pendiente — La información del perfil del cliente está obsoleta y requiere una nueva confirmación. Es especialmente importante conforme a la Reg BI, donde la obligación de cuidado exige que las recomendaciones reflejen las circunstancias actuales del cliente.
- Entrega de información obligatoria — Nuevas normas o modificaciones de reglas exigen entregar a los clientes existentes información actualizada (actualizaciones del Form CRS, enmiendas del Form ADV, avisos de privacidad).

**Los eventos de la práctica** se detectan a partir del seguimiento de la actividad del CRM y de los datos de gestión de la práctica:

- Brecha de contacto con el cliente — No se ha contactado con un cliente (por ningún canal) dentro del estándar de servicio que la firma tiene definido para su nivel. Por ejemplo, un cliente de nivel 1 (más de 5 millones de dólares de AUM) con un estándar de contacto trimestral con el que no se ha contactado en 100 días.
- Próxima renovación de contrato — Se acerca la renovación de un contrato de asesoramiento o la revisión del baremo de comisiones.
- Oportunidad de referencia — Un cliente ha tenido recientemente una experiencia positiva (un periodo de rentabilidad fuerte, un hito exitoso del plan financiero, una interacción de servicio favorable) que presenta una oportunidad natural para una conversación de referencia.

### Biblioteca de acciones y lógica de recomendación

La biblioteca de acciones es el catálogo de todas las acciones que el sistema NBA puede recomendar. Cada acción es una unidad de trabajo del asesor definida y repetible, con plantillas, requisitos de contexto y criterios de finalización asociados.

**Diseño del catálogo de acciones.** Una biblioteca de acciones bien diseñada suele incluir entre 30 y 60 acciones distintas, organizadas por categoría. Ejemplos:

- Programar la reunión de revisión anual
- Proponer un rebalanceo de la cartera hacia el modelo objetivo
- Plantear una oportunidad de cosecha de pérdidas fiscales con el ahorro fiscal estimado
- Recomendar un análisis de conversión a Roth IRA (relevante para clientes en tramos impositivos temporalmente bajos)
- Actualizar las designaciones de beneficiarios tras un evento vital
- Revisar la adecuación de la cobertura de seguro de vida
- Plantear una revisión del plan patrimonial (desencadenada por un cambio legislativo, por el crecimiento del patrimonio o por un cambio familiar)
- Contactar con el cliente por una gran posición de efectivo sin invertir
- Felicitar al cliente por un hito vital (cumpleaños, jubilación, nacimiento de un nieto)
- Ofrecer un servicio de planificación financiera a un cliente que solo tiene inversión
- Presentar una estrategia de donaciones benéficas (fondo asesorado por donantes, distribución benéfica cualificada)
- Plantear una estrategia de solicitud del Seguro Social (al acercarse la edad de elegibilidad)
- Revisar una cuenta externa (held-away) por si hay una oportunidad de consolidación
- Entregar la información obligatoria de cumplimiento normativo

**Plantillas de acción.** Cada acción de la biblioteca incluye materiales de apoyo preconstruidos que reducen el tiempo de preparación del asesor y aumentan la probabilidad de que la acción se complete:

- Puntos de conversación — Temas clave de discusión adaptados al disparador concreto y al contexto del cliente (por ejemplo, "Su cartera se ha desviado hasta el 72% en renta variable frente a su objetivo del 65%. Le recomiendo rebalancear reduciendo el exceso en renta variable de gran capitalización y aumentando la exposición a renta variable internacional y a renta fija. Esta operación permitiría además materializar aproximadamente 12.000 dólares en pérdidas para compensar las ganancias que realizamos a principios de este año.").
- Borradores de correo electrónico — Correos de contacto redactados de antemano y personalizados con el nombre del cliente, los detalles del disparador concreto y los siguientes pasos propuestos. El asesor los revisa y los edita antes de enviarlos.
- Órdenes del día de las reuniones — Órdenes del día estructuradas para reuniones de revisión, conversaciones de planificación o charlas sobre un tema concreto.
- Resúmenes de análisis — Análisis cuantitativos generados de antemano (informe de desviación, estimación de cosecha de pérdidas fiscales, cálculo de la RMD, comparación de comisiones) adjuntos a la recomendación.

**Lógica de recomendación.** Los sistemas NBA utilizan dos enfoques principales para asociar los disparadores a las acciones:

- Lógica basada en reglas — Reglas deterministas SI-ENTONCES que asocian disparadores concretos a acciones concretas. Ejemplo: SI la edad del cliente alcanza los 72 años Y tiene una IRA tradicional Y no se ha registrado ninguna distribución por RMD este año ENTONCES recomendar "Contactar con el cliente sobre la RMD antes del plazo del 31 de diciembre". La lógica basada en reglas es transparente, auditable y apropiada para disparadores impulsados por el cumplimiento normativo y bien comprendidos.
- Lógica mejorada con aprendizaje automático — Modelos de aprendizaje automático que aprenden del comportamiento histórico de los asesores para mejorar las recomendaciones. El modelo observa qué acciones recomendadas aceptan o rechazan los asesores, qué acciones conducen a resultados positivos (retención de clientes, activos adicionales, planes completados) y qué características del cliente predicen la relevancia de una acción. La mejora con aprendizaje automático se superpone a la lógica basada en reglas: las reglas garantizan que nunca se pasen por alto las acciones obligatorias, mientras que el aprendizaje automático mejora la ordenación y la presentación de las acciones discrecionales.

### Priorización y puntuación

No todas las acciones son iguales. Un asesor con 200 clientes puede tener 50 acciones pendientes cualquier día, pero de forma realista podrá completar entre cinco y siete. La puntuación de priorización determina qué acciones encabezan la cola.

**Dimensiones de puntuación.** Una priorización eficaz considera varias dimensiones, cada una puntuada en una escala normalizada:

- **Urgencia** — ¿Hasta qué punto la acción es sensible al tiempo? Un plazo de RMD en diciembre es más urgente en noviembre que en marzo. Una llamada de margen es urgente de inmediato. Una oportunidad de referencia tiene baja urgencia. La puntuación de urgencia debe incorporar tanto los plazos duros (fechas de cumplimiento, plazos regulatorios) como los plazos blandos (ventanas de oportunidad óptimas que se pierden sin generar incumplimientos).
- **Impacto** — ¿Cuál es el beneficio potencial de completar la acción? El impacto puede medirse en varias subdimensiones: potencial de ingresos (¿llevará la acción a nuevos activos, a un encargo de planificación o a retener AUM?), riesgo de retención (¿corre el cliente el riesgo de marcharse si no se aborda este asunto?), requisito de cumplimiento (¿la acción viene impuesta por una norma o por la política de la firma?), satisfacción del cliente (¿reforzará la acción la relación?).
- **Esfuerzo** — ¿Cuánto tiempo de asesor y cuánta preparación requiere la acción? Una llamada rápida de felicitación exige cinco minutos; una revisión integral del plan financiero exige varias horas de preparación y una reunión de 90 minutos. La puntuación de esfuerzo garantiza que la cola incluya una mezcla realista de victorias rápidas y encargos sustanciales.
- **Importancia del cliente** — ¿Cuál es el nivel del cliente, su AUM, la profundidad de la relación y su valor estratégico? La mayoría de las firmas ponderan más las acciones destinadas a clientes de niveles superiores, lo que refleja el impacto desproporcionado que tiene retener y profundizar las relaciones grandes. Sin embargo, esta ponderación no debe hacer que los clientes de niveles inferiores queden sistemáticamente desatendidos: las acciones impulsadas por el cumplimiento normativo y por el riesgo deben primar sobre la puntuación basada en el nivel.

**Puntuación compuesta.** La puntuación global de prioridad es una combinación ponderada de las puntuaciones de cada dimensión:

Priority = (W_urgency x Urgency) + (W_impact x Impact) - (W_effort x Effort) + (W_client x ClientImportance)

Las ponderaciones se calibran según las prioridades estratégicas de la firma. Una firma centrada en el crecimiento puede ponderar intensamente el impacto y la importancia del cliente. Una firma bajo escrutinio regulatorio puede ponderar intensamente la urgencia y el impacto de las cuestiones de cumplimiento. Las ponderaciones deben revisarse y ajustarse periódicamente en función de los resultados del negocio.

**Gestión de la cola de prioridades.** El diseño de la cola previene la fatiga de acciones, el fenómeno por el cual los asesores ignoran las recomendaciones porque el sistema genera demasiadas:

- Limitar la cola diaria a entre cinco y siete acciones por asesor — una regla práctica (no un hallazgo de investigación citado): las colas más grandes tienden a deprimir las tasas de finalización y a alimentar la fatiga de acciones.
- Asegurar que la cola incluya una mezcla de tipos de acción — no exclusivamente elementos de cumplimiento ni exclusivamente elementos impulsados por los ingresos.
- Permitir que los asesores aplacen acciones (con un periodo de posposición) sin descartarlas de forma permanente. Las acciones aplazadas vuelven a la cola tras el periodo de posposición con una puntuación de prioridad ajustada.
- Las acciones impulsadas por el cumplimiento normativo con plazos próximos deben marcarse como no aplazables una vez entran en una ventana crítica (por ejemplo, dentro de los 15 días anteriores al plazo).

**Consideración de la capacidad del asesor.** El sistema NBA debe tener en cuenta la disponibilidad del asesor al generar las colas. Un asesor que vuelve de vacaciones se enfrenta a un atraso acumulado; un asesor con un día ligero de reuniones tiene capacidad para una acción compleja. La integración con el calendario del asesor y con el registro de actividad del CRM permite generar colas que conocen esa capacidad.

### Enrutamiento y asignación de acciones

No todas las acciones requieren la atención personal del asesor. Un enrutamiento eficaz dirige cada acción a la persona adecuada según la naturaleza del trabajo, la necesidad de relación y la estructura del equipo.

**Reglas de enrutamiento por rol:**

- **Asesor** — Decisiones de relación, conversaciones complejas, interacciones con clientes de alto valor, conversaciones sobre estrategia de inversión, revisiones de planificación financiera. El asesor se ocupa de las acciones en las que la relación personal y el criterio profesional son esenciales.
- **Asociado de servicio al cliente (CSA)** — Programación de reuniones, recopilación de documentación, llamadas de seguimiento rutinarias, solicitudes de mantenimiento de cuentas, felicitaciones por cumpleaños y hitos (si la firma delega estas tareas). Los CSA se ocupan de las acciones que son importantes pero no requieren la especialización del asesor.
- **Equipo de operaciones** — Traspasos de cuentas, tramitación de designaciones de beneficiarios, correcciones de base de coste, tramitación de distribuciones, documentación de apertura de cuentas. Operaciones se ocupa de las acciones que implican ejecución de back office.
- **Equipo de cumplimiento normativo** — Entrega de información regulatoria, revisión de recertificación de idoneidad, elementos de revisión publicitaria, resolución de excepciones de cumplimiento. Cumplimiento se ocupa de las acciones que requieren especialización regulatoria o aprobación supervisora.

**Reglas de escalado.** Las acciones que no se completan dentro de su acuerdo de nivel de servicio (SLA) deben escalarse automáticamente:

- Nivel 1 (acercándose al SLA) — Indicador visual en el panel de control (cambio de color de verde a amarillo).
- Nivel 2 (en el SLA) — Notificación push a la persona asignada y a su supervisor.
- Nivel 3 (SLA superado) — Escalado al responsable de la práctica o al responsable de la sucursal, con la acción vencida marcada en los informes de dirección.
- Nivel 4 (acciones de cumplimiento con el SLA superado) — Escalado al director de cumplimiento normativo (CCO), con la acción vencida registrada como excepción de cumplimiento.

**Enrutamiento basado en equipos.** En las prácticas de asesoramiento organizadas por equipos, las reglas de enrutamiento deben considerar la especialización del asesor (planificación fiscal, planificación patrimonial, rentas de jubilación), su carga de trabajo actual y la asignación de clientes. Si el asesor principal no está disponible, el sistema debe enrutar las acciones sensibles al tiempo a un asesor suplente designado en lugar de dejar que envejezcan en la cola.

### Canales de entrega y avisos

La recomendación mejor priorizada no sirve de nada si el asesor nunca la ve. El diseño de los canales de entrega y el formato de los avisos (nudges) afectan directamente a las tasas de adopción.

**Canales de entrega:**

- **Widget del panel de control (briefing matinal)** — Una sección dedicada de la pantalla de inicio del asesor que muestra la cola de prioridades del día. El briefing matinal es el canal de entrega principal de la mayoría de las implantaciones de NBA y está diseñado para ser lo primero que el asesor revise cada día. Un briefing matinal eficaz muestra las cinco a siete acciones principales ordenadas por prioridad, con un resumen de una línea y el nombre del cliente para cada una.
- **Notificaciones push (móvil y escritorio)** — Alertas en tiempo real para acciones urgentes y sensibles al tiempo (llamada de margen, gran ingreso de efectivo, plazo de cumplimiento en menos de 48 horas). Las notificaciones push deben reservarse para elementos realmente urgentes a fin de evitar la fatiga de notificaciones.
- **Resumen por correo electrónico (diario o semanal)** — Un correo de resumen que enumera las acciones pendientes, los plazos próximos y las acciones completadas en el periodo anterior. El resumen por correo sirve como canal secundario y como registro al que el asesor puede referirse fuera del panel de control. Los resúmenes semanales funcionan bien para los resúmenes a nivel de práctica; los resúmenes diarios encajan en prácticas de gran volumen.
- **Creación de tareas en el CRM** — Las recomendaciones de NBA crean automáticamente tareas en el sistema CRM de la firma, lo que garantiza que las acciones se sigan en la herramienta de trabajo que el asesor ya utiliza. La integración con el CRM es crítica para la adopción: si los asesores tienen que consultar un sistema aparte para ver las recomendaciones de NBA, la adopción será baja.
- **Integración con el calendario** — Para las acciones que implican reuniones con clientes, el sistema puede sugerir o bloquear automáticamente tiempo en el calendario según los horarios de reunión preferidos por el cliente y la disponibilidad del asesor. Esto reduce la fricción entre "debería programar una revisión con este cliente" y programarla realmente.

**Diseño de los avisos.** Un aviso (nudge) es la unidad atómica de la entrega de NBA: el mensaje breve y accionable que presenta la recomendación al asesor. Los avisos eficaces comparten varias características:

- Brevedad — Dos o tres frases como máximo en la visualización inicial. El asesor debe poder leer el aviso en menos de 10 segundos y decidir si actúa.
- Contexto — El aviso incluye suficiente información específica del cliente para que el asesor entienda por qué importa la acción sin abrir el expediente completo del cliente. Incluye el evento desencadenante, el dato relevante y la acción recomendada.
- Accionabilidad — El aviso incluye una llamada a la acción clara y un enlace directo para ejecutarla. "John Smith ingresó 150.000 dólares ayer. Su cartera tiene ahora un 12% en efectivo frente a un objetivo del 3%; se recomienda invertir conforme a su modelo de crecimiento. [Ver cuenta] [Crear propuesta]."
- Priorización — Las señales visuales (códigos de color, iconos, posición en la cola) comunican la prioridad de la acción en relación con los demás elementos.

**Momento de entrega.** El momento en que se entregan los avisos afecta a la adopción:

- Entrega matinal (7:00-8:00) para la cola de prioridades diaria, de modo que los asesores empiecen el día con un plan de acción claro.
- Entrega en tiempo real para los elementos urgentes (llamadas de margen, plazos de cumplimiento del mismo día, grandes movimientos de efectivo).
- Entrega tras el cierre del mercado para los disparadores relacionados con el rendimiento (alertas de caída, notificaciones de desviación) que no deben interrumpir la jornada de negociación.
- Entrega al final de la semana para los resúmenes a nivel de práctica y la previsión de la semana siguiente.

### Contexto del cliente y personalización

Las recomendaciones de NBA eficaces requieren un contexto profundo del cliente. Una recomendación genérica del tipo "llama a este cliente" es mucho menos accionable que una recomendación que explica por qué importa la llamada y aporta puntos de conversación específicos del cliente.

**Ensamblaje del contexto.** Cuando un evento activa una recomendación de NBA, el sistema debe ensamblar un paquete de contexto que incluya:

- **Perfil de inversión** — Asignación actual, modelo objetivo, perfil de riesgo, objetivos de inversión, tipos de cuenta, situación fiscal, resumen de la base de coste.
- **Estado del plan financiero** — Plan actual (si existe), grado de financiación de los objetivos, probabilidad de Monte Carlo, supuestos clave, hitos próximos. Un cliente cuyo plan de jubilación está financiado al 95% requiere una conversación distinta de la de uno que está al 60%.
- **Interacciones recientes** — Fecha del último contacto, fecha de la última reunión, temas tratados, tareas pendientes de reuniones anteriores, solicitudes de servicio recientes. El asesor no debe llamar a un cliente sin saber que este llamó ayer al servicio de atención con una reclamación.
- **Preferencias de comunicación** — Método de contacto preferido (teléfono, correo electrónico, vídeo), horario de reunión preferido, frecuencia preferida. Respetar las preferencias aumenta la implicación y demuestra atención.
- **Etapa vital y eventos próximos** — Etapa vital actual (acumulación, prejubilación, distribución, legado), hitos próximos (por edad, por contrato), eventos vitales recientes.
- **Contexto del hogar** — Información del cónyuge o pareja, hijos dependientes, otros familiares que también son clientes, agregación de activos a nivel de hogar, estado del plan patrimonial.

**Personalización.** La acción recomendada y sus materiales de apoyo deben reflejar la situación concreta del cliente:

- Los puntos de conversación deben referirse a las posiciones, los objetivos y las circunstancias concretas del cliente, no a un asesoramiento genérico.
- Los resúmenes de análisis deben utilizar los datos reales del cliente (el importe real de la desviación, la estimación real de pérdidas fiscales, el cálculo real de la RMD).
- Los borradores de correo electrónico deben reflejar el estilo de comunicación y el tono de la relación del cliente (formal o informal, orientado al detalle o al resumen).

**Contexto histórico.** El sistema debe registrar el historial de recomendaciones de NBA de cada cliente:

- ¿Qué acciones se recomendaron anteriormente? ¿Las aceptó, las aplazó o las rechazó el asesor?
- ¿Se completaron finalmente las acciones aplazadas?
- ¿Cuál fue la respuesta del cliente a los contactos anteriores motivados por recomendaciones de NBA?

Este historial evita recomendaciones repetitivas (no recomendar la misma acción que se rechazó la semana pasada) y permite analizar tendencias (un cliente que aplaza sistemáticamente las reuniones de revisión puede necesitar un enfoque de implicación distinto).

### Integración en el flujo de trabajo

La NBA aporta el máximo valor cuando la recomendación conecta sin fricciones con el flujo de ejecución. Hacer clic en "Proponer rebalanceo" no debería limitarse a recordar al asesor que rebalancee: debería abrir la herramienta de rebalanceo con las cuentas del cliente precargadas, el análisis de desviación actual mostrado y las operaciones propuestas listas para revisar.

**Conexiones con el flujo de ejecución:**

- "Proponer rebalanceo" abre el sistema de gestión de carteras con la cuenta del cliente, la asignación actual frente a la objetivo y las operaciones propuestas ya rellenadas.
- "Programar revisión" abre el calendario con los horarios de reunión preferidos del cliente resaltados, una plantilla de orden del día adjunta y un borrador de invitación listo para enviar.
- "Enviar informe de pérdidas fiscales" genera el análisis de cosecha de pérdidas fiscales desde el sistema de carteras, lo formatea con la plantilla de informes de la firma y lo pone en cola para su entrega por el canal preferido del cliente.
- "Actualizar beneficiarios" abre el flujo de mantenimiento de cuentas con las designaciones de beneficiarios actuales del cliente mostradas y un formulario rellenado con la información del cliente.
- "Entregar información obligatoria" pone en cola el documento requerido para su entrega a través del sistema de entrega de documentos de la firma, con confirmación de seguimiento.

**Registro de actividad en el CRM.** Cuando un asesor completa una acción recomendada por la NBA, el sistema debe registrar automáticamente la actividad en el CRM:

- Registrar el evento desencadenante, la acción recomendada, la acción del asesor (aceptada, aplazada, rechazada), la marca temporal de finalización y el resultado.
- Vincular la actividad al registro del cliente y al registro del asesor.
- Si la acción implicó una interacción con el cliente, registrar los detalles de la interacción (fecha, método, duración, temas, siguientes pasos).

El registro automático elimina la introducción manual de datos que los asesores suelen omitir, garantiza que el CRM refleje la actividad real de la práctica y aporta la base de datos para el seguimiento de relaciones, la documentación de cumplimiento y la analítica de la práctica.

**Bucle de retroalimentación.** La aceptación y el rechazo de las recomendaciones de NBA por parte de los asesores deben realimentar el sistema para mejorar las recomendaciones futuras:

- Seguir las tasas de aceptación por tipo de acción, tipo de disparador, asesor y segmento de cliente.
- Identificar las acciones que se rechazan de forma sistemática e investigar si hay que refinar la lógica de disparadores, la priorización o la plantilla de la acción.
- Identificar a los asesores con tasas de aceptación bajas y determinar si el problema es la calidad de las acciones, el momento de entrega o la implicación del asesor.
- Utilizar los datos de aceptación y rechazo para entrenar modelos de aprendizaje automático que mejoren con el tiempo la ordenación y la personalización de las acciones.

### Acciones impulsadas por el cumplimiento normativo

Los sistemas NBA cumplen una doble función: aumentar la productividad del asesor y garantizar que las acciones exigidas por la normativa se completen a tiempo. Las acciones de NBA impulsadas por el cumplimiento se diferencian de las acciones discrecionales en varios aspectos importantes.

**Ejemplos de acciones de NBA impulsadas por el cumplimiento:**

- Revisión anual de idoneidad o de interés superior pendiente para un cliente cuya última revisión fue hace 11 meses.
- Entrega del Form CRS obligatoria porque la firma presentó un Form CRS enmendado y debe entregar la versión actualizada a los clientes existentes.
- Documentación de interés superior necesaria para una recomendación reciente que carece de la documentación exigida por la Reg BI.
- Revisión de restricción de cuenta necesaria — una cuenta restringida (por ejemplo, titular fallecido, litigio, bloqueo regulatorio) requiere una revisión periódica y no puede negociarse hasta que se resuelva la restricción.
- Entrega del aviso anual de privacidad obligatoria conforme a la Reg S-P.
- Verificación de identidad del cliente incompleta — laguna documental de CIP identificada durante una revisión periódica.

**Acciones no descartables.** A diferencia de las acciones discrecionales (en las que un asesor puede decidir razonablemente que una conversación de referencia no procede esta semana), las acciones impulsadas por el cumplimiento no pueden ignorarse ni descartarse de forma permanente sin la anulación de un supervisor. El sistema debe imponerlo:

- Las acciones de cumplimiento no pueden posponerse más allá de su plazo regulatorio.
- El descarte de una acción de cumplimiento exige introducir un motivo y la aprobación de un supervisor.
- Las acciones de cumplimiento vencidas se escalan automáticamente conforme a las reglas de escalado.

**Pista de auditoría.** Todas las acciones de NBA impulsadas por el cumplimiento deben mantener una pista de auditoría completa:

- Marca temporal de la detección del disparador (cuándo identificó el sistema el evento de cumplimiento).
- Marca temporal de la creación de la acción (cuándo se generó la recomendación).
- Marca temporal de la notificación al asesor (cuándo se entregó la recomendación).
- Respuesta del asesor (aceptada, aplazada con fecha, escalada).
- Marca temporal de finalización y evidencia (notas de la reunión, documentos firmados, confirmación de entrega).
- Parte responsable (la persona que completó la acción).
- Acuse de recibo del supervisor (para los elementos escalados o vencidos).

Esta pista de auditoría sirve como prueba de la supervisión en los exámenes regulatorios. Cuando un examinador de la SEC o de FINRA pregunta "¿Cómo garantizan que todos los clientes reciban revisiones anuales?", la firma puede presentar el registro de cumplimiento de NBA que muestra las fechas de disparo, las fechas de notificación, las fechas de finalización y los registros de escalado de cada cliente.

### Medición y optimización

Un sistema NBA que no puede medir su propia eficacia no puede mejorar. Los marcos de medición deben seguir tanto métricas operativas (¿funciona el sistema?) como métricas de resultados (¿crea valor el sistema?).

**Métricas operativas:**

- **Tasa de aceptación de acciones** — ¿Qué porcentaje de las acciones recomendadas aceptan y completan los asesores? Como objetivo de planificación ilustrativo (no una estadística verificada por el sector), una implantación madura podría aspirar a una aceptación del 60-75%; tasas persistentes por debajo del 40% sugieren que las recomendaciones no son relevantes o que la entrega no es eficaz.
- **Tiempo hasta la acción** — ¿Con qué rapidez se completan las acciones aceptadas tras la recomendación? Medir la distribución, no solo la media. Una mediana de dos días con una cola larga de finalizaciones de más de 30 días indica un problema de gestión de la cola.
- **Utilización de la cola** — ¿Qué porcentaje de la capacidad de la cola diaria (cinco a siete acciones) se está utilizando? Una infrautilización persistente sugiere disparadores insuficientes o una puntuación demasiado conservadora. Una sobreutilización persistente (asesores que reciben sistemáticamente más acciones de las que pueden completar) sugiere que hay que ajustar el límite o que la práctica necesita más personal.
- **Precisión de los disparadores** — ¿Qué porcentaje de los eventos detectados justifica realmente una acción? Los disparadores falsos positivos (por ejemplo, marcar un ingreso de efectivo que el cliente ya había comentado con el asesor) reducen la confianza en el sistema.
- **Tasa de finalización de cumplimiento** — ¿Qué porcentaje de las acciones impulsadas por el cumplimiento se completa antes de su plazo? Objetivo: 100% para los plazos regulatorios duros y 95% o más para los plazos impuestos por la firma.

**Métricas de resultados:**

- **Impacto en los ingresos** — ¿Generan más ingresos los clientes que reciben contactos impulsados por NBA (mediante activos adicionales, encargos de planificación o adopción de productos) que clientes comparables que no los reciben? Esto exige una medición cuidadosa con los controles adecuados, ya que los clientes objeto de NBA pueden diferir sistemáticamente de los que no lo son.
- **Impacto en la retención** — ¿Es mayor la tasa de retención de clientes entre los que reciben contacto regular del asesor impulsado por NBA? La retención es un indicador retardado, por lo que las firmas también deben seguir indicadores adelantados como las puntuaciones de satisfacción del cliente y la frecuencia de implicación.
- **Productividad del asesor** — ¿Completan los asesores más actividades de cara al cliente al día o a la semana tras implantar la NBA? Medir tanto la cantidad (número de interacciones con clientes) como la calidad (acciones que conducen a resultados frente a contactos de mero trámite).

**Mejora continua:**

- Pruebas A/B — Comparar distintas plantillas de acción, momentos de entrega y formatos de aviso para identificar qué impulsa tasas de aceptación y finalización más altas. Ejecutar las pruebas dentro de cohortes de asesores para controlar las diferencias individuales.
- Opinión de los asesores — Recoger la opinión cualitativa de los asesores sobre la calidad, la relevancia y el momento de las acciones mediante encuestas periódicas y consejos asesores. Los asesores que sienten que el sistema trabaja para ellos se convierten en defensores; los que sienten que trabaja contra ellos se convierten en detractores.
- Refinamiento de disparadores — Revisar periódicamente los umbrales y la lógica de los disparadores. Si el 80% de las acciones de rebalanceo activadas por desviación se aplazan porque la desviación está cerca del umbral pero no es apremiante, puede que el umbral sea demasiado estrecho. Si las acciones por gran ingreso de efectivo se aceptan sistemáticamente, el sistema funciona bien para ese tipo de disparador.
- Actualización de plantillas — Actualizar las plantillas de acción (puntos de conversación, borradores de correo, resúmenes de análisis) según la opinión de los asesores y la evolución de las condiciones de mercado. Las plantillas que se refieren a temas de mercado obsoletos o a datos anticuados merman la credibilidad.

## Ejemplos resueltos

Consulta [references/examples.md](references/examples.md) para ver tres ejemplos resueltos de principio a fin: el diseño de un motor NBA para un RIA de 15 asesores (catálogo de disparadores, ponderaciones de puntuación, cola de ejemplo), un disparador de gran ingreso de efectivo que recorre todo el flujo de trabajo, y un sistema de finalización de revisiones anuales impulsado por el cumplimiento normativo. Cárgalo cuando el usuario necesite un recorrido completo por un escenario.

## Errores frecuentes

- Generar demasiadas acciones por asesor y por día, lo que provoca fatiga de acciones y abandono del sistema: limita las colas diarias a entre cinco y siete elementos e invierte en la calidad de la priorización más que en la cantidad de disparadores.
- Implantar la NBA como un sistema aislado y desconectado del CRM, de la gestión de carteras y de las herramientas de planificación financiera: si los asesores tienen que consultar un sistema aparte, la adopción fracasará; la NBA debe integrarse en los flujos de trabajo existentes.
- Depender por completo de la lógica basada en reglas sin incorporar la opinión de los asesores: las reglas que generan recomendaciones irrelevantes o mal cronometradas erosionan la confianza; construye mecanismos de retroalimentación desde el primer día.
- Tratar todas las acciones como si tuvieran la misma prioridad: sin un modelo de puntuación robusto, los plazos de cumplimiento, las oportunidades de ingresos y los puntos de contacto rutinarios compiten por las mismas posiciones en la cola y los elementos importantes quedan enterrados.
- Diseñar avisos que carecen de contexto específico del cliente: una recomendación genérica del tipo "Contacta con este cliente" no aporta ningún valor; los avisos deben incluir el motivo del disparador, los datos relevantes y una acción recomendada concreta.
- No conectar las recomendaciones de NBA con los flujos de ejecución: si al hacer clic en "Proponer rebalanceo" solo se crea un recordatorio en lugar de abrir la herramienta de rebalanceo con los datos del cliente precargados, el sistema añade trabajo en lugar de reducirlo.
- Hacer que las acciones impulsadas por el cumplimiento puedan descartarse sin supervisión: los elementos de cumplimiento no deben poder aplazarse más allá de su plazo regulatorio, con escalado a los supervisores y al CCO.
- No seguir el resultado de las acciones (aceptación, finalización, respuesta del cliente): sin datos de resultados, el sistema no puede mejorar y la firma no puede medir el retorno de su inversión en NBA.
- Ignorar la capacidad del asesor al generar las colas: recomendar siete acciones complejas un día en que el asesor tiene seis horas de reuniones es contraproducente.
- Implantar el sistema sin contar con la opinión de los asesores sobre los umbrales de los disparadores, las plantillas de acción y las preferencias de entrega: una implantación de arriba abajo sin la adhesión de los asesores produce sistemáticamente tasas de adopción bajas.
- Omitir la pista de auditoría de las acciones impulsadas por el cumplimiento: todo el valor de cumplimiento de la NBA depende de la capacidad de presentar registros completos y con marca temporal durante los exámenes regulatorios.
- Dejar que la biblioteca de acciones se quede obsoleta: los puntos de conversación que se refieren a condiciones de mercado desfasadas, las plantillas de correo con una imagen de marca antigua o los resúmenes de análisis que utilizan datos del año pasado merman la credibilidad del sistema.

## Referencias cruzadas

- **CRM y ciclo de vida del cliente** (skill crm-client-lifecycle, de esta biblioteca): los registros de actividad del CRM, la segmentación de clientes y los datos del ciclo de vida son las principales entradas de los disparadores de NBA; cada acción de NBA actualiza el CRM.
- **portfolio-management-systems** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): los eventos de cartera (desviación, posición de efectivo, posiciones concentradas, rendimiento) son una categoría principal de disparadores de NBA; el sistema de gestión de carteras aporta los flujos de datos y las herramientas de ejecución.
- **Paneles de control del asesor** (skill advisor-dashboards, de esta biblioteca): el panel del asesor es el canal de entrega principal de las recomendaciones de NBA; el widget del briefing matinal muestra la cola de acciones priorizada.
- **Integración de la planificación financiera** (skill financial-planning-integration, de esta biblioteca): los cambios en el estado del plan financiero (avance de los objetivos, grado de financiación, cambios de supuestos) activan acciones de NBA relacionadas con la planificación; los datos del plan enriquecen el contexto de la acción.
- **Rebalanceo de cartera** (skill rebalancing, de esta biblioteca): la desviación de cartera y los disparadores de rebalanceo son una categoría clave de eventos de NBA; la recomendación de NBA enlaza directamente con el flujo de rebalanceo.
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca): las oportunidades de cosecha de pérdidas fiscales detectadas a partir de los datos de base de coste activan recomendaciones de NBA; el contexto fiscal (posición de ganancias y pérdidas, periodos de tenencia) enriquece las acciones de rebalanceo y de inversión.
- **Idoneidad de las inversiones** (skill investment-suitability, de esta biblioteca): las revisiones anuales de idoneidad y las recertificaciones del perfil son acciones de NBA impulsadas por el cumplimiento; los datos de idoneidad informan el contexto del cliente que se ensambla para todas las recomendaciones de NBA.
- **Preparación para exámenes regulatorios** (skill examination-readiness, de esta biblioteca): los registros de acciones de cumplimiento de NBA (marcas temporales de disparo, registros de escalado, evidencia de finalización) sirven como prueba auditable de la supervisión durante los exámenes de la SEC y de FINRA.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*