---
name: financial-planning-integration
description: "Integra los motores de planificación financiera con el stack tecnológico del asesor: flujos de datos entre las herramientas de planificación, el CRM, el PMS, los custodios y las plataformas de agregación; gobernanza y sincronización de los supuestos de mercado de capitales (CMA); vinculación plan-IPS-modelo; y parámetros fiscales de referencia gobernados en las herramientas de planificación. Úsala cuando el usuario pregunte por conectar eMoney, MoneyGuidePro o RightCapital con el CRM o con los sistemas de cartera, por eliminar la reintroducción manual de datos entre sistemas, por mantener coherentes los supuestos del plan y de la cartera, por trasladar los resultados del plan (rentabilidad requerida, capacidad de riesgo, calendario de retiradas) a la IPS y a la asignación de modelos, o por establecer la cadencia de actualización del plan y las reglas de frescura de los datos. Actívala también ante 'plan-to-IPS linkage', 'assumption synchronization', 'CMA governance' o 'planning tool integration'. Para la metodología de planificación en sí —modelización de Monte Carlo, estrategia de conversión a Roth, reclamación del Seguro Social, proyecciones de jubilación— usa financial-planning-workflow (plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice)."
---

# Integración de la planificación financiera

## Conceptos fundamentales

### Arquitectura del sistema de planificación financiera
El motor de planificación financiera es el núcleo analítico del stack tecnológico del asesor. Ingiere datos del cliente procedentes de múltiples sistemas, modela el futuro financiero del cliente y produce resultados que impulsan la construcción de la cartera, la gestión del efectivo y las recomendaciones de asesoramiento continuadas. (Para la metodología de planificación que implementan esos motores, véase financial-planning-workflow —plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice—.)

**Relación con otros sistemas del stack tecnológico del asesor:**
- **CRM (gestión de relaciones con clientes):** fuente de los datos demográficos del cliente, la composición del hogar, la situación laboral, los acontecimientos vitales y los disparadores de revisión del plan. El CRM es el sistema de registro de los hechos del cliente; la herramienta de planificación consume esos hechos como entradas.
- **PMS (sistema de gestión de carteras):** fuente de las posiciones actuales de la cartera, la asignación de activos y los tipos de cuenta. El plan produce un objetivo de rentabilidad requerida y una capacidad de riesgo que vuelven al PMS como restricciones para la construcción de la cartera.
- **Custodio:** fuente de los saldos de las cuentas, las posiciones y el historial de operaciones. Los feeds de datos de custodia garantizan que el plan refleje los valores reales de las cuentas en lugar de estimaciones obsoletas.
- **Plataforma de agregación:** fuente de los activos mantenidos fuera —cuentas en otros custodios, planes de jubilación de empleadores, cuentas bancarias, estimaciones del patrimonio inmobiliario, opciones sobre acciones—. La agregación cubre la brecha entre lo que el asesor custodia y lo que el cliente posee realmente, algo esencial para una imagen financiera completa.

**Plataformas comunes de planificación financiera (a fecha de 2026; verifica los catálogos actuales de proveedores):** eMoney Advisor, MoneyGuidePro (Envestnet), RightCapital, Naviplan (InvestCloud) y módulos de planificación integrados en plataformas todo en uno (p. ej., Orion Planning, Advyzon). La selección de plataforma depende del tamaño de la firma, los requisitos de integración, la complejidad de la planificación y las necesidades de presentación ante el cliente. Algunas plataformas hacen hincapié en portales interactivos para el cliente (eMoney, RightCapital); otras, en la profundidad analítica orientada al asesor (MoneyGuidePro, Naviplan).

### Modelo de datos de objetivos y seguimiento del estado
Los objetivos son los registros estructurados que fluyen entre la herramienta de planificación, el CRM y el portal del cliente. Cada objetivo lleva un conjunto definido de atributos que los sistemas posteriores consumen:

- **Importe objetivo:** la cantidad en dólares necesaria, en dólares de hoy o de futuro
- **Fecha objetivo:** cuándo se necesitan los fondos (una única fecha o un rango para objetivos continuos, como la renta de jubilación)
- **Prioridad:** esencial, importante o aspiracional
- **Fuente de financiación:** qué cuentas y flujos de ingresos financian el objetivo —esta vinculación de cuentas es lo que conecta el plan con el PMS
- **Supuesto de inflación:** la tasa de inflación específica de la categoría aplicada (IPC general, educación, sanidad)

Cada objetivo lleva un estado derivado de su probabilidad de éxito actual, y las actualizaciones de estado salen hacia el CRM y el portal del cliente:

- **En buen camino:** probabilidad igual o superior al umbral objetivo (habitualmente 80-90%)
- **Requiere atención:** 60-80%, donde ajustes modestos podrían restaurar el estado de "en buen camino"
- **En riesgo:** 40-60%, lo que exige cambios significativos en el plan
- **Poco probable:** por debajo del 40%, donde el objetivo puede necesitar reestructuración o pérdida de prioridad

Estos indicadores de estado deben actualizarse dinámicamente a medida que los feeds de cartera refrescan las entradas del plan. Cómo fijar objetivos, priorizarlos y modelar las disyuntivas es metodología: véase financial-planning-workflow (plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice).

### Los supuestos de mercado de capitales como entradas gobernadas
Los supuestos de rentabilidad esperada, volatilidad y correlación que respaldan las proyecciones del plan son los elementos de datos más determinantes —y los que se desincronizan con más frecuencia— de todo el stack de planificación.

- Los cambios pequeños tienen un gran efecto: reducir la rentabilidad esperada de la renta variable del 8% al 7% puede desplazar la probabilidad de éxito de un plan entre 10 y 15 puntos porcentuales. Un único número de probabilidad presentado sin el contexto de los supuestos crea una falsa precisión.
- La firma debe mantener un único documento autoritativo de supuestos de mercado de capitales (CMA) —cuyo propietario es el comité de inversiones y que se revisa con una cadencia definida (trimestral o anual)— al que hagan referencia todos los sistemas (herramienta de planificación, PMS, motor de propuestas). Los supuestos fijados de forma independiente en cada sistema acabarán divergiendo.
- Cuando los CMA cambian, todos los sistemas deben actualizarse simultáneamente y todos los planes de clientes deben volver a ejecutarse, marcando los cambios materiales de probabilidad para revisión del asesor.
- Las decisiones de distribución (normal frente a log-normal, bootstrapping histórico, cambio de régimen) también son supuestos que deben documentarse en el registro de gobernanza de los CMA, ya que distintas herramientas de planificación usan métodos predeterminados diferentes.

La mecánica de Monte Carlo y cómo interpretar los resultados de probabilidad de éxito se tratan en financial-planning-workflow (plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice).

### Los parámetros fiscales de referencia como entradas gobernadas
Las proyecciones fiscales de las herramientas de planificación dependen de datos de referencia actualizados anualmente: umbrales de tramos federales y estatales, importes de la deducción estándar, umbrales de IRMAA (importe de ajuste mensual de la renta de Medicare relacionado con los ingresos), límites de aportación y edades de RMD. Estos parámetros son una cuestión de gobernanza de datos, no solo entradas de planificación:

- La mayoría de los proveedores de planificación publican actualizaciones anuales de las tablas fiscales, pero las firmas deben verificar que la actualización se ha aplicado antes de ejecutar análisis de conversión o retirada de fin de año. Un plan calculado con los tramos del año anterior declara erróneamente y en silencio el margen de llenado de tramos y la exposición a IRMAA.
- Ancla cada cifra a un año fiscal en los resultados de cara al cliente. Como referencia, los valores de 2026: deducción estándar de $32,200 (matrimonio que presenta declaración conjunta); el tramo del 22% llega hasta $211,400 de renta imponible para MFJ; primer umbral de IRMAA de $218,000 para MFJ (basado en el MAGI de dos años antes). Verifica siempre los valores del año en curso: se ajustan anualmente.
- Las anulaciones personalizadas (p. ej., un supuesto de impuesto estatal introducido a mano) deben inventariarse y revalidarse cada año, ya que no se refrescan con las actualizaciones del proveedor.

### Vinculación entre el plan y la cartera
El plan financiero y la cartera de inversión son dos caras de la misma moneda. El plan determina lo que la cartera debe entregar (rentabilidad requerida, presupuesto de riesgo, calendario de retiradas), y la cartera debe construirse para cumplir esos requisitos. Cuando el plan y la cartera están desconectados, el cliente recibe un asesoramiento incoherente.

**Del plan a la cartera: el vínculo hacia delante:**
- El plan produce una tasa de rentabilidad requerida: la rentabilidad que la cartera debe alcanzar para que el plan tenga éxito con la probabilidad objetivo.
- El plan identifica la capacidad de riesgo del cliente: la caída máxima tolerable o la volatilidad máxima antes de que el plan fracase. La capacidad de riesgo se deriva del plan: un cliente con un plan bien financiado y un gasto flexible tiene una capacidad de riesgo alta; un cliente al borde del fracaso del plan tiene una capacidad de riesgo baja.
- Estos resultados alimentan la declaración de política de inversión (IPS), que traduce los supuestos de planificación en restricciones de cartera: asignación objetivo, rangos permitidos, disparadores de rebalanceo, reglas de retirada.

**La IPS como documento puente:**
- La IPS conecta el plan financiero con la cartera. Especifica el objetivo de rentabilidad (del plan), la tolerancia al riesgo (la capacidad, del plan; la disposición, de la evaluación del cliente) y las restricciones (necesidades de liquidez del calendario de retiradas del plan, horizonte temporal de las fechas objetivo del plan, consideraciones fiscales de la proyección fiscal del plan).
- Cuando el plan cambia, la IPS debe revisarse y actualizarse. Cuando la IPS cambia, la cartera debe ajustarse en consecuencia.

**De la cartera al plan: el bucle de retroalimentación:**
- La rentabilidad de la cartera (rentabilidades reales, aportaciones, retiradas) retroalimenta la actualización del plan. Si la cartera supera lo previsto, la probabilidad de éxito del plan mejora. Si la cartera rinde por debajo, el plan puede necesitar ajustes.
- La actividad a nivel de cuenta (conversiones a Roth ejecutadas, RMD tomadas, cosecha de pérdidas fiscales realizada) afecta a la proyección fiscal del plan y debe reflejarse en la siguiente actualización del plan.

**Planificación en bucle cerrado:** los cambios en la cartera retroalimentan la actualización del plan; los cambios en el plan se trasladan hacia delante para actualizar la cartera. Esta conexión bidireccional es el sello distintivo de una práctica de asesoramiento integrada. Sin ella, el plan y la cartera divergen con el tiempo y el cliente recibe mensajes contradictorios sobre su situación financiera.

**Mapeo de objetivos a cuentas y horizontes temporales:**
- Los objetivos a corto plazo (1-3 años) se mapean a asignaciones de bajo riesgo: efectivo, bonos a corto plazo, fondos del mercado monetario.
- Los objetivos a medio plazo (3-10 años) se mapean a asignaciones moderadas: bonos a plazo intermedio, estrategias equilibradas.
- Los objetivos a largo plazo (más de 10 años) se mapean a asignaciones de crecimiento: renta variable, activos reales, alternativos.
- Este mapeo de objetivos a cuentas ("bucketing" o "segmentación temporal") es la vinculación de datos que permite a los clientes ver por qué distintas partes de la cartera se invierten de forma diferente, y solo funciona si los registros de objetivos de la herramienta de planificación están vinculados a cuentas concretas del PMS.

### Flujos de datos y patrones de integración
El plan financiero vale tanto como los datos que entran en él y el grado en que se actúa sobre sus resultados.

**Datos que entran en el plan financiero:**
- **Datos demográficos del cliente** (del CRM): nombres, fechas de nacimiento, estado civil, dependientes, situación laboral, fecha prevista de jubilación, estado de salud, estado de residencia.
- **Cartera actual** (del PMS/custodio): tipos de cuenta, saldos, posiciones, asignación de activos, coste fiscal, ganancias/pérdidas no realizadas.
- **Activos mantenidos fuera** (de la agregación): planes 401(k) de empleadores actuales o anteriores, cuentas del cónyuge, cuentas bancarias, patrimonio inmobiliario, opciones sobre acciones, unidades de acciones restringidas, compensación diferida.
- **Pólizas de seguros** (de la entrevista con el cliente o de la carga de documentos): vida, incapacidad, cuidados de larga duración, contratos de rentas vitalicias.
- **Inmuebles** (de la entrevista con el cliente o de una valoración de terceros): valor de la vivienda habitual, saldo de la hipoteca, propiedades de alquiler y vacacionales.
- **Datos de ingresos y gastos** (de la entrevista con el cliente, las declaraciones de la renta o herramientas de presupuestación): salario, bonus, ingresos por alquiler e inversiones, estimaciones del Seguro Social (de los extractos de la SSA), detalles de pensiones, gastos desglosados o tasas de gasto estimadas.

**Datos que salen del plan financiero:**
- **Objetivo de rentabilidad requerida** (al PMS/IPS): impulsa las decisiones de asignación de activos.
- **Capacidad de riesgo** (al PMS/IPS): el riesgo máximo que el plan puede tolerar antes de que la probabilidad de éxito caiga por debajo del umbral aceptable.
- **Tasa de ahorro recomendada** (al asesor/cliente): el ahorro anual necesario para mantener el plan en buen camino.
- **Calendario de retiradas** (al PMS para la gestión del efectivo): momento e importe de las retiradas de cada cuenta, teniendo en cuenta la optimización fiscal y los requisitos de RMD.
- **Calendario de conversiones a Roth** (al PMS para su ejecución): importes de conversión recomendados por año.
- **Actualizaciones del estado de los objetivos** (al CRM/portal del cliente): en buen camino, requiere atención, en riesgo, poco probable —para cada objetivo.

**Retos de integración:**
- **Reintroducción manual:** muchas firmas de asesoramiento siguen reintroduciendo datos a mano entre sistemas (p. ej., teclear los datos del cliente del CRM en la herramienta de planificación, o actualizar manualmente el plan cuando cambian los valores de la cartera). Esto introduce errores, consume tiempo del asesor y provoca obsolescencia de los datos.
- **Frescura de los datos:** si el plan usa una instantánea de la cartera de hace tres meses, sus resultados pueden no reflejar la realidad actual. Los feeds de datos automatizados (mediante API o feeds de datos de custodia) mantienen el plan al día.
- **Sincronización de supuestos:** el plan financiero y el PMS deben usar supuestos de rentabilidad coherentes. Si el plan asume una rentabilidad del 7% para la renta variable pero el PMS usa el 8%, el plan y la cartera producirán mensajes contradictorios. La sincronización de supuestos exige un proceso documentado: los supuestos se fijan una sola vez (normalmente en el documento de CMA) y todos los sistemas posteriores hacen referencia a la misma fuente.
- **Actualizaciones bidireccionales:** los cambios en la cartera (rentabilidad, ingresos, retiradas, conversiones a Roth) deberían volver para actualizar el plan automáticamente. Los cambios en el plan (nuevos objetivos, supuestos revisados, estrategia de reclamación actualizada) deberían avanzar para disparar una revisión de la cartera. La mayoría de las plataformas actuales soportan razonablemente bien una dirección, pero no ambas.

### Resultados del plan, cadencia de actualización y documentación
**Resultados visuales estándar de las herramientas de planificación** (útiles al especificar integraciones de portales o informes): indicador de probabilidad (probabilidad de éxito global), gráfico de financiación de objetivos (probabilidad por objetivo), cascada de flujos de caja (fuentes de ingresos apiladas frente a gastos por año), proyección del patrimonio neto (caso base más líneas de escenario) y gráfico de abanico de Monte Carlo (bandas de mediana y percentiles). Las herramientas modernas también permiten el recálculo de escenarios en tiempo real durante las reuniones con el cliente, lo que exige conexiones de datos en vivo en lugar de importaciones obsoletas.

**Cadencia y disparadores de actualización del plan:**
- **Revisión anual:** como mínimo, el plan se actualiza una vez al año con los valores actuales de la cartera, los supuestos revisados de ingresos/gastos y cualquier cambio de objetivos.
- **Actualizaciones por eventos:** los acontecimientos vitales importantes registrados en el CRM (cambio de empleo, jubilación, herencia, divorcio, fallecimiento de un cónyuge, nacimiento de un hijo, compra o venta de vivienda) deberían disparar automáticamente una actualización del plan.
- **Monitorización continua:** algunas plataformas ofrecen actualizaciones diarias del plan a partir de feeds de cartera en vivo, alertando al asesor cuando la probabilidad de éxito cae por debajo de un umbral. Las reejecuciones por lotes tras grandes perturbaciones del mercado (p. ej., una caída superior al 15%) identifican a los clientes cuyos planes necesitan atención.

**Aceptación del plan y documentación:** tras presentar el plan, documenta el acuse de recibo por parte del cliente de los supuestos utilizados, las recomendaciones formuladas y las decisiones del cliente (aceptadas, aplazadas, rechazadas). Esto respalda los requisitos de cumplimiento y garantiza que la herramienta de planificación, el CRM y la IPS reflejen el mismo estado acordado.

## Ejemplos resueltos

### Ejemplo 1: Cerrar el bucle entre la planificación financiera y la gestión de carteras

**Escenario:** una RIA de tamaño medio con $800M de activos bajo gestión utiliza sistemas separados para la planificación financiera (eMoney) y la gestión de carteras (Orion). La firma descubre que la herramienta de planificación asume una rentabilidad del 6.5% para una cartera equilibrada, mientras que el PMS asume el 7.5% para la misma asignación. Esta discrepancia de 100 puntos básicos hace que los planes sean más conservadores de lo que implican las carteras, lo que genera comunicaciones incoherentes con el cliente: el plan dice "necesitas ahorrar más" mientras que la proyección de la cartera dice "vas por delante de lo previsto". La firma quiere cerrar el bucle.

**Consideraciones de diseño:**
1. **Sincronización de supuestos.** La causa raíz es que los supuestos se fijan de forma independiente en cada sistema. La solución exige una única fuente autoritativa de supuestos de mercado de capitales (CMA). Establece un documento formal de CMA —revisado y aprobado trimestral o anualmente por el comité de inversiones de la firma— que especifique la rentabilidad esperada, la desviación estándar y la correlación de cada clase de activo. Tanto la herramienta de planificación como el PMS deben hacer referencia a este documento. Cuando los CMA cambien, ambos sistemas deben actualizarse simultáneamente.

2. **Mapeo plan-IPS-modelo.** Define una cadena clara: el plan financiero produce una rentabilidad requerida y una capacidad de riesgo para cada cliente. Estas se trasladan a la IPS del cliente, que especifica una asignación objetivo y una cartera modelo. La cartera modelo se implementa en el PMS. El mapeo debe ser explícito y estar documentado:
   - Resultado del plan: "Este cliente necesita una rentabilidad real del 5.2% con una tolerancia máxima a la caída del -25%."
   - Traducción a la IPS: "Asignación objetivo: 65% renta variable / 30% renta fija / 5% alternativos. Índice de referencia: 65% MSCI ACWI / 30% Bloomberg Aggregate / 5% HFRI Fund Weighted."
   - Implementación en el PMS: "Asignar al modelo Balanced Growth (Modelo BG-65)."

3. **Arquitectura de integración.** Mapea los flujos de datos entre sistemas:
   - CRM a herramienta de planificación: datos demográficos del cliente, datos del hogar, acontecimientos vitales (automatizado vía API o entrada manual).
   - Custodio a PMS: saldos de cuentas, posiciones, operaciones (automatizado vía feed de datos de custodia, diario).
   - PMS a herramienta de planificación: valor actual de la cartera, asignación, tipos de cuenta (automatizado vía API, o exportación/importación manual si no existe API). Este feed debe refrescarse al menos mensualmente, preferiblemente a diario.
   - Herramienta de planificación a PMS: objetivo de rentabilidad requerida, calendario de retiradas, calendario de conversiones a Roth (normalmente manual: el asesor interpreta los resultados del plan y los implementa en el PMS, pero la firma debe documentar este traspaso).
   - Herramienta de planificación a CRM: estado de los objetivos, fecha de revisión del plan, probabilidad de éxito del plan (para el panel del asesor y la visualización en el portal del cliente).

4. **Flujo de trabajo de actualización continuo.** Define la cadencia y los disparadores:
   - **Trimestral:** el PMS envía los valores actualizados de la cartera a la herramienta de planificación. El plan recalcula la probabilidad de éxito. Si la probabilidad cambia más de 5 puntos porcentuales, el asesor revisa el plan y valora si hace falta actuar.
   - **Anual:** el comité de inversiones revisa y publica los CMA actualizados. Tanto la herramienta de planificación como el PMS se actualizan simultáneamente. Todos los planes de clientes se vuelven a ejecutar con los nuevos supuestos. Los cambios materiales de probabilidad se marcan para revisión del asesor.
   - **Por eventos:** los acontecimientos vitales importantes del cliente (registrados en el CRM) disparan una revisión del plan. Los acontecimientos importantes del mercado (una caída superior al 15%) disparan una reejecución por lotes de todos los planes para identificar a los clientes cuya probabilidad ha caído por debajo del umbral.

**Análisis:**
El desajuste de supuestos es un fallo de gobernanza, no un fallo tecnológico. La solución tecnológica (sincronizar los supuestos) es sencilla; la solución de gobernanza (establecer una única fuente de verdad para los CMA, con un proceso documentado de revisión y actualización) es lo que evita que el problema se repita.

Pasos de implementación:
1. El comité de inversiones publica un documento formal de CMA con las rentabilidades esperadas, las desviaciones estándar y las correlaciones de todas las clases de activo usadas en los modelos de la firma. Incluye expectativas de rentabilidad tanto nominal como real.
2. Actualiza la herramienta de planificación para que use los CMA publicados. La mayoría de las herramientas de planificación permiten supuestos personalizados por clase de activo: introduce las cifras exactas del documento de CMA.
3. Actualiza el PMS para que use los mismos CMA en las proyecciones de cartera y las expectativas de rentabilidad.
4. Verifica la coherencia: ejecuta un caso de prueba por ambos sistemas. Un cliente con una cartera 60/40 debería ver la misma rentabilidad esperada en el plan y en la proyección del PMS. Documenta la verificación.
5. Establece la cadencia de revisión trimestral/anual y asigna la titularidad (el comité de inversiones es el propietario de los CMA; el equipo de planificación, de la actualización del lado del plan; el equipo de operaciones de cartera, de la actualización del lado del PMS).
6. Crea una comprobación de conciliación: trimestralmente, compara los supuestos de rentabilidad esperada de la herramienta de planificación y del PMS para una muestra de clientes. Marca cualquier discrepancia.
7. Documenta el mapeo plan-IPS-modelo para cada segmento de cliente o cartera modelo. Cuando se complete el plan de un nuevo cliente, el asesor usa el mapeo para asignar el modelo adecuado en el PMS.

El flujo de trabajo en bucle cerrado garantiza que el plan impulse la cartera (vínculo hacia delante) y que la cartera actualice el plan (bucle de retroalimentación), con supuestos coherentes en cada paso. El cliente oye una historia coherente, no mensajes contradictorios de sistemas desconectados.

### Ejemplo 2: Gobernar los parámetros fiscales que respaldan un calendario de conversiones a Roth

**Escenario:** un asesor usa la herramienta de planificación para modelar una escalera de conversiones a Roth a varios años para un cliente recién jubilado, llenando los tramos fiscales bajos cada año sin superar los umbrales de IRMAA. (La metodología de conversión en sí —lógica de llenado de tramos, dimensionamiento de la conversión, pago del impuesto de la conversión con activos sujetos a tributación— se trata en financial-planning-workflow —plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice—.) La pregunta de integración: la corrección del calendario de conversiones depende por completo de los parámetros fiscales de referencia cargados en la herramienta de planificación y de que el calendario llegue con exactitud al PMS para su ejecución.

**Consideraciones de diseño:**
1. **Vigencia de los parámetros fiscales.** El cálculo de llenado de tramos depende de tres cifras actualizadas anualmente, cada una de las cuales debe reflejar el año fiscal correcto en la herramienta de planificación. Para el año fiscal 2026 (verifica los valores del año en curso): la deducción estándar para MFJ es de $32,200; el tramo del 22% llega hasta $211,400 de renta imponible; y el primer umbral de recargo de IRMAA es de $218,000 de MAGI (MFJ), aplicado con una retrovisión de dos años. Si la herramienta aún arrastra las tablas del año anterior, cada año del calendario de conversiones está mal dimensionado: el plan o bien dejará sin usar margen de tramo, o bien empujará las conversiones por encima de un umbral de IRMAA, donde el recargo puede añadir varios miles de dólares por persona y año en costes de Medicare.
2. **Auditoría de parámetros antes de las ejecuciones de fin de año.** Añade un punto a la lista de comprobación del calendario de operaciones de planificación de la firma: confirma que se ha aplicado la actualización anual de la tabla fiscal del proveedor y revalida cualquier anulación introducida a mano (tipos de impuesto estatal, supuestos de deducción personalizados) antes de ejecutar los análisis de conversión de fin de año.
3. **Traspaso del calendario al PMS.** El resultado del plan —el importe de conversión recomendado por año— debe llegar al equipo que ejecuta las conversiones en el PMS/custodio. Documenta este traspaso: quién transcribe el calendario, dónde vive en el PMS y cómo los cambios de ingresos a mitad de año (que alteran el margen de tramo restante) disparan un recálculo en la herramienta de planificación antes de ejecutar la conversión.
4. **Bucle de retroalimentación.** Las conversiones ejecutadas deben volver al plan (mediante el feed de custodia o una actualización manual) para que el cálculo de llenado de tramos del año siguiente parta del saldo real restante de la IRA tradicional, no del proyectado.

**Análisis:**
El modo de fallo recurrente no es una mala lógica de planificación, sino datos obsoletos o desincronizados: tablas fiscales del año anterior, un calendario de conversiones ejecutado a partir de una versión desactualizada del plan, o conversiones ejecutadas que nunca se reflejan de vuelta en el plan. Trata los parámetros fiscales como los CMA —versionados, con propietario y verificados en calendario— y trata el calendario de conversiones como cualquier otro flujo de datos del plan al PMS, con un traspaso documentado y un feed de retorno. Como IRMAA usa una retrovisión del MAGI de dos años, el plan también debe conservar con exactitud los datos de ingresos de años anteriores; una herramienta de planificación que solo modela el año en curso hacia delante pasará por alto los recargos provocados por ingresos ya realizados.

## Errores frecuentes
- Usar supuestos de mercado de capitales distintos en la herramienta de planificación financiera y en el sistema de gestión de carteras, lo que genera comunicaciones contradictorias al cliente sobre si el plan va por buen camino.
- Reintroducir manualmente datos entre los sistemas de planificación y de cartera, introduciendo errores y obsolescencia de los datos que socavan la exactitud del plan.
- Tratar las actualizaciones de supuestos como algo ad hoc en lugar de gobernado: sin una única fuente de verdad de CMA con titularidad asignada y cadencia de revisión, los sistemas vuelven a divergir después de cada arreglo.
- Presentar un único número de probabilidad de Monte Carlo sin reconocer la sensibilidad a los supuestos: un cambio del 1-2% en la rentabilidad esperada puede mover la probabilidad entre 10 y 15 puntos porcentuales, por lo que la gobernanza de los supuestos es inseparable de una comunicación honesta del plan.
- Ejecutar análisis fiscales de fin de año (conversiones a Roth, cosecha de ganancias) con parámetros fiscales de referencia obsoletos: los umbrales de tramo, las deducciones estándar y los umbrales de IRMAA cambian cada año y deben verificarse en la herramienta.
- Soportar solo una dirección de sincronización: los cambios de cartera que nunca actualizan el plan, o los cambios de plan que nunca disparan una revisión de la cartera, rompen el bucle cerrado.
- No vincular los objetivos a cuentas y horizontes temporales concretos: sin esta vinculación, la asignación de la cartera no tiene conexión de datos con los requisitos del plan, y el estado de los objetivos no puede calcularse a partir de los valores vivos de las cuentas.
- No documentar el acuse de recibo del cliente de los supuestos y las recomendaciones de planificación: esto crea riesgo de cumplimiento y dificulta demostrar el razonamiento del asesor en futuras reuniones de revisión.

## Referencias cruzadas
- **financial-planning-workflow** (plugin financial-planning-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): el punto de referencia único para la metodología de planificación —recopilación de datos, modelización de la jubilación, interpretación de Monte Carlo, estrategia de conversión a Roth y del Seguro Social, modelización de escenarios y presentación del plan—. Esta skill cubre cómo esa metodología conecta con el resto del stack tecnológico.
- **Política de inversión** (`investment-policy`): el plan financiero impulsa la construcción de la IPS al aportar la rentabilidad requerida, la capacidad de riesgo, el horizonte temporal y las restricciones que la IPS formaliza en gobernanza de la cartera.
- **Asignación de activos** (`asset-allocation`): la rentabilidad requerida y la capacidad de riesgo del plan fijan los límites de la asignación estratégica de activos; los objetivos del plan se mapean a cestas de asignación basadas en el horizonte temporal.
- **portfolio-management-systems** (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): el PMS implementa la cartera derivada de los resultados del plan financiero; los flujos de datos entre la herramienta de planificación y el PMS deben ser bidireccionales y coherentes en supuestos.
- **client-reporting-delivery** (plugin client-reporting-delivery del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): la presentación del avance del plan —estado de los objetivos, probabilidad de éxito, seguimiento de hitos— es un componente central del paquete de informes al cliente.
- **proposal-generation** (plugin proposal-generation del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): los resultados del plan financiero (rentabilidad requerida, asignación recomendada, tipos de cuenta) alimentan directamente la propuesta de inversión que se presenta a clientes nuevos y existentes.
- **crm-client-lifecycle** (plugin crm-client-lifecycle del catálogo original, no incluida en esta biblioteca; originalmente en el plugin advisory-practice): el CRM almacena los datos de planificación (objetivos, supuestos, fechas de revisión del plan), dispara las actualizaciones del plan basadas en acontecimientos vitales y muestra el estado del plan en el panel del asesor.
- **Inversión fiscalmente eficiente** (`tax-efficiency`): define los principios de localización de activos, conversión a Roth, secuenciación de retiradas y cosecha cuyos resultados fluyen a través de las integraciones aquí descritas.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
