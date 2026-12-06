---
name: negocio-manufactura
description: "Monta y explota un negocio de manufactura o taller de fabricación: coste unitario con merma, mano de obra directa, amortización de máquina, energía y consumibles, reparto de costes fijos por unidad, cálculo de capacidad y cuello de botella, lote económico y setup, compras y stock, calidad y coste de la no calidad, mantenimiento, automatización y su retorno, turnos y normativa. Úsala cuando pidan 'quiero montar un taller de fabricación', 'cómo calculo el coste de esta pieza', 'cuánto debo cobrar por unidad', 'me compensa comprar la máquina', 'por qué no me cuadra el margen con más volumen' o 'acepto este lote pequeño'."
category: negocios-sectoriales
tags: ["manufactura", "taller", "coste-unitario", "produccion", "mecanizado", "calidad", "capacidad", "automatizacion"]
---

# Negocio de manufactura y taller de fabricación

## Cuándo usar

- Hay que decidir si se monta un taller, se compra una máquina o se industrializa un producto artesanal.
- Piden el coste unitario real de una pieza o un producto y el precio al que deja margen.
- Hay que calcular capacidad, turnos, cuello de botella o el tamaño de lote rentable.
- Aparecen rechazos, retrabajos o plazos incumplidos y hay que saber qué cuesta cada uno.
- Se duda entre automatizar, subcontratar o seguir con proceso manual.

Si lo que piden es el estudio de inversión completo (VAN, TIR, escenarios), pásalo por **estudios-factibilidad-inversiones**; esta skill aporta el oficio y las cifras del sector.

## Formatos y su economía

| Formato | Inversión de entrada | Lote mínimo viable | Margen bruto (1) | Escalabilidad |
|---|---|---|---|---|
| Taller artesanal | 5.000-30.000 en herramienta | 1 unidad | 40-60 % | baja: crece con personas |
| Serie corta | 30.000-150.000 en máquinas y utillaje | 20-200 unidades | 25-45 % | media: más turnos |
| Mecanizado por arranque | 60.000-400.000 por centro | 1-50 piezas | 20-40 % | alta con segundo turno |
| Carpintería metálica o de madera | 20.000-120.000 | 1-20 unidades | 30-50 % | media, intensiva en mano de obra |
| Impresión 3D y prototipado | 3.000-60.000 | 1 unidad | 35-60 % | alta en piezas pequeñas |
| Alimentación artesanal | 15.000-150.000 con sala y maquinaria | 50-500 unidades por lote | 30-55 % | media: limitada por sanidad y frío |
| Ensamblaje y subcontratación industrial | 10.000-80.000 | según contrato | 8-20 % | alta si hay contrato marco |

(1) Sobre venta sin impuestos. El margen del ensamblaje es bajo porque compites por precio de montaje; el del taller propio es alto porque cobras el oficio.

## Coste del producto

```
Coste unitario = material con merma + mano de obra directa + maquina por hora x horas
               + energia + consumibles + calidad + embalaje + fijos / unidades
```

| Partida | Cómo se calcula | Referencia |
|---|---|---|
| Material | precio de compra x (1 + merma) | merma 3-10 % en chapa, 5-15 % en madera |
| Mano de obra directa | tiempo por unidad x coste hora con multiplicador | multiplicador 1,3-1,6 sobre salario bruto |
| Máquina | (precio - residual) / horas de vida, más mantenimiento | centro de mecanizado 6-15 por hora |
| Energía | potencia media x horas x precio del kWh | 5-15 % del coste unitario |
| Consumibles | herramienta, insertos, boquillas, hilo, resina | se calcula por pieza, no por mes |
| Control de calidad | tiempo de inspección por lote o por unidad | 1-5 % del tiempo de fabricación |
| Embalaje | caja, protección, etiqueta | 0,10-3,00 por unidad |
| Fijos repartidos | alquiler, estructura, seguros, gestoría / unidades | el error más caro del taller |

Ejemplo de pieza mecanizada, con 6.000 de costes fijos al mes:

| Concepto | Pieza suelta | 1.000 unidades al mes |
|---|---|---|
| Material con merma del 8 % | 4,86 | 4,86 |
| Mano de obra directa (12 min) | 4,80 | 4,80 |
| Máquina y consumibles (0,2 h) | 1,60 | 1,60 |
| Calidad y embalaje | 0,75 | 0,75 |
| Fijos repartidos | 60,00 | 6,00 |
| **Coste unitario** | **72,01** | **18,01** |
| A 25 de precio | pierde 47 por pieza | gana 7 por pieza (28 %) |

- El mismo producto pasa de ruina a negocio cambiando el volumen, no el precio. Antes de firmar un precio, comprueba a qué volumen es rentable.
- Setup de una hora, entre operario y máquina, son 30-40: repartidos entre 100 piezas son 0,35; entre 10 piezas, 3,50.

## Capacidad y cuello de botella

```
Horas maquina disponibles = dias x turnos x horas por turno x OEE
Capacidad = horas disponibles / tiempo de ciclo por unidad
Lote economico = raiz(2 x demanda anual x coste de setup / coste de almacenar una unidad al ano)
```

- Tiempo de ciclo real incluye carga, descarga, espera y retrabajo; el nominal engaña.
- OEE sano: 60-75 % en taller pequeño, 80-85 % en planta madura. Por debajo del 50 %, el problema está en paradas y preparación.
- Setup largo con lotes pequeños mata el margen: por debajo de 30-60 minutos de preparación, agrupa pedidos.
- El recurso limitante es el que va al 100 % mientras el resto espera. **Toda mejora fuera de ese recurso es dinero perdido**: invierte primero en el cuello de botella.
- Antes de un turno más, agota: reducir setup, mejorar mantenimiento y subcontratar el pico.

## Compras y stock

- Plazo y fiabilidad del proveedor valen más que el precio: un retraso de materia prima puede parar la planta entera.
- Precios por volumen: descuentos del 5-20 % por escalón; compáralos con el coste de almacenar.
- Materia prima crítica: identifica sustituto y segundo proveedor para cada una. Si solo hay uno, tienes una parada esperando.
- Stock de seguridad = consumo diario x plazo de reposición x factor de 1,2-1,5.
- Almacenar cuesta: 15-25 % del valor del stock al año entre espacio, seguro, mermas y dinero dormido.

## Calidad y coste de la no calidad

- Define tolerancias antes de producir y mide con instrumento calibrado, no a ojo.
- Inspección por muestreo en serie estable; inspección al 100 % solo en arranque o en pieza crítica.
- Coste de la no calidad: chatarra (material y horas perdidas), retrabajo (1,3-2 veces el coste original), devolución (transporte, reproceso y descuento) y garantía.
- Registra cada defecto por causa (máquina, material, operario, utillaje, diseño). Sin causa no hay mejora; solo hay culpa.
- Objetivo de rechazo: por debajo del 2 % en serie madura; 5-10 % en arranque es normal, pero se mide y baja.

## Mantenimiento y automatización

- Preventivo por horas de máquina: lubricación, correas, filtros, calibración y revisión de husillos o cuchillas.
- Repuestos críticos en estantería: el que para la planta entera, siempre en stock.
- Una parada no planificada cuesta horas de producción más horas extra de recuperación, más el retraso con el cliente.
- Mantenimiento propio a partir de 10-15 máquinas; por debajo, servicio del proveedor con contrato de tiempo de respuesta.
- Automatizar compensa con piezas repetitivas, volumen estable y mano de obra escasa. Calcula recuperación = inversión / ahorro anual; por debajo de 3 años suele ser buena decisión.
- Riesgos: rigidez ante cambios de producto, dependencia de un solo cliente y coste de reprogramar.

## Personas, organización y normativa

- Polivalencia: cada operario debe cubrir 2-3 puestos; con uno solo, las vacaciones paran la planta.
- Turnos: el segundo turno baja el coste fijo por unidad, pero encarece primas nocturnas y mantenimiento.
- Prima por producción sola premia cantidad y rompe la calidad. Prima por unidades conformes, con umbral de rechazo, alinea.
- Normativa a comprobar por país y por actividad: seguridad de máquinas y marcado de conformidad, marcado de producto, licencia de actividad, residuos y vertidos, ruido y PRL. Confírmalo con tu asesor antes de comprar la máquina.

## KPIs

| Indicador | Referencia sana |
|---|---|
| Coste unitario | conocido por referencia y revisado al mes |
| Tasa de rechazo | por debajo del 2 % |
| OEE | 60-85 % según madurez |
| Cumplimiento de plazo | por encima del 95 % |
| Rotación de inventario | 4-12 veces al año según producto |
| Horas extra | por debajo del 5 % de las horas normales |
| Margen por pedido | medido, no estimado |

## Errores típicos

- Calcular el coste sin amortizar la máquina y sin repartir los fijos.
- Aceptar lotes pequeños sin cobrar el setup ni el cambio de utillaje.
- Prometer plazos sin colchón para averías, rechazos y vacaciones.
- Comprar máquina antes de tener pedidos que la llenen.
- Mejorar un proceso que no es el cuello de botella y esperar más producción.
- Fijar el precio con el coste del mejor mes y mantenerlo todo el año.
- Vender a un solo cliente que representa más del 50 % de la facturación.
- Premiar solo unidades producidas y descubrir el rechazo al mes siguiente.
- No registrar los defectos por causa y repetirlos cada lote.
- Guardar stock «por si acaso» y financiarlo con la caja del negocio.
- Automatizar antes de estabilizar el proceso manual: se automatiza el desorden.
- Ignorar la licencia de actividad o el marcado de producto hasta la primera inspección.

## Checklist antes de entregar

1. ¿El coste unitario incluye material con merma, mano de obra, máquina, energía, consumibles, calidad y embalaje?
2. ¿Los costes fijos están repartidos por unidad y se ve el efecto del volumen?
3. ¿El precio se ha comprobado a varios volúmenes, no solo al mejor mes?
4. ¿El setup está calculado y cobrado en lotes pequeños?
5. ¿Está identificado el recurso limitante y la inversión va dirigida a él?
6. ¿El tiempo de ciclo es el real, con OEE medido y no supuesto?
7. ¿Hay segundo proveedor o sustituto para cada materia prima crítica?
8. ¿El stock de seguridad está calculado con plazo y fiabilidad reales?
9. ¿Tolerancias, metrología y muestreo están definidos antes de producir?
10. ¿La tasa de rechazo y el coste de la no calidad se miden y tienen causa registrada?
11. ¿El plan de mantenimiento preventivo y los repuestos críticos están cubiertos?
12. ¿La automatización tiene cálculo de recuperación y riesgo de rigidez evaluados?

## Continuar el trabajo

- Estudio económico completo de la inversión: **estudios-factibilidad-inversiones**.
- Costes del país, salarios y entorno: **economia-negocios-erp**.
- Compras de máquinas, utillaje y consumibles: **compras-tiendas-online**.
- Nave, instalación eléctrica y adecuación del taller: **negocio-construccion**.
- Distribución y entrega del producto: **negocio-transporte-logistica**.
- Trazabilidad, pedidos y costes en el sistema: **construir-erp**.
