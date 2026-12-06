---
name: negocio-ecommerce
description: "Analiza y monta un negocio de comercio electrónico: modelos (marca propia, multimarca, dropshipping, impresión bajo demanda, suscripción, marketplace), economía unitaria por pedido, adquisición y CAC, conversión, logística y devoluciones, plataformas, pasarelas y fraude, atención al cliente y KPIs. Úsala cuando pidan 'quiero montar una tienda online', 'qué margen deja el dropshipping', 'cómo calculo el CAC y el LTV', 'cuánto puedo pagar por clic', 'por qué me abandonan el carrito' o 'no me salen las cuentas con las devoluciones'."
category: negocios-sectoriales
tags: ["ecommerce", "tienda online", "cac", "ltv", "conversion", "logistica", "devoluciones", "pasarelas"]
---

# Negocio de comercio electrónico

## Cuándo usar
- Hay que decidir si abrir una tienda online, con qué modelo y con cuánto capital.
- La tienda vende pero no gana dinero y no se sabe si el problema es precio, envío o publicidad.
- Hay que fijar el coste de adquisición máximo por canal o decidir si escalar campañas.
- Hay que montar logística, devoluciones, pasarela de pago o atención al cliente.
- Frases que la activan: «quiero montar una tienda online», «qué margen deja el dropshipping», «cuánto puedo pagar por clic», «por qué me abandonan el carrito».
- Si el encargo es una tienda física con local, empieza por **negocio-comercio-minorista**; para el cuadro de mando, precios y flujo de caja, usa **economia-negocios-erp**.

## Modelos de negocio
| Modelo | Margen bruto | Capital necesario | Control | Riesgo principal |
|---|---|---|---|---|
| Marca propia (D2C) | 60-80 % | medio-alto: producto, stock y diseño | total sobre precio, marca y experiencia | stock parado y producto que no vende |
| Distribución multimarca | 20-40 % | medio: stock de varias marcas | medio: dependes de precios y stock del fabricante | guerra de precios y márgenes comprimidos |
| Dropshipping | 10-25 % | bajo | bajo: no controlas stock, plazo ni calidad | proveedor que falla, plazos largos, cuenta suspendida |
| Impresión bajo demanda | 40-60 % tras coste de impresión | bajo | medio: catálogo amplio sin stock | calidad y tiempos; el cliente reclama al vendedor |
| Suscripción | 60-85 % recurrente | bajo-medio | alto | churn: si el cliente se va al mes 2, no amortizas el CAC |
| Marketplace (como vendedor) | margen del producto − comisión 10-20 % | bajo si no hay stock propio | bajo: reglas, tarifas y cuenta de la plataforma | dependes de una cuenta que no es tuya |

- Regla: cuanto menos capital, menos control y menos margen. Elegir dropshipping no elimina el problema del stock, lo traslada a un tercero.
- Empieza con un catálogo corto (20-100 referencias) y demuestra que el pedido deja margen antes de ampliar.

## Economía unitaria: el pedido que gana o pierde dinero
Fórmula base: **margen de contribución = precio sin impuestos − coste del producto − comisión de pasarela − coste de envío y embalaje + lo que paga el cliente por el envío − coste esperado de devolución − CAC**.

Ejemplo completo (producto vendido a 39,90 € con IVA del 21 %; si el negocio no deduce ese IVA, es un coste más):

| Concepto | Importe |
|---|---|
| Precio con IVA | 39,90 € |
| Base sin IVA (21 %) | 32,98 € |
| Coste del producto | 12,00 € |
| Comisión de pasarela (2,5 % + 0,25 €) | 1,25 € |
| Envío y embalaje reales | 6,50 € |
| Envío cobrado al cliente | +3,95 € |
| Devoluciones (12 % de pedidos × 8 €) | 0,96 € |
| CAC de publicidad | 9,00 € |
| **Margen de contribución** | **7,22 € (18 % del PVP)** |

- **Umbral de rentabilidad**: con 3.000 € de costes fijos al mes, necesitas 3.000 / 7,22 ≈ 416 pedidos/mes solo para cubrir estructura. Con 300 pedidos/mes, pierdes dinero aunque la tienda "venda".
- **CAC máximo tolerable**: sin contar recompra, 16,22 € (el margen antes del CAC). Con dos compras por cliente, hasta ~32 €. Si el CAC real supera el margen de contribución de la vida del cliente, escalar publicidad acelera la quiebra.
- Envío gratis a partir de un importe: súbelo un 10-15 % por encima del ticket medio para que empuje al alza el carrito, y calcula el coste del envío dentro del margen.

## Adquisición: canales, CAC y LTV
| Canal | Coste típico | Cuándo tiene sentido |
|---|---|---|
| SEO | casi 0 por visita, 3-12 meses de trabajo | catálogo amplio con búsquedas reales de producto |
| SEM / shopping | 0,20-2 € por clic general; 1-5 € en categorías competidas | cuando el margen por pedido aguanta el clic |
| Redes y creadores | 10-25 % de comisión o canje + muestra | producto visual y audiencia afín |
| Marketplace | comisión 10-20 % por venta | validar demanda y ganar volumen rápido |
| Email y recurrencia | coste marginal casi nulo por envío | base de clientes propia y postventa |
| Referidos | incentivo de 5-10 € por cliente válido | producto de recomendación natural |

- **CAC real por canal** = (inversión del canal en el periodo + horas imputadas) / clientes nuevos atribuibles. Sin atribución, cada canal se atribuye la venta y tu CAC parece mejor de lo que es.
- **LTV** = margen de contribución por pedido × pedidos al año × años de vida del cliente. **Regla: LTV/CAC > 3** y recuperación del CAC en menos de 12 meses (mejor menos de 6 si hay recompra).
- Un canal con CAC alto puede seguir siendo bueno si trae clientes que repiten; mide la recompra a 90 días por canal antes de decidir presupuesto.

## Conversión
- Referencia: 1-3 % de conversión global (0,5-1 % en tráfico frío, 2-5 % en email, marca o clientes que repiten). Abandono de carrito: 60-80 %.
- **Ficha de producto que vende**: 4-8 fotos reales (producto en uso, escala y detalle), medidas y peso exactos, material, qué incluye, plazo de entrega con fecha, garantía y devoluciones, dudas frecuentes resueltas. Fotos del fabricante con producto distinto = devolución segura.
- **Precio y gastos de envío**: el coste de envío inesperado al final es una de las primeras causas de abandono. Muéstralo antes del checkout o dilo en la ficha.
- **Checkout**: cada campo extra cuesta conversión. Deja solo los datos imprescindibles, permite compra como invitado y muestra los medios de pago locales.
- **Prueba social**: reseñas con foto y fecha, número de pedidos enviados, devoluciones sin preguntas. Reseñas falsas se detectan y destruyen la marca.
- Mide por separado ficha vista → carrito → checkout → pago. La ficha que no se añade al carrito es un problema de producto o de precio, no de diseño.

## Logística y devoluciones
| Opción | Coste orientativo | Cuándo elegirla |
|---|---|---|
| Almacén propio | alquiler + personal + sistema; bajo por pedido si hay volumen | catálogo propio, control de calidad y stock, más de 200-300 pedidos/mes |
| Operador logístico (3PL) | 2-4 € por pedido preparado + almacenaje 3-8 €/m³/mes | picos, catálogo grande o sin espacio ni personal |
| Envío desde proveedor | incluido en el coste del producto, sin control | dropshipping con proveedor fiable y probado |

- Plazos: 24-72 h nacional es lo esperado en la mayoría de categorías; promete lo que cumples y avisa del retraso antes de que el cliente pregunte.
- **Tasa de devolución por categoría**: moda y calzado 15-30 %, electrónica 5-10 %, hogar y menaje 3-8 %, muebles 3-8 % (con coste de recogida alto).
- **Coste real de una devolución**: envío de vuelta (3-8 €), reacondicionamiento y reinspección (2-6 €), pérdida de valor si vuelve usado, y el coste del pedido original que ya pagaste.
- Política de devoluciones: 14-30 días, quién paga la vuelta según motivo (defecto siempre el vendedor), reembolso o cambio. Una política clara reduce reclamaciones; una política hostil reduce ventas.
- Embalaje: probado con caída. Cada rotura en el transporte cuesta el producto, el envío, la reposición y la reseña.

## Plataformas, catálogo y pasarelas
- **Plataforma**: SaaS tipo Shopify (30-40 €/mes + 2 % si no usas su pasarela), WooCommerce sobre hosting (10-40 €/mes) con más trabajo técnico, PrestaShop, o desarrollo a medida (20.000-150.000 € + 15-25 % anual de mantenimiento).
- Cuándo cambiar de plataforma: límites de catálogo o variantes, necesidad de lógica de precios propia, más de 2.000-3.000 pedidos/mes con procesos manuales, o integración con almacén que la plataforma no soporta. Cambiar por moda cuesta más que aguantar.
- **Catálogo**: cada producto con SKU único, variantes (talla, color) que comparten ficha, stock sincronizado entre canales y un solo maestro de datos. Vender lo que no tienes es la primera causa de cancelaciones.
- **Pasarelas y fraude**: comisión habitual 1,5-4 % + 0,20-0,35 €; ofrece tarjeta, transferencia, pago aplazado y el método local dominante. Verificación de CVV y autenticación reforzada; contracargos por debajo del 0,3-1 % de pedidos es tolerable, por encima la pasarela sanciona.
- **Impuestos y facturación**: el IVA depende del país del cliente y del producto; en ventas internacionales hay umbrales y regímenes especiales. No improvises cifras: confirma con un asesor fiscal qué aplicar y cómo facturar.

## Atención al cliente y reputación
- Tiempo de respuesta objetivo: menos de 24 h, y menos de 4 h en horario laboral. La consulta previa a la compra es una venta en riesgo, no una molestia.
- Entre el 30 y el 50 % de los tickets son "dónde está mi pedido": automatiza el aviso de envío con seguimiento y adelanta la respuesta.
- Plantillas por caso (envío, devolución, talla, avería) con hueco para lo específico. Una plantilla mal personalizada se nota y enfada.
- Reclamaciones: reconoce, da plazo concreto y cumple. Escala a reembolso antes de que llegue la reseña de una estrella; el coste de perder un cliente recurrente supera el del pedido.

## KPIs de referencia
| KPI | Cálculo | Referencia |
|---|---|---|
| AOV / ticket medio | ingreso / pedidos | depende del sector; compáralo contigo mismo mes a mes |
| Conversión | pedidos / sesiones | 1-3 % global |
| Abandono de carrito | carritos sin pago / carritos | 60-80 % |
| CAC | inversión de captación / clientes nuevos | debe ser < margen de contribución del primer pedido + recompra |
| LTV | margen de contribución × compras/año × años | LTV/CAC > 3 |
| Margen de contribución | ver economía unitaria | > 15-20 % del PVP para poder escalar |
| Tasa de devolución | pedidos devueltos / pedidos | 3-8 % general; 15-30 % moda |
| Contribución por canal | margen del canal − CAC del canal | decide el reparto de presupuesto |
| Recompra a 90 días | clientes que repiten / clientes nuevos | > 20-30 % si esperas LTV sano |

## Errores típicos
- Escalar publicidad con margen de contribución negativo: más pedidos, más pérdida.
- Olvidar el coste de la devolución al fijar el precio: es un coste cierto, no un imprevisto.
- Vender producto frágil con embalaje barato y descubrirlo en la primera rotura.
- Calcular el margen antes del CAC y creer que el pedido es rentable.
- Mezclar ventas con IVA y costes sin IVA: el margen baila y las decisiones salen mal.
- Comprar stock por un descuento del proveedor y no por rotación demostrada.
- No medir la contribución por canal y financiar el canal que más gasta en vez del que más deja.
- Depender de una sola cuenta, plataforma o proveedor sin plan alternativo.
- Regalar el envío sin calcular su coste dentro del precio.
- Usar fotos y datos del fabricante y recibir medidas o acabados distintos.
- Tener un checkout largo, sin compra como invitado y sin el medio de pago local.
- Ignorar los tickets de "dónde está mi pedido": son el aviso de un problema de logística.

## Checklist antes de entregar
1. ¿Está calculada la economía unitaria por pedido con todos los costes, incluido el CAC y la devolución esperada?
2. ¿Se conoce el número de pedidos mensuales necesarios para cubrir los costes fijos?
3. ¿Está fijado el CAC máximo por canal y el LTV/CAC resultante?
4. ¿Se mide la recompra a 90 días y la contribución real de cada canal?
5. ¿La ficha de producto tiene medidas, plazo, garantía, devoluciones y fotos propias?
6. ¿La tasa de conversión y el abandono de carrito se miden paso a paso?
7. ¿Está definida la política de devoluciones y su coste unitario?
8. ¿El embalaje está probado para el tipo de producto y el transporte?
9. ¿Hay un maestro de catálogo con SKU único y stock sincronizado entre canales?
10. ¿Están elegidas las pasarelas con sus comisiones y las reglas antifraude?
11. ¿Se ha confirmado con un asesor el IVA, la facturación y las ventas internacionales?
12. ¿Existe un plan B si el proveedor, la plataforma o la cuenta de marketplace fallan?

## Continuar el trabajo
- negocio-comercio-minorista
- pasarelas-de-pago
- gestion-seo
- economia-negocios-erp
- redes-sociales
- automatizacion-procesos
