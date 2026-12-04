---
name: compras-tiendas-online
description: "Encuentra productos por especificaciones en Alibaba, AliExpress, Temu y Shein: normaliza la ficha tecnica, construye la busqueda, compara precio real con envio y MOQ, y evalua muestras y proveedor. Usala cuando haya que localizar un articulo concreto al mejor coste total."
category: negocios
tags: ["alibaba", "aliexpress", "temu", "shein", "sourcing", "compras", "importacion"]
---

# Busqueda de productos en tiendas online

## Cuando usar
- Necesitas un producto con especificaciones concretas (potencia, tension, medida, material).
- Hay que comparar proveedores y coste total, no solo el precio de la ficha.
- Se evalua pedir muestra o si el proveedor acepta MOQ bajo.
- Se quiere seguir el precio de un articulo en el tiempo.

## Paso 1: normaliza la especificacion
Convierte el deseo en una ficha comparable. Ejemplo del enunciado: *inversor hibrido, entrada
24 V, salida 110 V, 3-4 kW*.

```
Producto:   inversor hibrido (hybrid inverter) / off-grid inverter
Entrada:    DC 24 V  (bateria)
Salida:     AC 110 V / 120 V, 50/60 Hz
Potencia:   3000-4000 W continuos  (pico >= 2x)
Forma onda: onda senoidal pura (pure sine wave)  <- imprescindible
Funciones:  MPPT, cargador, transferencia automatica
Certificados: UL/CE/FCC segun destino
Cantidad:   1 muestra + lote inicial
```

## Paso 2: construye los terminos de busqueda
- Traduce al **ingles tecnico** y al **chino simplificado** cuando busques en Alibaba:
  `hybrid inverter 24v 110v 3kw`, `纯正弦波 混合逆变器 24V 110V 3000W`.
- Usa el nombre de categoria, no la marca: las tiendas no usan tu vocabulario.
- Anade unidades en la forma local: `110V 60Hz` (EEUU) frente a `220V 50Hz`.
- Filtra por: rango de precio, MOQ, "ready to ship", pais de envio, valoracion.

## Paso 3: coste total, no precio
```
coste_total = precio_unitario * cantidad
            + envio (o flete si es pallet)
            + seguro
            + aranceles e IVA de importacion
            + tasa de despacho
            + ultima milla
```
- **MOQ** cambia el precio unitario: pide siempre precio por 1, 10 y 100.
- **Muestras**: muchos proveedores cobran la muestra y la descuentan del primer pedido. Pregunta.
- **Incoterms**: `EXW` (recoges tu), `FOB` (puerto origen), `DDP` (puerta destino, impuestos
  pagados). Compara siempre el mismo incoterm o el numero miente.
- En AliExpress/Temu/Shein el envio ya viene calculado: compara el precio **con envio al
  codigo postal real**, no el de la ficha.

## Paso 4: busca y verifica
1. Ejecuta la busqueda con 2-3 variantes de terminos.
2. Abre 5-10 fichas y descarta las que no cumplan un requisito duro (p. ej. onda modificada).
3. Comprueba en la ficha: potencia **continua** vs pico, eficiencia, certificados (con numero),
   garantia, y si el vendedor es fabricante u intermediario.
4. Pide el datasheet en PDF: si no lo tienen, no es fabricante.
5. Verifica el historial: antiguedad, transacciones, valoraciones con fotos reales.

## Paso 5: contacto con proveedor (plantilla)
```
Hola, necesito cotizar:
- Modelo/especificacion: ...
- Cantidad: 1 muestra, luego 50 unidades
- Destino: <pais, ciudad, codigo postal>
- Requisitos: certificado <X>, garantia <N> meses, manual en espanol
Preguntas:
1. Precio EXW y DDP para <cantidad>
2. MOQ y descuento por volumen
3. Coste y plazo de la muestra
4. Plazo de produccion y de envio
5. Certificados disponibles (adjuntar)
```

## Paso 6: seguimiento de precio
- Guarda la ficha (URL + captura con fecha) porque cambian el precio y el modelo.
- Un script de comprobacion periodica con Playwright y aviso por correo cuando baje.
- Ojo: las tiendas muestran precios distintos por region y por sesion.

## Errores tipicos
- Comparar precios con incoterms distintos.
- Confundir potencia pico con potencia continua.
- Olvidar aranceles e IVA y descubrir el coste real en la aduana.
- Comprar la muestra sin pedir datasheet ni certificados.
- Asumir que una foto de la ficha es el producto que llega.

## Referencias
- Incoterms (ICC): https://iccwbo.org/business-solutions/incoterms-rules/
- Alibaba sourcing: https://sourcing.alibaba.com/
- AliExpress: https://www.aliexpress.com/