---
name: sistemas-fuera-de-red
description: "Diseña, dimensiona y mantiene instalaciones aisladas de la red: auditoría de cargas con picos de arranque, energía diaria, días de autonomía, banco de baterías, campo fotovoltaico, inversor-cargador, grupo electrógeno de apoyo, estacionalidad, gestión de energía y mantenimiento en sitio remoto, con casos de vivienda, cabaña, granja, bombeo, repetidores, señalización, obras y embarcaciones. Úsala cuando pidas 'quiero una casa sin red eléctrica', 'cuántos paneles y baterías necesito para una cabaña', 'dimensiona un bombeo solar', 'cómo arranco el generador automáticamente' o 'por qué me quedo sin luz los días nublados'."
category: energia
tags: ["off-grid", "aislada", "autonomia", "generador", "bombeo-solar", "inversor-cargador", "dimensionado", "remoto"]
---

# Instalaciones aisladas de la red (off-grid)

## Cuándo usar
- Vivir o trabajar donde no llega la red: vivienda, cabaña, granja, obra, repetidor o embarcación.
- Dimensionar bombeo solar, señalización o alumbrado público autónomo.
- Añadir autonomía a una instalación que se queda corta en invierno o con varios días nublados.
- Decidir si conviene grupo electrógeno de apoyo, con qué prioridades y a qué coste por kWh.
- Revisar y mantener un sistema al que solo se puede ir una o dos veces al año.
- Si el problema es solo la generación, pasa a energia-solar-fotovoltaica; si es el banco, a baterias-y-bms; si es el cuadro o los cables, a electricidad-instalaciones.

## Auditoría de cargas
- Inventario por aparato: potencia (W), horas reales de uso al día y factor de uso; multiplica y suma.
- El factor de uso corrige lo que nadie confiesa: la nevera no consume su potencia nominal las 24 h, cicla.
- Separa cargas críticas (nevera, bombeo, comunicaciones, iluminación básica) de prescindibles (climatización, lavadora, microondas).
- Anota el arranque: motores, compresores y bombas consumen de 3 a 8 veces su potencia nominal durante décimas de segundo, y ese pico dimensiona el inversor, no la media.
- Mide con pinza o analizador si la instalación ya existe; estimar de memoria siempre queda corto.

| Carga de vivienda aislada | Potencia | h/día | Factor | Wh/día |
|---|---|---|---|---|
| Iluminación LED (10 puntos de 9 W) | 90 W | 5 | 1,0 | 450 |
| Nevera 12/24 V eficiente | 60 W | 24 | 0,35 | 504 |
| Bombeo de agua (motor 1,1 kW) | 1.100 W | 1 | 1,0 | 1.100 |
| Lavadora (media por ciclo) | 500 W | 0,8 | 1,0 | 400 |
| TV, portátil y cargadores | 200 W | 4 | 1,0 | 800 |
| Router y comunicaciones | 25 W | 24 | 1,0 | 600 |
| Microondas y pequeños | 900 W | 0,5 | 1,0 | 450 |
| **Total** | | | | **4.304 → 4,4 kWh/día** |

- Pico simultáneo del ejemplo: unos 2.800 W; arranque del motor de bombeo: 3,3-8,8 kW durante décimas de segundo.
- Ajusta por estación: en invierno la iluminación sube un 20-30 %, en verano mandan el bombeo y el riego. Dimensiona con el mes de mayor consumo, no con el de mayor producción.

## Dimensionado en pasos, con ejemplo
1. **Energía diaria de diseño** = consumo medido · 1,10-1,15 de margen → 4,4 · 1,10 = **4,9 kWh/día**.
2. **Días de autonomía**: 2-3 con generador de apoyo, 4-7 sin ninguna otra fuente. Toma 3 → 14,7 kWh que hay que poder entregar en la peor racha.
3. **Energía del banco**: E_banco = E_entregar / (DOD · k_temp · η_inversor · η_cableado) = 14,7 / (0,80 · 0,90 · 0,90 · 0,98) ≈ **23,1 kWh**.
4. **Tensión y capacidad del banco**: 48 V por encima de 2-3 kW de inversor, porque reduce corriente y sección → C = 23.100 / 51,2 ≈ **451 Ah**; con 2 ramas de 280 Ah en paralelo (560 Ah, 28,7 kWh) queda margen.
5. **Campo fotovoltaico**: P_FV = E_diaria / (HSP_mes_peor · PR) = 4.900 / (2,8 · 0,72) ≈ **2.430 Wp** → 5 módulos de 550 Wp = 2.750 Wp.
6. **Corriente de carga resultante**: I ≈ P_FV · 0,8 / U_banco = 2.750 · 0,8 / 57,6 ≈ 38 A, es decir 0,07C sobre 560 Ah: suave para el banco y dentro del regulador.
7. **Inversor**: continua ≥ 1,3 × pico sostenido (2.800 W) ≈ **3,6 kVA**; pico ≥ arranque mayor. Con arranque directo de la bomba (6 × 1,1 kW = 6,6 kW) necesitas 7-8 kVA de pico, o mejor un arrancador suave o variador que lo baje a 2-2,5 kW y te deje en un inversor de 4 kVA.
8. **Margen final**: añade un 20 % para ampliación, con módulos degradando en torno al 0,5 %/año y batería perdiendo hasta un 20 % en diez años.

- Fórmulas de bolsillo: E_util = U · C · DOD; C = E_util / (U · DOD); P_FV = E_diaria / (HSP · PR); días_autonomía = E_banco_útil / E_diaria.
- Comprueba que la corriente máxima de carga encaja con el regulador y la de descarga con la sección de cable y el BMS.

## Estacionalidad e invierno
- En latitudes medias, diciembre produce un 25-35 % de lo de junio: dimensiona con la HSP del mes peor y verifica el consumo de ese mes concreto.
- Semanas malas: 5-10 días nublados seguidos son normales en invierno. Cada día extra de autonomía se paga en batería; cada vatio extra se paga en paneles.
- Casi siempre sale más barato subir FV un 30-50 % que duplicar batería, siempre que el banco pueda absorber el excedente de los días buenos.
- El híbrido con generador deja de ser un compromiso y pasa a ser el diseño correcto cuando se da cualquiera de estas tres condiciones: necesitas más de 5-6 días de autonomía, el consumo invernal supera la producción del mes peor en más del 40-50 %, o el coste de la batería extra para cubrir la peor racha supera el del grupo con su combustible y mantenimiento a diez años.
- Con generador, baja la autonomía a 1-2 días y úsalo como respaldo: reduce coste, peso y espacio del banco.

## Inversor/cargador
| Parámetro | Cómo se elige | Trampa habitual |
|---|---|---|
| Potencia continua | ≥ 1,3 × pico sostenido, a la temperatura real del local | muchos equipos reducen potencia a partir de 40 °C |
| Potencia de pico | ≥ arranque mayor, 5-30 s | el pico aguanta segundos, no un motor que arranca en varias etapas |
| Cargador integrado | suma su corriente a la del FV sin superar el C-rate del banco | cargar a 0,5C porque el grupo puede, y acortar la vida |
| Prioridades de fuente | FV primero, batería después, generador o red al final | arrancar el grupo teniendo batería y sol |
| Consumo propio | 15-40 W en vacío; modo búsqueda reduce de noche | ignorarlo: 25 W son 0,6 kWh/día, un 14 % del consumo del ejemplo |

- Configura tensión y frecuencia de salida (230 V / 50 Hz), límite de descarga, corriente máxima de carga, umbral de arranque del generador y alarmas por SOC bajo.
- Rendimiento del conjunto 85-92 % en un inversor-cargador decente; el modo de búsqueda de carga evita malgastar en vacío, pero algunos equipos sensibles no lo toleran.
- Si el pico supera al inversor, primero intenta no coincidir cargas (bomba y lavadora a la vez), después arranque suave o variador, y solo entonces compra más inversor.

## Grupo electrógeno
- Dimensionado: potencia del grupo ≈ 1,5-2 × la potencia del cargador, o 2-3 × la carga pico si alimenta cargas directas. Un grupo sobredimensionado trabaja en vacío, se ensucia y gasta igual.
- Arranque automático y conmutación: el inversor-cargador ordena el arranque por SOC bajo (40-50 %), transfiere la carga, y lo para al alcanzar el umbral de carga previsto. Añade arranque manual de emergencia.
- Coste real: gasóleo a 1,3-1,6 €/l con consumos de 0,6-1,2 l/h en grupos de 5-10 kVA → **0,35-0,80 €/kWh** cargando batería a buena carga, más mantenimiento cada 200-250 h y aceite y filtros anuales.
- Frente a fotovoltaica más batería, cuyo coste nivelado en aislada suele caer entre 0,20 y 0,40 €/kWh, el grupo sale caro para uso diario y barato como respaldo esporádico.
- Es imprescindible cuando hay cargas críticas permanentes (repetidores, equipos médicos, bombeo de ganado), varios días nublados seguidos o un consumo invernal muy superior a la producción.
- Mantenimiento: aceite y filtro cada 200-250 h, filtro de aire más a menudo con polvo, batería de arranque vigilada y prueba de conmutación cada 3-6 meses.

## Gestión de energía
- Prioridades: nevera y comunicaciones siempre; después agua y alumbrado; climatización y lavadora solo con excedente. El sistema debe poder desconectar cargas no críticas por SOC.
- Umbrales de referencia en litio: aviso a 40 %, desconexión de no críticas a 30-35 %, arranque del generador a 25-30 % y corte total a 15-20 %. En plomo, sube todo un 20-25 %.
- Día nublado: reduce consumo un 20-30 %, retrasa el bombeo y la limpieza, y no arranques el grupo antes del umbral previsto.
- Fallo de batería: modo bypass alimentando solo lo crítico desde el grupo, con las protecciones del cuadro, y registro del evento.
- Alarmas por SMS, correo o aplicación: SOC bajo, sobretensión, fallo de generación, temperatura de batería y fallo del grupo. Sin telemetría no hay diagnóstico a distancia.

## Casos de uso y sus particularidades
| Caso | Potencia típica | Particularidad de diseño |
|---|---|---|
| Vivienda aislada permanente | 2-4 kWp FV, 3-5 kVA inversor | estacionalidad y autonomía mandan; prever ampliación |
| Cabaña de fin de semana | 0,5-1,5 kWp FV | consumo intermitente; batería de autodescarga baja |
| Granja y riego | 1-10 kW | motores, arranques fuertes y mucho polvo |
| Bombeo solar | 0,5-10 kW | sin batería, MPPT directo y el depósito como almacenamiento |
| Repetidor de telecomunicaciones | 100-800 W | 24 h continuo, crítico, telemetría obligatoria y doble camino de carga |
| Señalización y alumbrado público | 50-300 W | batería pequeña y panel sobredimensionado para invierno |
| Obra | 3-15 kVA | traslado, robo, combustible y polvo; híbrido con generador |
| Vehículo o embarcación | 0,3-3 kW | vibración, espacio, fugas y tierra flotante |

- En bombeo, dimensiona por caudal y altura manométrica, y usa el depósito en vez de batería; el grupo queda solo como respaldo.
- En señalización y repetidores, prioriza fiabilidad y acceso: un equipo barato que falla a 40 km sale carísimo.

## Mantenimiento en sitio remoto
- Visita cada 6-12 meses y siempre tras un temporal; con polvo o sal, cada 3-6 meses.
- Qué se revisa en cada visita: limpieza de módulos, apriete de terminales y bornes, conectores y prensaestopas, ventilación y filtros del inversor, niveles y batería de arranque del grupo, prueba de alarmas, lectura de contadores y captura del histórico.
- Repuestos críticos que se dejan en el sitio: fusibles, conectores MC4, un módulo, sensor de temperatura, regulador de repuesto y una batería de arranque.
- Registro de datos: producción, consumo, SOC mínimo diario y horas de grupo. Sin histórico no se puede decidir una ampliación ni reclamar una garantía.
- Coste de la visita: entre 150 y 500 € por salida según distancia, accesos y horas de trabajo, más repuestos. Agrupa tareas en una sola jornada larga en vez de tres visitas cortas y presupuesta el mantenimiento desde el primer año, no como extra.

## Errores típicos
- Dimensionar con la mejor semana del año o con la HSP media anual en lugar del mes peor.
- Olvidar la corriente de arranque de motores y bombas al elegir el inversor: arranca y se apaga todo.
- No prever la degradación de módulos ni la pérdida de capacidad de la batería en diez años.
- Sobredimensionar el banco y no la generación, o al revés: el sistema se queda corto igual y además se paga dos veces.
- Ignorar el consumo propio del inversor: 20-40 W en vacío son 0,5-1 kWh/día, hasta un 20 % del consumo.
- Usar baterías de arranque de automóvil para ciclado diario y esperar que duren.
- Poner el grupo a cargar sin control de SOC y tenerlo horas en vacío quemando combustible.
- Dejar el inversor en un cuarto sin ventilación y a pleno sol.
- Reutilizar secciones de cable pensadas para 12 V en un banco de 48 V.
- No dejar margen de ampliación ni en el regulador ni en el cuadro.
- Instalar sin monitorización ni alarmas a kilómetros del primer vecino.
- Presupuestar el equipo y olvidar mantenimiento, repuestos y desplazamientos.

## Checklist antes de entregar
1. ¿Está la auditoría de cargas medida o estimada con factor de uso, y no copiada de memoria?
2. ¿Se ha usado la HSP del mes peor y el consumo del mes de mayor demanda?
3. ¿Cubre la autonomía los días nublados previstos y cuánto cuesta cada día extra en batería?
4. ¿Aguanta el inversor el arranque de la carga inductiva más grande, y hay margen de pico documentado?
5. ¿Está el banco dentro del C-rate de carga y descarga que admite su BMS?
6. ¿Hay fusible y seccionador entre batería e inversor, y por rama si hay paralelo?
7. ¿Está dimensionado el grupo, resuelta la conmutación automática y calculado su coste por kWh?
8. ¿Hay prioridades definidas, desconexión automática de cargas no críticas y umbrales de SOC escritos?
9. ¿Existe monitorización con alarmas remotas y registro histórico de datos?
10. ¿Quedan repuestos críticos en el sitio y un plan de visitas con calendario y coste?
11. ¿Se ha presupuestado el mantenimiento anual y la sustitución del banco dentro de diez años?

## Continuar el trabajo
- energia-solar-fotovoltaica
- baterias-y-bms
- electricidad-instalaciones
- automatizacion-procesos
- esp32
