# Datos de mercado — Ejemplos resueltos

Las cifras de coste que figuran a continuación reflejan los precios de tarifa de 2024-2025; verifica los precios vigentes con los proveedores y las bolsas antes de elaborar un presupuesto.

## Contenido

1. [Ejemplo 1: Infraestructura de datos de mercado para un RIA de tamaño medio](#ejemplo-1-infraestructura-de-datos-de-mercado-para-un-ria-de-tamaño-medio)
2. [Ejemplo 2: Datos de mercado para una plataforma de negociación electrónica](#ejemplo-2-datos-de-mercado-para-una-plataforma-de-negociación-electrónica)
3. [Ejemplo 3: Gestión de derechos de uso y cumplimiento de licencias de bolsa](#ejemplo-3-gestión-de-derechos-de-uso-y-cumplimiento-de-licencias-de-bolsa)

### Ejemplo 1: Infraestructura de datos de mercado para un RIA de tamaño medio

**Escenario:** un RIA de 2.000 millones de dólares con 3.000 cuentas de clientes necesita:
cotizaciones en tiempo real para 15 gestores de cartera/operadores, datos diferidos para 40
asociados de atención al cliente, datos de cierre para la contabilidad de carteras y el rendimiento,
datos históricos para investigación y un portal de cliente con los valores de mercado actuales.

**Evaluación del nivel de datos:** el Nivel 1 es suficiente. La firma cursa órdenes de clientes, no
crea mercado ni hace HFT. Esto reduce notablemente el coste y la complejidad de la infraestructura.

**Evaluación de proveedores:**

| Opción | Coste anual estimado | Compromiso clave |
|---|---|---|
| Bloomberg (15 terminales + Data License) | $375K-$425K | Analítica profunda, pero modelo caro por terminal |
| Refinitiv Eikon (15 puestos) + DataScope | $200K-$275K | Menor coste, pero comunidad de usuarios más pequeña |
| FactSet (15 puestos) + paquete de cierre | $150K-$225K | Precios flexibles, API sólida, menos profundidad de negociación en tiempo real |

FactSet ofrece el mejor equilibrio para esta firma: cotizaciones en tiempo real y filtrado para los
gestores de cartera, datos históricos y herramientas de factores para investigación, y acceso por
API para los sistemas internos.

**Estrategia de datos del portal de cliente:** la redistribución en tiempo real añadiría
$100K-$200K al año en tasas de bolsa por 3.000 usuarios no profesionales. La firma opta por datos
diferidos 15 minutos, con lo que elimina las tasas de redistribución y etiqueta claramente los
precios como diferidos.

**Licencias de bolsa:** 15 usuarios profesionales para Nivel 1 en tiempo real. 40 asociados con
datos diferidos (sin licencia de bolsa). Portal de cliente con datos diferidos (sin tasas de
redistribución). Un administrador gestiona el reporte mensual de suscriptores a través del
proveedor.

**Análisis:** coste total de aproximadamente $175K-$250K frente a más de $400K con un enfoque
centrado en Bloomberg. La arquitectura separa el tiempo real (profesionales con licencia) de lo
diferido (todos los demás), lo que minimiza la complejidad de licencias. Las revisiones anuales de
proveedores y las auditorías de uso garantizan el cumplimiento.

### Ejemplo 2: Datos de mercado para una plataforma de negociación electrónica

**Escenario:** un broker-dealer que construye una plataforma institucional de renta variable con
visualización de datos de mercado en tiempo real, encaminamiento inteligente de órdenes, algoritmos
de ejecución (TWAP, VWAP) y TCA posterior a la operación. Debe equilibrar latencia, completitud,
coste y cumplimiento de la Reg NMS.

**La firma necesita tanto el SIP como flujos directos:** el SIP proporciona el NBBO autoritativo
para el cumplimiento de la mejor ejecución. Los flujos directos de las principales bolsas
proporcionan la profundidad por bolsa que requieren el encaminamiento inteligente de órdenes y los
algoritmos.

**Selección de flujos:** flujos directos de NYSE Arca, Nasdaq TotalView (ITCH), NYSE (Pillar),
Cboe BZX/EDGX (PITCH) e IEX DEEP, que cubren la mayor parte del volumen. Las bolsas de menor
volumen se añaden más adelante si el análisis de encaminamiento indica liquidez desaprovechada.

**Diseño de la planta de cotizaciones:** (1) manejadores de flujo por bolsa con redes con bypass
del kernel, (2) calculador de NBBO que compara el NBBO interno con el del SIP para validarlo,
(3) constructor de libros que mantiene los libros de órdenes por bolsa y consolidado, (4) capa de
publicación pub-sub con flujos a tasa completa para los algoritmos y flujos conflacionados para las
pantallas de cliente, (5) captura histórica para TCA, registros regulatorios e investigación de
estrategias.

**Licencias de redistribución:** mostrar datos en tiempo real a clientes institucionales exige
acuerdos de redistribución con cada bolsa, reporte mensual de usuarios profesionales y tasas por
usuario, o bien un precio empresarial de redistribución si resulta económico.

**Análisis:** el coste total de datos de mercado es sustancial: flujos directos ($300K-$500K al
año), SIP ($50K-$100K al año), construcción de la planta de cotizaciones ($200K-$400K iniciales),
tasas de redistribución ($100K-$500K al año). Los datos de mercado son uno de los mayores costes
operativos de una plataforma electrónica. Presupuesta los incrementos anuales de las tasas de
bolsa.

### Ejemplo 3: Gestión de derechos de uso y cumplimiento de licencias de bolsa

**Escenario:** un fondo de cobertura multiestrategia de 200 empleados (Nueva York, Londres, Hong
Kong) recibe una notificación de auditoría de la NYSE. Los recuentos de suscriptores se han
estimado en lugar de registrarse, y el fondo no tiene claro si el uso de los precios de la NYSE por
parte de su sistema de riesgo constituye un uso de no visualización.

**Inventario de consumo de datos:** el fondo cataloga todos los consumidores de datos de la NYSE:
(1) usuarios de visualización: cada terminal de Bloomberg, escritorio Eikon y cuadro de mando
interno que muestra datos de la NYSE en tiempo real. Resultado: 120 usuarios profesionales de
visualización encontrados frente a los 95 declarados anteriormente. (2) aplicaciones de no
visualización: negociación algorítmica, riesgo (VaR/griegas), valoración de carteras, OMS, motores
de precios. Resultado: 8 aplicaciones de no visualización no declaradas identificadas.
(3) datos derivados: un fichero diario de posiciones con precios de cierre de la NYSE enviado al
prime broker requiere revisión conforme a la política de datos derivados de la NYSE.

**Remediación:** presentar informes de suscriptores rectificados (cabe esperar facturación
retroactiva). Registrar las aplicaciones de no visualización por categoría (A: negociación,
B: interno no de negociación, C: derivados/redistribución). Desplegar una plataforma de gestión de
derechos de uso (Bloomberg SSEOMS, Refinitiv DACS o herramientas específicas como TRG Screen).
Establecer políticas de alta y baja de accesos. Automatizar la generación y la conciliación
mensuales del recuento de suscriptores.

**Exposición financiera:**

| Carencia | Facturación retroactiva estimada |
|---|---|
| Subdeclaración de visualización (25 usuarios x 12 meses) | $75K-$150K |
| Aplicaciones de no visualización (8, algunas de categoría A) | $200K-$500K |
| Posible redistribución (1 flujo en revisión) | $0-$100K |
| **Exposición total** | **$275K-$750K** |

**Análisis:** el coste de la remediación ($100K-$200K por el sistema de derechos de uso más la
administración continua) es modesto frente a la exposición de una auditoría. La gestión de los
derechos de uso de datos de mercado debe ser una función formal de cumplimiento. Realiza auditorías
internas anualmente, antes de que las bolsas auditen externamente.
