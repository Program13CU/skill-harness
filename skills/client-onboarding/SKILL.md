---
name: client-onboarding
description: "Diseña e implanta flujos de alta de clientes de extremo a extremo, desde la captación del cliente potencial hasta la cuenta financiada, cubriendo la verificación KYC, la recopilación de documentos, la firma electrónica y el envío al custodio. Úsala cuando el usuario pregunte por cómo construir un flujo de alta digital, integrar la verificación de identidad o las comprobaciones del CIP, reducir las tasas de rechazo NIGO, abrir tipos de cuenta complejos como fideicomisos o entidades, conectarse a las API de los custodios, diseñar cuestionarios de idoneidad o comparar los modelos asistido por asesor y autoservicio. Actívala también cuando los usuarios mencionen 'new account opening', 'onboarding bottleneck', 'KYC integration', 'beneficial ownership', 'OFAC screening', 'account funding' o 'onboarding automation'."
---

# Alta de clientes

## Conceptos fundamentales

### Arquitectura del flujo de alta
El alta de clientes es un proceso orquestado y de múltiples etapas que transforma a un cliente potencial en una cuenta financiada e invertible. Las etapas canónicas son:

1. **Captación del cliente potencial** — recoger la información de contacto, crear el registro en el CRM y asignar un asesor
2. **Verificación de identidad** — comprobaciones del CIP/KYC (nombre, fecha de nacimiento, dirección, SSN/TIN, documento de identidad oficial)
3. **Recopilación de datos de idoneidad** — objetivos de inversión, tolerancia al riesgo, horizonte temporal, situación financiera
4. **Selección del tipo de cuenta** — individual, conjunta, fideicomiso (trust), IRA, entidad u otra estructura
5. **Generación de documentos** — armar el paquete documental requerido según el tipo de cuenta y sus características
6. **Firma electrónica** — formalizar electrónicamente los formularios de apertura de cuenta, los contratos y las revelaciones
7. **Envío al custodio** — transmitir la solicitud completada al custodio para la creación de la cuenta
8. **Financiación** — transferencia ACH, transferencia bancaria (wire), traspaso ACAT o depósito de cheque para dotar de fondos la nueva cuenta
9. **Inversión inicial** — asignar la cuenta financiada a una cartera modelo o ejecutar la operación inicial

Los dos modelos de flujo principales son el **asistido por asesor** y el **autoservicio (digital directo)**. En el alta asistida por asesor, el asesor guía al cliente por cada paso, a menudo en una reunión o compartiendo pantalla, mientras la plataforma de alta precarga datos procedentes del CRM. En el alta de autoservicio, el cliente completa por su cuenta un flujo digital guiado, y el asesor revisa y aprueba la solicitud completada. La mayoría de las firmas admite un modelo híbrido en el que el autoservicio se ocupa de los tipos de cuenta sencillos y el asistido por asesor de los complejos.

La plataforma de alta actúa como orquestador entre múltiples sistemas posteriores: CRM (maestro de clientes), proveedor de KYC/AML (verificación de identidad), custodio (API de apertura de cuentas), gestión documental (almacenamiento y recuperación) y sistema de gestión de carteras (asignación de modelos). La plataforma debe gestionar las transiciones de estado, tratar los errores en cada etapa y proporcionar visibilidad tanto al asesor como a cumplimiento.

### Verificación digital de identidad
La verificación de identidad durante el alta debe satisfacer los requisitos del CIP conforme a la Sección 326 de la Ley USA PATRIOT y, en el caso de personas jurídicas, la Regla de CDD de FinCEN (31 CFR 1010.230). El flujo de alta recopila la siguiente información identificativa mínima:

- **Personas físicas:** nombre legal completo, fecha de nacimiento, dirección residencial, número de la Seguridad Social (o TIN para no ciudadanos)
- **Entidades:** denominación legal, fecha de constitución, domicilio principal de la actividad, EIN/TIN, documentos de constitución

**Métodos de verificación integrados en el alta digital:**

- **Verificación contra bases de datos** — llamadas API en tiempo real a proveedores de verificación de identidad (LexisNexis Risk Solutions, Equifax, TransUnion, Alloy) que cotejan los datos facilitados con los ficheros de las agencias de crédito, los registros públicos y las bases de datos gubernamentales. Es el método más habitual en el alta digital porque no exige manipular documentos y devuelve un resultado de apto/no apto en segundos.
- **Verificación documental** — el cliente sube una fotografía de un documento de identidad oficial (permiso de conducir, pasaporte) y, opcionalmente, un selfie para la comparación facial. El OCR extrae los campos de datos y la detección de vivacidad (liveness detection) evita la suplantación. Se usa como método alternativo cuando la verificación contra bases de datos no es concluyente o como método principal para personas no estadounidenses.
- **Autenticación basada en conocimiento (KBA)** — el cliente responde a preguntas de desafío generadas a partir de su historial de crédito (p. ej., «¿En cuál de las siguientes direcciones ha residido?»). El uso de la KBA está decayendo por la exposición a filtraciones de datos, pero sigue siendo un método complementario.
- **Verificación biométrica** — huella dactilar o reconocimiento facial, que se suele usar en los flujos de alta móviles.

**El cribado de la OFAC y de sanciones** es una puerta obligatoria antes de la apertura de la cuenta. La plataforma de alta debe cribar a todas las personas asociadas a la cuenta (titulares, firmantes autorizados, titulares reales, fideicomisarios) frente a la lista SDN de la OFAC, las listas 314(a) de FinCEN y cualquier lista de restricciones propia de la firma. Una coincidencia o posible coincidencia debe detener el flujo de alta y derivarlo a cumplimiento para revisión manual.

**La recopilación de la titularidad real en cuentas de entidades** exige identificar a toda persona física que posea, directa o indirectamente, el 25 % o más de los intereses de capital de la persona jurídica, además de al menos una persona física con control de gestión significativo (la persona de control). El flujo de alta debe presentar dinámicamente los formularios de titularidad real cuando el tipo de cuenta sea una entidad (LLC, sociedad anónima, sociedad colectiva o determinados fideicomisos).

**Disparadores de diligencia debida reforzada** que el sistema de alta debería detectar y señalar: personas con responsabilidad pública (PEP), vínculos con jurisdicciones de alto riesgo (según los avisos de FinCEN y las directrices del GAFI), estructuras de titularidad complejas y con múltiples capas, y resultados negativos en el cribado de noticias. Cuando se activa la EDD, el flujo de alta debe pausarse y escalar al equipo de cumplimiento antes de continuar.

### Idoneidad y perfilado de riesgo
El alta es el principal evento de recopilación de datos para la idoneidad de la inversión. Antes de poder formular cualquier recomendación de inversión, la firma debe reunir información suficiente para satisfacer la Regla 2111 de FINRA (idoneidad) en el caso de los bróker-dealers y la Regulation Best Interest para las recomendaciones de BD, o el deber fiduciario de cuidado en el caso de los asesores de inversión registrados.

**Elementos de datos obligatorios:**
- Objetivos de inversión (preservación del capital, rentas, crecimiento, crecimiento agresivo, especulación)
- Horizonte temporal (corto plazo, menos de 3 años; medio plazo, de 3 a 10 años; largo plazo, más de 10 años)
- Tolerancia al riesgo (conservadora, moderada, agresiva — y la disposición conductual a soportar volatilidad)
- Necesidades de liquidez (retiradas previstas, gastos importantes, reservas de emergencia)
- Ingresos anuales y patrimonio neto (incluido el patrimonio neto líquido)
- Experiencia inversora (años de experiencia, clases de activos negociadas, nivel de conocimiento)
- Situación fiscal (tramo marginal del impuesto, cuentas fiscalmente sensibles frente a cuentas exentas)
- Circunstancias especiales (posiciones concentradas en acciones, restricciones del empleador, preferencias ESG)

**El diseño del cuestionario de riesgo** sigue dos enfoques:

- **Cuestionarios psicométricos** que miden la relación emocional y conductual del cliente con el riesgo — su disposición a aceptar pérdidas, su reacción a las caídas del mercado, su comodidad ante la incertidumbre. Captan mejor la tolerancia real al riesgo, pero pueden ser subjetivos.
- **Cuestionarios basados en conocimiento** que evalúan la comprensión que el cliente tiene de los conceptos de inversión y su capacidad financiera objetiva para asumir riesgo. Son más defendibles desde el punto de vista del cumplimiento, pero pueden no captar las tendencias conductuales.

La buena práctica es un enfoque combinado: preguntas psicométricas para evaluar la disposición, datos financieros para evaluar la capacidad y un algoritmo de mapeo que produzca una puntuación o categoría de riesgo. La puntuación de riesgo se traduce después en una cartera modelo o un rango de estrategias de inversión.

**Requisitos regulatorios en el alta:** el perfil de idoneidad debe documentarse antes de la primera recomendación de inversión. En las cuentas discrecionales, la declaración de política de inversión (IPS) debería establecerse durante el alta. En las cuentas sujetas a la Reg BI, la Obligación de Cuidado exige que cualquier recomendación —incluido el tipo de cuenta— tenga una base razonable dado el perfil del cliente.

### Selección y configuración del tipo de cuenta
El flujo de alta debe guiar la selección del tipo de cuenta en función de las necesidades del cliente. Tipos de cuenta y sus características clave:

**Cuentas individuales y conjuntas:**
- Individual sujeta a tributación — un único titular, la estructura más sencilla
- Copropiedad con derecho de acrecer (Joint Tenants with Right of Survivorship, JTWROS) — copropietarios; al fallecer uno, el superviviente hereda automáticamente
- Copropiedad en común (Tenants in Common, TIC) — copropietarios; cada uno posee una participación determinada que pasa a su herencia
- Bienes gananciales (Community Property) — disponible en los estados de régimen de gananciales; los activos adquiridos durante el matrimonio son de titularidad conjunta

**Cuentas de jubilación:**
- IRA tradicional — aportaciones deducibles fiscalmente (sujetas a límites de renta), crecimiento con impuestos diferidos, RMD a los 73 años
- Roth IRA — aportaciones después de impuestos, crecimiento y retiradas cualificadas libres de impuestos, sin RMD durante la vida del titular
- SEP IRA — financiada por el empleador; límites de aportación de hasta el 25 % de la retribución o el límite anual en dólares
- SIMPLE IRA — diferimiento salarial del empleado más aportación del empleador o aportación no electiva
- IRA heredada — cuenta de beneficiario; sujeta a la regla de distribución a 10 años (Ley SECURE) para la mayoría de los beneficiarios que no son cónyuges

**Cuentas de fideicomiso:**
- Fideicomiso revocable (en vida) — el constituyente mantiene el control; los activos evitan el proceso de sucesión (probate); normalmente se usa el SSN del constituyente como TIN
- Fideicomiso irrevocable — el constituyente cede el control; entidad fiscal separada con su propio EIN; se aplican las reglas de titularidad real
- Fideicomiso testamentario — creado por testamento; requiere documentación judicial

**Cuentas de entidades:**
- LLC — requiere escritura de constitución (articles of organization), acuerdo de socios (operating agreement), EIN y certificación de titularidad real
- Sociedad anónima (C-Corp, S-Corp) — requiere escritura de constitución (articles of incorporation), estatutos, resolución societaria y EIN
- Sociedad colectiva o comanditaria (LP, LLP, GP) — requiere contrato de sociedad, EIN e identificación del socio o socios colectivos

**Cuentas de custodia de menores:**
- UTMA/UGMA — el custodio gestiona los activos en nombre de un menor hasta la mayoría de edad (18 o 21 años según el estado)

**Cuentas de herencia (estate):**
- Requieren el auto judicial de nombramiento de albacea (letters testamentary) o de administrador (letters of administration), el certificado de defunción y el EIN del patrimonio hereditario

**Características de la cuenta que se configuran durante el alta:**
- Elegibilidad para margen (requiere un contrato de margen independiente y revelaciones adicionales)
- Nivel de aprobación para opciones (niveles 0-4 según el custodio; requiere contrato de opciones y revelación de riesgos)
- Emisión de cheques y acceso a tarjeta de débito
- Selección del método contable de lotes fiscales (identificación específica, FIFO, coste medio)
- Designación de beneficiarios (primarios y contingentes en cuentas de jubilación y cuentas TOD)
- Preferencias de reinversión de dividendos y plusvalías
- Persona de contacto de confianza (Regla 4512 de FINRA)

### Recopilación y generación de documentos
Cada tipo de cuenta requiere un paquete documental específico. El sistema de alta debería armar dinámicamente los documentos necesarios según el tipo de cuenta y las características seleccionadas.

**Documentos universales (todos los tipos de cuenta):**
- Formulario de solicitud de nueva cuenta (específico de cada custodio)
- W-9 (personas estadounidenses) o W-8BEN/W-8BEN-E (personas no estadounidenses)
- Contrato de asesoramiento o contrato de corretaje
- Formulario CRS (Client Relationship Summary)
- Aviso de privacidad (Reg S-P)
- Designación de persona de contacto de confianza

**Documentos específicos del tipo de cuenta:**
- Cuentas conjuntas: contrato de cuenta conjunta que especifique el tipo de titularidad
- Cuentas de fideicomiso: certificación del fideicomiso (o el contrato de fideicomiso completo), identificación de los fideicomisarios y documentación del TIN del fideicomiso
- Cuentas de entidades: documentos de constitución (escritura de constitución, contrato de sociedad), resolución societaria o acuerdo de socios que autorice la cuenta, formulario de certificación de titularidad real (FinCEN)
- Cuentas IRA: contrato de adhesión de la IRA, formulario de designación de beneficiarios, declaración de revelación de la IRA, formularios de traspaso o transferencia (si se financian desde otra cuenta de jubilación)
- Cuentas de herencia: auto de nombramiento de albacea o administrador, certificado de defunción, carta de asignación del EIN
- Cuentas de custodia de menores (UTMA/UGMA): contrato de cuenta de custodia, SSN del menor

**Documentos específicos de características:**
- Margen: contrato de margen, revelación de riesgos de margen
- Opciones: contrato de opciones, documento de Características y Riesgos de las Opciones Estandarizadas de la OCC

**El ensamblaje de documentos** en las plataformas de alta modernas implica precargar los formularios con los datos ya recopilados en etapas anteriores del alta (identidad, idoneidad, tipo de cuenta). El sistema genera un paquete documental personalizado con los datos del cliente ya cumplimentados, dejando solo los bloques de firma y los campos que requieran cumplimentación manual. Esto reduce drásticamente los errores y acelera el proceso.

**Consideraciones sobre la gestión documental:**
- Control de versiones: registrar qué versión de cada formulario se utilizó (los custodios actualizan los formularios periódicamente)
- Seguimiento de caducidades: determinados documentos (p. ej., certificaciones de fideicomiso, resoluciones societarias) pueden necesitar recertificación periódica
- Conservación: la Regla 17a-4 de la SEC (bróker-dealers) y la Regla 204-2 (asesores de inversión) rigen los plazos de conservación documental — normalmente de 5 a 6 años, con algunos registros conservados durante toda la vida de la cuenta
- Almacenamiento: los documentos deben guardarse en un repositorio indexado y con capacidad de búsqueda, vinculado a los registros del cliente y de la cuenta

### Firma electrónica y consentimiento
Las firmas electrónicas son jurídicamente vinculantes para los documentos de apertura de cuenta conforme a la Ley E-SIGN (15 USC 7001) y la Ley Uniforme de Transacciones Electrónicas (UETA), adoptada de alguna forma por 49 estados y el Distrito de Columbia.

**Requisitos de la Ley E-SIGN para que las firmas electrónicas sean válidas:**
- El firmante debe consentir el uso de registros y firmas electrónicos
- El consentimiento debe ser informado — debe explicarse al firmante qué tipos de registros se facilitarán electrónicamente y cómo retirar el consentimiento
- El firmante debe demostrar que puede acceder a los registros electrónicos en el formato utilizado
- La firma debe conservar el registro electrónico en una forma que reproduzca fielmente el original

**Integración de la plataforma de firma electrónica:** la mayoría de las firmas de asesoramiento usa DocuSign, Adobe Sign o herramientas de firma integradas en el custodio (p. ej., la firma electrónica de Schwab dentro de su API de apertura de cuentas). Los patrones de integración son:

- **Firma integrada (embedded)** — la ceremonia de firma electrónica se incrusta en la interfaz de usuario de la plataforma de alta, lo que ofrece una experiencia fluida
- **Firma por redirección (redirect)** — el cliente es redirigido al portal del proveedor de firma electrónica para completar la firma y después vuelve a la plataforma de alta
- **Firma por correo electrónico** — el cliente recibe un correo electrónico con un enlace para revisar y firmar los documentos, y completa el proceso de forma asíncrona

**El consentimiento para la entrega electrónica** es un requisito previo. Antes de entregar documentos electrónicamente, la firma debe obtener el consentimiento afirmativo del cliente, informarle de su derecho a recibir copias en papel y verificar su capacidad de acceder a los documentos electrónicos. Este consentimiento se suele recoger como uno de los primeros pasos de un flujo de alta digital.

**Excepciones de firma manuscrita:** algunos custodios y ciertos tipos de formulario siguen exigiendo firmas originales (a tinta). Entre las excepciones habituales figuran: determinados formularios de cuentas internacionales, cierta documentación de fideicomisos, contratos de suscripción de inversiones alternativas concretos y garantías de firma medallón (medallion signature guarantees) para las transferencias de cuentas. El sistema de alta debe identificar estas excepciones y encauzarlas a un flujo de firma manuscrita.

**Diseño de la ceremonia de firma en cuentas con varios intervinientes:**
- Cuentas conjuntas: deben firmar ambos titulares; el sistema debe definir un orden de firma o permitir la firma en paralelo
- Cuentas de fideicomiso: deben firmar todos los fideicomisarios autorizados a actuar en la cuenta
- Cuentas de entidades: deben firmar los firmantes autorizados según la resolución societaria o el acuerdo de socios
- El sistema debe hacer seguimiento del estado de finalización de cada firmante y enviar recordatorios cuando la ceremonia quede incompleta

**Requisitos de la pista de auditoría:** el registro de firma electrónica debe incluir: la identidad del firmante (nombre, correo electrónico), la marca temporal de cada firma, la dirección IP, el método de autenticación utilizado, el hash del documento (para demostrar que el documento firmado no se alteró tras la firma) y un certificado de finalización. Esta pista de auditoría debe conservarse como parte de los registros de la cuenta.

### Envío al custodio y financiación de la cuenta
Una vez firmados los documentos, el paquete de solicitud completado se envía al custodio para la creación de la cuenta. Los métodos de envío varían según el custodio y la complejidad de la cuenta:

**Envío por API (procesamiento directo o straight-through):**
- Los grandes custodios (Charles Schwab, Fidelity, Pershing, TD Ameritrade/Schwab) ofrecen API de apertura de cuentas que aceptan datos estructurados y documentos
- La plataforma de alta envía mediante programación los datos del cliente, la configuración de la cuenta y los documentos firmados
- El custodio valida el envío y devuelve un número de cuenta (normalmente en minutos u horas para las cuentas estándar)
- Este es el estado objetivo de las firmas de gran volumen que buscan el procesamiento directo (STP)

**Envío semiautomático:**
- Algunos custodios aceptan envíos a través de su portal de asesores con los datos precargados
- La plataforma de alta genera un fichero de datos o rellena previamente los formularios web del custodio
- Un miembro del equipo de operaciones revisa y pulsa «enviar» — con intervención humana en el circuito

**Envío manual:**
- Los tipos de cuenta complejos (determinados fideicomisos, herencias, entidades, cuentas internacionales) suelen exigir un envío manual
- Los documentos firmados se suben al portal documental del custodio o se envían por transferencia segura de ficheros
- El tiempo de tramitación va de días a semanas según la complejidad de la cuenta

**Gestión de NIGO (Not In Good Order, fuera de orden):**
Un rechazo NIGO significa que el custodio ha encontrado errores o información faltante en la solicitud. Causas habituales de NIGO:
- Firmas ausentes o ilegibles
- Datos incoherentes entre formularios (p. ej., el nombre del W-9 no coincide con el de la solicitud de cuenta)
- Falta de documentos obligatorios (p. ej., no se incluyó la certificación del fideicomiso)
- Documentos de identidad no válidos o caducados
- Falta de la certificación de titularidad real en cuentas de entidades
- Codificación incorrecta del tipo de cuenta
- Falta de designación de beneficiarios en cuentas de jubilación

Flujo de subsanación de NIGO: el sistema de alta debe recibir las notificaciones de NIGO del custodio (por callback de API, correo electrónico o sondeo de estados), interpretar el motivo del rechazo, avisar al asesor o al cliente, recopilar la información o los documentos corregidos y reenviar la solicitud. Reducir las tasas de NIGO es una de las optimizaciones del alta de mayor impacto.

**Métodos de financiación de la cuenta:**
- **Transferencia ACH** — transferencia electrónica desde una cuenta bancaria vinculada; normalmente 2-4 días hábiles; requiere verificar la cuenta bancaria (microdepósitos, Plaid o cheque anulado manual)
- **Transferencia bancaria (wire)** — financiación el mismo día o el día siguiente para importes elevados; requiere las instrucciones de transferencia del custodio
- **Traspaso ACAT** — sistema automatizado de transferencia de cuentas de clientes (Automated Customer Account Transfer, ACAT) de DTCC para traspasar activos desde otra casa de bolsa; normalmente 4-6 días hábiles para traspasos totales; ACAT parcial para posiciones concretas
- **Depósito de cheque** — cheque físico o depósito móvil de cheques; sujeto a periodos de retención
- **Transferencia en especie** — traspasar valores existentes sin liquidarlos; importante para clientes fiscalmente sensibles
- **Traspaso de plan (rollover)** — traspaso directo desde un plan de empleo u otra IRA; requiere la documentación de traspaso de la institución distribuidora

**Inversión inicial:** una vez financiada la cuenta, el sistema de alta debe disparar la asignación de cartera modelo. En las cuentas discrecionales, esto significa vincular la cuenta al modelo adecuado en el sistema de gestión de carteras (PMS) y generar las órdenes de operación iniciales. En las cuentas no discrecionales, el asesor presenta la primera recomendación de inversión.

### Puntos de control de cumplimiento
Un alta eficaz incorpora puertas de cumplimiento en etapas concretas, lo que impide que el flujo avance hasta que se cumplan los requisitos:

**Puerta 1 — Verificación de identidad (antes de la apertura de la cuenta):**
- La verificación del CIP debe devolver un resultado de apto
- El cribado de la OFAC y de sanciones debe dar resultado limpio para todas las personas asociadas
- Si falla cualquiera de los dos, el flujo se detiene y se deriva a cumplimiento
- No puede abrirse ninguna cuenta hasta que se verifique la identidad (Sección 326 de la Ley USA PATRIOT)

**Puerta 2 — Documentación de la idoneidad (antes de invertir):**
- Debe completarse el perfil de inversión (objetivos, tolerancia al riesgo, horizonte temporal, situación financiera)
- El cuestionario de riesgo debe puntuarse y documentarse
- Para la Reg BI: la recomendación inicial (incluida la recomendación del tipo de cuenta) debe tener una base razonable documentada
- Para los asesores fiduciarios: el perfil de idoneidad debe respaldar la estrategia de inversión propuesta

**Puerta 3 — Titularidad real (antes de abrir la cuenta de la entidad):**
- Debe completarse la certificación de titularidad real de FinCEN en todas las cuentas de personas jurídicas
- Deben identificarse y verificarse los titulares del 25 % y al menos una persona de control
- Los tipos de entidad exentos (sociedades cotizadas, entidades financieras reguladas, entidades públicas) deben documentarse

**Puerta 4 — Entrega de revelaciones (antes o en el momento de la apertura de la cuenta):**
- El Formulario CRS debe entregarse antes o en el momento de abrir la cuenta
- El Formulario ADV Parte 2A (RIA) debe entregarse antes o en el momento de celebrar el contrato de asesoramiento
- El aviso de privacidad debe entregarse en la apertura de la cuenta
- Las revelaciones de margen y de opciones deben entregarse si se seleccionan esas características

**Puerta 5 — Revisión de supervisión (basada en el riesgo, antes de activar la cuenta):**
- Determinados tipos de cuenta o perfiles de cliente activan una revisión de supervisión obligatoria antes de que la cuenta pase a estar activa
- Disparadores habituales: solicitud de autoridad discrecional, negociación con margen u opciones, inversores sénior (65 años o más), umbrales de alto patrimonio, clientes PEP o sometidos a EDD, posiciones concentradas, estructuras de entidades complejas
- El supervisor revisa el paquete de solicitud, la documentación de idoneidad y cualquier alerta de cumplimiento
- El sistema debe hacer seguimiento del estado de la revisión e impedir la activación de la cuenta hasta que se registre la aprobación del supervisor

**Retención por cumplimiento y escalado:**
- Cuando falla cualquier puerta, la solicitud entra en un estado de retención por cumplimiento
- El sistema notifica al equipo de cumplimiento el motivo concreto del fallo y la documentación justificativa
- Vías de escalado: supervisor de línea, responsable de cumplimiento (compliance officer), director de cumplimiento (chief compliance officer), asesoría jurídica
- Opciones de resolución: solicitar información adicional al cliente, aprobar con condiciones, rechazar la cuenta
- Todas las decisiones de cumplimiento deben documentarse y conservarse

### Flujo de datos e integración de sistemas
El alta es el principal evento de recopilación de datos que nutre los sistemas posteriores. Los datos recopilados durante el alta fluyen a:

- **CRM (maestro de clientes)** — información de contacto, relaciones del hogar, asignación de asesor, nivel de servicio, preferencias de comunicación. El CRM debería ser el primer sistema actualizado y a menudo actúa como fuente autorizada de los datos de identidad del cliente.
- **Sistema de gestión de carteras (PMS)** — número de cuenta, asignación de cartera modelo, restricciones de inversión, método de lotes fiscales, preferencias de rebalanceo. El PMS recibe la nueva cuenta una vez creada en el custodio y financiada.
- **Maestro de custodio/cuentas** — el custodio mantiene el registro oficial de la cuenta, incluidos la titularidad registral, la situación fiscal, los beneficiarios y las partes autorizadas. El sistema de alta envía los datos al custodio; el custodio devuelve el número de cuenta y la confirmación.
- **Sistemas de cumplimiento** — registros de KYC/AML, documentación de idoneidad, confirmaciones de entrega de revelaciones, registros de revisión de supervisión. Estos registros deben conservarse conforme a los requisitos regulatorios y ser accesibles para los exámenes.
- **Repositorio documental** — documentos firmados de apertura de cuenta, registros de verificación de identidad, documentos de constitución de entidades, certificaciones de fideicomiso. Debe estar indexado por cliente y cuenta para su recuperación.
- **Sistema de planificación financiera** — objetivos, horizontes temporales, proyecciones de ingresos, datos fiscales. Si la firma usa una herramienta de planificación, los datos del alta deberían alimentar el plan inicial.

**Patrones de integración:**
- **Llamadas API en tiempo real** — para la verificación de identidad, el envío al custodio y el cribado de la OFAC. Exigen respuestas inmediatas e incluir tratamiento de tiempos de espera y procedimientos alternativos.
- **Asíncrono/orientado a eventos** — para notificaciones posteriores (p. ej., avisar al PMS de que una nueva cuenta está lista para la asignación de modelo). Son habituales las colas de mensajes o los patrones de webhook.
- **Procesamiento por lotes** — algunas integraciones con custodios funcionan con ciclos de envío por lotes (p. ej., cargas de ficheros a fin de día). El sistema de alta debe poner en cola los envíos y conciliar los resultados.

**Validación de datos:** el sistema de alta debe validar la coherencia de los datos entre sistemas. Comprobaciones de validación habituales:
- El nombre y el SSN/TIN coinciden en todos los formularios y sistemas
- El tipo de cuenta es coherente entre la plataforma de alta y el custodio
- Las designaciones de beneficiarios coinciden entre el registro del alta y el registro del custodio
- La asignación de asesor en el CRM coincide con el contrato de asesoramiento
- El método de lotes fiscales del PMS coincide con la elección del cliente

**Precarga para clientes existentes:** cuando un cliente existente abre una cuenta adicional, el sistema de alta debe precargar los datos conocidos del CRM y de los registros de cuentas existentes. La verificación de identidad puede simplificarse (reverificación frente a CIP completo, según la política de la firma) y los datos de idoneidad pueden bastar con confirmarse en lugar de volver a recopilarse.

### Métricas y optimización del alta
Medir la eficacia del alta permite la mejora continua:

**Indicadores clave de rendimiento:**
- **Tiempo hasta la financiación de la cuenta** — tiempo transcurrido desde la captación del cliente potencial hasta el primer dólar financiado. Referencias del sector: 3-5 días hábiles para cuentas sencillas mediante alta digital, 2-4 semanas para cuentas complejas. Objetivo para la élite digital: el mismo día en cuentas individuales sujetas a tributación.
- **Tasa de abandono de solicitudes** — porcentaje de flujos de alta iniciados pero no completados. Un abandono elevado en un paso concreto indica fricción. Media del sector: 25-40 % en flujos digitales directos; bastante menor en el alta asistida por asesor.
- **Tasa de NIGO** — porcentaje de envíos rechazados por el custodio. Objetivo: por debajo del 5 %. Media del sector: 10-20 % en firmas sin validación automatizada.
- **Tasa de procesamiento directo (STP)** — porcentaje de solicitudes que pasan del envío a la creación de la cuenta sin intervención manual. Objetivo: por encima del 80 % en cuentas individuales y conjuntas estándar.
- **Tasa de resolución en el primer contacto** — porcentaje de incidencias del alta resueltas sin que el cliente tenga que realizar ninguna acción adicional.
- **Puntuación de satisfacción del cliente** — encuesta posterior al alta que mide la experiencia del cliente.

**Identificación de cuellos de botella:**
- Analizar el tiempo dedicado a cada etapa del alta para identificar dónde se atascan las solicitudes
- Cuellos de botella habituales: fallos en la verificación de identidad (especialmente en personas no estadounidenses), falta de documentos de fideicomisos, demoras del cliente en completar la firma electrónica, acumulación de trabajo en el procesamiento del custodio, colas de revisión de cumplimiento
- Implantar paneles que muestren el estado del pipeline: cuántas solicitudes hay en cada etapa, tiempo medio por etapa y solicitudes envejecidas

**Estrategias de optimización:**
- **Reducir la introducción de datos** — precargar desde el CRM, usar OCR para extraer datos de documentos e integrarse con servicios de verificación bancaria (Plaid, Yodlee) para la financiación
- **Validar pronto** — ejecutar comprobaciones de validación en tiempo real a medida que se introducen los datos, en lugar de esperar al envío al custodio; detectar los errores que causan NIGO antes de firmar los documentos
- **Paralelizar lo que se pueda** — ejecutar la verificación de identidad mientras el cliente completa el cuestionario de idoneidad; generar los documentos mientras se esperan los resultados de la verificación
- **Diseñar primero para móvil** — los clientes completan cada vez más el alta en dispositivos móviles; los formularios deben ser adaptables y los flujos de firma deben funcionar en pantallas pequeñas
- **Probar los flujos de alta con A/B testing** — probar distintos órdenes de preguntas, diseños de formularios y ritmos de comunicación para reducir el abandono
- **Automatizar el seguimiento** — enviar recordatorios automáticos para solicitudes incompletas, documentos sin firmar y cuentas sin financiar

## Ejemplos resueltos

Hay tres ejemplos resueltos en [references/examples.md](references/examples.md): cárgalos para un escenario de extremo a extremo: (1) diseñar un flujo de alta digital para cuentas individuales sujetas a tributación con integración de Schwab/Salesforce/Orion, (2) dar de alta una cuenta de fideicomiso irrevocable para un cliente de alto patrimonio junto con cuentas individuales, y (3) reducir una tasa de NIGO del 35 % mediante reglas de validación y ensamblaje automatizado de documentos.

## Errores frecuentes
- Abrir una cuenta antes de completar la verificación de identidad — el CIP debe cumplirse antes o en el momento de la apertura, no después
- Recopilar los datos de idoneidad pero no documentarlos en un formato que satisfaga los requisitos regulatorios — el perfil debe estar por escrito, firmado o reconocido, y conservarse
- Usar un paquete documental único para todos los casos en lugar de armar los documentos dinámicamente según el tipo de cuenta y las características
- No cribar frente a la OFAC a todas las personas asociadas (cotitulares, fideicomisarios, titulares reales, firmantes autorizados) — cribar solo al titular principal de la cuenta es insuficiente
- Permitir que el flujo de alta avance más allá de las puertas de cumplimiento cuando falla un punto de control — las puertas blandas que pueden eludirse socavan el marco de cumplimiento
- Dar por hecho que las firmas electrónicas se aceptan de forma universal — ciertos custodios y tipos de formulario siguen exigiendo firmas manuscritas
- No mantener un mapeo entre las puntuaciones del cuestionario de riesgo y las carteras modelo, lo que genera recomendaciones de inversión incoherentes entre asesores
- No validar la coherencia de los datos antes del envío al custodio, lo que se traduce en tasas de NIGO elevadas
- Tratar el alta de entidades y fideicomisos igual que el alta de personas físicas — estos tipos de cuenta exigen bastante más documentación, verificación y revisión
- No vincular varias cuentas abiertas para un mismo cliente en un único hogar, lo que fragmenta los datos del cliente entre el CRM y el PMS
- Desatender el paso de financiación — una cuenta abierta pero sin financiar no genera ingresos y el custodio puede cerrarla tras un periodo de inactividad
- Recopilar la información de titularidad real pero no verificar la identidad de los titulares reales, lo que infringe el requisito de verificación de la Regla de CDD

## Referencias cruzadas
- **Conocimiento del cliente (KYC)** (skill know-your-customer, de esta biblioteca): requisitos de KYC/CIP que debe satisfacer la etapa de verificación de identidad del alta; la skill de KYC define los estándares regulatorios y esta skill describe cómo implantarlos en un flujo de alta
- **Idoneidad de las inversiones** (skill investment-suitability, de esta biblioteca): la recopilación de datos de idoneidad durante el alta constituye la base de todas las recomendaciones de inversión posteriores; la skill de idoneidad define las obligaciones regulatorias y esta skill cubre cómo reunir los datos necesarios
- **Prevención del blanqueo de capitales** (skill anti-money-laundering, de esta biblioteca): el cribado de la OFAC y las comprobaciones de AML están integrados como puertas de cumplimiento en el flujo de alta; la skill de AML cubre el marco regulatorio y esta skill describe los puntos de integración
- **Reg BI** (skill reg-bi, de esta biblioteca): las obligaciones de revelación y de cuidado de la Reg BI deben cumplirse en el momento de la apertura de la cuenta o antes; la entrega del Formulario CRS es un paso obligatorio del alta para bróker-dealers y RIA
- **Revelación de información al cliente** (skill client-disclosures, de esta biblioteca): los documentos de revelación (Formulario ADV, Formulario CRS, aviso de privacidad, prospecto) deben entregarse durante el alta en los momentos prescritos
- **crm-client-lifecycle** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): el CRM recibe los datos del cliente y del hogar procedentes del proceso de alta; el alta crea el registro maestro de cliente que el CRM gestiona a lo largo de toda la relación
- **portfolio-management-systems** (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): el PMS recibe del alta las nuevas cuentas para la asignación de cartera modelo y la ejecución de la inversión inicial
- **Privacidad y seguridad de los datos** (skill privacy-data-security, de esta biblioteca): el alta recopila información personal no pública sensible (SSN, datos financieros, documentos de identidad) que debe protegerse conforme a la Reg S-P y a las políticas de ciberseguridad de la firma
- **account-opening-workflow** (plugin client-operations del catálogo original, no incluida en esta biblioteca): proceso de back-office de apertura de cuentas que recibe los resultados del alta; gestiona el procesamiento operativo, el envío al custodio y la activación de la cuenta
- **estate-gifting** (plugin wealth-management del catálogo original, no incluida en esta biblioteca): contexto sobre los tipos de fideicomiso y las designaciones de beneficiarios, relevante a la hora de abrir y titular cuentas de fideicomiso

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
