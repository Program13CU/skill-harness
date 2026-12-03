---
name: market-data
description: "Diseña y gestiona la infraestructura de datos de mercado —flujos en tiempo real y diferidos, profundidad de nivel 1/2/3, cinta consolidada frente a flujos directos, selección de proveedores, licencias y arquitectura de distribución. Úsala cuando haya que elegir entre datos en tiempo real y datos diferidos, evaluar proveedores de datos de mercado como Bloomberg o Refinitiv, diseñar plantas de cotizaciones (ticker plants) o arquitecturas de distribución (fan-out), gestionar licencias y derechos de uso (entitlements) de datos de las bolsas, diagnosticar cotizaciones obsoletas o ticks ausentes, decidir entre el SIP y los flujos directos de las bolsas, o evaluar los requisitos de profundidad del libro (Level 2/3) para negociar. Actívala con: 'market data', 'Level 1/2/3', 'depth of book', 'consolidated tape', 'SIP', 'direct feed', 'NBBO', 'ticker plant', 'B-PIPE', 'data license', 'non-display use', 'market data entitlements', 'conflation', 'tick data', 'real-time feed'."
---

# Datos de mercado

## Conceptos básicos

### 1. Tipos de datos de mercado

- **Datos de operaciones:** precio de la última operación, cantidad, marca temporal, códigos de
  condición (regular, lote irregular, apertura/cierre), volumen acumulado, VWAP.
- **Datos de cotizaciones:** NBBO (mejor precio de compra y de venta entre todas las bolsas),
  tamaños de compra y de venta. Las actualizaciones de cotizaciones superan con creces a las
  actualizaciones de operaciones en los instrumentos líquidos.
- **Profundidad del libro:** varios niveles de precio más allá del NBBO con las cantidades de
  órdenes en reposo. Profundidad agregada (tamaño por nivel) u orden por orden (órdenes
  individuales visibles).
- **Datos de índices:** valores de índices en tiempo real, composición, ponderaciones, valores de
  rentabilidad total. Las fuentes incluyen índices calculados por la bolsa (S&P 500 a través de
  Cboe) y de terceros (MSCI, FTSE Russell).
- **Precios de renta fija:** cotizaciones de creadores de mercado (dealers), precios evaluados
  (ICE, Bloomberg BVAL), informes de operaciones TRACE para bonos corporativos, EMMA para bonos
  municipales. Inherentemente menos estandarizados que la renta variable.
- **Datos de opciones:** cadenas (strikes/vencimientos), griegas, volatilidad implícita, volumen,
  interés abierto. OPRA proporciona el flujo consolidado de opciones.
- **Datos fundamentales:** resultados, estados financieros, acciones corporativas, estimaciones de
  analistas. Proceden de proveedores (Bloomberg, FactSet, S&P Capital IQ) y no de los flujos de las
  bolsas.
- **Noticias y eventos:** titulares, calendario económico (FOMC, empleo), eventos corporativos
  (fechas de resultados, fechas ex-dividendo), puntuaciones de sentimiento.

### 2. Niveles de datos

**Nivel 1 — Cima del libro (top of book):** NBBO, última operación, volumen, OHLC diario.
Suficiente para la gestión de carteras, la información al cliente y la introducción de órdenes. El
menor coste y ancho de banda.

**Nivel 2 — Profundidad de mercado:** varios niveles de precio con tamaño agregado (los 5-20
niveles superiores de cada lado). Revela la liquidez más allá del NBBO. Esencial para la
negociación activa, la evaluación del impacto de mercado y la ejecución algorítmica (TWAP, VWAP).
Mayor coste y ancho de banda.

**Nivel 3 — Libro de órdenes completo:** detalle de órdenes individuales (precio, tamaño,
identificador de orden) que permite reconstruir por completo el libro y seguir el ciclo de vida de
las órdenes. Lo proporcionan los flujos directos (Nasdaq ITCH, NYSE Arca). Necesario para la
creación de mercado, el HFT y la modelización de la posición en la cola. El mayor coste: cientos de
miles de mensajes por segundo y por bolsa.

| Caso de uso | Nivel | Justificación |
|---|---|---|
| Gestión de carteras / informes | Nivel 1 | El NBBO y la última operación bastan para la valoración |
| Mesa de negociación activa de renta variable | Nivel 2 | Los operadores evalúan la profundidad antes de las órdenes grandes |
| Ejecución algorítmica | Nivel 2 | Los algoritmos adaptan el ritmo según la liquidez disponible |
| Creación de mercado / HFT | Nivel 3 | Requiere modelizar la posición en la cola y el flujo de órdenes |
| Aplicación para clientes (diferida) | Nivel 1 (diferido) | Solo visualización; un retardo de 15 minutos es aceptable |

### 3. Cinta consolidada frente a flujos directos

**Procesadores de información de valores (SIP):** CTA/CQS para los valores cotizados en la NYSE
(Tape A/B), UTP para los cotizados en Nasdaq (Tape C), OPRA para las opciones. Los SIP recopilan
los datos de todas las bolsas, calculan el NBBO y difunden un flujo consolidado. Conforme a la Reg
NMS, el NBBO del SIP es la referencia regulatoria para la mejor ejecución.

**Flujos directos de las bolsas:** flujos propietarios de bolsas concretas (NYSE Arca, Nasdaq
TotalView/ITCH, Cboe PITCH, IEX DEEP) que entregan datos orden por orden con menor latencia que el
SIP. Una firma debe suscribirse a varios flujos y calcular el NBBO internamente. Cada bolsa utiliza
protocolos distintos, lo que exige analizadores (parsers) específicos por bolsa.

| Dimensión | SIP (consolidado) | Flujos directos |
|---|---|---|
| Latencia | Mayor (~10-50 microsegundos de procesamiento del SIP) | Menor (evita el SIP) |
| NBBO | Se proporciona directamente | Debe calcularse a partir de varios flujos |
| Profundidad de datos | Nivel 1 (NBBO + última operación) | Nivel 2/3 (profundidad completa, orden por orden) |
| Coste | Menor y predecible | Mayor; escala con el número de bolsas |
| Normalización | Ya normalizada de antemano | Requiere analizadores por bolsa |
| Consumidor típico | Gestión de activos, asesoramiento, minorista | Negociación por cuenta propia, creación de mercado, HFT |

### 4. Proveedores de datos de mercado

Las cifras de coste de toda esta skill reflejan los precios de tarifa de 2024-2025; verifica los precios vigentes con los proveedores antes de elaborar un presupuesto.

**Bloomberg:** Terminal ($20K-$25K/usuario/año), B-PIPE (flujo en tiempo real para empresas), Data
License (datos de cierre y de referencia en bloque), BEAP (API en la nube).

**Refinitiv (LSEG):** Eikon (escritorio, más barato que Bloomberg, fuerte en divisas y renta fija),
Elektron/LSEG Real-Time (flujo para empresas), DataScope (datos de cierre en bloque), Tick History
(ticks históricos).

**ICE Data Services:** flujos consolidados, precios evaluados de renta fija (muy usados para el NAV
y el reporte regulatorio), ICE Benchmark Administration.

**FactSet:** orientado a la investigación, entrega flexible mediante API, precios competitivos para
la gestión de activos más pequeña, sólida integración con Excel y con la gestión de carteras.

**S&P Capital IQ / Market Intelligence:** fundamentales exhaustivos, calificaciones crediticias,
presentaciones de empresas. **Morningstar:** datos de fondos y ETF, calificaciones, Morningstar
Direct para investigación.

**Fuentes gratuitas/abiertas:** los sitios web de las bolsas y los portales financieros ofrecen
cotizaciones diferidas (15 minutos). Útiles para visualización no sensible al tiempo, pero con
fiabilidad y cobertura limitadas.

**Criterios de selección de proveedor:** cobertura de clases de activo, latencia, fiabilidad y SLA
de disponibilidad, calidad de la API, coste total de licencias (incluidas las tasas de las bolsas),
profundidad de datos históricos, soporte y tratamiento de la calidad de los datos.

### 5. Licencias y derechos de uso de datos de mercado

**Categorías de licencia:** no profesional (minorista, uso personal, tasas más bajas) frente a
profesional (uso empresarial, sensiblemente más caro). Visualización (personas mirando una pantalla)
frente a no visualización (sistemas automatizados: algoritmos, motores de riesgo, valoración; las
tasas se basan en el tipo de aplicación, no por usuario). Datos derivados (transformados
sustancialmente; la redistribución puede permitirse si los datos originales no pueden
reconstruirse por ingeniería inversa; las políticas varían según la bolsa).

**Modelos de licencia:** por usuario y por dispositivo (se exige el recuento mensual exacto), para
toda la empresa (tarifa plana que cubre una entidad definida), por uso en aplicaciones de no
visualización (tasas por categoría de aplicación: negociación, riesgo, valoración).

**Obligaciones de reporte:** recuentos de suscriptores mensuales o trimestrales remitidos a cada
bolsa o a través del proveedor de datos. El subregistro da lugar a facturación retroactiva,
penalizaciones y rescisión del contrato.

**Redistribución:** los datos brutos de las bolsas exigen acuerdos explícitos de redistribución y
tasas adicionales para la visualización destinada a clientes. Normalmente los proveedores gestionan
la redistribución de los datos consumidos a través de sus plataformas.

**Gestión de costes:** audita el uso periódicamente para eliminar suscripciones infrautilizadas.
Usa datos diferidos cuando no sea necesario el tiempo real. Haz seguimiento del uso en aplicaciones
de no visualización: muchas firmas solo descubren obligaciones no declaradas de este tipo durante
las auditorías de las bolsas.

### 6. Arquitectura de distribución de datos de mercado

**Planta de cotizaciones (ticker plant):** capa central de ingesta y normalización. Analiza los
protocolos de las bolsas (ITCH, PITCH, FIX), normaliza a un esquema unificado, mapea la simbología,
almacena en caché los últimos valores, aplica conflación y monitoriza la salud de los flujos.

**Patrones de distribución (fan-out):** publicación-suscripción por temas (patrón dominante;
middleware: Solace, TIBCO, 29West, Kafka para necesidades de menor latencia), petición-respuesta
(REST para consultas bajo demanda), multidifusión (distribución a nivel de red para entornos
co-ubicados de latencia ultrabaja).

**Conflación:** limita la tasa de actualizaciones para los consumidores más lentos. Basada en el
tiempo (entregar el último valor cada N ms), basada en cambios (suprimir duplicados), basada en
prioridades (no conflacionar nunca las operaciones; conflacionar las cotizaciones para los
consumidores más lentos).

**API:** REST para datos históricos y de referencia, WebSocket para streaming en tiempo real a
aplicaciones web y móviles, API binarias propietarias para consumidores de latencia ultrabaja.

**Servicios en la nube:** AWS Data Exchange, Google Cloud Marketplace, Azure Data Share. Añaden
latencia de red (no aptos para negociación sensible a la latencia), pero adecuados para analítica,
gestión de carteras y aplicaciones orientadas al cliente.

### 7. Datos de mercado históricos

**Bases de datos de cierre (EOD):** OHLCV diario. Suficiente para la analítica de carteras y el
backtesting de horizonte largo. **Datos a nivel de tick:** cada operación y cotización con marcas
temporales de microsegundos. Necesarios para el backtesting intradía y la investigación de
microestructura. Un solo día de ticks de renta variable estadounidense puede superar los 10-20 TB.
Proveedores: Refinitiv Tick History, NYSE TAQ, LOBSTER.

**Precios ajustados frente a no ajustados:** no ajustados para el análisis a nivel de operación y
los registros regulatorios. Ajustados por splits y totalmente ajustados (splits + dividendos) para
los cálculos de rentabilidad.

**Sesgo de supervivencia:** las bases de datos que solo incluyen valores todavía cotizados inflan
la rentabilidad del backtest. Para una investigación sin sesgo se necesitan bases de datos
punto-en-el-tiempo (que muestran el universo tal como existía históricamente). Los **datos
punto-en-el-tiempo** también se aplican a los fundamentales: los informes de resultados iniciales
pueden ser reformulados, y usar datos reformulados introduce sesgo de anticipación (look-ahead
bias).

### 8. Calidad de los datos de mercado

**Detección de datos obsoletos:** marcar las cotizaciones no actualizadas dentro de los plazos
previstos durante el horario de mercado. Excluir los datos obsoletos de las decisiones de
negociación y de valoración.

**Detección de huecos:** a nivel de flujo (huecos en los números de secuencia de ITCH/PITCH) y a
nivel de aplicación (frecuencia de datos esperada frente a la real).

**Filtrado de ticks erróneos:** procesar los mensajes de anulación de operaciones (trade bust) de
las bolsas. Filtrar las impresiones atípicas (precios muy alejados del NBBO, ajustados por
diferencial y volatilidad). Distinguir las operaciones inusuales legítimas (bloques, subastas,
fuera de horario) de los errores.

**Monitorización y alertas:** cuadros de mando de la salud de los flujos, seguimiento de la
latencia (de la bolsa a la recepción), monitorización del volumen frente a las líneas base, alertas
automáticas por desconexiones, picos de latencia, obsolescencia y huecos.

**Conmutación por error (failover):** arquitectura de flujo primario y secundario con conmutación
automática ante desconexión, latencia excesiva o incumplimiento de calidad. Los sistemas aguas
abajo deben soportar una degradación gradual (por ejemplo, perder la profundidad de Nivel 3 al
pasar del flujo directo al SIP).

| Métrica | Objetivo |
|---|---|
| Disponibilidad del flujo (horario de mercado) | > 99,95% |
| Latencia mediana | < 1 ms (directo), < 50 ms (SIP) |
| Latencia del percentil 99 | < 10 ms (directo), < 100 ms (SIP) |
| Tasa de obsolescencia | < 0,1% de los instrumentos |
| Tasa de huecos | < 0,01% de los mensajes esperados |

## Ejemplos resueltos

Tres escenarios resueltos (selección de proveedor y licencias para un RIA de tamaño medio, arquitectura con SIP más flujos directos para una plataforma de negociación electrónica, y remediación de derechos de uso y auditoría de bolsas con tablas de exposición de costes) están en `references/examples.md`. Carga ese archivo cuando diseñes una infraestructura de datos de mercado concreta, compares costes de proveedores o resuelvas un problema de cumplimiento de derechos de uso.

## Errores frecuentes

1. **Confundir el NBBO del SIP con los mejores precios de los flujos directos.** El NBBO del SIP
   es la referencia regulatoria de la Reg NMS. El NBBO que una firma calcula internamente a partir
   de los flujos directos puede diferir por la latencia. A efectos del cumplimiento de la mejor
   ejecución, el NBBO del SIP es el autoritativo.

2. **Subdeclarar los suscriptores de las bolsas.** Estimar en lugar de contar los usuarios
   profesionales y las aplicaciones de no visualización arriesga una facturación retroactiva
   importante durante las auditorías de las bolsas.

3. **Ignorar las tasas por uso en aplicaciones de no visualización.** Cualquier sistema que consuma
   datos de bolsa con fines automatizados (algoritmos, riesgo, valoración) suele requerir una
   licencia específica de no visualización.

4. **Tratar los datos diferidos como gratuitos.** Los costes de entrega del proveedor y las tasas de
   usuario profesional para datos diferidos a través de determinadas plataformas siguen aplicándose.
   Verifica las condiciones para cada caso de uso.

5. **Suscribirse en exceso a datos de mercado.** Las firmas acumulan suscripciones infrautilizadas
   con el tiempo. Las auditorías periódicas de uso permiten identificar ahorros de coste
   significativos.

6. **Descuidar la monitorización de la calidad de los datos.** Consumir datos sin monitorizar
   obsolescencia, huecos y ticks erróneos expone a la firma a fallos silenciosos. Un VaR calculado
   con precios obsoletos es peligrosamente engañoso.

7. **No planificar los picos de caudal de datos.** Los volúmenes se disparan durante los eventos de
   mercado. Dimensiona la infraestructura para 2-3 veces el volumen punta habitual a fin de evitar
   fallos cuando los datos son más importantes.

8. **Ignorar el sesgo de supervivencia en los datos históricos.** Usa bases de datos
   punto-en-el-tiempo y libres de sesgo de supervivencia para la investigación de estrategias, y
   así evitar rentabilidades de backtest infladas.

9. **Distribuir datos brutos de las bolsas sin licencias de redistribución.** Las cotizaciones en
   tiempo real orientadas a clientes exigen acuerdos explícitos de redistribución. Los
   incumplimientos arriesgan la rescisión de la licencia y responsabilidad legal.

## Referencias cruzadas

- **datos de referencia** (`reference-data`) (plugin data-integration del catálogo original, no incluida en esta biblioteca): el maestro de valores y la simbología sustentan la infraestructura de datos de mercado; los sistemas de datos de mercado se apoyan en los datos de referencia para el mapeo de símbolos y el tratamiento de acciones corporativas.
- **conectividad con los mercados** (`exchange-connectivity`, skill incluida en esta biblioteca; originalmente en el plugin trading-operations): conexiones físicas y lógicas con las bolsas por las que viajan los flujos de datos de mercado; cubre la co-ubicación y el tratamiento de protocolos.
- **ejecución de operaciones** (`trade-execution`, skill incluida en esta biblioteca; originalmente en el plugin trading-operations): los encaminadores inteligentes de órdenes y los algoritmos de ejecución consumen datos de mercado de Nivel 2/3 para las decisiones de encaminamiento y el ritmo de ejecución.
- **sistemas de gestión de carteras (PMS)** (`portfolio-management-systems`) (plugin advisory-practice del catálogo original, no incluida en esta biblioteca): las plataformas PMS consumen datos de mercado para la valoración de posiciones, la monitorización de desviaciones y los disparadores de reequilibrio.
- **métricas de rendimiento ajustado al riesgo** (`performance-metrics`, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): los flujos de precios de cierre proporcionan los precios de cierre para los cálculos diarios de rentabilidad; la calidad de los datos afecta directamente a las métricas calculadas.
- **modelización de la volatilidad** (`volatility-modeling`, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): la volatilidad implícita se deriva de los datos de opciones de OPRA; los modelos GARCH/EWMA se calibran con series históricas de precios procedentes de la infraestructura de datos de mercado.
- **renta variable** (`equities`, skill incluida en esta biblioteca; originalmente en el plugin wealth-management): estructura e instrumentos del mercado de renta variable; esta skill cubre la infraestructura de datos que entrega la información del mercado de renta variable a los sistemas consumidores.

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
