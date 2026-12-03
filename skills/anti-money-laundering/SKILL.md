---
name: anti-money-laundering
description: "Guía el diseño de programas de cumplimiento de la BSA/AML, la monitorización continua de transacciones y los reportes a FinCEN para casas de bolsa ('broker-dealers'), bancos y asesores de inversión. Úsala cuando el usuario pregunte por reportes de actividades sospechosas ('suspicious activity reports'), reportes de transacciones en efectivo ('currency transaction reports'), cribado de la OFAC ('OFAC screening'), detección de estructuración ('structuring detection'), revisiones continuas de calificación de riesgo y escalado, o requisitos de FinCEN. Actívala también cuando los usuarios mencionen 'large cash deposit', 'sanctions check', 'money laundering red flags', 'unusual transaction patterns', 'wire to a foreign country', 'SDN list', 'tipping off a client about a SAR', 'AML audit', 'correspondent account due diligence', o pregunten si una transacción debe reportarse. (Para la verificación de identidad en el alta, el CIP/CDD, la titularidad real y la calificación inicial de riesgo del cliente, usa know-your-customer (plugin know-your-customer del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance).)"
---

# Cumplimiento contra el blanqueo de capitales

Situación regulatoria vigente a junio de 2026 — verifica las fechas de entrada en vigor, los umbrales en dólares y las normas pendientes de tramitación contra fuentes actuales de la SEC/FINRA/FinCEN antes de asesorar.

## Conceptos fundamentales

### Marco de la BSA — ganchos clave
Las leyes y autoridades operativas: la Ley de Secreto Bancario (Bank Secrecy Act, 31 U.S.C. §§ 5311–5332), ampliada por la Ley USA PATRIOT (2001), que añadió requisitos de diligencia debida reforzada, disposiciones de intercambio de información (secciones 314(a) y 314(b)) y el requisito de contar con un programa escrito de AML. FinCEN, una oficina del Tesoro de EE. UU., administra la BSA, emite las normas de desarrollo (31 CFR capítulo X) y recoge los CTR y los SAR.

### Regla 3310 de FINRA — Programa de cumplimiento de AML
La Regla 3310 de FINRA exige que toda firma miembro de FINRA establezca y aplique un programa escrito de cumplimiento de AML que incluya cuatro pilares:

1. **Procedimientos escritos** — Políticas y procedimientos razonablemente diseñados para detectar y provocar el reporte de actividades sospechosas. Deben adaptarse al modelo de negocio, los productos, los tipos de clientes y la exposición geográfica de la firma.
2. **Responsable designado de cumplimiento de AML (AMLCO)** — Una persona cualificada responsable de la supervisión diaria del AML. El AMLCO debe estar identificado por nombre y cargo en los procedimientos escritos de la firma y registrado ante FINRA. El AMLCO debe disponer de autoridad, recursos y experiencia suficientes.
3. **Pruebas independientes (auditoría)** — El programa de AML debe someterse a pruebas independientes al menos cada año natural (o cada dos años si la firma no ejecuta transacciones ni mantiene fondos o valores de clientes). Las pruebas pueden realizarlas personal interno cualificado no implicado en el programa de AML o un tercero externo.
4. **Formación continua** — Todo el personal relevante debe recibir formación en AML adecuada a sus responsabilidades. La formación debe cubrir la normativa BSA/AML aplicable, las políticas propias de la firma, las señales de alerta y cómo escalar actividades sospechosas. Deben documentarse la frecuencia y el contenido de la formación.

### Reportes de transacciones en efectivo (CTR)
Las entidades financieras deben presentar el formulario 112 de FinCEN (CTR) por cada transacción en efectivo que supere los 10.000 $ en un mismo día hábil (31 CFR § 1010.311). Reglas clave:

- **Umbral de 10.000 $** — Se aplica al efectivo recibido o desembolsado, incluidos billetes, monedas, cheques de caja (en determinadas circunstancias) y giros postales adquiridos con efectivo.
- **Regla de agregación** — Deben agregarse las múltiples transacciones en efectivo realizadas por la misma persona o en su nombre durante un mismo día hábil. Si el agregado supera los 10.000 $, se exige un CTR.
- **Plazo de presentación** — Los CTR deben presentarse dentro de los 15 días naturales siguientes a la fecha de la transacción.
- **Prohibición de estructuración (31 U.S.C. § 5324)** — Es un delito federal estructurar transacciones (es decir, fragmentar una transacción en importes más pequeños) para eludir los requisitos de reporte de los CTR. Tanto el cliente como cualquier empleado que colabore son responsables. La estructuración es ilegal con independencia del origen de los fondos — incluso los fondos legítimos estructurados para evitar el reporte generan responsabilidad penal.
- **Exenciones** — Determinados clientes (p. ej., sociedades cotizadas, organismos públicos, bancos) pueden quedar exentos de presentar el CTR conforme al 31 CFR § 1020.315, pero las exenciones deben documentarse y revisarse periódicamente.

### Reportes de actividades sospechosas (SAR)
Los SAR se presentan mediante el formulario 111 de FinCEN para reportar infracciones de la ley conocidas o sospechadas, transacciones sospechosas o transacciones sin propósito lícito aparente. Los umbrales y las obligaciones de presentación varían según el tipo de entidad:

- **Casas de bolsa (miembros de FINRA)** — Deben presentar un SAR por transacciones de 5.000 $ o más respecto de las cuales la firma sepa, sospeche o tenga motivos para sospechar que implican fondos procedentes de actividades ilegales, están diseñadas para eludir los requisitos de la BSA, carecen de propósito empresarial o lícito aparente, o implican el uso de la firma para facilitar actividades delictivas (31 CFR § 1023.320).
- **Bancos** — Deben presentar un SAR por transacciones de 5.000 $ o más cuando haya sospechosos conocidos, o de 25.000 $ o más con independencia de que se identifique al sospechoso (31 CFR § 1020.320).
- **Plazo de presentación** — Los SAR deben presentarse dentro de los 30 días naturales siguientes a la detección inicial. Si no se identifica ningún sospechoso, el plazo se amplía a 60 días.
- **Actividad continuada** — Si la actividad sospechosa continúa, la firma debe presentar SAR de continuación al menos cada 90 días.
- **Prohibición de alertar al cliente ('tipping-off')** — Constituye una infracción notificar al sujeto del SAR que se ha presentado o se va a presentar un SAR (31 U.S.C. § 5318(g)(2)). Esta prohibición se extiende a todos los empleados, directivos y consejeros. La divulgación de la presentación de un SAR puede acarrear sanciones penales.
- **Puerto seguro** — Las entidades financieras y sus empleados están protegidos frente a responsabilidad civil por presentar SAR de buena fe (31 U.S.C. § 5318(g)(3)). Este puerto seguro se aplica incluso si la actividad reportada resulta ser legítima.
- **Confidencialidad de los SAR** — Los SAR son confidenciales. No pueden aportarse en respuesta a citaciones, solicitudes de prueba documental ('discovery') o solicitudes FOIA (con estrechas excepciones para las fuerzas del orden). Sin embargo, los hechos subyacentes que motivaron el SAR no son en sí mismos privilegiados.

### Cribado de la OFAC
La Oficina de Control de Activos Extranjeros (OFAC), una oficina dentro del Tesoro de EE. UU., administra y hace cumplir las sanciones económicas y comerciales de EE. UU. Las entidades financieras deben cribar a los clientes, las contrapartes y las transacciones contra las listas que mantiene la OFAC:

- **Lista SDN (Specially Designated Nationals and Blocked Persons)** — Personas y entidades propiedad de países objetivo o controladas por ellos, o designadas como narcotraficantes, terroristas o proliferadores. Las transacciones con partes incluidas en la lista SDN deben bloquearse (congelarse), y los bienes bloqueados deben reportarse a la OFAC en un plazo de 10 días hábiles.
- **Sanciones sectoriales (lista SSI)** — Restricciones sobre tipos concretos de transacciones con entidades identificadas (p. ej., prohibir la emisión de nueva deuda o de capital). La transacción no queda totalmente bloqueada; solo se restringe el tipo de operación prohibido.
- **Sanciones geográficas** — Los programas de sanciones integrales prohíben prácticamente todas las transacciones con determinados países o regiones (p. ej., Corea del Norte, Irán, Cuba, la región de Crimea). Cualquier transacción que toque una jurisdicción sancionada de forma integral debe bloquearse o rechazarse.
- **Obligaciones de cribado** — Las firmas deben cribar en la apertura de la cuenta, al recibir transferencias u otras transacciones y cuando la OFAC actualiza sus listas. El cribado debe cubrir todos los identificadores relevantes: nombres, alias, direcciones, fechas de nacimiento, números de pasaporte y otra información identificativa.
- **Responsabilidad objetiva** — Las infracciones de la OFAC se rigen por un régimen de responsabilidad objetiva. Una firma puede ser sancionada incluso si no sabía que la contraparte estaba sancionada. Las sanciones pueden alcanzar millones de dólares por infracción.
- **Autodenuncia voluntaria** — La OFAC valora favorablemente la autodenuncia voluntaria y la considera un factor atenuante significativo en las acciones de ejecución.

### Señales de alerta de blanqueo de capitales
Principales señales de alerta, asignadas a las etapas de colocación/estratificación/integración:

- **Estructuración** — Depósitos o retiradas justo por debajo de 10.000 $ (p. ej., 9.500 $, 9.800 $), especialmente si se repiten a lo largo de varios días o cuentas. Múltiples depósitos en distintas sucursales en un mismo día.
- **Movimiento rápido de fondos** — Fondos recibidos e inmediatamente transferidos, en particular a terceros no relacionados o a jurisdicciones extranjeras. Sin justificación económica para la velocidad del movimiento.
- **Patrones de estratificación ('layering')** — Múltiples transferencias entre cuentas de distintas entidades, uso de cuentas intermediarias, conversión frecuente entre tipos de activos (efectivo a valores a transferencias), transacciones en importes redondos sin propósito empresarial aparente.
- **Patrones de integración** — Compra de activos de alto valor (inmuebles, bienes de lujo, valores) con fondos de origen poco claro. Uso de cuentas de inversión para crear la apariencia de rentabilidades de inversión legítimas.
- **Actividad de sociedades pantalla** — Cuentas en poder de entidades sin operaciones empresariales aparentes, con capital nominal, consejeros fiduciarios ('nominee directors') o registradas en jurisdicciones de secreto. Transacciones que no se corresponden con el propósito empresarial declarado de la entidad.
- **Comportamiento inusual del cliente** — Reticencia a aportar identificación, uso de múltiples SSN o TIN, cambios frecuentes en la titularidad de la cuenta o en la autoridad de firma, riqueza inexplicada incompatible con el empleo o la actividad empresarial conocidos.
- **Riesgo geográfico** — Transacciones que implican jurisdicciones identificadas como de alto riesgo por el FATF, los avisos de FinCEN o la propia evaluación de riesgo de la firma. Conexiones inexplicadas con países de regímenes AML débiles o sujetos a sanciones integrales.
- **Transacciones de terceros** — Depósitos o pagos realizados por terceros no relacionados sin explicación clara, especialmente si el tercero no tiene relación aparente con el titular de la cuenta.

### AML para asesores de inversión
Históricamente, los asesores de inversión registrados (RIA) no han estado sujetos a los requisitos de programa de la BSA/AML. En 2024, FinCEN emitió una norma final (31 CFR parte 1032) que obligaría a los asesores de inversión registrados ante la SEC y a los asesores que presentan declaraciones exentas ('exempt reporting advisers') a establecer programas de AML/CFT, presentar SAR y cumplir otros requisitos de la BSA. La fecha de entrada en vigor original de la norma, el 1 de enero de 2026, se aplazó: FinCEN concedió una exención en agosto de 2025 y finalizó una norma de aplazamiento el 31 de diciembre de 2025, trasladando la fecha de entrada en vigor al **1 de enero de 2028**. FinCEN ha declarado que tiene intención de revisar el fondo de la norma (y, junto con la SEC, la propuesta complementaria de norma de CIP para asesores) mediante una nueva tramitación normativa antes de esa fecha — verifica la situación actual y los posibles requisitos revisados antes de asesorar. Elementos clave tal como se adoptaron:

- Los asesores cubiertos deben implantar programas de AML basados en el riesgo con los mismos cuatro pilares que las casas de bolsa (procedimientos escritos, responsable de cumplimiento designado, pruebas independientes, formación).
- Los asesores cubiertos deben presentar SAR y atender las solicitudes de intercambio de información de FinCEN conforme a la sección 314(a).
- Los asesores con filiales bancarias o casas de bolsa deberían coordinar sus programas de AML para evitar lagunas.
- Los asesores registrados en los estados no están cubiertos.

### Consideraciones sobre cuentas corresponsales y ómnibus
La diligencia debida reforzada se aplica a las cuentas corresponsales de entidades financieras extranjeras (sección 312 de la Ley USA PATRIOT, 31 CFR § 1010.610):

- Las firmas deben evaluar el riesgo de AML que plantea cada relación corresponsal extranjera, considerando el régimen de AML de la jurisdicción, los controles de AML de la entidad y la naturaleza de los servicios corresponsales prestados.
- Respecto a los bancos pantalla ('shell banks'), las cuentas corresponsales están prohibidas. Las firmas deben obtener certificaciones de que la entidad extranjera no es un banco pantalla y de que no permitirá que sus cuentas sean utilizadas por bancos pantalla.
- Las cuentas ómnibus (en las que una única cuenta mantiene posiciones de múltiples clientes subyacentes) presentan un riesgo elevado porque la firma puede tener una visibilidad limitada sobre los titulares reales últimos. Las firmas deberían obtener información suficiente para identificar y monitorizar actividades sospechosas, y pueden necesitar «mirar a través» de la estructura ómnibus en determinadas circunstancias.

### Calificación del riesgo del cliente
Un enfoque basado en el riesgo exige que las firmas evalúen y asignen calificaciones de riesgo a los clientes en función de factores como:

- **Tipo de cliente** — Personas físicas, entidades, fideicomisos, PEP (personas con responsabilidad pública), extranjeros no residentes, entidades financieras extranjeras.
- **Riesgo geográfico** — Domicilio del cliente, contrapartes de las transacciones y jurisdicciones de flujo de fondos.
- **Riesgo de producto/servicio** — Entre los productos de mayor riesgo están la banca privada, las cuentas corresponsales, las transferencias y las cuentas que mantienen valores al portador.
- **Patrones de transacción** — Volumen, frecuencia y naturaleza de las transacciones en relación con el perfil del cliente.

Las calificaciones de riesgo deben documentarse, revisarse periódicamente y actualizarse cuando haya nueva información disponible. Los clientes de mayor riesgo justifican una diligencia debida reforzada (EDD), que puede incluir una monitorización de transacciones más frecuente, la aprobación de la alta dirección para la apertura de la cuenta y la recopilación de documentación adicional sobre el origen de los fondos y el origen del patrimonio.

### Requisitos de conservación de registros
La normativa BSA/AML impone obligaciones específicas de conservación de registros:

- **SAR** — La documentación de respaldo debe conservarse durante 5 años desde la fecha de presentación (31 CFR § 1010.320(d)). El propio SAR y toda la documentación de respaldo deben ponerse a disposición de FinCEN y de las fuerzas del orden cuando lo soliciten.
- **CTR** — Los registros deben conservarse durante 5 años desde la fecha del reporte (31 CFR § 1010.306(a)).
- **Registros de CIP** — Los registros de identificación del cliente (copias de los documentos de identidad o descripciones de los documentos revisados, métodos empleados para verificar la identidad) deben conservarse durante 5 años después del cierre de la cuenta (31 CFR § 1023.220(a)(3)).
- **Correspondencia y registros de transacciones** — Con carácter general se conservan durante 5 años conforme a la BSA y a las reglas de FINRA (Regla 3110 de FINRA, Regla 17a-4 de la SEC).
- Las firmas deben asegurarse de que los registros de AML estén organizados, sean recuperables y estén protegidos frente a accesos o alteraciones no autorizados.

### Tendencias de ejecución y sanciones de FinCEN
FinCEN ha aumentado notablemente su actividad de ejecución en los últimos años. Entre las tendencias clave:

- **Sanciones crecientes** — Las sanciones pecuniarias civiles por infracciones dolosas pueden alcanzar el mayor de estos importes: el importe implicado en la transacción (hasta 1 millón de dólares) o 77.651 $ por infracción (cifra correspondiente al ajuste por inflación de FinCEN de enero de 2025 conforme al 31 U.S.C. § 5321; se reindexa anualmente en 31 CFR 1010.821 — verifica el importe actual). Las sanciones penales pueden incluir penas de prisión de hasta 10 años.
- **Responsabilidad individual** — FinCEN y el DOJ persiguen cada vez más acciones de ejecución contra responsables de cumplimiento y altos directivos concretos, no solo contra las instituciones.
- **Ceguera deliberada ('willful blindness')** — Las firmas y las personas pueden ser declaradas responsables por no implantar deliberadamente controles de AML adecuados, incluso sin conocimiento directo de transacciones ilícitas concretas.
- **Áreas de atención** — Los intercambios y administradores de moneda virtual, las empresas de servicios monetarios y las firmas con deficiencias de examen reiteradas. FinCEN también se ha centrado en los fallos de presentación oportuna y completa de SAR.
- **Coordinación con otros reguladores** — Las acciones de FinCEN van frecuentemente acompañadas de acciones paralelas de la SEC, FINRA, OCC o DOJ, lo que da lugar a sanciones acumulativas y órdenes correctivas.
- **Información sobre la titularidad real (BOI)** — La Ley de Transparencia Corporativa exigía originalmente que la mayoría de las sociedades reportaran información sobre la titularidad real a FinCEN a partir de 2024, pero conforme a la norma provisional final de FinCEN de marzo de 2025 todas las entidades constituidas en EE. UU. quedan exentas; solo las entidades extranjeras registradas para hacer negocios en EE. UU. siguen siendo sociedades obligadas a reportar, y no necesitan reportar titulares reales que sean personas estadounidenses. Por tanto, los datos de la CTA no sustituyen a la recopilación de titularidad real que la propia firma debe realizar conforme a la Regla de CDD (véase account-opening-compliance, plugin account-opening-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin client-operations). Verifica el estado actual de la tramitación normativa de la CTA, que sigue siendo cambiante.

## Ejemplos resueltos

### Ejemplo 1: Detección de estructuración en múltiples cuentas
**Escenario:** Un cliente de una casa de bolsa realiza los siguientes depósitos en efectivo a lo largo de un periodo de cinco días: lunes — 8.000 $ en la cuenta A; martes — 7.500 $ en la cuenta B (mismo cliente, distinta titulación); miércoles — 9.000 $ en la cuenta A; jueves — 6.000 $ en la cuenta A; viernes — 8.500 $ en la cuenta B. Ningún depósito individual ni ningún agregado de un solo día supera los 10.000 $, por lo que no se presenta ningún CTR. Un analista de cumplimiento que revisa los informes semanales de transacciones advierte el patrón.
**Cuestiones de cumplimiento:**
- Aunque ningún día individual active un CTR, el patrón de depósitos en efectivo repetidos justo por debajo de 10.000 $ en múltiples cuentas es un indicador clásico de estructuración (31 U.S.C. § 5324).
- La firma tiene la obligación de monitorizar la estructuración con independencia de que se alcancen o no los umbrales de los CTR.
- Si el analista tiene motivos para sospechar que las transacciones están diseñadas para eludir los requisitos de los CTR, debe presentarse un SAR.
**Análisis:**
El analista de cumplimiento debe escalar el patrón al AMLCO. El AMLCO debe revisar el perfil del cliente, el historial de transacciones y el origen de fondos declarado. Si los depósitos en efectivo son incompatibles con la actividad empresarial o el empleo conocidos del cliente, o si el cliente no tiene una razón aparente para hacer depósitos frecuentes en efectivo en una cuenta de corretaje, la firma debería presentar un SAR en el formulario 111 de FinCEN dentro de los 30 días siguientes a la detección del patrón por parte del analista. La narrativa del SAR debe describir el patrón de estructuración, incluidas las fechas, los importes y las cuentas implicadas. La firma no debe informar al cliente de que se ha presentado un SAR (prohibición de alertar al cliente). La firma también debería considerar si debe elevar la calificación de riesgo del cliente y si procede una monitorización reforzada en adelante. Toda la documentación de respaldo — registros de transacciones, notas del analista, comunicaciones de escalado — debe conservarse durante 5 años.

### Ejemplo 2: Identificación de estratificación mediante movimientos rápidos de fondos
**Escenario:** Una cuenta de corretaje de nueva apertura recibe una transferencia entrante de 500.000 $ procedente de un banco extranjero situado en una jurisdicción de alto riesgo identificada por el FATF. En el plazo de tres días hábiles, el cliente compra y vende varias acciones muy líquidas con un beneficio o una pérdida insignificantes, y después solicita una transferencia saliente de 490.000 $ a un banco distinto de un tercer país. El cliente no tiene historial previo de negociación y la solicitud de cuenta lo describe como «consultor» sin más detalle.
**Cuestiones de cumplimiento:**
- El movimiento rápido de grandes fondos mediante transacciones de valores sin motivo de beneficio aparente es un sello distintivo de la estratificación — la segunda etapa del blanqueo de capitales.
- La transferencia de origen extranjero procedente de una jurisdicción de alto riesgo activa obligaciones de diligencia debida reforzada.
- La transferencia saliente casi inmediata a una jurisdicción distinta sugiere que la cuenta de corretaje se está utilizando como vehículo de paso.
- La ocupación vaga y la falta de historial de negociación son señales de alerta adicionales.
**Análisis:**
La firma debería bloquear de inmediato la transferencia saliente a la espera de la revisión del AMLCO. El AMLCO debería solicitar información adicional al cliente sobre el origen de los fondos entrantes, el propósito de las operaciones y la relación con el destinatario de la transferencia saliente. Con independencia de la respuesta del cliente, el patrón de actividad — transferencia entrante desde una jurisdicción de alto riesgo, operaciones rápidas de compraventa sin justificación económica y transferencia saliente casi inmediata a un tercer país — justifica claramente la presentación de un SAR. La narrativa del SAR debe detallar la cronología, los importes, las contrapartes y la ausencia de propósito empresarial legítimo. La firma también debería evaluar si presentar una autodenuncia voluntaria a la OFAC si algún aspecto de la transacción implica a una jurisdicción o parte sancionada. La calificación de riesgo del cliente debería elevarse a alta, y la firma debería considerar si poner fin a la relación (presentar un SAR antes de cerrar la cuenta, y no revelar el SAR como motivo del cierre de la cuenta).

### Ejemplo 3: Gestión de una coincidencia en la lista SDN de la OFAC durante el alta
**Escenario:** Durante el proceso de apertura de cuenta, el sistema automatizado de cribado de una casa de bolsa genera una posible coincidencia entre un nuevo solicitante y una persona de la lista SDN de la OFAC. El nombre del solicitante es «Ahmad Al-Rashid», que coincide con una entrada de la SDN. La fecha de nacimiento del solicitante y el país del pasaporte también concuerdan con la información identificativa de la entrada de la SDN.
**Cuestiones de cumplimiento:**
- Si el solicitante es efectivamente la persona incluida en la lista SDN, la firma tiene prohibido abrir la cuenta y debe bloquear cualquier bien o interés sobre bienes de esa persona.
- Las infracciones de la OFAC conllevan responsabilidad objetiva — la firma es responsable incluso si opera con una persona sancionada de forma inadvertida.
- Un falso positivo (una persona distinta con el mismo nombre) debe distinguirse cuidadosamente de una coincidencia real.
**Análisis:**
La firma no debería abrir la cuenta mientras no se resuelva la coincidencia con la OFAC. El equipo de cumplimiento debería comparar toda la información identificativa disponible — nombre legal completo, alias, fecha de nacimiento, nacionalidad, número de pasaporte, dirección — con la entrada de la SDN. Si los datos identificativos coinciden o son sustancialmente similares y no pueden distinguirse, la firma debe tratar al solicitante como persona bloqueada. La firma debe rechazar la solicitud de cuenta, bloquear cualquier fondo o bien presentado con la solicitud y presentar un reporte de bienes bloqueados a la OFAC en un plazo de 10 días hábiles utilizando el sistema de reporte en línea de la OFAC. Si el equipo de cumplimiento determina que el solicitante definitivamente no es la persona incluida en la lista SDN (p. ej., fecha de nacimiento distinta, número de pasaporte distinto, país de ciudadanía distinto), la firma debería documentar la base de la determinación de falso positivo, conservar la documentación y proceder con la apertura normal de la cuenta y los procedimientos de CIP/CDD. En casos ambiguos en los que la firma no pueda confirmar ni descartar de forma concluyente una coincidencia, debería contactar con la línea directa de la OFAC (1-800-540-6322) para obtener orientación antes de continuar. Todo el proceso de cribado, el análisis y la resolución deben documentarse y conservarse.

## Errores frecuentes
- Presentar CTR pero no monitorizar la estructuración — la obligación de detectar la evasión existe con independencia de la obligación de presentar el CTR
- Tratar la presentación del SAR como un hecho puntual en lugar de monitorizar la actividad sospechosa continuada y presentar SAR de continuación cada 90 días
- Alertar al cliente sobre la presentación de un SAR, incluso indirectamente, alegando «preocupaciones de cumplimiento» como motivo del cierre de la cuenta o del rechazo de una transacción
- Basarse únicamente en el cribado automatizado de la OFAC sin una revisión manual de las posibles coincidencias — los algoritmos de coincidencia difusa requieren criterio humano para resolverse
- No cribar a los clientes existentes cuando la OFAC actualiza su lista SDN — el cribado debe ser continuo, no limitado a la apertura de la cuenta
- Aplicar un enfoque uniforme a la calificación de riesgo del cliente en lugar de una metodología basada en el riesgo que tenga en cuenta el tipo de cliente, la geografía, los productos y los patrones de transacción
- Narrativas de SAR inadecuadas que describen lo que ocurrió pero no explican por qué la actividad es sospechosa o carece de propósito lícito
- Tratar el programa de AML como un documento estático en lugar de actualizarlo a medida que evolucionan el negocio, la base de clientes y el perfil de riesgo de la firma
- Dar por sentado que el calendario de la norma de AML para asesores de inversión está resuelto — la fecha de entrada en vigor de la norma final de FinCEN de 2024 se aplazó al 1 de enero de 2028, y FinCEN ha declarado que revisará el fondo de la norma antes de entonces; verifica la situación actual
- No coordinar la monitorización de AML entre entidades afiliadas (p. ej., una casa de bolsa y un asesor de inversión bajo una propiedad común), creando lagunas en la detección
- Descuidar la documentación de las conclusiones de las pruebas independientes (auditoría) y de la subsanación por la firma de las deficiencias identificadas
- No conservar la documentación de respaldo de los SAR y los CTR durante todo el periodo de 5 años exigido por la normativa de la BSA

## Referencias cruzadas
- **know-your-customer** (plugin know-your-customer del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance) — el CIP y el CDD son datos de entrada previos a la monitorización de AML; la identificación y la verificación del cliente alimentan directamente la calificación de riesgo y la monitorización de transacciones
- **sales-practices** (plugin sales-practices del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance) — los sistemas de supervisión para detectar actividad inadecuada se solapan con la vigilancia de AML para detectar patrones de transacciones sospechosas
- **client-disclosures** (plugin client-disclosures del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance) — las comunicaciones sobre el programa de AML en la apertura de la cuenta y la interacción entre la confidencialidad de los SAR y las obligaciones de comunicación al cliente
- **account-opening-compliance** (plugin account-opening-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin client-operations) — el flujo de trabajo operativo de alta en el que la verificación CIP, el cribado de la OFAC y la recopilación de la titularidad real se ejecutan como controles de cumplimiento
- **account-opening-workflow** (plugin account-opening-workflow del catálogo original, no incluida en esta biblioteca; originalmente en el plugin client-operations) — el proceso de back-office de apertura de cuentas que produce los registros de clientes y las calificaciones de riesgo que consume la monitorización de AML
- **private-placements** (plugin private-placements del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): contexto de diligencia debida de AML y de titularidad real para suscripciones de fondos privados y agentes de colocación

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
