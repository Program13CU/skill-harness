---
name: shopify-store-command-center
description: "Opera una tienda Shopify desde la línea de comandos contra la Admin API: pedidos e ingresos, niveles de inventario, fulfillment y seguimientos, catálogo y precios, clientes y analítica de 30 días, y comprobación de salud de la tienda. Actívala con 'cómo van los pedidos hoy', 'qué se está quedando sin stock', 'marca este pedido como enviado' o 'revisa la salud de la tienda'."
category: negocios-sectoriales
tags: ["shopify", "ecommerce", "inventario", "pedidos", "fulfillment", "analitica", "admin-api"]
---

# Centro de mando de una tienda Shopify

Consulta y operación de una tienda mediante la Admin API. Dos reglas antes de
tocar nada: las credenciales no se escriben en el chat ni en los artefactos, y
ninguna escritura se ejecuta sin confirmación y sin mostrar el antes y el después.

## Cuándo usar

- Revisar pedidos, ingresos del día, de 7 o de 30 días.
- Detectar productos agotados o con stock bajo.
- Ver pedidos sin enviar y seguimientos pendientes.
- Actualizar precios o inventario de variantes.
- Comprobar la salud de la tienda y la conectividad de la API.

Si el encargo es comprar en tiendas online, usa `compras-tiendas-online`; si es
la difusión del catálogo en redes, `redes-sociales`; si es la analítica de
negocio, `dashboard-builder`.

## Credenciales y conexión

Orden de resolución: configuración del complemento, luego variables de entorno,
luego un gestor de secretos como Doppler. Si tras recorrerlo todo siguen
faltando la URL o el token, se pasa al flujo de configuración.

```bash
SHOPIFY_BASE="https://${SHOPIFY_STORE}/admin/api/2024-10"
SHOPIFY_AUTH="X-Shopify-Access-Token: ${SHOPIFY_TOKEN}"

curl -s -H "$SHOPIFY_AUTH" "${SHOPIFY_BASE}/shop.json" | \
  jq '.shop | {name, domain, plan: .plan_display_name}'
```

- El token de la Admin API empieza por `shpat_`.
- Permisos habituales de una app privada: `read_orders`, `write_orders`,
  `read_products`, `write_products`, `read_customers`, `read_inventory`,
  `write_inventory`, `read_fulfillments`, `write_fulfillments`, `read_analytics`.
- Una respuesta 401 o 403 significa token inválido o sin permisos: se explica y
  se vuelve a pedir, no se reintenta en bucle.
- Si hay varias tiendas, cada una se trata por separado y se muestra el estado
  de su token antes de pedir datos.
- No se leen historiales de navegador, llaveros del sistema ni gestores de
  contraseñas del usuario sin permiso explícito para ello.

## Enrutado por argumento

| Entrada | Acción |
|---|---|
| vacío | Resumen compacto de la tienda |
| `orders` | Panel de pedidos e ingresos |
| `inventory` | Niveles de stock |
| `fulfillment` | Estado de envíos |
| `health` | Comprobación de salud |
| `products` | Catálogo y precios |
| `customers` | Estadísticas de clientes |
| `analytics` | Ingresos, ticket medio y más vendidos |
| `setup` | Configuración de credenciales |

## Pedidos e ingresos

```bash
TODAY=$(date -u +"%Y-%m-%dT00:00:00Z")

curl -s -H "$SHOPIFY_AUTH" \
  "${SHOPIFY_BASE}/orders.json?status=any&limit=50&order=created_at+desc" | \
  jq '{
    total: (.orders | length),
    today: ([.orders[] | select(.created_at >= "'"$TODAY"'")] | length),
    orders: [.orders[:10][] | {id: .order_number, status: .financial_status,
      fulfillment: .fulfillment_status, total: .total_price}]
  }'
```

Presenta siempre tres ventanas temporales (hoy, 7 días, 30 días) y el recuento
de pedidos junto al importe: un ingreso sin su número de operaciones engaña.

## Inventario

```bash
curl -s -H "$SHOPIFY_AUTH" \
  "${SHOPIFY_BASE}/products.json?limit=250&fields=id,title,status,variants" | \
  jq '[.products[] | {title, status,
    variants: [.variants[] | {sku, qty: .inventory_quantity, policy: .inventory_policy}]}]'
```

Umbrales del original: stock bajo por debajo de 10 unidades y agotado con 0 o
menos. `inventory_policy` decide si se puede seguir vendiendo sin existencias,
así que un agotado con política de venta permitida no es lo mismo que uno
bloqueado.

## Fulfillment y envíos

```bash
curl -s -H "$SHOPIFY_AUTH" \
  "${SHOPIFY_BASE}/orders.json?fulfillment_status=unfulfilled&status=open&limit=50" | \
  jq '[.orders[] | {id: .order_number, total: .total_price,
        items: [.line_items[] | {title, qty: .quantity}]}]'
```

- Para seguimientos, consulta los pedidos enviados ordenados por `updated_at` y
  extrae `tracking_number`, `tracking_url`, `tracking_company` y
  `shipment_status`.
- Si hay token de ShipBob, se cruzan los envíos en estado `Processing`.
- Antes de marcar un pedido como enviado, confirma el número de seguimiento y
  la transportista: es una escritura irreversible de cara al cliente.

## Productos y precios

```bash
curl -s -X PUT -H "$SHOPIFY_AUTH" -H "Content-Type: application/json" \
  "${SHOPIFY_BASE}/variants/${VARIANT_ID}.json" \
  -d '{"variant":{"id":'${VARIANT_ID}',"price":"'${NEW_PRICE}'"}}'
```

- Muestra el precio actual y el nuevo antes de aplicar el cambio.
- Un precio en la variante equivocada se propaga a todos los pedidos nuevos.
- La búsqueda por término filtra por título sobre la lista ya descargada.

## Clientes y analítica

- Clientes recientes con número de pedidos y gasto total.
- Mayores gastadores ordenados por `total_spent`.
- Ticket medio a 30 días: ingresos entre número de pedidos.
- Más vendidos: agrupa las líneas de pedido por título y suma cantidades.
- La analítica se calcula con pedidos pagados (`financial_status=paid`); los
  reembolsos y los pedidos cancelados falsean el ingreso si no se excluyen.
- En salud de la tienda revisa nombre, plan, divisa y zona horaria;
  conectividad de la API; tema activo; productos activos; pedidos de las últimas
  24 horas; y estado del límite de peticiones. Todo con la zona horaria de la
  tienda, no la del equipo.

## Errores típicos

- Mostrar importes sin indicar la divisa ni la zona horaria.
- Sumar pedidos reembolsados o cancelados como ingreso.
- Marcar un pedido como enviado sin seguimiento verificado.
- Cambiar un precio sin enseñar el valor anterior.
- Escribir el token en el historial del shell o en un informe.
- Pedir credenciales al usuario antes de buscar en la configuración y el entorno.
- Reintentar en bucle contra un 401 en lugar de explicar el fallo.
- Ignorar el límite de peticiones y recibir 429 a mitad de la consulta.
- Confundir stock bajo con agotado sin mirar la política de inventario.
- Aplicar cambios en varias tiendas a la vez sin separar los estados.

## Checklist antes de entregar

1. ¿Está claro con qué tienda y con qué credenciales se trabajó?
2. ¿La conexión se verificó con `shop.json` antes de operar?
3. ¿Los importes llevan divisa y las fechas, zona horaria?
4. ¿Los ingresos excluyen reembolsos y cancelaciones?
5. ¿El inventario distingue stock bajo, agotado y venta sin existencias?
6. ¿Los envíos pendientes muestran antigüedad, no solo el recuento?
7. ¿Toda escritura se confirmó y muestra el antes y el después?
8. ¿Los cambios de precio indican la variante exacta afectada?
9. ¿Se respetó el límite de peticiones de la API?
10. ¿El informe no contiene tokens ni datos personales innecesarios?

## Continuar el trabajo

- `compras-tiendas-online` para la experiencia de compra del lado del cliente.
- `redes-sociales` para la difusión del catálogo y las novedades.
- `crm-client-lifecycle` para la relación con el comprador recurrente.
- `dashboard-builder` para llevar estas métricas a un panel propio.
- `automatizacion-navegadores` si hay que operar el panel de administración.
- `advertising-compliance` para las promociones y sus condiciones legales.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `shopify-store-command-center` del repositorio
**davepoon/buildwithclaude** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/davepoon/buildwithclaude/HEAD/plugins/claude-ops/skills/ops-ecom/SKILL.md