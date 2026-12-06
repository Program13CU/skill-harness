---
name: baterias-y-bms
description: "Dimensiona, conecta y diagnostica bancos de baterías y sus BMS: capacidad y energía útil, DOD, SOC y SOH, comparativa de químicas (plomo abierto, AGM, GEL, LiFePO4, NMC, LTO y flujo), cálculo de serie y paralelo, fusibles por rama, balanceo, comunicaciones CAN y RS485 con el inversor, tensiones de carga por etapa y seguridad en la sala. Úsala cuando pidas 'qué batería necesito para 8 kWh al día', 'cuántos ciclos aguanta esta LiFePO4', 'por qué el BMS corta la descarga', 'a qué tensión cargo el banco' o 'cómo conecto el BMS al inversor'."
category: energia
tags: ["baterias", "bms", "litio", "lifepo4", "plomo-acido", "carga", "almacenamiento", "autoconsumo"]
---

# Baterías y BMS

## Cuándo usar
- Elegir química y tamaño de un banco para autoconsumo, instalación aislada, respaldo o movilidad.
- Calcular cuánta energía útil entrega un banco y cuánta capacidad hay que comprar de verdad.
- Configurar tensiones de carga, corriente máxima y ecualización según la química.
- Integrar el BMS con el inversor y decidir si va en lazo cerrado o en lazo abierto.
- Diagnosticar pérdida de autonomía, cortes del BMS o una celda que va por libre.
- Si el problema es la generación, pasa a energia-solar-fotovoltaica; si es la instalación sin red, a sistemas-fuera-de-red; si es el cuadro o los cables, a electricidad-instalaciones.

## Parámetros y unidades
| Parámetro | Unidad | Qué significa | Valor que verás |
|---|---|---|---|
| Capacidad C | Ah | carga que entrega a un régimen dado (C20, C10, C5) | 100-1.000 Ah por celda o monobloque |
| Energía nominal | kWh | U_nominal · C; es energía bruta, no la que puedes usar | 5-50 kWh en vivienda |
| Tensión nominal | V | 2 V plomo y LTO, 3,2 V LiFePO4, 3,6-3,7 V NMC; banco en 12, 24 o 48 V | 48 V es el estándar cómodo |
| C-rate | C | corriente dividida por capacidad; 0,1C es carga lenta | carga 0,1-0,5C, descarga 0,2-1C |
| DOD | % | profundidad de descarga que admite sin castigar la vida | 50 % plomo, 80-90 % litio |
| SOC | % | estado de carga; se estima, no se mide directo | cuenta de Coulomb más tensión en reposo |
| SOH | % | capacidad real frente a la nominal | por debajo del 80 % el banco está al final |
| Ciclos | — | ciclos equivalentes a un DOD dado; no cuentan igual a 30 % y a 80 % | 500 plomo, 3.000-6.000 LiFePO4 |
| Temperatura | °C | rango de operación, y muy distinto del de carga | el litio carga solo por encima de 0 °C |
| Eficiencia de ida y vuelta | % | energía que sale frente a la que entró | 75-85 % plomo, 92-96 % litio |
| Autodescarga | %/mes | pérdida con el banco en reposo | 4-6 % plomo, 1-2 % LiFePO4 |

- Energía útil (kWh) ≈ U_nominal (V) · C (Ah) · DOD · rendimiento. Sin los tres factores el número engaña.
- La capacidad nominal se mide a C20 y 25 °C: a 0 °C un plomo entrega un 20-35 % menos y el litio, sobre todo, carga mucho más despacio.
- Compara siempre por **coste por kWh útil y por ciclo**: el plomo es barato al comprar y caro al usar.

## Químicas: comparativa
| Química | Tensión por celda | Ciclos | DOD admisible | Coste por kWh útil | Seguridad | Mantenimiento | Temperatura de trabajo | Idoneidad |
|---|---|---|---|---|---|---|---|---|
| Plomo-ácido abierto | 2,0 V | 300-800 | 50 % | 120-200 | gases H2, exige ventilación | agua destilada cada 1-3 meses | −10 a 45 °C, pierde capacidad con frío | presupuesto bajo, uso ocasional, banco estacionario grande |
| AGM | 2,0 V | 400-800 | 50 % | 150-250 | sellada VRLA, sin derrame | ninguno | −20 a 50 °C | respaldo y arranque sin mantenimiento |
| GEL | 2,0 V | 500-1.000 | 50-60 % | 180-300 | tolera abuso y vibración | ninguno | −20 a 45 °C | ciclado profundo lento; carga máxima C/5 |
| LiFePO4 | 3,2 V | 3.000-6.000 | 80-90 % | 250-500 | la más estable del litio, BMS obligatorio | ninguno | carga 0-45 °C, descarga −20 a 60 °C | opción por defecto en autoconsumo y aislada |
| NMC | 3,6-3,7 V | 1.000-2.500 | 80 % | 300-600 | riesgo térmico real, exige separación | ninguno | carga 0-45 °C | movilidad, donde manda peso o volumen |
| LTO | 2,3-2,4 V | 10.000-20.000 | 90 % | 600-1.200 | muy segura, apenas calienta al cargar | ninguno | −30 a 55 °C | frío extremo, ciclado intenso, carga rápida |
| Flujo (vanadio) | 1,2-1,6 V | 10.000-20.000 | 100 % | 400-800 | electrolito no inflamable, sí corrosivo | bombas, membranas y control | 5-40 °C | almacenamiento estacionario grande con descarga diaria total |

- Decisión rápida: ciclado diario, litio; respaldo esporádico con presupuesto ajustado, AGM o GEL; frío intenso con carga fuerte, LTO.
- Nunca mezcles químicas distintas, ni en serie ni en paralelo, aunque compartan tensión nominal.

## Cálculo del banco
1. **Energía útil necesaria**: E_util = E_diaria · dias_autonomia / (rend_inversor · rend_cableado). Inversor 0,90-0,94 y cableado 0,97-0,99.
2. **Corrección por DOD**: E_bruta = E_util / DOD. Con DOD 0,5 en plomo compras el doble de lo que usas.
3. **Corrección por temperatura**: E_bruta = E_bruta · k_temp, con 1,0 a 25 °C, 1,10 a 10 °C, 1,25 a 0 °C y 1,4-1,5 a −10 °C en plomo; en litio 1,0-1,05 si cargas sobre 0 °C.
4. **Corrección por envejecimiento**: divide por k_envej 0,80-0,85 para que al final de la vida siga cumpliendo. Sin esto el sistema se queda corto en el tercer año.
5. **Capacidad**: C (Ah) = E_bruta (Wh) / U_banco (V).
6. **Serie y paralelo**: N_serie = U_banco / U_celda, redondeado a entero; N_ramas = C_total / C_rama, redondeado hacia arriba. En plomo no pases de 3-4 ramas, en litio de 2-4 y mejor una sola: más ramas reparten mal y esconden la rama débil.
7. **Corriente máxima**: I_max = P_inversor / (U_banco · rend_inversor). Comprueba que no supera el C-rate admisible ni el corte del BMS.
8. **Secciones y fusible de rama**: interconexión dimensionada para I_max con caída por debajo del 1 %, longitudes y secciones idénticas en todas las ramas, fusible por rama de 1,25-1,5 × I_max y seccionador general junto al banco.

**Ejemplo completo.** Consumo 8 kWh/día, 3 días de autonomía, banco de 48 V con LiFePO4, inversor de 5 kW con rendimiento 0,92 y cableado 0,98.
- E_util = 8.000 · 3 / (0,92 · 0,98) = 24.000 / 0,9016 = **26,6 kWh**.
- Con DOD 0,80, k_temp 1,0 y k_envej 0,85: E_bruta = 26,6 / (0,80 · 0,85) = **39,1 kWh**.
- Capacidad: 39.100 / 51,2 = **764 Ah**. Se montan 16 celdas de 280 Ah en serie (51,2 V, 14,3 kWh) y **3 ramas en paralelo** → 840 Ah y 43 kWh nominales, con margen.
- I_max = 5.000 / (48 · 0,92) = **113 A**, es decir 0,4C sobre 280 Ah: dentro de rango, cable de 50 mm² entre banco e inversor y fusible general de 150-175 A.
- Cada rama lleva fusible de 125 A (1,25 × 100 A de rama) y el seccionador queda junto a la batería, accesible y etiquetado.

## BMS: qué hace y cómo se elige
| Función | Umbral típico | Consecuencia si falta |
|---|---|---|
| Sobretensión de celda | corte a 3,60-3,75 V | la celda se degrada y puede inflarse |
| Subtensión de celda | aviso a 3,0 V, corte a 2,5 V | descarga profunda irreversible |
| Sobrecorriente | 1,5-3 × I_nominal, con retardo | fusibles fundidos o contactor soldado |
| Temperatura | corte de carga a 45-60 °C y de descarga a 60-70 °C | fuga térmica en el peor caso |
| Balanceo | actúa desde 10-30 mV de desviación | una sola celda limita todo el banco |
| Contactor o MOSFET de corte | — | protección teórica sin efecto real |

- **Balanceo pasivo**: disipa el sobrante en resistencias, 50-200 mA, solo en carga o con la tensión alta. Barato y suficiente con celdas nuevas y casadas; si hay que balancear horas cada día, el banco está mal.
- **Balanceo activo**: transfiere carga entre celdas, 1-5 A, también en reposo. Cuesta bastante más y compensa en bancos grandes, celdas de segunda vida o ciclado fuerte.
- **Topologías**: centralizado (una placa para todo el banco, lo habitual hasta 48 V en vivienda), distribuido (electrónica por módulo, alta tensión), maestro-esclavo (maestro con contactor y comunicaciones, esclavos por módulo; el estándar en bancos grandes y vehículo).
- **Comunicaciones**: CAN para lazo cerrado con el inversor (protocolos tipo Pylontech, Victron VE.Can o SMA) y RS485 con Modbus RTU para monitorizar y registrar. En lazo cerrado el inversor obedece los límites del BMS; en abierto los fijas tú y el BMS solo corta. Verifica la lista de compatibilidad del inversor antes de comprar.
- **Datos que debes poder leer y registrar**: tensión mínima y máxima de celda con su desviación, corriente de carga y descarga, SOC, SOH, ciclos, temperatura por sensor, estado del contactor, energía acumulada y histórico de alarmas y disparos. Una gráfica de desviación entre celdas explica más que cualquier medida puntual.

## Cargadores y reguladores
- **MPPT frente a PWM**: PWM solo aprovecha el módulo cuando su tensión se acerca a la de batería y pierde un 20-30 %; MPPT gana un 15-30 % en frío, con nubes o con bancos de tensión alta. Por encima de 300-400 W, MPPT sin discusión.
- **Etapas**: bulk (corriente limitada hasta la tensión de absorción), absorción (tensión constante y corriente decreciente) y flotación (mantenimiento). Tensiones por celda a 25 °C:

| Química | Bulk / absorción | Flotación | Ecualización |
|---|---|---|---|
| Plomo abierto | 2,40-2,50 V | 2,23-2,27 V | 2,50-2,60 V durante 2-4 h |
| AGM | 2,40-2,45 V | 2,25-2,30 V | no recomendada |
| GEL | 2,35-2,40 V | 2,25-2,30 V | nunca |
| LiFePO4 | 3,45-3,55 V | 3,35-3,40 V | nunca |

- **Compensación por temperatura**: en plomo −4 a −5 mV/°C por celda (unos −25 a −30 mV/°C en un banco de 12 V). En litio no se compensa: el BMS corta la carga bajo cero y el inversor debe respetarlo.
- **Ecualización solo en plomo-ácido abierto** y solo con celdas descompensadas. En AGM, GEL y litio destruye el banco o dispara protecciones.
- **Corriente máxima de carga recomendada**: plomo abierto C/8-C/5, AGM C/5-C/4, GEL C/5 como máximo, LiFePO4 0,2-0,5C, LTO 1-5C. Cargar despacio baja la temperatura, reduce la gasificación (menos agua y menos materia activa perdida) y evita el plateado de litio: es la palanca más barata para alargar la vida.
- Carga a fondo al menos una vez al mes en plomo para evitar estratificación y sulfatación; ninguna química agradece meses a SOC bajo.

## Instalación y seguridad
- **Plomo**: la carga produce hidrógeno y el rango explosivo arranca alrededor del 4 % en aire. Ventilación permanente en alto y bajo del recinto, nunca en armario cerrado, y ninguna chispa, interruptor ni borne flojo dentro. El ácido derramado se neutraliza con bicarbonato.
- **Litio**: el riesgo es térmico. Sepáralo de material combustible, no lo instales bajo una escalera ni en un hueco de vehículo sin ventilación, y evita golpes y perforaciones. LiFePO4 es estable; NMC no perdona el abuso.
- **Separación y anclaje**: 1-2 cm entre monobloques para ventilar, 10-20 cm entre bancos distintos, soporte anclado que aguante el doble del peso, bandeja de retención bajo plomo abierto y sujeción antivibración en movilidad.
- **Par de apriete**: el del fabricante; en bornes M8 suele estar entre 8 y 12 N·m. Aprieta con dinamométrica, reaprieta tras la primera semana y comprueba con termografía: un borne flojo es punto caliente y caída de tensión.
- **Fusibles y seccionador**: fusible por rama, seccionador DC junto al banco, protección de la línea al inversor y, en litio, la secuencia de conexión que indique el manual (primero BMS, después cargas).
- **Extinción**: para plomo, polvo ABC; para litio, agua pulverizada o niebla para enfriar y frenar la propagación. El CO2 no enfría lo suficiente y el polvo no detiene una fuga térmica: no sirven como respuesta principal.
- **Temperatura de la sala**: 15-25 °C alarga la vida. En plomo, cada 8-10 °C por encima de 25 °C reduce la vida a la mitad; en litio, por encima de 35-40 °C el envejecimiento se acelera con claridad.
- **Transporte y normativa a comprobar**: el litio viaja con ficha de seguridad, SOC en torno al 30-50 % y la documentación de pruebas exigida; el plomo es mercancía corrosiva. Confirma con la autoridad local y un instalador habilitado los requisitos de ventilación del local, protección contra incendios, gestión de residuos y conexión: cambian por país y municipio.

## Diagnóstico y vida útil
| Síntoma | Causa probable | Cómo confirmarlo |
|---|---|---|
| Una celda llega antes al corte | celda débil o mal casada, conexión floja | mide celda a celda en descarga y revisa pares de apriete |
| Desviación que crece cada semana | balanceo insuficiente o celda con más resistencia interna | registra la desviación con el banco a media carga |
| Autonomía cada vez menor | deriva de capacidad, SOH bajando | ensayo de descarga cronometrado frente a la capacidad nominal |
| Corta con todo en orden | disparo del BMS por temperatura o sobrecorriente | lee el histórico de alarmas, no solo el estado actual |
| Tensión que se hunde al pedir pico | resistencia interna alta | pulso de corriente conocido y R = ΔV / ΔI |
| Absorción eterna y mucha agua | plomo sulfatado o banco infradimensionado | mide densidad del electrolito vaso a vaso |

- **Resistencia interna**: se estima con un pulso de corriente conocido dividiendo la caída de tensión entre la corriente. Compara celdas y con el valor de cuando el banco era nuevo: sube un 30-50 % al final de la vida. Un medidor de impedancia a 1 kHz sirve para el seguimiento comparativo.
- **Fin de vida**: SOH por debajo del 80 %, autonomía real por debajo del 70 % de la de diseño, una celda que dispara el corte de forma sistemática o consumo de agua anómalo. Ahí no hay ajuste que valga: se sustituye la celda o el banco.
- **Segunda vida**: módulos de vehículo con SOH 60-80 % sirven en usos estacionarios de C-rate bajo, pero exigen BMS nuevo, ensayo celda a celda y más vigilancia. Presupuesta ese trabajo antes de decidir.
- **Reciclaje**: el plomo se recupera en proporción muy alta; el litio va a gestor autorizado o punto limpio, nunca a la basura común. Guarda el justificante de entrega: en muchos países es exigible.

## Errores típicos
- Mezclar baterías de distinta antigüedad, química o capacidad en el mismo banco: la más débil marca el ritmo y arrastra al resto.
- Subdimensionar el BMS: menos corriente de corte, menos sensores de temperatura o balanceo insuficiente para el tamaño real del banco.
- Cargar a temperatura extrema: litio bajo cero (plateado) o plomo por encima de 40 °C (corrosión de rejillas).
- Confundir capacidad nominal en Ah con energía útil en kWh: olvidar DOD, tensión y rendimiento da bancos a la mitad de lo necesario.
- Poner en serie baterías con BMS independientes sin verificar que soportan la tensión total y se coordinan: dos BMS cortando a la vez dejan el sistema ciego.
- No prever ventilación en plomo: gases, corrosión de terminales y riesgo real de explosión.
- Aplicar tensiones de plomo o ecualización a un banco de litio: se destruye o el BMS corta en cada carga.
- Dejar el banco meses descargado: sulfatación en plomo y degradación acelerada en litio. Guárdalo en torno al 50-60 % de SOC.
- Dimensionar sin días de autonomía ni envejecimiento y quedarse sin margen en el primer invierno malo.
- Interconectar ramas con secciones o longitudes distintas: reparto desigual de corriente y una rama trabajando de más.
- Fiarse del SOC que muestra el inversor en lazo abierto: es una estimación por tensión que se desvía con carga y temperatura.
- Instalar el banco en una sala caliente o a la intemperie sin protección térmica y luego culpar a la química.

## Checklist antes de entregar
1. ¿Está la energía calculada en kWh útiles, con DOD, rendimiento del inversor, temperatura y envejecimiento aplicados?
2. ¿La química encaja con el ciclado diario, el clima y el presupuesto, comparada por coste por kWh útil y por ciclo?
3. ¿Están definidos N_serie y N_ramas, con longitudes y secciones de interconexión idénticas?
4. ¿Tiene cada rama su fusible y el banco un seccionador accesible y etiquetado?
5. ¿La corriente máxima de descarga queda por debajo del C-rate admisible y del corte del BMS?
6. ¿Las tensiones de bulk, absorción y flotación corresponden a la química y están compensadas por temperatura donde toca?
7. ¿Se ha descartado la ecualización en AGM, GEL y litio?
8. ¿Comunica el BMS con el inversor por un protocolo soportado y permite leer y registrar tensión por celda, SOC, SOH, temperatura y alarmas?
9. ¿Hay ventilación, separación, anclaje y medio de extinción adecuados a la química instalada?
10. ¿Está anotado el par de apriete aplicado y previsto el reapriete tras la primera semana?
11. ¿Se ha comprobado con el instalador o la autoridad local la normativa de ventilación, residuos y transporte?
12. ¿Hay criterio de sustitución por SOH y destino final o reciclaje resuelto?

## Continuar el trabajo
- energia-solar-fotovoltaica
- sistemas-fuera-de-red
- electricidad-instalaciones
- automatizacion-redes
- esp32
