# Acciones societarias — Ejemplos resueltos

## Contenido

1. [Ejemplo 1: Tramitar una fusión mixta de efectivo y acciones en miles de cuentas de clientes](#ejemplo-1-tramitar-una-fusión-mixta-de-efectivo-y-acciones-en-miles-de-cuentas-de-clientes) — asignación del «boot»/base conforme a la Sección 368 por lote fiscal, efectivo sustitutivo por fracciones, conciliación posterior a la liquidación
2. [Ejemplo 2: Gestionar una OPA con sobresuscripción y prorrateo](#ejemplo-2-gestionar-una-opa-con-sobresuscripción-y-prorrateo) — recogida de elecciones, tratamiento del valor predeterminado, prioridad de lotes impares, cálculo del prorrateo, ganancia realizada por lote
3. [Ejemplo 3: Tramitar una escisión con acciones fraccionarias y asignación de la base de coste](#ejemplo-3-tramitar-una-escisión-con-acciones-fraccionarias-y-asignación-de-la-base-de-coste) — porcentajes de asignación del Formulario 8937, división de la base por lote, ganancia/pérdida de las acciones fraccionarias, validación en toda la firma

## Ejemplo 1: Tramitar una fusión mixta de efectivo y acciones en miles de cuentas de clientes

**Escenario:** Adquirer Corp anuncia la adquisición de Target Inc. Los términos de la fusión son: por cada acción de Target Inc, los accionistas reciben 25.00 USD en efectivo más 0.4 acciones de Adquirer Corp. Está previsto que la fusión se cierre el 15 de marzo. Target Inc tiene el CUSIP 876543210. Adquirer Corp tiene el CUSIP 012345678. La firma mantiene Target Inc en 3.200 cuentas de clientes con posiciones que van de 10 a 50.000 acciones. La posición total de la firma es de 4,8 millones de acciones. El precio de cierre de Adquirer Corp el 15 de marzo es de 80.00 USD.

**Consideraciones de diseño:**
- Los términos de la fusión son fijos (sin elección ni prorrateo), lo que la convierte en una acción obligatoria.
- La contraprestación mixta (efectivo y acciones) implica que el tratamiento fiscal depende de la caracterización del IRS. Supongamos que la fusión cualifica como reorganización conforme a la Sección 368 del IRC, lo que significa que la parte en acciones tiene los impuestos diferidos pero la parte en efectivo («boot») es imponible.
- Las acciones fraccionarias de Adquirer Corp se pagarán en efectivo sustitutivo al precio de cierre de la fecha efectiva.
- La firma debe tramitar esto en dos custodios (Schwab y Fidelity) y una plataforma de autocompensación.

**Análisis:**

Paso 1 — Validación previa al evento:
Verifica los términos de la fusión en DTCC, Bloomberg y la presentación del proxy del emisor. Confirma: la contraprestación por acción (25.00 USD en efectivo + 0.4 acciones), la fecha efectiva (15 de marzo), la política de acciones fraccionarias (efectivo sustitutivo a precio de mercado), los cambios de CUSIP y el tratamiento fiscal (reorganización conforme a la Sección 368). Comprobación de discrepancias: Bloomberg informó inicialmente de la relación como 0.40; DTCC informó de 0.4000. Son coherentes. No hay discrepancia.

Paso 2 — Fotografía de posiciones en la fecha de registro:
Extrae todas las cuentas que mantienen Target Inc en la fecha de registro. En las fusiones, la fecha de registro suele ser la fecha efectiva. Total: 3.200 cuentas, 4.800.000 acciones. Valídalo contra los ficheros de posiciones del custodio. Dos cuentas muestran discrepancias por liquidaciones pendientes: márcalas para revisión manual después de la liquidación.

Paso 3 — Cálculo de los derechos (ejemplo por cuenta):
La cuenta del cliente mantiene 1.500 acciones de Target Inc con los siguientes lotes fiscales:
- Lote 1: 800 acciones, adquiridas el 15/06/2019, base de coste 32.00 USD/acción (25.600 USD en total)
- Lote 2: 700 acciones, adquiridas el 03/11/2021, base de coste 38.00 USD/acción (26.600 USD en total)

Derecho en efectivo: 1.500 acciones x 25.00 USD = 37.500,00 USD.
Derecho en acciones: 1.500 acciones x 0.4 = 600,0 acciones de Adquirer Corp (sin acciones fraccionarias en este caso).

Para una cuenta que mantiene 113 acciones:
Derecho en acciones: 113 x 0.4 = 45,2 acciones. Acciones enteras: 45. Parte fraccionaria: 0,2 acciones. Efectivo sustitutivo: 0,2 x 80.00 USD = 16,00 USD.

Paso 4 — Asignación de la base de coste (reorganización conforme a la Sección 368):
Conforme a la Sección 368, la base de coste total de las acciones de Target Inc se arrastra a las acciones de Adquirer Corp y a cualquier «boot» (efectivo) recibido. La asignación exige determinar los valores razonables de mercado relativos de los componentes en acciones y en efectivo.

Contraprestación total por acción: 25.00 USD en efectivo + 0.4 x 80.00 USD en acciones = 25.00 USD + 32.00 USD = 57.00 USD.
Porcentaje de efectivo: 25.00 USD / 57.00 USD = 43,86%.
Porcentaje de acciones: 32.00 USD / 57.00 USD = 56,14%.

Para el Lote 1 (800 acciones, 25.600 USD de base total):
Base asignada al efectivo: 25.600 USD x 43,86% = 11.228,07 USD. Efectivo recibido: 800 x 25.00 USD = 20.000,00 USD. Ganancia imponible de la parte en efectivo: 20.000,00 USD - 11.228,07 USD = 8.771,93 USD.
Base asignada a las acciones: 25.600 USD x 56,14% = 14.371,93 USD. Acciones recibidas: 800 x 0.4 = 320 acciones. Base por acción: 14.371,93 USD / 320 = 44,91 USD.

Para el Lote 2 (700 acciones, 26.600 USD de base total):
Base asignada al efectivo: 26.600 USD x 43,86% = 11.666,76 USD. Efectivo recibido: 700 x 25.00 USD = 17.500,00 USD. Ganancia imponible de la parte en efectivo: 17.500,00 USD - 11.666,76 USD = 5.833,24 USD.
Base asignada a las acciones: 26.600 USD x 56,14% = 14.933,24 USD. Acciones recibidas: 700 x 0.4 = 280 acciones. Base por acción: 14.933,24 USD / 280 = 53,33 USD.

Paso 5 — Tramitación en los sistemas:
Para cada una de las 3.200 cuentas, el motor de tramitación ejecuta de forma atómica:
1. Eliminar la posición en Target Inc (todos los lotes).
2. Abonar efectivo por el componente en efectivo de la contraprestación de la fusión.
3. Crear una posición nueva en Adquirer Corp con los lotes fiscales correctamente asignados, conservando las fechas de adquisición originales a efectos del periodo de tenencia.
4. Abonar el efectivo sustitutivo de las acciones fraccionarias.
5. Registrar la ganancia imponible del componente en efectivo («boot») por lote.

Paso 6 — Conciliación posterior a la liquidación:
Compara los derechos esperados (efectivo y acciones) con los cobros reales de DTC. Para las cuentas custodiadas en Schwab, compara la confirmación de acciones societarias de Schwab con los cálculos de la firma. Investiga cualquier discrepancia. Problemas habituales: liquidaciones pendientes que alteraron la posición en la fecha de registro, ajustes de reclamaciones de DTC por operaciones que se liquidan después de la fecha de registro y diferencias de redondeo en los cálculos del efectivo sustitutivo.

## Ejemplo 2: Gestionar una OPA con sobresuscripción y prorrateo

**Escenario:** MegaCorp lanza una oferta pública de adquisición sobre sus propias acciones para recomprar hasta 10 millones de acciones ordinarias a 50.00 USD por acción (precio de mercado actual: 46.50 USD). La oferta está abierta durante 20 días hábiles. La firma mantiene MegaCorp en 1.400 cuentas de clientes, con un total de 2,1 millones de acciones. Los clientes pueden elegir acudir con todas, con algunas o con ninguna de sus acciones.

**Consideraciones de diseño:**
- Es una acción voluntaria: los clientes deben elegir expresamente participar.
- El precio de la OPA representa una prima del 7,5% sobre el mercado, lo que puede resultar atractivo, pero los clientes deben considerar su tesis de inversión para mantener MegaCorp.
- Si el total de acciones presentadas por todos los titulares supera los 10 millones, la empresa prorrateará la aceptación a prorrata (con prioridad para los lotes impares de los titulares con menos de 100 acciones).
- El plazo interno de elección de la firma es 3 días hábiles antes del plazo de DTC, para disponer de tiempo para la agregación y el envío.
- Las acciones presentadas que sean aceptadas generarán un evento imponible (ganancia o pérdida de capital según la base de coste frente al precio de la OPA de 50.00 USD).

**Análisis:**

Paso 1 — Notificación al cliente (días 1-2 tras el anuncio):
Genera notificaciones para las 1.400 cuentas afectadas. Cada notificación incluye: el precio de la OPA (50.00 USD), la prima sobre el mercado (7,5%), el máximo de acciones que la empresa aceptará (10 millones), las opciones de elección (acudir con todas, acudir con un número especificado o no acudir), la elección predeterminada de la firma (no acudir), el plazo interno de elección y un recordatorio de que puede aplicarse el prorrateo si la oferta está sobresuscrita.

En las cuentas de asesoramiento, el asesor recibe la notificación y decide en nombre del cliente dentro del alcance del contrato de asesoramiento. En las cuentas autogestionadas, el cliente recibe la notificación directamente.

Paso 2 — Recogida de elecciones (días 2-17):
Las elecciones llegan poco a poco durante el periodo de la oferta. El equipo de operaciones hace seguimiento del estado de las elecciones:
- 620 cuentas eligen acudir con todas sus acciones (1.050.000 acciones)
- 180 cuentas eligen acudir con una parte de sus acciones (310.000 acciones)
- 450 cuentas eligen no acudir
- 150 cuentas no han respondido en el día 15

Para las 150 que no responden, la firma envía una notificación recordatoria el día 15. Antes del plazo interno (día 17), responden 90 cuentas más (60 eligen acudir y 30 eligen no acudir). Las 60 que siguen sin responder reciben la elección predeterminada de «no acudir».

Recuento final de elecciones:
- Total de acciones con elección de acudir: 1.050.000 + 310.000 + 95.000 (de las 60 que respondieron tarde) = 1.455.000 acciones
- Total de acciones que no acuden: la posición restante

Paso 3 — Envío de elecciones (días 17-18):
La firma envía su elección agregada de 1.455.000 acciones a DTC mediante el sistema PTOP. El envío especifica el número de participante de la firma, el ID del evento y el total de acciones presentadas. A nivel de cuenta, la firma mantiene sus propios registros de las elecciones de cada cliente.

Paso 4 — Prorrateo (tras el vencimiento, día 20 en adelante):
La oferta pública de adquisición vence. Total de acciones presentadas por todos los titulares: 18 millones de acciones (sobresuscrita en un 80%). La empresa aceptará 10 millones de acciones, por lo que el factor de prorrateo es 10.000.000 / 18.000.000 = 55,56%.

Los titulares de lotes impares (menos de 100 acciones) son aceptados en su totalidad conforme a los términos de la oferta. La firma identifica 45 cuentas con lotes impares que suman 2.800 acciones: todas aceptadas sin prorrateo.

Para las cuentas que no son de lote impar, se aplica el factor de prorrateo del 55,56%:
- Ejemplo: el cliente eligió acudir con 5.000 acciones. Aceptadas: 5.000 x 55,56% = 2.778 acciones. Devueltas: 2.222 acciones.
- Redondeo: el agente redondea las acciones aceptadas a la baja hasta la acción entera más próxima. No se aceptan acciones fraccionarias.

Prorrateo en toda la firma: 1.455.000 acciones con elección de acudir, menos 2.800 acciones de lotes impares = 1.452.200 acciones que no son de lote impar. Aceptadas: 1.452.200 x 55,56% = 806.842 acciones (redondeadas a la baja por cuenta). Devueltas: 645.358 acciones más la diferencia de los lotes impares.

Paso 5 — Tramitación de la liquidación:
Para cada cuenta con acciones aceptadas:
1. Retirar de la posición las acciones presentadas y aceptadas.
2. Abonar efectivo: acciones aceptadas x 50.00 USD.
3. Devolver a la posición las acciones no aceptadas (prorrateadas).
4. Calcular la ganancia o pérdida realizada por lote fiscal de las acciones aceptadas.

Ejemplo de una cuenta:
- Posición antes de la OPA: 5.000 acciones, un solo lote fiscal, base de coste 42.00 USD/acción.
- Elección de acudir: 5.000 acciones. Aceptadas tras el prorrateo: 2.778 acciones. Devueltas: 2.222 acciones.
- Efectivo recibido: 2.778 x 50.00 USD = 138.900,00 USD.
- Base de coste de las acciones aceptadas: 2.778 x 42.00 USD = 116.676,00 USD.
- Ganancia realizada: 138.900,00 USD - 116.676,00 USD = 22.224,00 USD.
- Posición restante: 2.222 acciones con una base de coste de 42.00 USD/acción (sin cambios).

Paso 6 — Actividades posteriores a la liquidación:
Concilia la liquidación de DTC frente a los derechos esperados. Verifica que las cantidades prorrateadas coinciden con el factor de prorrateo publicado por el agente. Comunica los resultados finales a los clientes, incluidos: acciones aceptadas, acciones devueltas, efectivo recibido y ganancia/pérdida realizada. Actualiza los registros de lotes fiscales y los sistemas de rentabilidad.

## Ejemplo 3: Tramitar una escisión con acciones fraccionarias y asignación de la base de coste

**Escenario:** ParentCo anuncia que escindirá su división tecnológica como NewTechCo. Relación de distribución: 1 acción de NewTechCo por cada 5 acciones de ParentCo mantenidas en la fecha de registro del 10 de junio. Las acciones fraccionarias se agregarán y se venderán en el mercado abierto, y el efectivo sustitutivo se distribuirá a los titulares. ParentCo cotiza actualmente a 120.00 USD. Está previsto que NewTechCo empiece a cotizar a aproximadamente 30.00 USD. El Formulario 8937 del IRS publicado por ParentCo asigna el 80% de la base de coste anterior a la escisión a ParentCo y el 20% a NewTechCo.

La firma mantiene ParentCo en 2.500 cuentas, con un total de 3,6 millones de acciones.

**Consideraciones de diseño:**
- Es una acción obligatoria: no se requiere ninguna elección.
- La relación 1:5 generará acciones fraccionarias en cualquier posición que no sea divisible de forma exacta por 5.
- La asignación de la base de coste debe aplicarse a nivel de lote fiscal individual, no a nivel de posición agregada.
- La escisión crea un valor nuevo (NewTechCo) que debe darse de alta en todos los sistemas antes de la fecha de distribución.
- Los motores de cálculo de rentabilidad deben enlazar las posiciones de ParentCo y NewTechCo para no distorsionar la rentabilidad en la fecha de distribución.

**Análisis:**

Paso 1 — Configuración previa al evento:
Da de alta NewTechCo como valor nuevo en el fichero maestro de valores: asigna o recibe el nuevo CUSIP, establece los flujos de precios, configura el valor en el sistema de contabilidad de carteras y habilita la capacidad de negociación (el valor puede cotizar sobre una base «when-issued» antes de la fecha de distribución).

Paso 2 — Análisis de posiciones:
Extrae todas las posiciones en ParentCo a la fecha de registro (10 de junio).
- Total de acciones: 3.600.000. Relación de distribución: 1:5. Total de acciones de NewTechCo a distribuir: 720.000.
- Cuentas con posiciones divisibles de forma exacta por 5: 1.850 cuentas (sin acciones fraccionarias).
- Cuentas con restos de acciones fraccionarias: 650 cuentas.

Ejemplo de acción fraccionaria: la cuenta mantiene 1.237 acciones de ParentCo. Derecho a NewTechCo: 1.237 / 5 = 247,4 acciones. Acciones enteras: 247. Fraccionarias: 0,4 acciones. El total de acciones fraccionarias de las 650 cuentas se agrega en acciones enteras, se vende en el mercado y el producto en efectivo se asigna de vuelta a cada cuenta proporcionalmente.

Paso 3 — Asignación de la base de coste:
El Formulario 8937 del emisor especifica: el 80% de la base de coste anterior a la escisión permanece en ParentCo y el 20% se asigna a NewTechCo.

Ejemplo de una cuenta con dos lotes fiscales:
- Lote 1: 600 acciones de ParentCo, adquiridas el 20/03/2018, base de coste 85.00 USD/acción (51.000 USD en total).
- Lote 2: 637 acciones de ParentCo, adquiridas el 11/08/2022, base de coste 105.00 USD/acción (66.885 USD en total).

Ajuste de la base de coste del Lote 1:
Base retenida por ParentCo: 51.000 USD x 80% = 40.800,00 USD. Nueva base por acción: 40.800 USD / 600 = 68,00 USD.
Base asignada a NewTechCo: 51.000 USD x 20% = 10.200,00 USD. Acciones de NewTechCo del Lote 1: 600 / 5 = 120 acciones. Base por acción: 10.200 USD / 120 = 85,00 USD.
Fecha de adquisición del lote de NewTechCo: hereda la fecha original del 20/03/2018 (el periodo de tenencia se arrastra).

Ajuste de la base de coste del Lote 2:
Base retenida por ParentCo: 66.885 USD x 80% = 53.508,00 USD. Nueva base por acción: 53.508 USD / 637 = 84,00 USD.
Base asignada a NewTechCo: 66.885 USD x 20% = 13.377,00 USD. Acciones de NewTechCo del Lote 2: 637 / 5 = 127,4 acciones. Acciones enteras: 127. Fraccionarias: 0,4 acciones.

Para las 0,4 acciones fraccionarias:
Base de la parte fraccionaria: (13.377,00 USD / 127,4) x 0,4 = 42,00 USD (aproximadamente).
Efectivo sustitutivo recibido: 0,4 x 30.00 USD (precio de mercado en la venta) = 12,00 USD.
Pérdida realizada en la acción fraccionaria: 12,00 USD - 42,00 USD = -30,00 USD (pérdida).

Lote 2 de NewTechCo (solo acciones enteras): 127 acciones, base = 13.377,00 USD - 42,00 USD = 13.335,00 USD, base por acción = 105,00 USD. Fecha de adquisición: 11/08/2022 (el periodo de tenencia se arrastra).

Paso 4 — Tramitación en los sistemas:
Para cada una de las 2.500 cuentas:
1. Reducir la base de coste por acción de ParentCo al 80% de la original (por lote).
2. Crear la posición en NewTechCo con los lotes fiscales asignados (el 20% de la base original por lote), conservando las fechas de adquisición originales.
3. En las cuentas con acciones fraccionarias de NewTechCo, registrar el importe del efectivo sustitutivo y la ganancia/pérdida realizada de la parte fraccionaria.
4. Verificar que la suma de (base ajustada de ParentCo + base de NewTechCo + cualquier base de acciones fraccionarias utilizada) es igual a la base original de ParentCo anterior a la escisión para cada lote.

Paso 5 — Validación posterior a la tramitación:
Ejecuta una conciliación en toda la firma:
- El total de acciones enteras de NewTechCo distribuidas debe ser igual al derecho total calculado menos las acciones fraccionarias agregadas.
- La base de coste total de ParentCo (ajustada) + NewTechCo + la base de las acciones fraccionarias debe ser igual a la base de coste total de ParentCo anterior a la escisión.
- Verifica que ningún lote fiscal tenga una base de coste negativa ni una base por acción irrazonable.
- Comprueba que los informes de rentabilidad de la fecha de distribución muestran un valor combinado (ParentCo + NewTechCo) aproximadamente igual al valor de ParentCo anterior a la escisión, lo que confirma que el evento no creó ninguna ganancia o pérdida artificial.

Paso 6 — Seguimiento continuo:
El Formulario 8937 del emisor con los porcentajes de asignación definitivos puede no estar disponible hasta varias semanas o meses después de la escisión. Si la firma utilizó estimaciones preliminares (por ejemplo, basadas en la negociación «when-issued»), la asignación de la base de coste debe revisarse cuando se publique el Formulario 8937 definitivo. Esta revisión puede exigir registros de lotes fiscales rectificados y, si ya se emitieron los formularios fiscales, 1099-B corregidos.
