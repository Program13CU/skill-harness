---
name: integracion-apis
description: "Disena e integra APIs de terceros y propias: leer OpenAPI, autenticacion, paginacion, reintentos, idempotencia, webhooks y manejo de errores. Usala al conectar con un servicio externo, al publicar una API o al depurar una integracion que falla de forma intermitente."
category: datos
tags: ["api", "rest", "openapi", "webhooks", "oauth", "rate limit", "integracion"]
---

# Integracion de APIs

## Cuando usar
- Conectar tu sistema con un servicio externo (pagos, mensajeria, CRM, IA).
- Publicar una API que otros van a consumir.
- Una integracion falla a veces, o se rompe al cambiar de version.
- Hay que implementar webhooks o un cliente tipado.

## Antes de escribir codigo
1. **Lee la especificacion**: OpenAPI/Swagger si existe (`/openapi.json`, `/swagger.json`).
   De ahi salen tipos, campos obligatorios y codigos de error reales.
2. **Entiende el modelo de autenticacion**: API key en cabecera, Bearer JWT, OAuth2
   (con refresh), HMAC firmado. Cada uno tiene su caducidad y su rotacion.
3. **Limites**: peticiones por minuto, tamano maximo, ventanas de cuota, coste por llamada.
4. **Entornos**: sandbox, produccion, y claves distintas para cada uno.
5. **Versionado**: fija la version en la URL o cabecera; no consumas "lo ultimo".

## Cliente HTTP correcto
- **Timeout** de conexion (3-5 s) y de lectura (10-30 s). Sin timeout, una caida ajena
  cuelga tu servicio.
- **Reintentos con backoff exponencial + jitter** solo en errores transitorios
  (429, 500, 502, 503, 504, timeouts). Nunca reintentes un `400` ni un `POST` no idempotente
  sin clave de idempotencia.
- **Paginacion**: cursor si existe (mas estable que offset); agota paginas con limite duro.
- **Compresion** y `keep-alive` activados.
- **Trazabilidad**: guarda `request-id` de la respuesta y tu propio id de correlacion.

## Idempotencia y webhooks
- Enviar cabecera `Idempotency-Key` (UUID) en creaciones; el proveedor devuelve el mismo
  resultado si repites.
- Webhook entrante: **verifica la firma** (HMAC del cuerpo crudo con el secreto), comprueba
  la marca de tiempo contra replay, responde `2xx` rapido y procesa en cola.
- Guarda el `event.id` para no procesar duplicados: los webhooks se reintentan.

## Manejo de errores
| Codigo | Significado | Accion |
|---|---|---|
| 400 | peticion mal formada | corrige el payload; no reintentes |
| 401 / 403 | credenciales o permisos | refresca token; revisa scopes |
| 404 | recurso inexistente | no reintentes |
| 409 | conflicto | resuelve el estado, no repitas a ciegas |
| 422 | validacion | muestra el error de campo al usuario |
| 429 | rate limit | espera `Retry-After`, luego backoff |
| 5xx | fallo del proveedor | reintenta con backoff y alerta |

## Contrato de tu propia API
- Errores con forma estable: `{ "error": { "code", "message", "details" } }`.
- Nunca devuelvas trazas internas ni SQL al cliente.
- `GET` sin efectos; `POST` para crear; `PUT`/`PATCH` idempotentes; `DELETE` idempotente.
- Paginacion obligatoria en listados, con `limit` maximo.
- Documenta con OpenAPI generado desde el codigo, no a mano.

## Pruebas
- Coleccion reproducible (Postman/Insomnia/curl) por entorno.
- Test de contrato: falla si el proveedor cambia un campo que usas.
- Simula el proveedor con un mock para probar tus caminos de error (429, timeout, 500).

## Errores tipicos
- Reintentar a lo bruto y duplicar cobros o pedidos.
- Confiar en el `200` sin mirar el cuerpo (muchas APIs devuelven errores con 200).
- Parsear JSON sin validar tipos: un campo que pasa de numero a string rompe todo.
- Claves de API en el frontend o en el repositorio.
- Webhook sin verificacion de firma: cualquiera puede invocarte.

## Referencias
- OpenAPI 3.1: https://spec.openapis.org/oas/v3.1.0
- HTTP semantics (RFC 9110): https://www.rfc-editor.org/rfc/rfc9110
- OAuth 2.1 draft: https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/