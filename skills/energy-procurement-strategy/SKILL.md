---
name: energy-procurement-strategy
description: "Compra electricidad y gas natural para instalaciones comerciales e industriales: optimización de tarifas y término de potencia, mitigación del cargo por demanda, RFP a comercializadoras, coberturas fija, indexada y block-and-index, evaluación de PPA y REC, y reporte de sostenibilidad. Úsala con 'negocia el contrato de luz', 'baja el término de potencia', 'evalúa esta PPA', 'prepara el RFP energético' o 'cuadra el presupuesto de energía'."
category: energia
tags: ["energia", "compra-de-energia", "tarifas-electricas", "termino-de-potencia", "ppa", "recs", "presupuesto", "riesgo-de-mercado"]
---

# Compra y estrategia energética para industria

## Cuándo usar

- Hay que lanzar un RFP de electricidad o gas para varias instalaciones.
- Toca analizar la tarifa, el término de potencia o el término de energía.
- Piden evaluar baterías, desplazamiento de carga o respuesta a la demanda.
- Aparece una oferta de PPA (físico o virtual) o de RECs y hay que decidir.
- Se construye el presupuesto energético anual o el plan de coberturas.
- Estalla un episodio de volatilidad: ola de frío, ola de calor o cambio regulatorio.

Si el encargo es diseño de instalación o autoconsumo, ve a energia-solar-fotovoltaica y electricidad-instalaciones; si es almacenamiento, a baterias-y-bms.

## Anatomía de la factura y perfil de carga

Cada componente se analiza por separado. Agruparlo todo en un «precio» oculta dónde está el ahorro real.

| Componente | Cómo se factura | Peso típico y cifras |
|---|---|---|
| Energía | Por kWh; fija, por tramos horarios (TOU) o precio horario (RTP) | 40-55 % del total en clientes industriales; es lo único competitivo en mercado libre |
| Demanda | Por kW pico del mes, medido en intervalos de 15 minutos | 8-25 $/kW; 20-40 % de la factura con carga variable; un mal intervalo de 15 minutos suma 5.000-15.000 $ |
| Capacidad | Reparto del coste de capacidad del sistema según tu PLC | En PJM, ISO-NE y NYISO; el PLC se mide en las 1-5 horas de pico coincidente del año anterior; bajar carga ahí recorta el cargo 15-30 % |
| Transporte y distribución (T&D) | Cargos regulados por transporte y por distribución | No evitables: aunque tengas generación en sitio, pagas distribución por estar conectado |
| Recargos y riders | Cumplimiento renovable, desmantelamiento nuclear, transición, programas obligatorios | Un expediente tarifario puede añadir 0,005-0,015 $/kWh; hay que seguir los procedimientos abiertos en el regulador estatal |

La forma de la carga decide qué producto comprar y dónde está el ahorro:

- **Carga base frente a variable**: la base corre 24/7 (refrigeración de proceso, salas de servidores, fabricación continua); la variable sigue producción, ocupación y clima (HVAC).
- **Factor de carga** = kWh totales / (kW pico × horas del periodo). Por encima de 0,75 la compra es fácil y el cargo por demanda pesa poco; por debajo de 0,50 la factura la dominan el pico y la demanda, y ahí está el mejor retorno.
- Un factor de 0,85 pide bloques las 24 horas; un factor de 0,45 pide productos con forma horaria que sigan el patrón punta/valle.
- **Reparto por sistema** en manufactura: HVAC 25-35 %, motores y variadores 30-45 %, aire comprimido 10-15 %, iluminación 5-10 %, calor de proceso 5-15 %.
- El sistema que más energía consume no siempre es el que fija el pico: el aire comprimido suele tener la peor relación pico/media por el funcionamiento en vacío y los ciclos.

## Estructuras de compra y riesgo

| Estructura | Qué pagas | Cuándo encaja |
|---|---|---|
| Precio fijo (suministro completo) | $/kWh bloqueado 12-36 meses, con prima sobre la curva forward del 5-12 % | Cuando la certidumbre presupuestaria vale más que minimizar coste |
| Indexada | Precio mayorista más un margen del proveedor de 0,002-0,006 $/kWh | Cultura que tolera variación; exige gestión activa del riesgo |
| Block-and-index | Bloques fijos para la carga base (60-80 %) y el resto a indexado | Equilibrio entre coste y certidumbre |
| Compra por tramos | Tranches repartidos 12-24 meses | Técnica de gestión de riesgo más eficaz para la mayoría de compradores |

Detalles que deciden el resultado:

- La indexada da el coste medio más bajo a largo plazo y toda la exposición a picos. En ERCOT durante la tormenta Uri (febrero de 2021) el mayorista llegó a 9.000 $/MWh: una instalación de 5 MW indexada superó 1,5 M$ en una semana.
- Los bloques deben copiar la forma de la carga: si la planta tiene 3 MW base 24/7 y 2 MW variables en horario de producción, compra 3 MW continuos y 2 MW solo en punta.
- Ejemplo de escalonado para el año de contrato 2027: 25 % en el primer trimestre de 2025, 25 % en el tercero de 2025, 25 % en el primero de 2026 y el 25 % restante en el tercero de 2026. Elimina la pregunta «¿compramos en el techo?».

## RFP a comercializadoras

1. Envía el RFP a 5-8 comercializadoras cualificadas.
2. Adjunta 36 meses de datos de intervalo, factor de carga, direcciones, números de cuenta y fechas de vencimiento de los contratos actuales.
3. Añade requisitos de sostenibilidad (RECs, objetivos libres de carbono) si existen.
4. Evalúa por coste total de energía, no por $/MWh: capacidad, transporte, servicios auxiliares y prima de riesgo.
5. Comprueba la calidad crediticia del proveedor (S&P, Moody's): una quiebra a mitad de contrato te devuelve a la tarifa regulada.
6. Valora flexibilidad contractual: cambio de uso, terminación anticipada, y servicios añadidos (gestión de respuesta a la demanda, reporte, inteligencia de mercado).

Cuanto más completos sean los datos de carga, menos margen de incertidumbre mete el proveedor en su oferta.

## Cargo por demanda: cómo bajarlo

1. Descarga los datos de intervalo de 15 minutos y localiza los 10 picos mayores del mes.
2. En la mayoría de plantas, 6-8 de esos 10 picos comparten causa: arranques simultáneos de chillers, compresores y líneas entre las 6:00 y las 9:00.
3. **Desplazar carga**: mover procesos por lotes, carga de vehículos, acumulación térmica o calentamiento de agua a horas valle. 500 kW desplazados ahorran 5.000-12.500 $/mes solo en demanda, más la diferencia de energía.
4. **Recortar pico con baterías**: un sistema de 500 kW / 2 MWh cuesta 800.000-1.200.000 $ instalado. Con demanda a 15 $/kW, recortar 500 kW ahorra 7.500 $/mes (90.000 $/año) y da un retorno simple de 9-13 años; apilando arbitraje horario, reducción del tag de capacidad y pagos de respuesta a la demanda baja a 5-7 años.
5. **Respuesta a la demanda**: los programas de utility e ISO pagan por reducir carga. Un MW de capacidad de reducción genera 15.000-80.000 $/año según mercado y número de eventos.
6. **Cláusulas de arrastre (ratchet)**: la demanda facturable no puede bajar del 60-80 % del pico mayor de los últimos 11 meses. Un pico accidental de 6 MW con 4 MW normales te fija entre 3,6 y 4,8 MW durante un año. Revísala antes de cualquier modificación de planta.

## Renovables: PPA físico, VPPA, RECs y generación en sitio

- **PPA físico**: contrato con el generador a precio fijo en $/MWh durante 10-25 años. Recibes energía y RECs, pero asumes riesgo de base (nodo del generador frente a tu zona), de recorte y de forma (el sol produce cuando no consumes).
- **PPA virtual o financiero (VPPA)**: contrato por diferencias con un precio de ejercicio pactado (por ejemplo 35 $/MWh). Si el mercado está a 45 $/MWh, el generador te paga 10; si está a 25, le pagas 10. Recibes los RECs y no cambias tu suministro físico. Es un instrumento financiero: suele requerir aprobación de tesorería, contrato ISDA y contabilidad a valor razonable.
- **RECs**: 1 REC = 1 MWh de atributos renovables. Sin empaquetar cuestan 1-5 $/MWh (viento nacional), 5-15 $/MWh (solar) y 20-60 $/MWh en mercados regionales concretos. Cumplen la contabilidad de mercado, pero no demuestran adicionalidad y el GHG Protocol los mira cada vez con más lupa.
- **Generación en sitio**: solar en cubierta o suelo y cogeneración. El precio de PPA solar en sitio ronda 0,04-0,08 $/kWh según ubicación, tamaño y elegibilidad fiscal. Reduce exposición a T&D y puede bajar el tag de capacidad, pero añade riesgo de compensación por balance neto, costes de interconexión y complicaciones de arrendamiento. Compárala con la opción fuera de sitio por valor económico total, no solo por coste de energía.

## Mercados: regulados, desregulados y precio nodal

- **Mercados regulados**: una utility integra generación, transporte y distribución; las tarifas las fija la comisión estatal. No eliges comercializadora: solo puedes cambiar de tarifa, gestionar demanda y generar en sitio. Cerca del 35 % de la carga comercial de EE. UU. está en mercado regulado.
- **Mercados desregulados**: la generación compite y puedes comprar a comercializadoras, al mayorista o a través de brókeres y agregadores. Los operadores del sistema marcan las reglas: PJM, ERCOT, CAISO, NYISO, ISO-NE, MISO y SPP tienen mercados, capacidad y mecanismos de precio distintos.
- **Precio marginal local (LMP)** = componente de energía + congestión + pérdidas. En zonas congestionadas la entrega puede encarecerse 5-30 $/MWh, y esa congestión es justo la que define el riesgo de base de un VPPA.

## Presupuesto, cobertura, riesgo y sostenibilidad

- La compra por tramos es la cobertura principal. Se complementa con swaps, opciones y opciones sobre heat rate para exposiciones concretas.
- Una opción de venta (put) sobre electricidad mayorista con strike de 50 $/MWh cuesta 2-5 $/MWh de prima y evita el riesgo catastrófico por encima de 200 $/MWh.
- El equilibrio real: fijo da certidumbre con prima; indexado da coste medio menor con más varianza. La mayoría de compradores sofisticados acaba entre 60-80 % cubierto y 20-40 % indexado, según perfil financiero, tolerancia de tesorería y si la energía es insumo material o gasto general.
- **Riesgo climático**: los grados día de calefacción y refrigeración mueven el consumo. Un invierno un 15 % más frío puede disparar el gas 25-40 % sobre presupuesto. La mayoría lo cubre con reserva presupuestaria, no con derivados.
- **Riesgo regulatorio**: expedientes tarifarios, reformas de capacidad (el mercado de capacidad de PJM se ha reestructurado tres veces desde 2015), precio al carbono y cambios en balance neto pueden dar la vuelta a la estrategia a mitad de contrato.

**Sostenibilidad: Scope 2, RE100, CDP y SBTi**

- El GHG Protocol exige doble reporte de Scope 2: de ubicación (factor medio de la red, eGRID en EE. UU.) y de mercado (refleja tus compras de RECs o PPAs). Quien busca RE100 o validación SBTi trabaja el de mercado.
- **RE100** exige reporte anual de progreso y acepta PPA físicos, VPPA con RECs, tarifas verdes de utility, RECs sin empaquetar (con criterios de adicionalidad cada vez más estrictos) y generación en sitio.
- **CDP** puntúa la divulgación climática y se alimenta directamente de tus datos de energía (sección C8). **SBTi** valida que los objetivos de reducción encajen con el Acuerdo de París: firmar suministro fósil a 10 años puede chocar con la trayectoria aprobada.

## Señales de escalado y seguimiento

| Disparador | Acción | Plazo |
|---|---|---|
| Precio mayorista por encima del doble del presupuesto 5 días seguidos | Avisar a finanzas, revisar cobertura, considerar compra fija de emergencia | 24 horas |
| Rebaja de rating del proveedor por debajo de grado de inversión | Revisar terminación y buscar alternativas | 48 horas |
| Expediente tarifario con subida propuesta superior al 10 % | Abogado regulatorio y evaluar personación | 1 semana |
| Pico por encima del umbral de arrastre más del 15 % | Investigar causa con operaciones y modelar el impacto | 24 horas |
| El desarrollador entrega más de un 10 % menos REC del comprometido | Notificar incumplimiento y buscar RECs de sustitución | 5 días hábiles |
| El PLC sube más del 20 % interanual | Analizar horas de pico coincidente y plan de respuesta | 2 semanas |
| Amenaza regulatoria a la exigibilidad del contrato | Asesoría legal y cláusulas de fuerza mayor | 48 horas |
| Emergencia de red o cortes rotatorios | Activar reducción de emergencia y documentar para el seguro | Inmediato |

Indicadores mensuales (revisión trimestral con finanzas y sostenibilidad):

| Indicador | Objetivo | Señal roja |
|---|---|---|
| Coste medio ponderado frente a presupuesto | ±5 % | Más de 10 % de desvío |
| Coste de compra frente a la curva forward del momento de ejecución | Dentro del 3 % | Prima superior al 8 % |
| Demanda sobre factura total | Menos del 25 % en manufactura | Más del 35 % |
| Pico anual normalizado por clima | Plano o bajando | Subida superior al 10 % |
| Renovables en Scope 2 de mercado | En ruta al objetivo RE100 | Más de 15 % de retraso |
| Renovación de contrato firmada | 90 días antes del vencimiento | Menos de 30 días |
| Tendencia del tag de capacidad (PLC) | Plana o bajando | Subida superior al 15 % interanual |
| Precisión del pronóstico | ±7 % | Fallo superior al 12 % |

## Errores típicos

- Comparar ofertas por $/MWh e ignorar capacidad, transporte y servicios auxiliares.
- Cerrar todo el volumen en una sola fecha y concentrar el riesgo de mercado.
- Ir sin cobertura al invierno en un mercado con riesgo de cola.
- Ignorar la cláusula de arrastre y pagar un pico accidental durante once meses.
- Dar por hecho que el contrato fijo cubre T&D y recargos: no los cubre.
- Firmar una PPA de 20 años con precios de ejercicio por encima de la curva.
- No pedir al desarrollador datos históricos de base entre su nodo y tu zona.
- Contar los RECs sin empaquetar como adicionalidad sin revisar el criterio vigente.
- Elegir baterías solo por demanda, sin apilar arbitraje horario y capacidad.
- Ignorar la calidad crediticia del proveedor y acabar en tarifa regulada.
- Medir la respuesta a la demanda con una línea base que el propio autoconsumo reduce.
- Dejar el expediente tarifario fuera del calendario hasta que llega la subida.

## Checklist antes de entregar

1. ¿Están separados energía, demanda, capacidad, T&D y recargos en el análisis?
2. ¿Se partió del perfil de intervalo de 15 minutos y del factor de carga real?
3. ¿Se identificaron los 10 picos del mes y su causa común?
4. ¿Se comprobó la cláusula de arrastre antes de proponer cambios en planta?
5. ¿El RFP incluye 36 meses de datos, factor de carga, cuentas y vencimientos?
6. ¿Se evaluó por coste total y no solo por precio de energía?
7. ¿Se revisó el rating del proveedor y la flexibilidad contractual?
8. ¿La estrategia mezcla tramos y no concentra la compra en una fecha?
9. ¿La cobertura propuesta respeta los límites aprobados por dirección?
10. ¿El peor caso modelado es tolerable para tesorería y está cifrado?
11. ¿Se mapeó cada decisión a un objetivo de Scope 2, RE100 o SBTi?
12. ¿Hay calendario de renovaciones, expedientes tarifarios y revisión de indicadores?

## Continuar el trabajo

- energia-solar-fotovoltaica: para dimensionar autoconsumo y generación en sitio.
- electricidad-instalaciones: cuando el ahorro dependa de la instalación y no del contrato.
- baterias-y-bms: si la propuesta se apoya en almacenamiento para recortar picos.
- negocio-manufactura: para traducir la estrategia al lenguaje de operaciones.
- estudios-factibilidad-inversiones: para el análisis financiero de la inversión propuesta.
- economia-negocios-erp: si hay que cuadrar el presupuesto y su facturación en el ERP.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `energy-procurement-strategy-1783632040830` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/energy-procurement/SKILL.md
