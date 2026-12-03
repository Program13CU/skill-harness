---
name: reference-data
description: "Diseña y gestiona sistemas de datos de referencia —maestro de valores, maestro de clientes, maestro de cuentas, mapeo de identificadores, fuentes de datos de precios, designación de la fuente autorizada y gobernanza. Úsala al construir o evaluar una base de datos de maestro de valores, al mapear identificadores entre sistemas (CUSIP a ISIN, SEDOL a FIGI), al diseñar modelos de maestro de clientes para el alta o el KYC, al definir atributos del maestro de cuentas entre custodios, al designar fuentes autorizadas y patrones de MDM entre sistemas, al establecer una jerarquía de proveedores de precios con un orden de respaldo, al implantar la gobernanza y la administración de los datos de referencia, al tratar cambios de identificadores derivados de acciones corporativas o al diagnosticar problemas atribuidos a identificadores ausentes o modificados. Actívala con: 'security master', 'CUSIP', 'ISIN', 'SEDOL', 'FIGI', 'client master', 'account master', 'pricing data', 'reference data', 'golden source', 'MDM', 'master data', 'identifier mapping', 'data governance', 'vendor hierarchy'."
---

# Datos de referencia

## Conceptos fundamentales

### 1. Maestro de valores

El maestro de valores es el repositorio autoritativo de los datos de referencia a nivel de instrumento y constituye la base de los sistemas de gestión de carteras, negociación, rentabilidad, informes y cumplimiento.

**Campos principales:** Identificadores (CUSIP, ISIN, SEDOL, FIGI, ticker, ID interno), clasificación (clase de activo, subclase, sector GICS, país, divisa), información del emisor (nombre, LEI, calificaciones), términos y condiciones (atributos contractuales específicos de cada clase de activo) y factores de precios (multiplicador, convención de recuento de días (day count), convención de liquidación).

**Atributos específicos por clase de activo:** Renta variable (acciones en circulación, capitalización bursátil, sector, bolsa, frecuencia de dividendos). Renta fija (cupón, vencimiento, calendario de amortización anticipada (call), calificación crediticia, prelación, recuento de días). Fondos (NAV, ratio de gastos, clase de participaciones, frecuencia de distribuciones, estructura de comisiones de suscripción (load)). ETF (NAV, valor indicativo, ratio de gastos, índice subyacente). Opciones (subyacente, strike, vencimiento, tipo, multiplicador, estilo de ejercicio). Alternativos (tipo de estrategia, año de constitución (vintage year), compromiso, calendario de requerimientos de capital (capital calls), frecuencia de valoración).

**Eventos del ciclo de vida del valor:** OPV/salida a bolsa (creación de un registro nuevo con todos los campos obligatorios), acciones corporativas (desdoblamientos (splits), fusiones, escisiones (spin-offs), cambios de nombre/ticker/bolsa — la mayor fuente única de problemas de calidad de los datos del maestro de valores) y exclusión de cotización/vencimiento (marcar como inactivo y conservar el registro histórico para la rentabilidad y la auditoría).

**Designación de la fuente autorizada:** el maestro de valores debe ser la fuente autorizada (golden source) de la firma para los datos de referencia de instrumentos. Todos los sistemas posteriores obtienen de él los atributos de los valores, en lugar de mantener copias independientes.

### 2. Sistemas de identificadores

Los instrumentos financieros llevan múltiples identificadores que se solapan. Ningún esquema por sí solo es suficiente de forma universal.

- **CUSIP** — 9 caracteres (6 del emisor + 2 de la emisión + 1 dígito de control), valores de EE. UU./Canadá, administrado por CUSIP Global Services (FactSet). Cambia cuando cambian los términos fundamentales (fusiones, reorganizaciones).
- **ISIN** — 12 caracteres (2 de país + 9 del identificador nacional + 1 dígito de control), ISO 6166, único a escala mundial. Obligatorio para MiFID II y los informes EMIR. Envuelve el identificador nacional (CUSIP en EE. UU., SEDOL en el Reino Unido).
- **SEDOL** — 7 caracteres, asignado por la London Stock Exchange para los valores cotizados en la LSE y en el Reino Unido/Irlanda. Un mismo valor puede tener SEDOL distintos según la bolsa de cotización.
- **FIGI** — 12 caracteres, desarrollado por Bloomberg conforme al estándar de la OMG. De código abierto y disponible gratuitamente (a diferencia de CUSIP/SEDOL). Distingue identificadores a nivel de instrumento, compuesto y de bolsa.
- **Símbolos de ticker** — asignados por la bolsa, no son únicos a escala mundial y cambian con frecuencia. No los uses nunca como identificador principal; úsalos solo para mostrarlos o por comodidad de negociación.
- **Identificadores internos** — generados por la firma (UUID o entero secuencial), inmutables durante toda la vida del valor. Sirven como clave estable que enlaza todos los identificadores externos.

**Mapeo de identificadores:** el maestro de valores debe mantener una tabla de referencias cruzadas que enlace todos los identificadores de cada valor. Los retos incluyen relaciones de uno a muchos (un ISIN a varios SEDOL), cambios temporales derivados de acciones corporativas (mapeos versionados para consultas a una fecha determinada) y discrepancias entre proveedores que exigen resolución de conflictos.

### 3. Maestro de clientes

El maestro de clientes es el repositorio autoritativo de los datos de referencia a nivel de cliente que sustentan el alta, la gestión de cuentas, el cumplimiento de KYC/AML, los informes y la gestión de relaciones.

**Modelo de datos:** Personas físicas (nombre legal, fecha de nacimiento, SSN/TIN, dirección, teléfono, correo electrónico, ciudadanía, empleo). Entidades (nombre legal, EIN, estado/país de constitución, tipo de entidad, fecha de constitución). Fideicomisos (trusts) (nombre del trust, tipo, constituyente (grantor), fiduciario (trustee), beneficiarios, ley aplicable).

**Gestión de identidades:** cada cliente debe tener un identificador único, con independencia de cuántas cuentas o roles tenga. La deduplicación es crítica para los informes regulatorios, la facturación por unidad familiar, el cumplimiento entre cuentas (wash sales) y una atención unificada.

**Unidad familiar y relaciones:** la agrupación en unidades familiares (households) enlaza clientes relacionados para la facturación, los informes y la planificación. Los tipos de relación incluyen cónyuge, progenitor/hijo, fiduciario/beneficiario, firmante autorizado y contacto de confianza. La asignación de asesores (principal, secundario, equipo de servicio) se registra aquí.

**Datos de KYC/AML:** estado de verificación, método, calificación de riesgo, condición de PEP, resultados del cribado de la OFAC, titularidad real (entidades), origen de los fondos/patrimonio e indicadores de EDD.

**Preferencias del cliente:** canal de comunicación, entrega de extractos, idioma, preferencias de inversión (exclusiones ESG, restricciones sectoriales) y preferencia de método de lotes fiscales (tax lot).

**Fuente autorizada:** el CRM suele ser la fuente autorizada de los datos de relación y de asesoramiento; el custodio es la fuente autorizada de los datos de identidad regulatoria (nombre legal, SSN, dirección de registro). El maestro de clientes integra ambas y fuerza la sincronización.

### 4. Maestro de cuentas

El maestro de cuentas almacena los atributos y la configuración de cada cuenta de cliente, enlaza las cuentas con los clientes e impulsa la negociación, la facturación, los informes y el cumplimiento.

**Atributos:** Titularidad (individual, conjunta, trust, IRA, Roth, SEP, 401(k), societaria, patrimonial (estate), UGMA/UTMA), tipo de cuenta (asesorada, de corretaje (brokerage), wrap, de jubilación, de educación, benéfica), situación fiscal (sujeta a impuestos, con impuestos diferidos, exenta de impuestos), custodio, asesor, asignación de modelo y características (margen, nivel de opciones, DRIP, método de base de coste).

**Relaciones cuenta-cliente:** titular, parte autorizada (POA, autorización de negociación), beneficiario, fiduciario y custodio (para UGMA/UTMA).

**Gestión de estados:** Activa, restringida (bloqueo regulatorio, notificación de fallecimiento, litigio), cerrada (conservar los datos históricos conforme a los requisitos de libros y registros) e inactiva (exposición al traspaso al Estado de bienes no reclamados (escheatment)).

**Identificación entre sistemas:** el número de cuenta del custodio, el ID de cuenta del PMS, el ID de cuenta del CRM y el ID de cuenta de facturación pueden ser todos distintos. El maestro de cuentas mantiene los mapeos y proporciona un ID interno canónico como clave entre sistemas.

### 5. Datos de precios

Los precios son la categoría de datos de referencia más sensible al tiempo. Los precios incorrectos se propagan de inmediato a las valoraciones, la rentabilidad, la facturación y el cumplimiento.

**Precios de cierre del día:** cierre oficial de la bolsa (16:00 ET para la renta variable estadounidense), NAV de los fondos de inversión (disponible entre las 18:00 y las 19:00 ET) y precios evaluados para la renta fija negociada con poca frecuencia (modelos de Bloomberg, ICE y Refinitiv).

**Jerarquía de precios:** define una fuente preferente por tipo de valor con respaldo automático. Ejemplo: renta variable de EE. UU. — cierre de la bolsa, luego Bloomberg, luego Refinitiv. Bonos corporativos — ICE evaluado, luego Bloomberg BVAL, luego Refinitiv. Alternativos — valoración del gestor/GP, luego tasación de un tercero, luego modelo interno.

**Precios a valor razonable (fair value):** ajusta los precios de cierre de los valores internacionales para reflejar la evolución posterior del mercado, de las divisas y de las noticias cuando las bolsas extranjeras cierran horas antes que el mercado estadounidense. Evita el arbitraje con precios obsoletos en los fondos de inversión.

**Validación de precios y detección de precios obsoletos:** el diseño y la ejecución de las reglas de validación (comprobaciones de variación, detección de precios cero o negativos, ventanas de precios obsoletos, comparación entre fuentes y calibración de umbrales) son competencia de la skill **calidad de los datos** (`data-quality`, incluida en esta biblioteca; originalmente en el plugin data-integration); datos de referencia es la propietaria de la jerarquía de fuentes contra la que validan esas reglas.

**Anulaciones manuales:** restringidas a usuarios autorizados, documentadas con el motivo y la fuente, registradas en una pista de auditoría y limitadas en el tiempo a la espera de la corrección del proveedor.

### 6. Gobernanza de los datos de referencia

La gobernanza establece las estructuras, las políticas y los procesos que garantizan que los datos de referencia sean exactos, completos, puntuales y consistentes.

**Titularidad de los datos:** cada dominio tiene un propietario designado — maestro de valores (operaciones de inversión), maestro de clientes (titularidad compartida entre cumplimiento y la práctica de asesoramiento), maestro de cuentas (operaciones/servicios al cliente) y precios (contabilidad de carteras/valoración). Los propietarios responden de la calidad y autorizan los cambios en las definiciones y las fuentes.

**Administración de los datos:** los administradores (data stewards) ejecutan la gobernanza a diario — monitorizan los cuadros de mando de calidad, resuelven excepciones, coordinan con los proveedores, aprueban anulaciones y mantienen los diccionarios de datos.

**Métricas de calidad de los datos:** mide los datos de referencia según las dimensiones de calidad estándar (completitud, exactitud, puntualidad y consistencia). Las definiciones de las dimensiones, el diseño de las reglas de validación, el perfilado, la gestión de excepciones y la calibración de umbrales son competencia de la skill **calidad de los datos** (`data-quality`, incluida en esta biblioteca; originalmente en el plugin data-integration).

**Patrones de MDM:** registro (solo enlaces, sin resolución de conflictos), consolidación (registro autorizado de solo lectura agregado a partir de las fuentes), coexistencia (sincronización bidireccional entre el MDM y las fuentes) y transacción/centro (hub) (único sistema de entrada de todos los datos de referencia).

**Gestión de cambios:** análisis de impacto antes de los cambios, pruebas en entornos no productivos, notificación a los sistemas posteriores, procedimientos de reversión y validación posterior al cambio.

**Pista de auditoría:** registra cada cambio con el valor anterior, el valor nuevo, la marca temporal, el usuario/proceso y el motivo. Obligatorio para los exámenes regulatorios, la resolución de disputas y el análisis de causas raíz.

### 7. Distribución de los datos de referencia

Los datos de referencia maestros deben distribuirse de forma fiable a todos los sistemas consumidores.

**Modelos de publicación:** orientado a eventos/envío (push) (bus de mensajes o flujo de eventos para una propagación casi en tiempo real), sondeo/extracción (pull) (consultas programadas — más sencillo, pero introduce latencia), masivo/ficheros (CSV/XML/JSON por SFTP o S3 para las instantáneas de fin de día) y API/bajo demanda (recuperación en el punto de necesidad — elimina la obsolescencia de la caché, pero crea una dependencia en tiempo de ejecución).

**Distribución delta:** envía solo los registros modificados desde la última distribución. Exige seguimiento de cambios, secuenciación y capacidad de respaldo con recarga completa.

**Caché:** la caché local en los sistemas consumidores reduce la latencia, pero conlleva riesgo de obsolescencia. Mitígala con políticas de TTL, invalidación de caché orientada a eventos y números de versión.

**Recuperación a una fecha determinada (point-in-time):** admite consultas sobre el estado de cualquier registro a una fecha concreta. Obligatorio para la rentabilidad histórica, los informes regulatorios y la auditoría. Impleméntalo mediante columnas de fecha de entrada en vigor/fecha de expiración o tablas de historial completo.

### 8. Gestión de proveedores

Los proveedores de datos son la principal fuente externa de datos de referencia de valores, precios, calificaciones e identificadores.

**Proveedores principales:** Bloomberg (cobertura amplia, FIGI, precios en tiempo real), Refinitiv/LSEG (cobertura global, precios evaluados), ICE Data Services (precios de renta fija, índices), S&P Global (calificaciones, CUSIP, datos fundamentales), Moody's (calificaciones crediticias, datos de riesgo), FactSet (agregación multifuente, CUSIP Global Services) y MSCI (calificaciones ESG, datos de factores, índices).

**Criterios de evaluación:** cobertura (clases de activo, geografías), calidad (exactitud, completitud, corrección de errores), puntualidad (disponibilidad respecto a los plazos de procesamiento), formato/entrega (API, ficheros, estabilidad del esquema), condiciones de licencia (derechos de redistribución, tarifas por usuario), coste (coste total de propiedad) y calidad del soporte.

**Estrategia multiproveedor:** obtén los datos críticos de al menos dos proveedores — reglas de proveedor principal, de respaldo y de arbitraje para las discrepancias.

**Monitorización de proveedores:** haz seguimiento de las horas de llegada de los ficheros, vigila los recuentos de registros por si hay caídas inesperadas, compara con fuentes independientes, mantén cuadros de evaluación (scorecards) trimestrales de proveedores y escala los problemas de calidad persistentes.

## Ejemplos resueltos

### Ejemplo 1: Diseño de un maestro de valores para una firma de asesoramiento multicustodio

**Escenario:** Una RIA gestiona $1.2B en 1.500 cuentas en Schwab y Fidelity, y negocia renta variable estadounidense e internacional, ETF, fondos de inversión, bonos corporativos y bonos municipales. El flujo de cada custodio alimenta tablas de valores separadas — no existe un maestro de valores unificado. Problemas recurrentes: el mismo fondo de inversión aparece con nombres distintos según el custodio, los bonos corporativos carecen de calificaciones crediticias consistentes y un desdoblamiento de acciones (split) se procesó para Schwab pero se pasó por alto para Fidelity porque las acciones corporativas se gestionaban de forma independiente.

**Consideraciones de diseño:** La firma define un registro de maestro de valores con un UUID interno inmutable, todos los identificadores externos (CUSIP, ISIN, SEDOL, FIGI, ticker e ID específicos de cada custodio), campos de clasificación (clase de activo, sector GICS, nivel de crédito), datos del emisor (nombre, LEI, país), términos específicos de la clase de activo, campos de precios y estado. Una tabla de referencias cruzadas enlaza cada ID interno con todos los identificadores externos, con fechas de entrada en vigor para las consultas a una fecha determinada. Bloomberg es el proveedor principal de datos de referencia y precios; ICE es secundario para renta fija; los flujos de los custodios aportan comprobaciones de conciliación; CUSIP Global Services proporciona las notificaciones de cambios de identificadores. Todas las acciones corporativas se procesan primero a través del maestro de valores y después se propagan a ambos custodios — lo que elimina el procesamiento inconsistente. Los controles de calidad de los datos incluyen comprobaciones diarias de completitud y de validación de precios, una comparación semanal de precios entre proveedores y auditorías mensuales de clasificación.

**Análisis:** El maestro de valores centralizado elimina la causa raíz — datos de valores dispares y no conciliados. El UUID interno sobrevive a las acciones corporativas, a los cambios de identificadores y a las transiciones de custodio. El coste recurrente más significativo es el flujo de trabajo de acciones corporativas, que exige un analista dedicado de operaciones de datos como administrador (data steward) del maestro de valores.

### Ejemplo 2: Implantación de la gestión de datos de precios con validación y tratamiento de excepciones

**Escenario:** Un gestor de activos ejecuta valoraciones nocturnas de 30 cuentas separadas y 5 fondos colectivos (commingled) que mantienen 2.000 valores (renta variable estadounidense/internacional, bonos corporativos/municipales y MBS). Los precios proceden de un único proveedor (Refinitiv). Incidentes pasados: un bono municipal valorado a cero durante tres días sin que nadie lo advirtiera, una acción internacional obsoleta durante una semana coincidiendo con un festivo local y el precio evaluado de un bono corporativo desviado un 15% por un error del proveedor.

**Consideraciones de diseño:** La firma establece una jerarquía de precios por niveles según la clase de activo, con respaldo automático (por ejemplo, bonos corporativos: ICE evaluado, luego Refinitiv, luego Bloomberg BVAL). La validación automatizada se ejecuta antes de la carga: comprobación de variación (15% en renta variable, 5% en bonos), comprobación de precio cero, comprobación de precio obsoleto (2 días en renta variable, 5 días en bonos, ajustado por los festivos locales), comparación entre proveedores (marcar divergencias >2% en renta fija), verificación de divisa y límites de razonabilidad. Las excepciones se clasifican por severidad (crítica/alta/media/baja) y aparecen en un cuadro de mando de precios. Las excepciones críticas disparan alertas inmediatas; el analista de precios investiga, resuelve (acepta con documentación, sustituye por el proveedor de respaldo o aplica una anulación manual) y registra todas las acciones. Las excepciones sin resolver se escalan tras ventanas de tiempo definidas. Para la renta variable internacional, un modelo de valor razonable ajusta los precios de cierre extranjeros utilizando la evolución del mercado estadounidense, los cambios de divisa y los datos de ETF sectoriales.

**Análisis:** El marco transforma los precios de una recepción pasiva en un control de calidad activo. La jerarquía multiproveedor elimina la dependencia de un único proveedor. La validación automatizada detecta los tres tipos de incidentes anteriores. Una operación de precios bien gestionada aspira a tasas de excepción inferiores al 2% del universo por día, con resolución en el mismo día para las excepciones críticas y de severidad alta.

### Ejemplo 3: Construcción de la gobernanza de los datos del maestro de clientes para el cumplimiento regulatorio

**Escenario:** Una firma de gestión patrimonial que atiende a 3.000 unidades familiares descubre una calidad deficiente de los datos de clientes: 12% de direcciones incompletas, 8% de datos de empleo obsoletos (clientes de los que se sabe que están jubilados y que siguen figurando como empleados), 5% de clientes entidad sin documentación de titularidad real y agrupaciones familiares inconsistentes que provocan errores de facturación (descuentos por tramos (breakpoints) no aplicados). Los datos de clientes están en tres sistemas (Salesforce CRM, el custodio Schwab y Orion PMS) sin una fuente autorizada designada y con registros divergentes. La firma debe remediar y establecer la gobernanza antes de que entren en vigor los requisitos del programa AML/CFT de FinCEN para asesores de inversión — inicialmente el 1 de enero de 2026, retrasado por FinCEN al 1 de enero de 2028 (estado a junio de 2026; verifícalo en el momento actual).

**Consideraciones de diseño:** Se asignan propietarios de datos por dominio: identidad del cliente (CCO — relevancia regulatoria), relaciones con el cliente (responsable de servicios al cliente — servicio y facturación) y perfil financiero del cliente (CIO — idoneidad). Fuentes autorizadas: Schwab para los datos de identidad legal (verificados mediante el CIP y utilizados para los 1099), Salesforce para los datos de relación/asesoramiento y Orion únicamente como consumidor (sincronizado desde los otros dos, no editado directamente). Remediación: las direcciones incompletas se resuelven cruzando el CRM con el custodio y contactando con los clientes para cubrir las lagunas (objetivo del 100% en 90 días); el empleo obsoleto se marca para los clientes de 60 años o más sin actualizar en dos años, con disparadores automatizados cuando comienzan los rescates sistemáticos; la titularidad real que falta se recopila con los formularios de FinCEN, priorizando por tamaño de cuenta (objetivo del 100% en 60 días); las agrupaciones familiares se identifican mediante direcciones, teléfonos y nombres compartidos, se confirman con los asesores y se emiten reembolsos por el exceso de facturación. Gobernanza continua: comprobaciones de calidad automatizadas diarias con un cuadro de mando de excepciones, revisión semanal de tendencias por el administrador (steward), informes mensuales de métricas al comité de operaciones, revisión trimestral de la gobernanza con los propietarios de los datos y actualización completa anual de los datos de los clientes inactivos.

**Análisis:** El programa aborda tanto las lagunas inmediatas como las causas estructurales. La designación de la fuente autorizada elimina la ambigüedad entre sistemas. La remediación exige una participación significativa de los asesores y se posiciona mejor como una mejora del servicio al cliente. La fecha de entrada en vigor de FinCEN (1 de enero de 2028 tras el retraso) sigue justificando una remediación temprana — disponer de datos de identidad de clientes completos y verificados lleva años.

## Errores frecuentes

1. **Usar los símbolos de ticker como identificadores principales.** Los tickers no son únicos a escala mundial, cambian con frecuencia y se reciclan. Los sistemas que usan tickers como clave se rompen durante las acciones corporativas.
2. **Mantener registros de valores separados por custodio.** El mismo instrumento aparece como varios valores, lo que provoca posiciones duplicadas y un procesamiento inconsistente de las acciones corporativas.
3. **Tratar los precios como una recepción pasiva de datos.** Cargar los precios del proveedor sin validarlos permite que los precios cero, los precios obsoletos y los errores del proveedor se propaguen a las valoraciones y a la facturación.
4. **No designar una fuente autorizada para los datos de clientes.** Varios sistemas que mantienen datos de clientes sin jerarquía provocan divergencias, conflictos y la ausencia de un registro autoritativo.
5. **Ignorar el versionado temporal.** Sobrescribir el estado actual sin preservar el historial impide los informes a una fecha determinada, la rentabilidad histórica y el soporte de auditoría.
6. **Invertir poco en el procesamiento de acciones corporativas.** Las acciones corporativas son la principal fuente de fallos del maestro de valores — tratarlas como un trabajo administrativo de baja prioridad provoca roturas de conciliación persistentes.
7. **Depender de un único proveedor de precios.** No tener una fuente de respaldo significa valorar a mano cuando el proveedor llega tarde, falta o se equivoca — lo cual no escala.
8. **Descuidar las métricas de calidad de los datos.** Sin medir la completitud, la exactitud, la puntualidad y la consistencia, los problemas son invisibles hasta que provocan fallos posteriores.
9. **Integraciones punto a punto en lugar de un servicio central de datos de referencia.** Cada sistema consumidor que se conecta directamente a los proveedores crea N copias redundantes con problemas de calidad independientes.
10. **No planificar los cambios de identificadores durante las acciones corporativas.** Los sistemas que no gestionan con soltura los cambios de CUSIP/ISIN/ticker pierden el historial de posiciones y rompen las cadenas de rentabilidad.

## Referencias cruzadas

- **datos de mercado** (`market-data`) (plugin market-data del catálogo original, no incluida en esta biblioteca): los datos de mercado cubren los precios en tiempo real y los datos de operaciones; los datos de referencia proporcionan el maestro de instrumentos al que hacen referencia los datos de mercado.
- **calidad de los datos** (`data-quality`, skill incluida en esta biblioteca; originalmente en el plugin data-integration): los principios generales de calidad de los datos (perfilado, validación, monitorización) aplicados aquí específicamente a los datos de referencia financieros.
- **patrones de integración** (`integration-patterns`) (plugin integration-patterns del catálogo original, no incluida en esta biblioteca): los patrones de integración (orientados a eventos, por lotes, API) son los mecanismos para distribuir los datos de referencia.
- **sistemas de gestión de carteras (PMS)** (`portfolio-management-systems`) (plugin portfolio-management-systems del catálogo original, no incluida en esta biblioteca): el PMS es un consumidor principal de los datos del maestro de valores, de precios y del maestro de cuentas.
- **conciliación** (`reconciliation`) (plugin reconciliation del catálogo original, no incluida en esta biblioteca): las discrepancias en los datos de referencia (identificadores, precios obsoletos) son una causa destacada de roturas de conciliación.
- **acciones corporativas** (`corporate-actions`) (plugin corporate-actions del catálogo original, no incluida en esta biblioteca): las acciones corporativas impulsan los cambios en el maestro de valores; esta skill cubre las actualizaciones resultantes de los datos de referencia.
- **conocimiento del cliente (KYC)** (`know-your-customer`, skill incluida en esta biblioteca; originalmente en el plugin compliance): los requisitos de KYC definen qué datos de cliente deben recopilarse; el maestro de clientes los almacena y los gobierna.
- **libros y registros** (`books-and-records`, skill incluida en esta biblioteca; originalmente en el plugin compliance): los registros de datos de referencia son libros y registros sujetos a los requisitos de conservación y examen.

> El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.
