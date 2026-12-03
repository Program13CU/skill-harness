---
name: crm-client-lifecycle
description: "Diseña y optimiza sistemas CRM y flujos de trabajo del ciclo de vida del cliente para firmas de asesoramiento, cubriendo la segmentación, la gestión de hogares, los niveles de servicio y la analítica de retención. Úsala cuando el usuario pregunte por modelos de segmentación de clientes, la construcción de estructuras de hogar, la definición de SLA por nivel de servicio, la programación de revisiones, el seguimiento de las etapas del ciclo de vida desde el cliente potencial hasta el patrimonio sucesorio, la identificación de clientes en riesgo, el análisis de la cuota de cartera, la consolidación de activos externos o la evaluación de plataformas CRM. Actívala también cuando los usuarios mencionen 'client segmentation', 'retention risk', 'at-risk clients', 'household linking', 'multi-generational', 'service tiers', 'Redtail', 'Wealthbox', 'Salesforce for advisors', 'referral tracking' o 'contact gap'."
---

# CRM y ciclo de vida del cliente

## Conceptos fundamentales

### Modelos de segmentación de clientes
La segmentación de clientes asigna cada hogar a una categoría que determina el nivel de servicio, la frecuencia de contacto, la cadencia de revisiones y la asignación de recursos que ofrece la firma. Sin una segmentación sistemática, los asesores acaban prestando un servicio reactivo —responder a quien llama— en lugar de un compromiso proactivo y escalonado por niveles que ajuste el esfuerzo al valor de la relación.

**La segmentación por AUM** es el punto de partida más habitual. Un modelo típico de tres niveles:

| Nivel | AUM del hogar | Etiqueta habitual |
|------|--------------|---------------|
| A | $2,000,000+ | Platino |
| B | $500,000 - $1,999,999 | Oro |
| C | Menos de $500,000 | Plata |

La segmentación por AUM es sencilla de implantar porque los datos de AUM están fácilmente disponibles en el depositario o en el sistema de gestión de carteras. Sin embargo, el AUM por sí solo es una medida incompleta del valor de la relación.

**La segmentación por ingresos** utiliza las comisiones anuales totales generadas por el hogar en lugar de los niveles de activos. Esto captura el valor con más exactitud cuando las estructuras de comisiones varían entre clientes, cuando algunos hogares pagan comisiones de planificación financiera además de las comisiones por AUM, o cuando los clientes tienen acuerdos de facturación complejos. Los datos de ingresos proceden del sistema de facturación y deben anualizarse para suavizar las fluctuaciones trimestrales.

**La segmentación multifactor** combina dimensiones cuantitativas y cualitativas para obtener una imagen más completa:

- Activos bajo gestión (tamaño actual de la relación)
- Ingresos generados (valor económico real para la firma)
- Potencial de crecimiento (edad, trayectoria profesional, herencias esperadas, activos externos aún no consolidados)
- Actividad de referencias (clientes que recomiendan activamente a nuevos clientes potenciales)
- Profundidad de la relación (número de servicios contratados — gestión de inversiones, planificación financiera, planificación fiscal, planificación patrimonial, seguros)
- Importancia estratégica (centros de influencia, asesores profesionales que derivan clientes, miembros de consejos, líderes comunitarios)

**La segmentación conductual** clasifica a los clientes por patrones de implicación en lugar de por importes. Las categorías podrían incluir: muy implicado (contacto frecuente, asiste a eventos, usa el portal del cliente), moderadamente implicado (responde a las iniciativas de contacto, asiste a las revisiones anuales), pasivamente implicado (contacto mínimo, rara vez toma la iniciativa) y desvinculado (no responde a las iniciativas de contacto, se salta las revisiones). La segmentación conductual identifica el riesgo de retención y ayuda a los asesores a adaptar su enfoque de comunicación.

**Cadencia de revisión de la segmentación.** Los segmentos de clientes deberían reevaluarse al menos anualmente, normalmente después de la facturación de fin de año y de los informes de rendimiento. Los acontecimientos vitales importantes (herencia, venta de una empresa, divorcio, jubilación) pueden desencadenar una resegmentación inmediata. El CRM debería señalar los hogares cuyo AUM o ingresos hayan cruzado el límite de un nivel para que el asesor pueda ajustar el nivel de servicio.

### Gestión de hogares
El hogar es la unidad fundamental de la gestión de relaciones en el asesoramiento patrimonial. Un hogar agrupa a personas relacionadas, sus cuentas y las entidades asociadas en una única vista de la relación que refleja cómo piensa la familia sobre sus finanzas.

**La composición del hogar** normalmente incluye:

- Cliente principal (la persona que es el punto de contacto y el decisor principal)
- Cónyuge o pareja
- Hijos dependientes (relevantes para planes 529, cuentas de custodia y designaciones de beneficiarios)
- Hijos adultos que pueden ser clientes por derecho propio o clientes futuros
- Fideicomisos (revocables, irrevocables, benéficos) constituidos por el cliente principal o el cónyuge
- Entidades empresariales (LLC, S-Corps, sociedades) propiedad de miembros del hogar
- Fundaciones familiares o fondos asesorados por donantes

**Vinculación de cuentas al hogar.** Cada cuenta del sistema de gestión de carteras y del depositario debe estar vinculada a un hogar en el CRM. Los tipos de cuenta dentro de un hogar suelen incluir: individual sujeta a impuestos, conjunta sujeta a impuestos, IRA tradicional, Roth IRA, SEP IRA, IRA de traspaso, IRA heredada, fideicomiso revocable, fideicomiso irrevocable, custodia UTMA/UGMA, plan 529, cuentas de entidades y cuentas benéficas. Una vinculación exacta es esencial para la agregación del AUM a nivel de hogar, la determinación del nivel de comisiones, la elaboración de informes consolidados y la planificación financiera integral.

**Agregación del AUM del hogar.** El CRM debería mostrar el AUM total del hogar extrayendo datos a nivel de posición del sistema de gestión de carteras o de los flujos del depositario. La agregación debe gestionar: cuentas en varios depositarios, activos externos (held-away) —planes de jubilación del empleador, cuentas de corretaje externas, cuentas bancarias— que se siguen pero no se gestionan, y activos bajo asesoramiento (cuando la firma presta orientación pero no tiene discrecionalidad).

**Relaciones multigeneracionales.** Las relaciones de gestión patrimonial abarcan cada vez más generaciones. El CRM debería permitir la vinculación de hogares entre padres e hijos, de modo que cuando el hijo adulto de un cliente se convierte en cliente, el asesor pueda ver la relación familiar completa, seguir la transmisión generacional de patrimonio y coordinar la planificación patrimonial entre generaciones. Esto es crítico para la retención de clientes durante la transferencia intergeneracional de patrimonio prevista para las próximas décadas —estimada en unos $84 billones hasta 2045 (estimación de Cerulli Associates, publicada en 2022; verifica las proyecciones actuales).

**Asignación de asesor principal y secundario.** Cada hogar debería tener un asesor principal designado (responsable de la relación y de las decisiones de inversión) y, opcionalmente, un asesor secundario o un asociado de servicio al cliente. El CRM debería registrar estas asignaciones y usarlas para encaminar las solicitudes de servicio, programar las revisiones y generar informes de carga de trabajo. Cuando un asesor abandona la firma, los datos de asignación de asesores del CRM impulsan el proceso de reasignación de clientes.

**Higiene de los datos del hogar.** Los problemas de calidad de datos habituales incluyen: cuentas huérfanas no vinculadas a ningún hogar, registros de hogar duplicados para la misma familia, información de contacto obsoleta (direcciones, números de teléfono, correo electrónico), datos de beneficiarios ausentes o incorrectos en el CRM (que pueden diferir de los registros del depositario) y convenciones de nombres incoherentes (por ejemplo, «Robert Smith» en un registro y «Bob Smith» en otro). Las auditorías trimestrales de calidad de datos deberían identificar y corregir estos problemas.

### Marcos de niveles de servicio
Los niveles de servicio traducen la segmentación de clientes en un programa de prestación de servicios concreto y accionable. Cada nivel define los estándares mínimos de servicio que la firma se compromete a proporcionar, lo que crea coherencia entre asesores y responsabilidad en la prestación del servicio.

**Matriz de definición de niveles de servicio:**

| Elemento de servicio | Platino (A) | Oro (B) | Plata (C) |
|----------------|-------------|---------|-----------|
| Revisiones anuales | 4 (trimestrales) | 2 (semestrales) | 1 (anual) |
| Contactos proactivos | Mensuales | Bimestrales | Trimestrales |
| Plan financiero | Integral, actualizado anualmente | Modular, actualizado cada dos años | Basado en objetivos, actualizado en la revisión |
| Coordinación fiscal | Colaboración directa con el contador (CPA) | Inversión fiscalmente eficiente | Orientación sobre el método de lotes fiscales |
| Planificación patrimonial | Coordinación con el abogado, revisión del fideicomiso | Lista de comprobación del plan patrimonial | Revisión de beneficiarios |
| Invitaciones a eventos | Todos los eventos + cenas exclusivas | Todos los eventos | Seminarios educativos |
| SLA de tiempo de respuesta | Mismo día hábil | Siguiente día hábil | 2 días hábiles |
| CSA dedicado | CSA con nombre asignado | Fondo compartido de CSA | Cola general de servicio |

**Aplicación de los SLA.** Los acuerdos de nivel de servicio solo tienen sentido si la firma hace seguimiento de su cumplimiento. El CRM debería monitorizar: los días transcurridos desde el último contacto (por nivel), si se ha completado el número exigido de revisiones en los últimos 12 meses, el tiempo de respuesta a las solicitudes de servicio y si se están alcanzando los objetivos de contacto proactivo. Los asesores y los responsables de la práctica deberían recibir informes semanales o mensuales de cumplimiento de los SLA.

**Menú de servicios por nivel.** Más allá de la matriz anterior, las firmas deberían definir el menú completo de servicios disponibles en cada nivel. Los clientes Platino podrían recibir: recolección proactiva de pérdidas fiscales, coordinación anual del plan patrimonial con el abogado del cliente, análisis de optimización de la Seguridad Social y Medicare, estrategia de donaciones benéficas e invitación a un evento anual de agradecimiento a clientes. Los clientes Plata podrían recibir: revisión anual de la cartera, verificación de beneficiarios y acceso a seminarios web educativos. El menú de servicios debería documentarse y compartirse con todos los asesores y asociados de servicio al cliente para garantizar una prestación coherente.

**Planificación de la capacidad.** Los niveles de servicio determinan las necesidades de capacidad de los asesores. Si un cliente Platino exige 20 horas de tiempo del asesor al año y un cliente Plata exige 4 horas, la capacidad de un asesor determina cuántos clientes de cada nivel puede atender con eficacia. Un modelo de capacidad habitual: un asesor puede atender a 20-25 hogares Platino, 40-60 hogares Oro o 100-150 hogares Plata, y la mayoría de los asesores gestiona una cartera mixta.

### Programación de revisiones con clientes
Una programación sistemática de las revisiones garantiza que cada cliente reciba la cadencia de revisión adecuada a su nivel de servicio y que las revisiones se preparen a fondo, se realicen con eficacia y se documenten a efectos de cumplimiento normativo.

**Cadencia de revisiones por nivel:**
- Platino: revisiones trimestrales (cada 90 días)
- Oro: revisiones semestrales (cada 180 días)
- Plata: revisiones anuales (cada 365 días)

**Flujo de programación.** El CRM debería automatizar la programación de revisiones registrando la fecha de la última revisión completada de cada cliente y generando tareas de programación cuando se acerque la siguiente revisión. Una ventana de programación con 60 días de antelación da al asesor y al cliente tiempo suficiente para encontrar una fecha mutuamente conveniente. La tarea de programación debería incluir: el formato de reunión preferido por el cliente (presencial, vídeo, teléfono), el día y la hora preferidos y cualquier nota de preparación especial de la revisión anterior.

**Flujo de preparación de la revisión.** La lista de comprobación estandarizada de preparación y el proceso de ensamblaje de datos previo a la reunión se tratan en la skill client-review-prep (plugin advisory-practice del catálogo original, no incluida en esta biblioteca) — el papel del CRM es activar las tareas de preparación cuando se programa una revisión y almacenar los documentos de preparación resultantes en el registro del hogar.

**Documentación de la revisión.** Después de cada revisión, el asesor o el CSA registra en el CRM: la fecha de la reunión, los asistentes, los temas tratados, cualquier cambio en la estrategia de inversión o en el plan financiero, las acciones pendientes con responsables y plazos, la confirmación de idoneidad (se revisaron los objetivos, la tolerancia al riesgo y la situación financiera del cliente y siguen siendo adecuados o se actualizaron) y la fecha objetivo de la siguiente revisión. Esta documentación satisface el requisito de revisión anual que esperan los reguladores y proporciona un registro contemporáneo en caso de disputa con un cliente.

**Seguimiento de las acciones pendientes.** Cada revisión genera acciones pendientes — rebalancear la cartera, actualizar el plan patrimonial, traspasar un 401(k) antiguo, aumentar la cobertura de seguro de vida. El CRM debería hacer seguimiento de cada acción pendiente con un responsable, una fecha de vencimiento y un estado de finalización. Las acciones pendientes abiertas deberían aparecer en la lista de tareas del asesor y trasladarse a la preparación de la siguiente revisión si aún no se han completado.

### Etapas del ciclo de vida del cliente
Las etapas del ciclo de vida modelan la progresión del cliente a través de fases financieras distintas, cada una con necesidades, prioridades y requisitos de servicio diferentes. Hacer seguimiento de la etapa del ciclo de vida en el CRM permite a la firma adaptar el asesoramiento, la comunicación y las recomendaciones de productos a la situación actual del cliente.

**Cliente potencial.** Una persona o un hogar que ha mostrado interés o ha sido identificado como posible cliente, pero que aún no ha firmado un acuerdo de asesoramiento. El CRM registra: la fuente de la referencia, la fecha de la reunión inicial, el estado de la propuesta, la cadencia de seguimiento y la probabilidad de conversión. Métricas clave: tasa de conversión de cliente potencial a cliente, tiempo medio desde el primer contacto hasta la firma del acuerdo y valor del pipeline (AUM estimado de los clientes potenciales activos).

**Alta.** El periodo que va desde la firma del acuerdo hasta la cuenta financiada e invertida. El CRM hace seguimiento de los hitos del alta: acuerdo firmado, KYC/CIP completado, cuentas abiertas, cuentas financiadas, inversión inicial ejecutada, primera revisión programada. La etapa de alta suele durar de 2 a 6 semanas para cuentas sencillas y hasta 3 meses en situaciones complejas (fideicomisos, entidades, transferencias ACAT grandes). Consulta la skill Alta de clientes (client-onboarding, de esta biblioteca) para ver los flujos detallados de alta.

**Acumulación.** El cliente está construyendo patrimonio activamente — trabajando, ahorrando, aportando a cuentas de jubilación y haciendo crecer la cartera. Enfoque del asesoramiento: crecimiento de la inversión, acumulación fiscalmente eficiente, gestión de riesgos (revisión de seguros), optimización de la deuda y proyección de la jubilación. Esta etapa puede durar 20-30 años en el caso de clientes que contratan a un asesor en la treintena o la cuarentena. El CRM registra: patrones de aportación, tasa de ahorro, hitos profesionales y avance del plan financiero.

**Distribución.** El cliente ha pasado a extraer ingresos de la cartera — normalmente al jubilarse o cerca de la jubilación. El enfoque del asesoramiento cambia a: sostenibilidad de los ingresos, estrategia de retiradas, optimización de la Seguridad Social, inscripción en Medicare, distribuciones mínimas obligatorias, gestión del tramo fiscal en la jubilación y reducción del riesgo de la cartera. El CRM registra: tasa de retirada, cumplimiento de las RMD, fuentes de ingresos y patrones de gasto.

**Patrimonio y sucesión.** El foco de planificación del cliente pasa a la transmisión de patrimonio, el legado y la gestión financiera al final de la vida. Enfoque del asesoramiento: revisión del plan patrimonial, actualización de beneficiarios, estrategias de donación, donaciones benéficas, dotación y administración de fideicomisos y coordinación con abogados especializados en patrimonio y contadores (CPA). El CRM debería registrar: la última revisión del plan patrimonial, las estructuras de fideicomiso, el historial de donaciones y los contactos sucesores identificados (hijos adultos, albaceas, fiduciarios).

**Inactivo/en riesgo.** Un cliente que muestra señales de desvinculación: activos en descenso (retiradas sistemáticas no explicadas por distribuciones planificadas), falta de respuesta a las iniciativas de contacto (revisiones no realizadas, llamadas y correos electrónicos sin responder), implicación reducida (dejó de acceder al portal del cliente, se saltó eventos) o insatisfacción expresada. El CRM debería señalar a los clientes inactivos o en riesgo según reglas configurables, para que el asesor pueda intervenir antes de que el cliente se marche. Las estrategias de reactivación incluyen: una llamada personal del asesor principal, una invitación a un evento especial, una revisión del plan sin coste o una oferta para revisar la estructura de comisiones.

### Modelo de datos e integración del CRM
El CRM es el sistema de registro de los datos de la relación con el cliente y el eje de integración que se conecta con el sistema de gestión de carteras, el depositario, la herramienta de planificación financiera, el sistema de gestión documental y la plataforma de automatización del marketing.

**Entidades principales del CRM:**

- **Registro de contacto:** nombre, datos demográficos, información de contacto, empleo, situación fiscal, perfil de riesgo, preferencias de comunicación, persona de contacto de confianza. Un registro por persona.
- **Registro de hogar:** agrupa contactos relacionados. Almacena datos a nivel de hogar: AUM total, segmento/nivel, asesor principal, modelo de servicio, etapa del ciclo de vida.
- **Registro de cuenta:** se vincula a la cuenta del depositario. Almacena: número de cuenta, tipo de cuenta, titularidad, depositario, asignación de modelo, estado de facturación. Cada cuenta pertenece a un solo hogar.
- **Registro de actividad:** cada interacción con el cliente — llamadas, correos electrónicos, reuniones, solicitudes de servicio, entregas de documentos, revisiones completadas. Las actividades se vinculan a un contacto y/o hogar y se etiquetan por tipo y fecha.
- **Registro de oportunidad:** hace seguimiento del negocio potencial — clientes potenciales, oportunidades de cuentas adicionales, encargos de planificación financiera, referencias de seguros. Almacena: valor estimado, probabilidad, etapa y fecha prevista de cierre.
- **Registro de tarea:** acciones pendientes asignadas a miembros del equipo con fechas de vencimiento, prioridad y estado de finalización.

**Integración con el sistema de gestión de carteras (PMS).** El CRM debería sincronizarse con el PMS para mostrar: el AUM actual del hogar, los saldos a nivel de cuenta, la asignación de activos, las operaciones recientes, el resumen de rendimiento y la asignación de modelo. Los datos fluyen principalmente del PMS al CRM (posiciones, rendimiento, operaciones), con algunos flujos del CRM al PMS (estructura del hogar, asignación de asesor, preferencias de facturación). La frecuencia de sincronización debería ser como mínimo diaria; los flujos en tiempo real son preferibles en las firmas grandes.

**Integración con el depositario.** Los flujos de datos del depositario proporcionan: posiciones de las cuentas, operaciones, saldos de efectivo, transferencias pendientes y estado de las cuentas. La mayoría de los CRM consumen estos datos indirectamente a través del PMS en lugar de mediante una integración directa con el depositario, aunque algunas plataformas CRM (en particular Salesforce con conectores de gestión patrimonial) admiten flujos directos del depositario.

**Integración con herramientas de planificación financiera.** Las herramientas de planificación (eMoney, MoneyGuidePro, RightCapital) contienen: objetivos financieros, hipótesis del plan, resultados de Monte Carlo, proyecciones de flujo de caja y análisis de la Seguridad Social. La integración permite al CRM mostrar el estado del plan en el registro del cliente y activar alertas cuando las hipótesis del plan necesiten actualizarse. Los datos suelen fluir de la herramienta de planificación al CRM mediante API o exportación de archivos.

**Patrones de sincronización de datos.** El patrón más fiable es una única fuente de verdad por elemento de datos: el CRM es propietario de la información de contacto y de los datos de la relación; el PMS es propietario de los datos de inversión y del rendimiento; el depositario es propietario de los registros oficiales de cuentas y de las operaciones; la herramienta de planificación es propietaria de los datos del plan financiero. La sincronización bidireccional del mismo elemento de datos entre sistemas crea conflictos de conciliación y debería evitarse.

### Analítica de implicación del cliente
La analítica de implicación transforma los datos brutos de actividad del CRM en información accionable sobre la salud de la relación, el riesgo de retención y las oportunidades de crecimiento.

**Seguimiento de la frecuencia de contacto.** El CRM debería medir el número y el tipo de contactos (llamadas, correos electrónicos, reuniones, accesos al portal) por hogar y periodo, y compararlos con los objetivos de SLA del nivel de servicio. Un cuadro de mando de frecuencia de contacto muestra: hogares que cumplen su estándar de contacto (verde), que se acercan al umbral (ámbar) y que lo incumplen (rojo). Este cuadro de mando es una herramienta fundamental de gestión de la práctica para garantizar una prestación de servicio coherente.

**Net Promoter Score (NPS) y medición de la satisfacción.** Las encuestas de NPS preguntan a los clientes: «En una escala de 0 a 10, ¿qué probabilidad hay de que recomiende nuestra firma a un amigo o colega?». Las puntuaciones de 9-10 son promotores, las de 7-8 son pasivos y las de 0-6 son detractores. NPS = % de promotores menos % de detractores. Las referencias del sector para el NPS en gestión patrimonial van de 40 a 70. El NPS debería medirse anualmente mediante una encuesta breve distribuida después de las revisiones anuales o en un momento constante del año natural. El CRM debería almacenar los resultados de las encuestas a nivel de hogar y seguir su evolución en el tiempo.

**Puntuación del riesgo de retención.** Una puntuación compuesta que identifica los hogares con riesgo elevado de abandonar la firma. Los indicadores de riesgo incluyen:

- AUM en descenso no atribuible al comportamiento del mercado (salidas netas)
- Reuniones de revisión no realizadas o rechazadas
- Disminución de la frecuencia de contacto (menos llamadas, correos electrónicos o accesos al portal)
- Reclamaciones de servicio sin resolver
- Cambio reciente de asesor (reasignación involuntaria)
- Rendimiento inferior al índice de referencia durante más de dos periodos consecutivos
- Transición vital (divorcio, fallecimiento del cónyuge, pérdida de empleo) sin el correspondiente contacto del asesor
- Señales de sensibilidad a las comisiones (preguntas sobre comisiones, menciones de comparación de ofertas)

El CRM debería calcular una puntuación de riesgo de retención para cada hogar semanal o mensualmente y mostrar los hogares de alto riesgo en el cuadro de mando del asesor para una intervención proactiva.

**Análisis de la cuota de cartera (wallet share).** La cuota de cartera mide el porcentaje de los activos invertibles totales de un cliente que gestiona la firma. Si un hogar tiene $5 millones en activos invertibles totales pero solo $2 millones con la firma, la cuota de cartera es del 40%. Los datos de activos externos proceden de herramientas de planificación financiera, de lo que declara el propio cliente y de servicios de agregación. Una cuota de cartera baja combinada con una relación sólida indica una oportunidad de consolidación. El CRM debería registrar los activos totales estimados, los activos gestionados y el porcentaje de cuota de cartera a nivel de hogar.

**Seguimiento de referencias.** El CRM debería registrar: quién recomendó a cada cliente nuevo, la fecha de la referencia, el resultado (convertido o no) y el AUM de la relación resultante. El seguimiento de referencias permite: identificar las principales fuentes de referencias para reconocerlas y cultivarlas, medir la proporción de negocio nuevo impulsada por referencias y atribuir la referencia al cliente de origen para cualquier programa de incentivos por referencias (sujeto al cumplimiento de la Regla de Marketing de la SEC, Regla 206(4)-1, que permite testimonios y avales con las revelaciones exigidas).

## Ejemplos resueltos

### Ejemplo 1: Diseño de un modelo de servicio por niveles para un RIA en crecimiento

**Escenario:** Un asesor de inversiones registrado con 8 asesores que gestionan $1.6 mil millones en 900 hogares ha crecido rápidamente mediante adquisiciones y crecimiento orgánico. La firma no tiene una estructura formal de niveles de servicio — cada asesor determina su propia cadencia de revisiones, frecuencia de contacto y nivel de servicio. El resultado es una experiencia de cliente incoherente: algunos clientes de $500K reciben revisiones trimestrales mientras que algunos clientes de $3M no han sido contactados en 9 meses. La firma quiere implantar un modelo de servicio estandarizado de tres niveles.

**Consideraciones de diseño:**
- La segmentación debe tener en cuenta la diversa base de clientes de la firma, que abarca hogares desde $100K hasta $20M. Un modelo puramente basado en el AUM crearía tamaños de nivel muy desiguales dada la distribución sesgada.
- La firma tiene 3 asociados de servicio al cliente (CSA) compartidos entre los 8 asesores, lo que limita la capacidad de servicio para los clientes de niveles inferiores.
- Dos carteras adquiridas recientemente tienen clientes acostumbrados a niveles de servicio diferentes de su relación de asesoramiento anterior, lo que exige un plan de transición.
- El manual de cumplimiento de la firma exige revisiones anuales para todos los clientes, pero no existe un mecanismo sistemático de seguimiento ni de aplicación.

**Análisis:**
Empieza con un análisis de segmentación: ordena los 900 hogares por AUM e ingresos para identificar los puntos de corte naturales. Un patrón habitual en las firmas de asesoramiento sigue el principio de Pareto — aproximadamente el 20% de los hogares genera el 80% de los ingresos. Supongamos que el análisis revela: 90 hogares por encima de $3M (10% de los hogares, 55% del AUM), 270 hogares entre $750K y $3M (30% de los hogares, 35% del AUM) y 540 hogares por debajo de $750K (60% de los hogares, 10% del AUM).

Define tres niveles con los estándares de servicio correspondientes:

Nivel A (Platino, 90 hogares): revisiones trimestrales en profundidad con un paquete de preparación integral. Contacto proactivo mensual (llamada, correo electrónico o reunión). Plan financiero integral actualizado anualmente. Coordinación directa con el contador (CPA) y el abogado. CSA con nombre asignado. SLA de respuesta el mismo día hábil. Invitación a todos los eventos de la firma más cenas exclusivas de agradecimiento. Tiempo estimado del asesor: 20 horas por hogar y año.

Nivel B (Oro, 270 hogares): revisiones semestrales con un paquete de preparación estándar. Contacto proactivo bimestral. Plan financiero modular actualizado en cada revisión. Gestión de inversiones fiscalmente eficiente. Fondo compartido de CSA. SLA de respuesta el siguiente día hábil. Invitación a todos los eventos de la firma. Tiempo estimado del asesor: 10 horas por hogar y año.

Nivel C (Plata, 540 hogares): revisión anual con un paquete de preparación simplificado. Contacto proactivo trimestral (mínimo). Conversación de planificación basada en objetivos en la revisión anual. Verificación de beneficiarios y de la información de contacto en la revisión. Cola general de servicio. SLA de respuesta de dos días hábiles. Invitación a seminarios educativos. Tiempo estimado del asesor: 4 horas por hogar y año.

Comprobación de capacidad: cada asesor atiende de media aproximadamente 112 hogares. Con una cartera mixta de unos 11 hogares Platino (220 horas), 34 Oro (340 horas) y 67 Plata (268 horas), el tiempo total del asesor es de aproximadamente 828 horas al año, es decir, unas 16 horas semanales en actividades de cara al cliente. Esto es viable dado que los asesores suelen dedicar el 50-60% de su tiempo al trabajo de cara al cliente.

Implantación: configura el CRM con las asignaciones de nivel para los 900 hogares. Crea una programación automatizada de revisiones que se active según la fecha de la última revisión y la cadencia de revisión del nivel. Crea un cuadro de mando de prestación de servicios que muestre el cumplimiento de los SLA de cada nivel por parte de cada asesor. Para las carteras adquiridas, comunica el nuevo modelo de servicio a cada cliente durante su siguiente revisión, destacando la estructura mejorada y la coherencia. A los clientes que recibían un servicio más frecuente del que les corresponde por su nivel se les debería mantener el servicio anterior durante 12 meses, con una transición gradual a la cadencia estándar.

### Ejemplo 2: Creación de un flujo de preparación de revisiones con clientes

Consulta la skill client-review-prep (plugin advisory-practice del catálogo original, no incluida en esta biblioteca) para ver el flujo completo de preparación de revisiones — ensamblaje automatizado de datos, personalización por parte del asesor y documentación posterior a la revisión.

### Ejemplo 3: Identificación de clientes en riesgo mediante la analítica del CRM

**Escenario:** Una firma de gestión patrimonial con $2.4 mil millones de AUM en 1,100 hogares perdió 45 hogares ($180M de AUM) por pérdida de clientes el año pasado — una tasa de pérdida del 4.1% por número de clientes y del 7.5% por AUM, muy por encima de la media del sector del 3-5% por AUM. La firma cree que la mayoría de las salidas eran evitables y quiere construir un modelo de puntuación del riesgo de retención basado en el CRM para identificar a los clientes en riesgo antes de que se marchen.

**Consideraciones de diseño:**
- La firma dispone de 3 años de datos de actividad del CRM, de datos de operaciones del depositario y de un registro de qué hogares se marcharon y cuándo.
- El análisis de los clientes que se marcharon muestra patrones comunes: el 60% había reducido su frecuencia de contacto en los 6 meses anteriores a la salida, el 45% había tenido salidas netas en los 12 meses anteriores a la salida, el 35% se había saltado su última revisión programada y el 25% tenía una reclamación de servicio sin resolver.
- La firma necesita un modelo de puntuación lo bastante transparente para que los asesores lo entiendan y actúen en consecuencia — una puntuación de caja negra sin explicación no impulsará un cambio de comportamiento.

**Análisis:**
Construye una puntuación de riesgo de retención con indicadores ponderados derivados del análisis de salidas. Cada indicador se puntúa en una escala de 0-10, con pesos que reflejan la capacidad predictiva del indicador según los datos históricos de la firma:

Disminución de la frecuencia de contacto (peso: 25%). Compara la frecuencia de contacto del cliente en los últimos 6 meses con la del periodo de 6 meses anterior. Una disminución superior al 40% puntúa 8-10. Una disminución del 20-40% puntúa 5-7. Un contacto estable o creciente puntúa 0-2.

Flujos netos de activos (peso: 20%). Mide los flujos netos (aportaciones menos retiradas) de los últimos 12 meses, excluyendo las variaciones impulsadas por el mercado. Las salidas netas superiores al 10% del AUM puntúan 8-10. Las salidas netas del 5-10% puntúan 5-7. Los flujos netos positivos puntúan 0.

Cumplimiento de las revisiones (peso: 15%). ¿Ha completado el cliente su revisión programada más reciente? Saltarse la última revisión puntúa 8. Reprogramar una vez puntúa 4. Completarla a tiempo puntúa 0.

Reclamaciones de servicio (peso: 15%). Cualquier reclamación sin resolver en los últimos 12 meses puntúa 8-10 según su gravedad. Una reclamación resuelta puntúa 3-5. Ninguna reclamación puntúa 0.

Rendimiento respecto a las expectativas (peso: 10%). Si la cartera del cliente ha obtenido un rendimiento inferior a su índice de referencia en más de 300 puntos básicos en los últimos 12 meses, puntúa 7-10. Un rendimiento inferior de 100-300 puntos básicos puntúa 3-6. Un rendimiento igual o superior al índice de referencia puntúa 0.

Cambio en la relación con el asesor (peso: 10%). Si el asesor principal del cliente cambió en los últimos 12 meses (por la marcha del asesor, una reasignación o una reestructuración del equipo), puntúa 7. Si el cambio fue en los últimos 6 meses, puntúa 9. Ningún cambio puntúa 0.

Transición vital sin contacto (peso: 5%). Si se produjo un acontecimiento vital importante (jubilación, fallecimiento del cónyuge, divorcio) y el asesor no inició el contacto en un plazo de 14 días, puntúa 8-10. Un contacto oportuno tras un acontecimiento vital puntúa 0.

Puntuación de riesgo compuesta = suma de (puntuación del indicador multiplicada por el peso) de todos los indicadores, lo que produce una escala de 0-100. Los hogares con puntuación superior a 60 se señalan como riesgo alto (rojo), los de 40-60 como riesgo elevado (ámbar) y los inferiores a 40 como riesgo bajo (verde).

Implantación en el CRM: configura una automatización programada que recalcule las puntuaciones de riesgo semanalmente. Los hogares de alto riesgo aparecen en el cuadro de mando del asesor con los factores de riesgo específicos que impulsan la puntuación (no solo el número). El asesor ve: «Hogar Harrison — Puntuación de riesgo 72. Factores: frecuencia de contacto un 55% menor (puntuación 9), salidas netas de $120K / 8% del AUM (puntuación 7), revisión del T3 no realizada (puntuación 8)». Esta transparencia permite al asesor diseñar una intervención específica — en este caso, una llamada personal al Sr. Harrison para programar la revisión vencida, comentar las salidas y averiguar si hay alguna preocupación de fondo.

Haz seguimiento de la eficacia del modelo monitorizando: el porcentaje de hogares de alto riesgo que recibieron una intervención en los 14 días siguientes a ser señalados, la tasa de retención de los hogares de alto riesgo que recibieron intervención frente a los que no la recibieron, y la tasa de pérdida de clientes global en los 12 meses siguientes. Refina los pesos de los indicadores anualmente según el análisis actualizado de salidas.

## Errores frecuentes
- Segmentar a los clientes solo por AUM sin considerar los ingresos, el potencial de crecimiento, la actividad de referencias o la profundidad de la relación — lo que lleva a asignar mal el tiempo del asesor hacia clientes grandes pero con pocos ingresos o desvinculados
- No definir las estructuras de hogar en el CRM, lo que provoca vistas fragmentadas de la misma familia en múltiples registros no vinculados y una agregación de AUM inexacta
- Crear estándares de nivel de servicio aspiracionales en lugar de alcanzables — si la firma define revisiones trimestrales para el Nivel A pero los asesores no pueden completarlas de forma realista, los niveles pierden credibilidad y dejan de aplicarse
- No hacer seguimiento del cumplimiento de los SLA de los niveles de servicio en el CRM, lo que deja los compromisos con los clientes sin monitorizar y sin cumplir
- Tratar el CRM como una agenda de direcciones en lugar de como una plataforma de gestión de relaciones — almacenar información de contacto pero no registrar actividades, ni hacer seguimiento de oportunidades, ni medir la implicación
- Permitir que el registro de actividades sea opcional en lugar de obligatorio, lo que da lugar a datos incompletos en el CRM que socavan la analítica de implicación y la puntuación del riesgo de retención
- Definir etapas del ciclo de vida sin construir los flujos de trabajo correspondientes — etiquetar a un cliente como «fase de distribución» no tiene valor si la firma no ajusta su asesoramiento, su comunicación y su modelo de servicio en consecuencia
- Integrar el CRM con otros sistemas mediante sincronización bidireccional del mismo campo de datos, lo que crea conflictos de conciliación — cada elemento de datos debería tener un único sistema fuente autorizado
- Construir modelos de riesgo de retención sin datos históricos de salidas para validar los indicadores, lo que produce puntuaciones que en realidad no predicen la pérdida de clientes
- Descuidar la vinculación multigeneracional de hogares, perdiendo la oportunidad de retener activos durante los acontecimientos de transmisión de patrimonio — cuando un cliente fallece y la firma no tiene relación con los beneficiarios, los activos se marchan
- Ignorar los datos de activos externos y el análisis de la cuota de cartera, renunciando a oportunidades de consolidación que representan la fuente de crecimiento del AUM de menor coste
- Implantar un CRM sin la aportación de los asesores sobre los flujos de trabajo y los requisitos de introducción de datos, lo que produce un sistema que los asesores perciben como una carga administrativa en lugar de una herramienta de productividad

## Referencias cruzadas
- **Alta de clientes** (skill client-onboarding, de esta biblioteca): el alta crea el registro de cliente inicial del CRM, la estructura de hogar y la asignación de asesor que el CRM gestiona a lo largo de todo el ciclo de vida de la relación
- **Conocimiento del cliente (KYC)** (skill know-your-customer, de esta biblioteca): los datos de KYC recopilados durante el alta y las revisiones periódicas alimentan los campos del perfil del CRM; el CRM registra cuándo se verificó por última vez la información de KYC y señala los requisitos de reverificación
- **fee-billing** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): la determinación del nivel de comisiones depende de la agregación del AUM del hogar gestionada en el CRM; los datos de ingresos del sistema de facturación alimentan la segmentación del CRM y la analítica de ingresos por cliente
- **Informes y entrega para clientes** (skill client-reporting-delivery, de esta biblioteca): los informes para clientes se generan con los datos de cuentas y hogares estructurados en el CRM; las preferencias de entrega de los informes y su confirmación se registran como actividades del CRM
- **next-best-action** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): los registros de actividad del CRM, los datos de segmentación y la etapa del ciclo de vida son las principales entradas de los disparadores de la siguiente mejor acción (next-best-action); cada acción de NBA actualiza el registro de actividad del CRM
- **Idoneidad de las inversiones** (skill investment-suitability, de esta biblioteca): los perfiles de idoneidad almacenados en el CRM deben revisarse y confirmarse de nuevo en cada revisión con el cliente; el CRM registra cuándo se produjo la última confirmación de idoneidad y señala las recertificaciones vencidas
- **Privacidad y seguridad de los datos** (skill privacy-data-security, de esta biblioteca): el CRM almacena información personal no pública sensible protegida por la Reg S-P y por las políticas de ciberseguridad de la firma; los controles de acceso, el registro de auditoría y las políticas de conservación de datos se aplican a todos los registros del CRM
- **client-review-prep** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): el CRM proporciona la segmentación de clientes, la programación de revisiones y el historial de actividad que se utilizan en la preparación de la revisión previa a la reunión

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
