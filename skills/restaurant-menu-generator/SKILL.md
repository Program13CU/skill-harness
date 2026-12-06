---
name: restaurant-menu-generator
description: "Genera cartas de restaurante en PDF con marca, secciones por categoría, descripciones y precios, mediante la API de generación de documentos de Iteration Layer: bloques de contenido, estilos tipográficos y de tabla, cabecera y pie, y entrega del PDF en base64. Actívala con 'crear la carta en PDF', 'menú imprimible', 'carta con precios', 'genera el menú del restaurante' o 'PDF de la carta para imprimir'."
category: negocios-sectoriales
tags: ["restaurantes", "menu", "pdf", "documentos", "api", "maquetacion", "cartas"]
---

# Generador de cartas de restaurante

## Cuándo usar

- Hay que producir una carta imprimible o descargable con secciones, descripciones y precios.
- Frases típicas: «crear la carta en PDF», «menú imprimible», «carta con precios», «genera el menú del restaurante», «PDF de la carta para imprimir».
- Se necesita regenerar la carta por temporada, por localización de idioma o por canal (sala, delivery, web).
- Si el trabajo es de identidad visual y no de generación del documento, usa **sistemas-de-diseno**; si hay que encadenar la generación con otros sistemas, **integracion-apis**.

## Requisitos y coste

- Clave de API de Iteration Layer, obtenida en `platform.iterationlayer.com` (prueba de 7 días).
- Se consume la API de generación de documentos: **1 crédito por petición**.
- Endpoint: `POST https://api.iterationlayer.com/document-generation/v1/generate`, con `Authorization: Bearer <clave>` y `Content-Type: application/json`.
- La clave va en variable de entorno o gestor de secretos, nunca en el repositorio ni en el prompt del agente.

## Llamada directa

```bash
curl -X POST https://api.iterationlayer.com/document-generation/v1/generate \
  -H "Authorization: Bearer $IL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"format": "pdf", "document": { ... }}'
```

El cuerpo tiene siempre la misma forma: `format` (`pdf`) y `document` con `metadata`, `page`, `styles`, `footer` y `content`. Todo lo que no declares se queda con el estilo por defecto, así que declara al menos página, texto, titular y tabla.

## Estructura del documento

| Bloque | Para qué | Campos clave |
|---|---|---|
| `headline` | Nombre del restaurante y secciones | `level` (`h1`, `h2`), `text` |
| `paragraph` | Lema, aviso de alérgenos, notas de precio | `runs[].text` |
| `table` | Ítems con descripción y precio | `column_widths_in_percent`, `header.cells`, `rows[].cells` |
| `separator` | Separación entre secciones | sin campos |
| `image` | Logotipo o foto de plato | borde configurable en estilos |

- Cabecera y pie se declaran aparte del contenido: en el pie va dirección, teléfono y web.
- Las tablas son la pieza central de la carta: una por sección, con columnas de ítem, descripción y precio.
- Alinea el precio a la derecha (`horizontal_alignment: "right"`) en cabecera y en cada celda de precio.

## Página, estilos y jerarquía

| Ajuste | Valor de partida |
|---|---|
| Tamaño | A4 (`preset: "A4"`) |
| Márgenes | 72 pt por los cuatro lados |
| Texto | Helvetica 11 pt, interlineado 1.5, `#333333` |
| Titular | Helvetica 24 pt negrita, `#111111`, 12 pt antes y 6 pt después |
| Enlace | `#0066CC`, subrayado |
| Tabla | Cabecera `#333333` sobre `#FFFFFF`; cuerpo blanco con texto `#333333` |
| Bordes | Exterior `#CCCCCC` a 1 pt; interior `#EEEEEE` a 0.5 pt |
| Separador | `#CCCCCC` a 1 pt, 12 pt arriba y abajo |

Un restaurante con carta de una sola página admite más aire; uno con muchas secciones necesita 10-11 pt de cuerpo y menos espaciado. No mezcles familias tipográficas: si la marca pide una fuente propia, se aplica a titulares y cuerpo, no solo a uno.

## Contenido de una sección

```json
{"type": "headline", "level": "h2", "text": "Entrantes"},
{"type": "table", "column_widths_in_percent": [30, 45, 25],
 "header": {"cells": [{"text": "Plato"}, {"text": "Descripcion"}, {"text": "Precio", "horizontal_alignment": "right"}]},
 "rows": [
   {"cells": [{"text": "Burrata"}, {"text": "Tomate, albahaca, aceite"}, {"text": "EUR 16.00", "horizontal_alignment": "right"}]}
 ]},
{"type": "separator"}
```

Cada sección repite el patrón: titular `h2`, tabla, separador. Al final, una nota en `paragraph` con impuestos, propina y alérgenos.

## SDK y automatización

| Entorno | Uso |
|---|---|
| TypeScript | `new IterationLayer({ apiKey })` y `client.generateDocument({...})` |
| Python | `from iterationlayer import IterationLayer` y `client.generate_document(...)` |
| Go | `github.com/iterationlayer/sdk-go`, `client.GenerateDocument(...)` |
| n8n | Nodo comunitario `n8n-nodes-iterationlayer`, recurso Document Generation |
| Agente | Prompt con el esquema de bloques y la llamada a la herramienta |

- Instala el nodo comunitario en n8n autoalojado desde Settings > Community Nodes; en la nube, requiere nodos comunitarios verificados.
- En un agente, describe el esquema de bloques y deja que rellene secciones y precios; no le des la clave en el prompt.

## Respuesta y entrega

```json
{"success": true, "data": {"buffer": "JVBERi0xLjcK...", "mime_type": "application/pdf"}}
```

- El PDF llega en `data.buffer` codificado en base64: decodifícalo y guárdalo con extensión `.pdf` antes de abrirlo.
- Comprueba `mime_type` y el tamaño del binario resultante; un buffer vacío suele ser un error de validación del documento.
- Guarda junto al PDF el JSON de la definición: es la fuente reproducible de esa versión de la carta.
- Versiona por fecha y por canal: la carta de sala y la de delivery no llevan los mismos precios.

## Errores típicos

- Poner la clave de API en el código o en el repositorio.
- Olvidar declarar el estilo de tabla y quedarse con una tabla sin bordes ni alineación.
- Escribir los precios como número en lugar de texto con moneda y formato.
- No fijar `column_widths_in_percent` y dejar que la descripción aplaste el precio.
- Repetir el mismo texto de nota en cada sección en vez de usar una sola al final.
- Mezclar dos familias tipográficas y romper la jerarquía de la carta.
- Generar la carta sin revisar alérgenos ni aviso de impuestos y propina.
- Reutilizar el mismo JSON para sala y delivery con precios distintos.
- No versionar la definición y no poder reproducir la carta de la temporada pasada.
- Guardar el buffer base64 como texto en lugar de decodificarlo a PDF.

## Checklist antes de entregar

1. ¿La clave está en el entorno o en el gestor de secretos?
2. ¿Están declarados página, márgenes y tamaños de fuente?
3. ¿Cada sección tiene su titular y su tabla con columnas proporcionadas?
4. ¿Los precios llevan moneda, formato y alineación a la derecha?
5. ¿Hay una sola nota final con impuestos, propina y alérgenos?
6. ¿La tipografía es coherente en titulares, texto y tablas?
7. ¿Se revisó el PDF generado, no solo la respuesta de la API?
8. ¿El buffer se decodificó y el fichero se guardó con extensión correcta?
9. ¿El JSON de definición se guardó junto al PDF?
10. ¿La versión está identificada por fecha y por canal?
11. ¿Se comprobó el coste en créditos de la generación?
12. ¿Los textos están revisados ortográficamente antes de imprimir?

## Continuar el trabajo

- **negocio-restaurantes** para precios, escandallos y operación de la carta.
- **sistemas-de-diseno** para tokens de marca, tipografía y color de la carta.
- **diseno-ui** para jerarquía visual de la pieza impresa o digital.
- **integracion-apis** para autenticación, errores y reintentos de la API.
- **automatizacion-procesos** para regenerar la carta por temporada o por canal.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `restaurant-menu-generator` del repositorio
**iterationlayer/skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/iterationlayer/skills/HEAD/skills/generate-restaurant-menu/SKILL.md