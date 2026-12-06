---
name: negocio-agropecuario
description: "Monta y explota un negocio agropecuario: agricultura, ganadería y agroindustria. Calcula coste por hectárea y margen bruto por campaña, compara cultivos, dimensiona el riego y su energía, ordena el calendario y la tesorería estacional, define rotaciones y suelo, mide índices ganaderos y coste de alimentación, añade valor transformando y vendiendo en corto, y sitúa las ayudas y los seguros en su sitio. Úsala cuando pidan 'quiero montar una explotación agrícola', 'cuánto deja una hectárea de esto', 'me conviene regar con goteo', 'cuántas vacas caben aquí', 'transformo la producción o la vendo a granel' o 'vivo de las subvenciones'."
category: negocios-sectoriales
tags: ["agro", "agricultura", "ganaderia", "riego", "cultivos", "campaña", "subvenciones", "agroindustria"]
---

# Negocio agropecuario (agricultura, ganadería y agroindustria)

## Cuándo usar

- Hay que decidir si se monta o se amplía una explotación agrícola o ganadera, o una transformación agroindustrial.
- Piden el coste por hectárea, el margen por campaña o la comparación entre dos cultivos.
- Hay que dimensionar riego, carga ganadera, maquinaria o instalaciones, o preocupa la tesorería estacional (cuándo se gasta y cuándo se cobra).
- Se duda entre vender a granel, transformar o vender en corto.

Si lo que piden es el estudio de inversión completo (VAN, TIR, escenarios), pásalo por **estudios-factibilidad-inversiones**; esta skill aporta el oficio y las cifras del sector.

## Formatos y su economía

| Formato | Inversión de entrada | Margen bruto (1) | Ciclo | Riesgo principal |
|---|---|---|---|---|
| Cultivo extensivo (cereal, oleaginosas) | 300-900 por hectárea y campaña | 0-300 por hectárea | anual | precio y sequía |
| Hortícola al aire libre | 1.500-4.000 por hectárea y campaña | 1.000-5.000 por hectárea | 3-6 meses | precio en campaña |
| Invernadero | 15-40 por m2 de estructura y riego | 3-12 por m2 al año | 6-10 meses | energía, clima y precio |
| Frutal y olivar | 3.000-12.000 por hectárea, 3-6 años hasta producir | 800-4.000 por hectárea | 3-6 años hasta cuajar | años sin ingreso |
| Viñedo | 8.000-25.000 por hectárea con bodega | 1.000-6.000 por hectárea | 4-5 años hasta vendimia | clima y mercado del vino |
| Ganadería de carne | 800-2.500 por cabeza de reproductora | 100-400 por cabeza y año | 12-24 meses | pienso y sanidad |
| Ganadería de leche | 1.500-3.000 por vaca con instalaciones | 300-900 por vaca y año | diario | precio de la leche |
| Avicultura | 5-15 por pollo de capacidad | 0,15-0,60 por kilo vivo | 35-55 días | pienso y contrato integrador |
| Apicultura | 120-250 por colmena | 40-120 por colmena | anual | clima y varroa |
| Acuicultura | 1,5-6 por kilo de capacidad instalada | 0,3-1,5 por kilo | 8-24 meses | permisos y mortandad |
| Transformación artesanal | 10.000-150.000 en sala y equipos | 25-50 % sobre venta | anual | sanidad y etiquetado |

(1) Antes de amortizaciones y de estructura. Varía por país, clima y año: usa tus propias facturas, no medias de internet.

## Costes, rendimiento y margen

```
Margen bruto por hectarea = (rendimiento x precio) - costes variables de la hectarea
Margen de la explotacion = suma de margenes brutos - estructura - amortizaciones - intereses
```

| Partida | Ejemplo: cereal de secano | Ejemplo: hortícola de riego |
|---|---|---|
| Semilla o planta | 90 | 400 |
| Abono | 250 | 500 |
| Fitosanitarios | 120 | 300 |
| Agua y energía de bombeo | 0 | 450 |
| Mano de obra eventual | 50 | 900 |
| Labores y maquinaria | 190 | 400 |
| Alquiler de la tierra | 0 | 300 |
| **Coste variable por hectárea** | **700** | **3.250** |
| Rendimiento | 3.500 kg | 45.000 kg |
| Precio medio | 0,23 por kg | 0,18 por kg |
| Ingreso | 805 | 8.100 |
| **Margen bruto por hectárea** | **105 (13 %)** | **4.850 (60 %)** |

- El cereal vive de superficie y de ayudas; el hortícola vive de precio y puede terminar la campaña en pérdidas si el mercado cae. Ninguno de los dos es «mejor»: decide con tu suelo, tu agua y tu tolerancia al riesgo.
- Analiza por **margen por hectárea y por hora de trabajo**, no por facturación: un cultivo que factura mucho y consume toda tu mano de obra no deja nada. Y si no tienes 3-5 años de precios de tu zona, no proyectes con el precio del mejor año.

## Agua y riego

| Sistema | Eficiencia | Cuándo tiene sentido |
|---|---|---|
| Gravedad o inundación | 40-60 % | solo con agua muy abundante y barata |
| Aspersión | 70-85 % | cultivos densos, suelos ligeros, heladas |
| Goteo | 85-95 % | hortícolas, frutal, olivar; con fertirrigación |

- Necesidades orientativas por campaña: hortícolas 4.000-7.000 m3 por hectárea; frutal y olivar 1.500-3.500; cereal de secano, solo lluvia.
- Coste de la energía de bombeo: 0,06-0,25 por m3 según altura, caudal y tarifa. Bajar a riego nocturno o por turnos puede recortarlo un 20-40 %.
- Calidad del agua: salinidad y conductividad limitan el cultivo; analiza el agua antes de plantar, no después.
- Programa el riego con medida (sonda o balance hídrico): regar de memoria gasta agua, energía y lavado de nutrientes.

## Campaña, tesorería y precio

- El calendario manda: se gasta en siembra, abonado y tratamientos y se cobra meses después, a veces al año siguiente.
- Necesitas circulante para toda la campaña: insumos, jornales y cuota de maquinaria. Sin colchón, vendes a cualquier precio para pagar.
- Compra insumos con antelación y compara proveedor, pero no inmovilices más de lo que consumirás en la campaña.
- Precio: contrata una parte, cubre otra y vende escalonado. Guardar la cosecha es apostar, y almacenar cuesta mermas, humedad y dinero.
- La volatilidad es la norma: el mismo producto puede variar un 30-50 % entre campañas. Estructura el negocio para sobrevivir al año malo.

## Suelo, rotaciones y maquinaria

- Analiza el suelo cada 3-5 años: materia orgánica, pH, fósforo, potasio y salinidad. Es la decisión más barata y la que más rinde.
- Rotación de cultivos y barbecho rompen ciclos de plagas y enfermedades y recuperan fertilidad; el monocultivo se cobra en fitosanitarios.
- Siembra directa: menos laboreo, más materia orgánica y menos combustible, pero exige control de malas hierbas distinto.
- Erosión: en pendiente, cubierta vegetal y cultivo en curva. Perder suelo es perder el activo.
- Maquinaria: comprar, alquilar o contratar el servicio por horas. Coste orientativo de tractor con apero: 25-60 por hora. Salvo uso intensivo, alquilar o cooperativizar gana a comprar.

## Ganadería

```
Carga ganadera = UGM por hectarea admisible segun zona y pasto (referencia 0,5-2 UGM/ha)
Coste de alimentacion = consumo por cabeza x precio del pienso o forraje
```

| Índice técnico | Referencia |
|---|---|
| Leche por vaca y lactación | 8.000-11.000 litros |
| Conversión en leche | 1,3-1,6 kg de materia seca por litro |
| Intervalo entre partos | 380-400 días |
| Crecimiento en cebo | 0,9-1,4 kg al día |
| Mortalidad en cebo | 3-5 % como máximo |
| Alimentación sobre coste de producción | 50-70 % |
| Litros por hectárea forrajera | 8.000-20.000 según clima |

- Sanidad animal y calendario vacunal cerrados con tu veterinario; trazabilidad individual y libro de explotación al día.
- Bienestar animal (espacio, ventilación, agua, sombra) sube producción y baja mortalidad; registra mortalidad, fertilidad y conversión cada mes, porque son las tres señales que avisan antes de la ruina.

## Transformación, venta directa, ayudas y seguros

- Transformar añade margen y resta tiempo: 7-10 litros de leche por kilo de queso; 5-7 kg de aceituna por litro de aceite con rendimiento del 15-22 %.
- Requisitos sanitarios, registro de establecimiento y etiquetado alimentario: cambian por país y por producto. Compruébalos antes de adaptar la sala.
- Venta directa y canales cortos: mejor precio, más horas de trabajo, logística en frío y demanda estacional. Calcula el coste de vender, no solo el de producir.
- Ayudas y subvenciones: existen apoyos a la inversión, a la producción y a la condicionalidad, con compromisos plurianuales. Infórmate en el organismo competente de tu país y **no montes el negocio contando con ellas**: tramita, pero que el plan aguante sin subvención.
- Seguro agrario y climático: cubre sequía, pedrisco, helada o mortalidad según póliza. Es la herramienta que evita perder dos campañas en un día.

## KPIs

| Indicador | Referencia sana |
|---|---|
| Margen bruto por hectárea | positivo y comparable entre cultivos |
| Coste por litro o por kilo producido | conocido y desglosado |
| Rendimiento por unidad de superficie o animal | medido en tu parcela, no en el folleto |
| Mortalidad | a la baja y registrada |
| Precio medio de venta | por encima del coste y diversificado |
| Tesorería mínima de campaña | cubre insumos, jornales y cuotas hasta el cobro |
| Dependencia del comprador principal | por debajo del 50 % de la venta |

## Errores típicos

- Calcular el margen con el mejor año de precio y el mejor rendimiento.
- Olvidar la tesorería de campaña y vender la cosecha a cualquier precio para pagar.
- Sobredimensionar maquinaria: activo caro y parado la mayor parte del año.
- No analizar el suelo ni la calidad del agua antes de plantar.
- Depender de un solo comprador o de una sola cooperativa.
- Montar el plan contando con la subvención como ingreso garantizado.
- Regar de memoria sin medir ni programar, gastando agua y energía.
- Cargar más animales de los que aguanta el pasto o la nave.
- Ignorar la conversión alimenticia: es el 50-70 % del coste en ganadería.
- Vender a granel sin calcular el coste real de producir.
- Transformar sin resolver sanidad, etiquetado y frío antes de invertir en la sala.
- Llevar las cuentas por campaña mental: sin registro no sabes qué parcela pierde dinero.

## Checklist antes de entregar

1. ¿El margen está calculado por hectárea o por animal, con costes reales de tu zona?
2. ¿Se comparan al menos dos cultivos o dos orientaciones productivas?
3. ¿El rendimiento y el precio usan una media de 3-5 campañas, no el mejor año?
4. ¿Está cubierta la tesorería de toda la campaña hasta el cobro?
5. ¿El riego está dimensionado con eficiencia, energía y calidad del agua comprobadas?
6. ¿Hay análisis de suelo y rotación definida?
7. ¿La maquinaria está decidida entre compra, alquiler y servicio contratado con coste por hora?
8. ¿La carga ganadera respeta la capacidad del pasto y de las instalaciones?
9. ¿Los índices técnicos (producción, conversión, mortalidad, fertilidad) se registran?
10. ¿Ayudas, seguros y condicionalidad están situados como complemento y no como base?
11. ¿La transformación o venta directa tiene resueltos sanidad, etiquetado y logística en frío?
12. ¿Los KPIs se miden por parcela o por lote, no solo por el total de la explotación?

## Continuar el trabajo

- Estudio económico completo de la inversión: **estudios-factibilidad-inversiones**.
- Costes del país, salarios y entorno: **economia-negocios-erp**.
- Compras de insumos, maquinaria y equipos: **compras-tiendas-online**.
- Naves, riego e instalaciones: **negocio-construccion**.
- Transformación artesanal y envasado: **negocio-manufactura**.
- Transporte en frío y distribución: **negocio-transporte-logistica**.
