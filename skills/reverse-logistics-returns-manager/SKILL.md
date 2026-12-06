---
name: reverse-logistics-returns-manager
description: "Gestión del ciclo completo de devoluciones: elegibilidad y RMA, inspección y gradación de condición, decisión de destino con economía de recuperación, reembolsos, detección de fraude, reclamaciones a proveedor y garantías. Úsala cuando haya que 'aprobar una devolución', 'decidir si se reacondiciona o se liquida', 'investigar un devolutor en serie', 'gestionar una RMA o una reclamación a proveedor' o 'resolver una excepción de política de devoluciones'."
category: negocios-sectoriales
tags: ["devoluciones", "logistica-inversa", "rma", "fraude", "reembolsos", "garantias", "proveedores", "ecommerce"]
---

# Devoluciones y logística inversa

El objetivo no es aceptar o rechazar devoluciones, sino recuperar el máximo valor sin castigar al cliente legítimo. Cada decisión se mide con tres tensiones: satisfacción contra margen, velocidad contra precisión de inspección y prevención de fraude contra fricción innecesaria.

## Cuándo usar
- Determinar si una devolución cumple la política y emitir la RMA.
- Inspeccionar mercancía devuelta y asignar una nota de condición.
- Elegir destino: reingreso, reacondicionado, liquidación, donación o destrucción.
- Investigar patrones de fraude o abuso de la política de devoluciones.
- Gestionar garantías, reclamaciones de defectos y cargos a proveedor.

Los sistemas implicados son OMS, WMS, RMS, CRM, plataformas antifraude y portales de proveedor. Si lo que hace falta es la operación de tienda o el catálogo, usa `shopify-store-command-center`; si es la relación con el cliente a lo largo de su vida, `crm-client-lifecycle`.

## Ciclo operativo
1. Recibir la solicitud y validar elegibilidad: ventana temporal, condición y restricciones por categoría.
2. Emitir la RMA con etiqueta prepagada o punto de entrega, según valor del artículo y motivo.
3. Recibir e inspeccionar en el centro de devoluciones y asignar nota de condición de A a D.
4. Enrutar al canal de destino con mejor recuperación económica.
5. Procesar reembolso o cambio, marcar anomalías para revisión antifraude y acumular lo recuperable del proveedor para reclamarlo dentro del plazo contractual.

## Política de devoluciones
| Supuesto | Ventana habitual |
|---|---|
| Mercancía general | 30 días desde la entrega |
| Electrónica | 15 días |
| Muebles y colchones | 30 a 90 días, con requisitos de condición |
| Perecederos | No admiten devolución |
| Compras navideñas (1 nov a 31 dic) | Hasta el 31 de enero; el pico llega a mediados de enero |

- **Condición:** la mayoría exige embalaje original, todos los accesorios y ninguna señal de uso más allá de la inspección razonable. Ahí están las disputas: retirar el film protector de una pantalla es alterar el producto, pero también es un desempaquetado normal.
- **Comprobante:** la búsqueda en TPV por tarjeta, número de fidelidad o teléfono ha sustituido al tique de papel. El tique de regalo da derecho a cambio o saldo al precio de compra, nunca a efectivo. Sin comprobante, el tope suele ser 50-75 USD por operación y 3 al año móvil, reembolsando al precio de venta más bajo reciente.
- **Cargos por reacondicionamiento:** 15 % en electrónica abierta, 20-25 % en pedidos especiales y voluminosos que exigen coordinación de recogida. Se condonan en producto defectuoso o error de preparación. Condenar 45 USD en un artículo de 300 USD con 28 % de margen cuesta más de lo que parece.
- **Devolución entre canales:** comprar en línea y devolver en tienda es lo esperado y lo más complejo. El reembolso debe usar el precio de compra original, no el de la estantería, y el inventario de tienda debe aceptar la unidad o marcarla para retorno al almacén central.
- **Internacional:** la devolución de aranceles exige prueba de reexportación dentro del plazo legal, de 3 a 5 años según el país. Si el envío supera el 40 % del valor del producto, ofrece reembolso sin devolución.

## Inspección y gradación
La tensión real es velocidad contra precisión: 30 segundos de inspección visual mueven volumen y dejan pasar defectos; 5 minutos de prueba funcional lo detectan todo y crean cuello de botella.

| Nota | Estado | Recuperación | Tiempo objetivo |
|---|---|---|---|
| A (como nuevo) | Embalaje intacto, accesorios completos, sin uso, pasa prueba funcional | 85-100 % del precio de venta | 45-90 s |
| B (bueno) | Desgaste cosmético leve, embalaje dañado o sin funda, funcional | 60-80 %; reempaquetar cuesta 2-5 USD | 90-180 s |
| C (aceptable) | Desgaste visible, falta algún accesorio de menos del 10 % del valor | 30-50 % en canales secundarios | 2-4 min si hay prueba |
| D (recuperable) | No funcional, muy dañado o sin piezas críticas | 5-15 % por piezas o materiales | Según despiece |

La electrónica de consumo exige prueba funcional (encendido, pantalla, conectividad) y añade 2-4 minutos por unidad. En textil se revisan manchas, olor, tejido deformado y etiquetas ausentes, con olfato a distancia de brazo y luz ultravioleta para manchas. Cosmética y cuidado personal casi nunca vuelven a stock una vez abiertos por normativa sanitaria.

## Decisión de destino
- **Reingreso como nuevo:** solo nota A con embalaje completo y pruebas funcionales o de seguridad superadas. Cuidado con reetiquetar o resellar: puede considerarse venta de usado como nuevo. Coste de 3-8 USD por unidad.
- **Reempaquetar y vender como producto abierto:** notas A con embalaje dañado y B. El coste de 5-15 USD debe justificarse con la diferencia de margen frente al canal inferior.
- **Reacondicionar:** viable si el coste es menor del 40 % del precio de venta reacondicionado y existe canal de venta. Necesita estación, repuestos y capacidad de reprobar.
- **Liquidar:** para notas C y algunas B. Canales: subastas por palé, mayoristas por peso en textil y por unidad en electrónica. Recuperación del 5-20 %. Mezclar categorías en un palé destruye valor: se paga al ritmo de la categoría peor.
- **Donar:** deducible a valor de mercado; interesa cuando ese valor supera la liquidación y hay base fiscal para aprovecharlo. Restringe la donación de marca que pueda acabar en canales de descuento.
- **Destruir:** obligatorio en producto retirado, falsificaciones detectadas en el flujo, residuos regulados (baterías, RAEE, mercancías peligrosas) y marca que no admite mercado secundario. Exige certificado de destrucción.

## Enrutado por categoría y nota
| Categoría | A | B | C | D |
|---|---|---|---|---|
| Electrónica | Reingreso tras prueba | Abierto o renovado | Reacondicionar si el retorno supera el 40 %, si no liquidar | Despiece o residuo electrónico |
| Textil | Reingreso si conserva etiquetas | Reempaquetar o outlet | Liquidar por peso | Reciclaje textil |
| Hogar y muebles | Reingreso | Abierto con descuento | Liquidar en local, sin envío | Donar o destruir |
| Salud y belleza | Reingreso si está precintado | Destruir por normativa | Destruir | Destruir |
| Libros y medios | Reingreso | Reingreso con descuento | Liquidar | Reciclar |
| Deportes | Reingreso | Abierto | Reacondicionar si el coste es menor del 25 % del valor | Piezas o donación |
| Juguetes | Reingreso si está precintado | Abierto | Liquidar | Donar si cumple seguridad |

## Detección de fraude
El fraude en devoluciones cuesta más de 24.000 millones de USD al año al comercio minorista estadounidense. El reto es detectar sin friccionar al cliente legítimo.

- **Uso y devolución:** comprar ropa, usarla en un evento y devolverla. Señales: devoluciones concentradas en fiestas, restos de desodorante, maquillaje en cuellos, tejido deformado. Contra-medida: luz ultravioleta y etiquetas RFID que el cliente no debe retirar.
- **Fraude de tique:** usar tiques encontrados, robados o fabricados para devolver producto robado en efectivo. Contra-medida: identificación en todo reembolso en efectivo, devolución al mismo medio de pago y límite por identidad.
- **Cambio de producto:** devolver una imitación, algo más barato o roto en el embalaje de lo comprado. Contra-medida: verificar número de serie, comprobar el peso esperado e inspeccionar a fondo antes de reembolsar.
- **Devolutores en serie y compra por tallas:** tasas superiores al 30 % de las compras o más de 5.000 USD al año. No todos son fraudulentos: hay indecisos y quien pide varias tallas a propósito, conducta legítima que a escala se ataja con recomendación de talla, probador aumentado, cambio gratuito y cargo por devolución, no con castigo. Segmenta por coherencia del motivo, condición al devolver y valor neto de vida tras devoluciones.
- **Arbitraje de precio:** comprar en promoción y devolver en otro momento o tienda buscando el precio lleno. La política debe atar el reembolso al precio real de compra; la devolución entre canales es el vector principal.
- **Crimen organizado:** operaciones coordinadas de robo y devolución. Señales: devoluciones de alto valor desde varias identidades en la misma dirección, categorías muy robadas y agrupación geográfica. Se escala a prevención de pérdidas.

## Puntuación de fraude

Puntúa cada devolución de 0 a 100; revisa desde 65 y retén el reembolso desde 80.

| Señal | Puntos |
|---|---|
| Número de serie que no cuadra en electrónica de alto valor | +40 |
| Peso del producto con más de un 5 % de diferencia | +25 |
| Tasa de devolución superior al 30 % en 12 meses | +15 |
| Devolución sin comprobante | +15 |
| Motivo cambiado entre la solicitud y la recepción | +10 |
| Varias devoluciones en la misma semana | +10 |
| Dirección de devolución distinta de la de envío | +10 |

## Recuperación con proveedores
- **Retorno a proveedor (RTV):** acumula unidades defectuosas hasta el mínimo del proveedor, que suele ser de 200-500 USD, pide número de autorización, envía al centro designado y sigue la emisión del crédito. Error habitual: dejar producto elegible en el almacén pasado el plazo, a menudo 90 días desde la recepción.
- **Reclamación por defectos:** cuando la tasa supera el umbral del acuerdo, normalmente del 2 al 5 %, se reclama el exceso con documentación por SKU: fotos, notas de inspección y quejas agregadas. La calidad del dato decide la recuperación.
- **Cargos a proveedor:** por errores suyos, como envío equivocado, etiquetado incorrecto o fallo de embalaje, se repercute el coste completo, incluido el transporte de retorno y la mano de obra. Requiere programa de cumplimiento con baremos publicados.
- **Crédito, sustitución o baja:** pide crédito si el proveedor es solvente; negocia sustitución si está en el extranjero y cobrar es difícil; si la reclamación es menor de 200 USD y el proveedor es crítico, valóralo en la siguiente negociación.

La regla es: crédito esperado por probabilidad de cobro mayor que mano de obra más transporte más coste de relación. Por encima de 500 USD siempre se persigue; entre 200 y 500 USD, si hay programa RTV y se pueden agrupar envíos; por debajo de 200 USD, agrupa hasta el umbral o compensa en el siguiente pedido. Con proveedor extranjero, sube el mínimo a 1.000 USD y suma un 30 % al tiempo de tramitación.

## Garantías
- La devolución es un derecho de reversión dentro de la ventana comercial; la garantía es la notificación de un defecto dentro de su periodo, de 90 días a toda la vida del producto. Sistemas, políticas y tratamiento financiero distintos.
- La responsabilidad del minorista cubre la ventana de devolución; la del fabricante cubre el periodo de garantía. La zona gris es el producto que falla una y otra vez: el cliente quiere el reembolso, el fabricante ofrece reparación y el minorista queda en medio.
- Las garantías extendidas se venden con márgenes del 30-60 % y las tramita el proveedor de la garantía; el minorista solo facilita la reclamación.

## Excepciones de política
Evalúa en este orden:

1. ¿El producto es defectuoso? Acéptalo sin mirar ventana ni condición: el problema es de la empresa, no del cliente.
2. ¿Es un cliente de alto valor, el 10 % superior por valor de vida? Acepta con reembolso estándar; la retención casi siempre compensa.
3. ¿La petición parece razonable a un observador neutral? Un abrigo devuelto en marzo tras comprarlo en noviembre se entiende; un bañador devuelto en diciembre comprado en junio, menos.
4. ¿Qué destino tendrá? Si es nota A y vuelve a stock, la excepción cuesta poco. Si es C o peor, cuesta margen real.
5. ¿Crea precedente? La excepción puntual y documentada casi nunca lo crea; la que se hace pública en redes, siempre.

## Casos límite
Firmware borrado con cientos de ciclos de batería tras un «defecto»; mercancía peligrosa devuelta sin embalaje homologado; retorno transfronterizo con aranceles ya pagados y sin documentación; creador de contenido que devuelve casi todo lo que usó para grabar; garantía reclamada sobre un producto modificado; devolutor en serie que además es cliente de alto valor; producto con retirada de seguridad activa, que va por el programa de retirada y no por devoluciones; y tique de regalo cuyo precio actual supera el de compra.

## Comunicación y escalado
- **Reembolso estándar y denegación:** el reembolso, cálido y breve, abre con el importe y el plazo. La denegación, empática y clara, explica la política concreta, ofrece alternativas (cambio, saldo, garantía) y da vía de escalado.
- **Retención por investigación:** neutral y factual, «necesitamos más tiempo para procesar su devolución», con plazo. Las palabras «fraude» o «investigación» no se dicen al cliente; los indicadores se documentan en la comunicación interna.

| Disparador | Acción | Plazo |
|---|---|---|
| Devolución de más de 5.000 USD en un artículo | Aprobación de supervisor antes de reembolsar | Antes de procesar |
| Puntuación de fraude de 80 o más | Retener reembolso y enviar a revisión | Inmediato |
| Contracargo abierto en paralelo | Detener el proceso y coordinar con pagos | 1 hora |
| Producto con retirada de seguridad | Derivar al coordinador de retiradas | Inmediato |
| Tasa de defecto del proveedor por encima del 5 % | Avisar a compras y gestión de proveedores | 24 horas |
| Tercera excepción de política en 12 meses | Revisión de responsable antes de conceder | Antes de procesar |

La cadena es: asociado, jefe de equipo en 2 horas, responsable de devoluciones en 8 horas, director de operaciones en 24 horas y dirección en 48 horas o ante cualquier artículo de más de 25.000 USD.

## Indicadores
| Métrica | Objetivo | Alerta |
|---|---|---|
| Tiempo de proceso, de recepción a reembolso | Menos de 48 h | Más de 96 h |
| Precisión de inspección en auditoría | Más del 95 % | Menos del 88 % |
| Tasa de reingreso a stock | Más del 45 % | Menos del 30 % |
| Detección de fraude confirmado | Más del 80 % | Menos del 60 % |
| Falsos positivos sobre clientes legítimos | Menos del 3 % | Más del 8 % |
| Recuperación de proveedor sobre lo elegible | Más del 70 % | Menos del 45 % |

## Errores típicos
- Reembolsar al precio de la estantería en vez del precio de compra original.
- Dejar producto elegible para RTV en el almacén más allá del plazo del proveedor.
- Mezclar categorías en un palé de liquidación y cobrar al ritmo de la peor.
- Reacondicionar sin comprobar que el coste cabe en el 40 % del precio de venta.
- Aceptar mercancía peligrosa sin el embalaje homologado y asumir la responsabilidad legal.
- Tratar un producto con retirada de seguridad como una devolución normal.
- Decir «fraude» o «investigación» al cliente en una retención.
- Decidir por tasa de devolución sin mirar el valor neto del cliente.

## Checklist antes de entregar
1. ¿Se validó la elegibilidad contra ventana, condición y categoría?
2. ¿La RMA lleva instrucciones de envío, plazo de reembolso y requisitos de condición?
3. ¿La inspección asignó una nota con criterio consistente y tiempo objetivo?
4. ¿El destino elegido maximiza la recuperación frente a su coste?
5. ¿Se puntuó el riesgo de fraude y se documentaron los indicadores en el expediente interno?
6. ¿El reembolso va al medio de pago original y al precio de compra?
7. ¿Se comprobó si el producto es recuperable del proveedor y dentro de plazo?
8. ¿Se comunicó el importe y el plazo antes de procesar?

## Continuar el trabajo
- `shopify-store-command-center`: para la operación de la tienda y el catálogo que originan la devolución.
- `crm-client-lifecycle`: para segmentar por valor de vida antes de decidir excepciones.
- `compras-tiendas-online`: cuando la compra y la relación con proveedores marcan la recuperación.
- `automatizacion-procesos`: para automatizar RMA, avisos y flujos de aprobación.
- `data-quality`: si los datos de devoluciones y SKU alimentan la puntuación de fraude.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `reverse-logistics-returns-manager-2` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/returns-reverse-logistics/SKILL.md