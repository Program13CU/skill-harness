---
name: energia-solar-fotovoltaica
description: "Diseña y revisa instalaciones solares fotovoltaicas: recurso solar, elección de módulos, cálculo de strings por temperatura, inversores, protecciones DC y AC, estructura, estimación de producción con HSP y PR, autoconsumo frente a vertido y mantenimiento. Úsala cuando pidas 'dimensiona una instalación solar para mi casa', 'cuántos paneles necesito', 'cuánto va a producir esto al año', 'por qué mi instalación produce menos' o 'cómo calculo los strings del inversor'."
category: energia
tags: ["solar", "fotovoltaica", "inversor", "strings", "autoconsumo", "irradiancia", "produccion", "mantenimiento"]
---

# Diseño de instalaciones fotovoltaicas

## Cuándo usar
- Dimensionar una instalación FV: vivienda, nave industrial, bombeo o planta pequeña.
- Elegir módulos, inversor, estructura y protecciones con números, no con folletos.
- Estimar producción anual, autoconsumo y plazo de retorno antes de comprar.
- Revisar por qué una instalación existente produce menos de lo esperado.
- Si el problema es el almacenamiento, pasa a baterias-y-bms; si no hay red, a sistemas-fuera-de-red; si es el cuadro eléctrico, a electricidad-instalaciones.

## Recurso solar y geometría
- Irradiancia es potencia instantánea (W/m²); STC = 1.000 W/m² y 25 °C de célula. La energía se mide en kWh/m²/día.
- HSP (hora solar pico) = kWh/m²/día dividido por 1 kW/m². Es el número que multiplica la potencia para estimar producción.
| Zona de referencia | HSP media anual | HSP diciembre | HSP junio |
|---|---|---|---|
| Norte oceánico | 3,0-3,8 | 1,2-1,8 | 5,0-5,6 |
| Centro peninsular | 4,2-4,8 | 1,8-2,4 | 6,2-6,8 |
| Sur mediterráneo | 4,8-5,6 | 2,4-3,2 | 6,8-7,4 |
| Caribe y tropical | 5,0-6,0 | 4,2-5,0 | 5,2-6,2 |

- Usa una base de datos del sitio (PVGIS, NASA POWER, estación local); la tabla solo sirve para pre-dimensionar.
- Inclinación: latitud − 10° maximiza el anual en instalaciones conectadas; en aisladas, latitud + 10 a 15° favorece el invierno.
- Azimut: 0° es sur en el hemisferio norte; desviar 15° cuesta menos del 2 %, 30° alrededor del 5 % y 45° del orden del 12 %.
- Sombras: mapa de sombras con la altitud solar mínima del periodo crítico (21 de diciembre al mediodía) y revisión de árboles que crecen.
- Distancia entre filas: d = h / tan(α), con h la altura del borde alto sobre el bajo y α la altitud solar del día crítico; añade 20-30 % de margen en latitudes medias.
- Temperatura de célula: T_cel = T_amb + (NOCT − 20) · G / 800. Con 30 °C ambiente y 900 W/m² la célula pasa de 60 °C y pierde un 12-15 % de potencia.

## Módulos: tecnologías y lectura de la ficha
| Tecnología | Eficiencia | Coef. de potencia | Degradación anual | Coste relativo |
|---|---|---|---|---|
| Monocristalino PERC | 19-21 % | −0,34 a −0,38 %/°C | 0,5-0,6 %/año | 1,00 |
| TOPCon (tipo n) | 21-22,5 % | −0,29 a −0,32 %/°C | 0,35-0,45 %/año | 1,05-1,15 |
| HJT (heterounión) | 22-24 % | −0,23 a −0,26 %/°C | 0,25-0,40 %/año | 1,20-1,40 |
| Policristalino | 16-18 % | −0,38 a −0,42 %/°C | 0,6-0,8 %/año | 0,85 (en retirada) |
| Bifacial | +5-15 % según albedo | igual que su célula | igual que su célula | 1,05-1,20 |

- Parámetros que importan: Voc, Isc, Vmp, Imp, Pmpp, NOCT, coeficientes de Voc, Pmax e Isc, tolerancia de potencia y garantía (25-30 años al 80-87 %).
- Para comparar dos fichas, normaliza por potencia y por área, mira el coeficiente de temperatura y la tolerancia positiva: un 1 % más de eficiencia rinde más por metro de tejado, que suele ser el recurso escaso.
- Bifacial solo compensa con albedo alto (grava clara, lámina blanca) y montaje elevado; coplanar sobre cubierta oscura aporta poco.
- Comprueba clase de protección II, certificados y que conectores y cable soporten la tensión del sistema.

## Cálculo de strings
- **Máximo por string**: N_max = V_dc_max_inversor / Voc_corr(T_min), con Voc_corr = Voc_STC · (1 + βVoc · (T_min − 25)).
- **Mínimo por string**: N_min = V_mppt_min_inversor / Vmp_corr(T_max_cel), con Vmp_corr = Vmp_STC · (1 + βVmp · (T_max_cel − 25)).
- Para el máximo usa la temperatura mínima histórica del sitio; para el mínimo, 60-70 °C de célula como escenario exigente.
- **Ejemplo completo**: módulo 550 Wp con Voc = 49,5 V, βVoc = −0,25 %/°C, Vmp = 41,5 V y βVmp = −0,30 %/°C; inversor de 1.000 V de entrada y MPPT de 200 a 850 V; T_min = −10 °C y T_max_cel = 65 °C.
1. Voc_corr = 49,5 · (1 + (−0,0025) · (−10 − 25)) = 49,5 · 1,0875 = 53,8 V.
2. N_max = 1.000 / 53,8 = 18,6 → **18 módulos** como máximo por string.
3. Vmp_corr = 41,5 · (1 − 0,0030 · (65 − 25)) = 41,5 · 0,88 = 36,5 V.
4. N_min = 200 / 36,5 = 5,5 → **6 módulos** como mínimo para arrancar el MPPT.
5. Configuración: 2 strings de 12 módulos = 24 módulos y 13,2 kWp; Voc de string 646 V y Vmp 438 V, dentro del rango con margen.
- Un string que supera la tensión máxima del inversor en frío lo destruye la primera mañana despejada de invierno.

## Inversores y arquitectura
| Tipo | Cuándo conviene | Punto débil |
|---|---|---|
| Inversor de string | cubiertas sin sombras, potencias medias y grandes | una sombra en un módulo arrastra al string |
| Microinversor | tejados pequeños con sombras, vigilancia por módulo | coste por vatio y más puntos de fallo |
| Optimizadores | sombra parcial con inversor de string | electrónica en el tejado, sustitución cara |
| Inversor híbrido | instalación con batería o prevista | menor rendimiento en algunos modelos |

- Rendimiento europeo típico 96-98,5 %; marca el consumo propio y la producción en horas de poca irradiancia.
- Relación DC/AC recomendada 0,9-1,25: con 1,1-1,2 en zona soleada se aprovecha mejor el inversor, y por debajo de 0,8 se paga equipo que nunca trabaja a fondo.
- Potencia nominal frente a pico: el pico aguanta segundos, no el arranque de un motor; mira la curva de potencia frente a temperatura ambiente.
- Instálalo a la sombra o ventilado: por encima de 45 °C ambiente muchos reducen potencia. IP65 para intemperie.

## Protecciones, cableado y puesta a tierra
| Elemento | Dónde | Criterio |
|---|---|---|
| Seccionador DC bajo carga | antes del inversor | accesible y etiquetado |
| Fusible gPV por string | positivo de cada string | 1,25-1,5 × Isc del string |
| SPD DC tipo 2 | lado DC del inversor | Up compatible con la tensión del string |
| Automático AC curva C | salida del inversor | In de salida con margen 1,25 |
| Diferencial tipo A o B | salida AC | según exija el manual del inversor |

- Cable DC de 4-6 mm² por string según longitud y corriente, unipolar solar de 1,5 kV y conectores del mismo fabricante; caída DC por debajo del 1-2 %.
- Caída AC por debajo del 1 %; el cableado fino es una de las causas más habituales de producción baja.
- Puesta a tierra de estructura y bastidor del inversor con conductor de protección continuo; en algunos inversores el DC no se referencia a tierra: sigue el manual.
- Añade protección contra sobretensión permanente si la red de distribución es inestable.

## Estructura y anclaje
| Montaje | Estructura | Carga a comprobar |
|---|---|---|
| Cubierta inclinada coplanar | triángulos de aluminio | viento y peso sobre la cubierta |
| Cubierta plana lastrada | bancada con lastre | 10-100 kg/m² según viento y altura |
| Suelo con hinca | perfiles hincados 1-1,5 m | arranque y tipo de terreno |
| Fachada o pérgola | aluminio o acero | viento dominante y corrosión |

- Separa el módulo 8-12 cm del tejado: la ventilación baja la temperatura de célula y sube la producción un 2-5 %.
- Aluminio anodizado y tornillería de acero inoxidable en costa: mezclar metales genera corrosión galvánica.
- Comprueba la capacidad portante de la cubierta antes de lastrar o perforar y consulta la carga de viento y nieve de la zona.

## Estimación de producción
- **E (kWh/día) = P_kWp · HSP · PR**; producción anual = E diaria · 365. El PR engloba temperatura, sombras, suciedad, cableado, inversor y degradación.
| Tipo de instalación | PR típico |
|---|---|
| Residencial bien orientada y sin sombras | 0,80-0,85 |
| Residencial con sombra o inclinación no óptima | 0,72-0,80 |
| Industrial con seguidores y mantenimiento | 0,82-0,88 |
| Sucia, mal ventilada o con sombras | 0,65-0,75 |

- Pérdidas típicas: temperatura 5-12 %, sombras 3-15 %, suciedad 2-5 %, cableado 2-3 %, inversor 2-4 % y degradación 0,5 %/año.
- **Ejemplo residencial**: 5 kWp con HSP 4,5 y PR 0,80 → 5 · 4,5 · 0,80 = 18 kWh/día y 6.570 kWh/año; con 8 kWh de consumo diurno, el autoconsumo ronda el 44 %.
- **Ejemplo industrial**: 100 kWp con HSP 5,2 y PR 0,82 → 426 kWh/día y 155.600 kWh/año. Cada punto de PR ganado son 1.900 kWh al año: limpieza y ventilación se pagan solas.

**Autoconsumo, vertido y baterías**
- Sin batería consumes lo que generas en el momento; la tasa de autoconsumo típica en vivienda está entre el 30 y el 50 %.
- Vertido a red: se retribuye según la tarifa y la normativa vigente; comprueba requisitos de contratación, contador y protecciones antes de ofrecerlo.
- Vertido cero: limita la potencia exportada y recorta la producción útil un 5-20 % si el control es pobre; exige medir bien.
- Batería: sube el autoconsumo 20-40 puntos, pero compara su coste por kWh y sus ciclos con el precio de la red; el dimensionado está en baterias-y-bms.
- Antes de comprar batería, añade monitorización y desplaza lavadora, bomba de calor o carga del vehículo a las horas centrales.

## Puesta en marcha, monitorización y O&M
- Revisión tras el montaje: pares de apriete, conectores bien encajados, radios de curvatura, estructura firme y etiquetado conforme al unifilar.
- Medición por string con pinza DC: corrientes parecidas y coherentes con la irradiancia; un string un 15-20 % por debajo apunta a módulo, conector o diodo.
- Termografía con la instalación en carga: puntos calientes en conectores, cajas y módulos, casi siempre conexiones flojas.
- Aislamiento con megado a 1.000 V: por debajo de 1 MΩ hay que investigar humedad o aislamiento dañado.
- Curva I-V en la revisión anual o ante sospecha: revela degradación, sombreado y número de módulos afectados.
- Limpieza 1-3 veces al año según polvo, polen o sal; nunca con agua a presión ni con los módulos calientes.
- Alarma: una caída superior al 15-20 % frente a la producción esperada, normalizada por irradiancia y sostenida varios días, es un fallo, no una nube.

## Errores típicos
- Calcular el máximo de módulos por string sin corregir la Voc por la temperatura mínima.
- Mezclar módulos de distinta potencia o antigüedad en el mismo string.
- Ignorar la sombra de una chimenea o de un árbol que aún crecerá: castiga el string completo.
- Sobredimensionar el inversor dejando la relación DC/AC por debajo de 0,8.
- Cablear strings con 1,5 mm² en tiradas largas y perder un 3-4 % de producción.
- Montar coplanar sin separación de ventilación y calentar los módulos sin necesidad.
- Dejar el seccionador DC inaccesible o sin etiquetar para el mantenimiento.
- Lastrar la cubierta sin comprobar su capacidad portante ni repartir la carga.
- Prescindir del SPD en zona de tormentas y perder el inversor el primer verano.
- Prometer producción con la HSP de junio en lugar de la media anual.
- No medir ni registrar: sin datos no se detecta la degradación ni se reclama garantía.

## Checklist antes de entregar
1. ¿La irradiancia usada procede de una base de datos del sitio y no de una tabla genérica?
2. ¿Está calculado N_max con la Voc corregida a la temperatura mínima histórica?
3. ¿Está calculado N_min con la Vmp corregida a la temperatura máxima de célula?
4. ¿Entra cada string en el rango MPPT del inversor en todas las estaciones?
5. ¿La relación DC/AC está entre 0,9 y 1,25 y justificada por la zona?
6. ¿Están las secciones DC y AC con caída por debajo del 1-2 % y del 1 %?
7. ¿Hay seccionador DC accesible, fusibles por string, SPD y puesta a tierra documentada?
8. ¿Se han previsto sombras, suciedad y degradación en el PR?
9. ¿Existe monitorización por string y un umbral de alarma definido?
10. ¿Se ha comprobado en el manual del inversor el tipo de diferencial exigido?

## Continuar el trabajo
- baterias-y-bms
- sistemas-fuera-de-red
- electricidad-instalaciones
- automatizacion-procesos
- esp32
