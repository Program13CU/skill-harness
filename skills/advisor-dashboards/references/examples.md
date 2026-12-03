# Ejemplos resueltos — Paneles de control del asesor

## Contenido

1. [Construcción de un panel ejecutivo para el equipo de dirección de un RIA](#ejemplo-1-construcción-de-un-panel-ejecutivo-para-el-equipo-de-dirección-de-un-ria) — vista de cuatro cuadrantes para el comité de dirección, capa de integración de datos, alineación de la frescura
2. [Diseño de un panel diario orientado al asesor](#ejemplo-2-diseño-de-un-panel-diario-orientado-al-asesor) — diseño de la cola de acciones, profundidad de la integración, medición de la adopción
3. [Creación de un panel de monitorización de excepciones para operaciones](#ejemplo-3-creación-de-un-panel-de-monitorización-de-excepciones-para-operaciones) — categorías de excepciones, antigüedad basada en SLA, análisis de tendencias

## Ejemplo 1: Construcción de un panel ejecutivo para el equipo de dirección de un RIA

**Escenario:** Un RIA de 1.800 millones de dólares con 22 asesores, 1.400 hogares clientes y dos oficinas necesita un panel ejecutivo para el comité de dirección de tres miembros (CEO, COO, CCO). La firma tiene un sistema de gestión de carteras (Orion), un CRM (Salesforce) y un sistema de facturación independiente. El comité de dirección se reúne semanalmente y quiere una vista de una sola página que responda a: ¿estamos creciendo?, ¿somos rentables?, ¿cumplimos la normativa?, ¿dónde tenemos que actuar?

**Consideraciones de diseño:**

El panel ejecutivo debe sintetizar datos de tres sistemas separados en una vista unificada sin obligar al comité de dirección a iniciar sesión en múltiples plataformas. La capa de integración de datos debería tomar los datos de AUM y de rendimiento de Orion cada noche, los datos de clientes y de pipeline de Salesforce vía API, y los datos de ingresos y de facturación del sistema de facturación después de cada proceso de facturación trimestral (con estimaciones de devengo provisionales durante el trimestre). Todos los datos deberían acabar en un almacén de datos ligero que alimente el panel, garantizando que los cálculos de las métricas sean coherentes y auditables.

La disposición debería organizarse en cuatro cuadrantes alineados con las cuatro preguntas clave del comité de dirección.

**Cuadrante de crecimiento:**

- AUM total de la firma con variación trimestral y anual
- Cascada de descomposición del crecimiento del AUM (mercado frente a activos netos nuevos)
- Tasa de crecimiento orgánico (anualizada) comparada con el objetivo sectorial del 5-10%
- Flujos netos del trimestre actual con tendencia móvil de 12 meses
- Pipeline de clientes nuevos con AUM estimado y previsión ponderada por probabilidad

**Cuadrante de ingresos:**

- Ingresos trimestrales totales con comparación con el trimestre anterior y con el año anterior
- Tendencia de la tasa efectiva de comisión (últimos 8 trimestres)
- Ingresos por asesor, ordenados por contribución
- Concentración de ingresos: porcentaje de ingresos de los 10 clientes principales, marcado si algún hogar supera el 5%
- Previsión de ingresos para el próximo trimestre basada en el AUM actual y en las tasas efectivas de comisión

**Cuadrante de cumplimiento:**

- Tasa de finalización de las revisiones anuales (porcentaje de clientes al día; objetivo 100%)
- Recuento de elementos de cumplimiento vencidos con desglose por antigüedad
- Estado de entrega de las revelaciones para las actualizaciones regulatorias pendientes
- Recuento de excepciones de vigilancia de operaciones

**Cuadrante de personas y productividad:**

- AUM por asesor e ingresos por asesor comparados con las medianas de los estudios sectoriales vigentes
- Clientes por asesor con indicadores de capacidad
- Retención de asesores (bajas o intención manifiesta de marcharse)
- Ratio de personal por asesor frente a las referencias del sector

**Análisis:**

El reto de diseño clave es la alineación de la frescura de los datos. Los datos de AUM se actualizan cada noche a partir de los flujos del depositario a través de Orion, pero los datos de ingresos se actualizan trimestralmente (con estimaciones de devengo mensuales que aportan visibilidad provisional). Los datos de pipeline en Salesforce dependen de la diligencia de los asesores al actualizar los registros de oportunidades: un pipeline obsoleto es peor que ningún pipeline, porque crea una falsa confianza. El comité de dirección debería recibir formación para entender la cadencia de actualización de cada métrica, y el panel debería mostrar marcas temporales de "a fecha de" en todos los paneles.

Los elementos más accionables para la reunión semanal son: la tasa de crecimiento orgánico (¿la firma capta activos o solo se deja llevar por el mercado?), la tasa de finalización de cumplimiento (¿vamos camino del 100% antes de fin de año?) y los indicadores de capacidad de los asesores (¿necesitamos contratar antes de que la capacidad limite el crecimiento?). La concentración de ingresos merece una atención especial: si la firma descubre que sus 10 hogares principales generan el 25% de los ingresos totales, ese riesgo de concentración debería desencadenar una discusión estratégica sobre diversificación mediante la captación de clientes nuevos y la ampliación de los niveles de servicio.

Con el tiempo, los datos de tendencia histórica resultarán más valiosos que la foto instantánea de cualquier semana concreta, ya que permiten al comité de dirección detectar cambios graduales —compresión de comisiones, aumento de la pérdida de clientes, descenso del crecimiento orgánico— antes de que se vuelvan críticos. La firma debería establecer una cadencia trimestral de revisión del panel para evaluar si las métricas mostradas siguen impulsando decisiones y si alguna nueva prioridad estratégica requiere paneles adicionales.

## Ejemplo 2: Diseño de un panel diario orientado al asesor

**Escenario:** Un RIA de 10 asesores quiere sustituir su práctica actual, en la que cada asesor consulta por la mañana varios sistemas (el CRM para las tareas, el PMS para las alertas de desviación, el correo para las notificaciones del depositario, una hoja de cálculo para los cumpleaños de los clientes), por un único panel diario que sirva como pantalla de inicio operativa del asesor. Cada asesor gestiona aproximadamente 100 hogares clientes. La firma utiliza Tamarac para la gestión de carteras, Redtail para el CRM y Schwab como depositario principal.

**Consideraciones de diseño:**

El panel diario debe ser la primera pantalla que vea el asesor cada mañana y debe responder a: ¿qué requiere mi atención hoy? El diseño debería priorizar la accionabilidad sobre la exhaustividad: cada elemento de la pantalla debería tener un siguiente paso claro, y el asesor debería poder actuar directamente desde el panel sin navegar a otro sistema.

La sección superior es un cuadro de mando personal que muestra: el AUM total del asesor con su variación diaria (de Tamarac), los activos netos nuevos del año hasta la fecha frente al objetivo anual, el número de hogares clientes activos y el próximo hito (la siguiente revisión de objetivos). Esta sección es compacta: una línea de métricas clave que aporta contexto para el día.

La sección principal es la cola de acciones, que muestra los cinco a siete elementos priorizados tomados de múltiples fuentes. Alertas de desviación de cartera de Tamarac (cuentas que superan el umbral de desviación absoluta del 5% fijado por la firma, mostrando el nombre del cliente, la magnitud de la desviación y un enlace a la herramienta de rebalanceo). Tareas del CRM con vencimiento hoy de Redtail (llamadas de seguimiento, recopilación de documentos, preparación de reuniones). Plazos de cumplimiento que vencen en los próximos 30 días (revisiones anuales, entregas de revelaciones, actualizaciones de perfil). Hitos de clientes de Redtail (cumpleaños de esta semana, aniversarios, disparadores basados en la edad). Grandes movimientos de efectivo detectados en el flujo de transacciones de Schwab (depósitos o retiradas superiores a 25.000 dólares en el día hábil anterior). Cada elemento de la cola incluye el nombre del cliente, una descripción de una línea de por qué importa y botones de acción directa (llamar, enviar correo, programar, ver cuenta, crear propuesta).

La sección secundaria aporta conciencia sin exigir acción: un resumen de mercado (rendimiento de los principales índices como contexto durante las conversaciones con clientes), la agenda de reuniones del asesor para el día (tomada de la integración con el calendario) y un registro de comunicación con clientes que muestra los cinco últimos contactos salientes con los días transcurridos desde el contacto para los clientes de primer nivel del asesor.

**Análisis:**

El factor crítico de éxito es la profundidad de la integración. Si el panel simplemente enlaza a Tamarac, Redtail y Schwab sin traer los datos a una vista unificada, no es más que una página de marcadores y no cambiará el comportamiento del asesor. Una integración real significa que al hacer clic en una alerta de desviación se abre la pantalla de rebalanceo de Tamarac con la cuenta del cliente precargada, que al hacer clic en una tarea del CRM se abre el registro de actividad de Redtail y que al hacer clic en una alerta de movimiento de efectivo se muestra el detalle completo de la cuenta del cliente en Schwab con la transacción reciente resaltada.

La cadencia de actualización de los datos debería ser: los datos de mercado se actualizan continuamente durante el horario de mercado, la desviación de carteras y los movimientos de efectivo se actualizan cada noche a partir de los flujos de fin de día del depositario, las tareas del CRM se actualizan en tiempo real vía API y los plazos de cumplimiento se actualizan a diario desde el calendario de cumplimiento. La capacidad de respuesta móvil es esencial: cuando un asesor está en una comida con un cliente y recibe una notificación push sobre un gran depósito, debería poder ver la alerta y tomar una nota en el teléfono sin volver a la oficina.

La medición de la adopción es crítica durante los primeros 90 días. Sigue cuántos asesores inician sesión a diario en el panel, cuántos elementos de acción se completan a través del panel frente a los sistemas subyacentes directamente y si los asesores informan de una reducción del tiempo dedicado a consultar varios sistemas. Si la adopción es baja, realiza entrevistas con los asesores para identificar los puntos de fricción: las barreras más habituales son los tiempos de carga lentos, los datos obsoletos y las acciones que exigen demasiados clics.

## Ejemplo 3: Creación de un panel de monitorización de excepciones para operaciones

**Escenario:** Un RIA de 3.500 millones de dólares con un equipo de operaciones de cinco personas procesa aproximadamente 200 eventos a nivel de cuenta al día en dos depositarios (Schwab y Fidelity). El responsable de operaciones quiere un panel de excepciones que centralice todos los elementos que requieren intervención humana, sustituya el proceso actual de consultar múltiples portales de depositarios y bandejas de correo, y ofrezca visibilidad de antigüedad y escalado para garantizar que nada se escape.

**Consideraciones de diseño:**

El panel de excepciones debería organizarse por categoría de excepción, y cada categoría debería mostrar una insignia con el recuento, una lista de detalle ordenable y estadísticas de antigüedad. Las categorías son:

Roturas de conciliación: discrepancias de posiciones, de transacciones y de efectivo entre el PMS y cada depositario, obtenidas del proceso diario de conciliación de Orion. Muestra el tipo de rotura, la cuenta, el título (si procede), el valor en el PMS frente al valor en el depositario, la magnitud de la discrepancia, la antigüedad en días hábiles y el miembro del personal de operaciones asignado. Marca en amarillo las roturas de más de 3 días hábiles y en rojo las de más de 5. El objetivo es tener menos de 10 roturas abiertas en cualquier momento y cero roturas de más de 5 días hábiles.

Seguimiento de transferencias (ACAT y no ACAT): todas las transferencias de activos pendientes, mostrando el depositario de origen y el de destino, el nombre del cliente, el valor estimado de los activos, la fecha de envío, la fecha prevista de finalización, el estado actual y cualquier aviso de NIGO o de rechazo. Las transferencias que tarden más de 10 días hábiles deberían escalarse al responsable de operaciones. Sigue la tasa de NIGO (porcentaje de transferencias devueltas por no estar en buen orden) y el tiempo medio de finalización de las transferencias como métricas de salud del proceso.

Estado de apertura de cuentas: cuentas nuevas en las distintas fases de configuración en cada depositario, mostrando el nombre del cliente, el tipo de cuenta, la fecha de envío, el estado actual y cualquier requisito documental pendiente. Los elementos NIGO deberían marcarse con la deficiencia concreta (falta de firma, versión de formulario incorrecta, designación de beneficiario incompleta) para que el CSA asignado pueda resolverlos con eficiencia.

Excepciones de facturación: obtenidas del informe de excepciones del sistema de facturación después de cada previsualización de facturación. Muestra las cuentas con comisiones que se desvían más de un 10% respecto al periodo anterior, las comisiones de cero dólares, las cuentas ausentes en el proceso de facturación y los desajustes con el baremo de comisiones. Las excepciones de facturación deben resolverse antes de aprobar el proceso de facturación y de enviar las instrucciones de cargo al depositario.

Cola de comunicación con el depositario: elementos que requieren seguimiento con el depositario —operaciones rechazadas, cargos de comisiones fallidos, consultas sobre restricciones de cuenta, disputas de base de coste y solicitudes de servicio generales. Sigue la fecha de envío, el número de caso del depositario (si procede) y los días abiertos.

**Análisis:**

El responsable de operaciones debería configurar un banner de resumen en la parte superior del panel que muestre el total de excepciones abiertas por categoría, el total de excepciones abiertas hoy, el total resueltas hoy y el elemento no resuelto más antiguo en este momento. Este banner aporta visibilidad instantánea sobre si el equipo mantiene el ritmo o se está quedando atrás.

Los gráficos de tendencia semanales que muestran el volumen de excepciones por categoría ayudan a identificar problemas sistémicos: un recuento creciente de roturas de conciliación puede indicar un problema con el flujo del depositario o un problema de configuración del PMS, mientras que una tasa de NIGO creciente puede indicar que los formularios de apertura de cuenta de la firma necesitan actualizarse o que se requiere formación para los CSA. Los datos de tendencia también revelan patrones estacionales: los volúmenes de transferencias se disparan en enero (traspasos de año nuevo) y en abril (movimientos relacionados con impuestos), y el equipo de operaciones puede prepararse ajustando la plantilla o precargando la documentación habitual.

El panel también debería generar un resumen diario por correo al responsable de operaciones al final del día, resumiendo los elementos abiertos, los resueltos y los que se acercan a su SLA, de modo que el responsable tenga una imagen completa incluso en los días en que no pueda monitorizar el panel en tiempo real. Los objetivos de SLA de cada categoría de excepción deberían mostrarse de forma destacada: roturas de conciliación resueltas en 3 días hábiles, elementos NIGO reenviados en 2 días hábiles, transferencias escaladas si no se completan en 10 días hábiles y excepciones de facturación resueltas antes del plazo de aprobación de la facturación. Estos SLA aportan tanto responsabilidad al equipo como la base para mejorar los procesos cuando los objetivos se incumplen de forma sistemática.