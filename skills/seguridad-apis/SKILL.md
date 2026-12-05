---
name: seguridad-apis
description: "Evaluación de seguridad autorizada de APIs REST, GraphQL, WebSocket y SOAP en 10 fases: descubrimiento, autenticación (JWT/OAuth), autorización (BOLA/IDOR/BFLA), lógica de negocio, WebSocket, límites de tasa, exposición de datos e integración en CI/CD. Actívala al auditar o probar una API."
category: seguridad
tags: ["api-security", "graphql", "jwt", "oauth", "bola"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Seguridad de APIs

## Cuándo usar

- Pruebas de seguridad de APIs REST (guiadas por OpenAPI/Swagger o a ciegas).
- Auditoría de seguridad GraphQL (introspección, consultas por lotes, sobrecarga de alias).
- Pruebas de seguridad de WebSocket.
- Pruebas de autenticación JWT / OAuth 2.0.
- Detección de vulnerabilidades de autorización BOLA/IDOR/BFLA.
- Bypass de límites de tasa y pruebas de DoS.

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: leer `../field-journal/precedent-pentest.md` — confirmar que la operación está autorizada.
2. `NOW`: confirmar si la tarea entra en el ámbito de esta skill.
3. `NEXT`: leer `../tool-index.md` y validar herramientas y rutas reales.
4. `NEXT`: si falta una herramienta, invocar bootstrap; no adivines rutas.
5. `ACT`: entrar en el primer paso del flujo (10 fases) y ejecutar; no quedarse en la confirmación.

> Cubre los protocolos REST / GraphQL / WebSocket / SOAP. Metodología de 10 fases, del descubrimiento a la integración en CI/CD.

## Fase 1: descubrimiento y reconocimiento de API

- **Descubrimiento activo**: `Vespasian` (rastreo con navegador sin cabeza → genera automáticamente especificación OpenAPI 3.0 / GraphQL SDL); `Entropy --discover` (extrae endpoints de robots.txt + ficheros JS); `Kiterunner` / `ffuf` (fuerza bruta de rutas no documentadas); comprobar rutas habituales `/swagger.json`, `/openapi.json`, `/graphql`, `/api-docs`.
- **Introspección GraphQL (tres intentos)**: 1) consulta de introspección estándar; 2) consulta reducida (para saltar el bloqueo total del WAF); 3) solo `__schema { types { name } }` (sonda mínima).

## Fase 2: pruebas de autenticación

- **Análisis JWT (jwt_tool / Burp)**: ataque `alg:none` (cabecera `"alg":"none"` y firma vacía); confusión de clave (clave pública RS256 → clave simétrica HS256); fuerza bruta de clave HMAC débil (`jwt_tool -C -d wordlist.txt`); manipulación de expiración/claims (`exp`/`iat`/`sub`/`role`); inyección en `kid` (`../../etc/passwd` → bypass de la firma HMAC).
- **OAuth 2.0**: manipulación de `redirect_uri` → fuga del authorization code; CSRF por falta del parámetro `state`; fuga del token en la cabecera `Referer`; detección de ausencia de PKCE.
- **Autenticación GraphQL**: mutation por petición GET que salta la autenticación (CSRF); bypass de autenticación con consultas por lotes.

## Fase 3: pruebas de autorización (BOLA/IDOR/BFLA)

- **BOLA (bypass de autorización a nivel de objeto)**: recorrer IDs numéricos (`/user/1` → `/user/2` → `/user/3`); recorrer UUID; recorrer nombres de usuario/email; Burp Autorize con replay de doble sesión comparada.
- **BFLA (bypass a nivel de función)**: un usuario normal ejecuta APIs de administrador; cambio de método HTTP (GET → PUT → PATCH → DELETE); degradación de versión de API (`/v2/admin` → `/v1/admin`); inyección en operaciones por lotes (`{"users": [1,2,3]}` → `{"users": [1,2,3,admin_id]}`).
- Herramientas: Burp Autorize, AuthMatrix, Entropy (persona `malicious_insider`).

## Fase 4: GraphQL específico

- Fuga por introspección → detección de exposición de información.
- Sobrecarga de alias → DoS con 100+ alias.
- Consultas por lotes → DoS con 10+ consultas simultáneas.
- Repetición de campos → `__typename` × 500.
- Sobrecarga de directivas → `@skip`/`@include` recursivos.
- Consultas circulares → recursión de introspección profundamente anidada.
- Sugerencias de campos → fuga de información en mensajes de error.
- Exposición de GraphiQL/Playground → riesgo de IDE público.
- Mutaciones por GET → riesgo de CSRF.
- Modo tracing/debug → fuga de metadatos.
- Herramientas: FireTail, Escape DAST, api.sh (fases 1-3).

## Fase 5: validación de entrada en REST

- Cambio de método HTTP: GET→POST→PUT→DELETE→OPTIONS→PATCH.
- Manipulación de Content-Type: JSON→XML→multipart.
- Inyección NoSQL: `{"username": {"$gt": ""}}`.
- SSRF por parámetro de URL: URL de webhook / de avatar / de importación.
- XXE en endpoints XML.
- Contaminación de parámetros: `/api?role=user&role=admin`.
- Asignación masiva: añadir `is_admin: true` al cuerpo de la petición.

## Fase 6: lógica de negocio y pruebas diferenciales

- `Entropy compare`: diff v1 vs v2 de la API → cambios de código de estado, campos eliminados, regresiones de latencia.
- Pruebas de flujo multirrol: matriz de permisos admin/user/readonly.
- Manipulación de cupones/puntos/precio.
- Condiciones de carrera: pruebas de concurrencia para TOCTOU.

## Fase 7: pruebas de WebSocket

- Descubrimiento de endpoints.
- Inyección de mensajes (inyección de payload, contaminación de prototipos).
- Manejo de mensajes sobredimensionados.
- Confusión de tipos.
- Secuestro de WebSocket entre sitios (CSWH).

## Fase 8: límites de tasa y DoS

- Bypass de límites por cabeceras: `X-Forwarded-For`, `X-Real-IP`.
- Variantes de ruta: `/api/` → `/api` → `/Api/` → `/API/`.
- Slowloris para agotar con poco ancho de banda.
- DoS por anidamiento profundo de consultas por lotes en GraphQL.
- Pruebas con rotación de IP (pool de proxies ProxyCat).

## Fase 9: exposición de datos

- Exposición excesiva en respuestas: comparar lo que devuelve la API con lo que muestra la UI.
- Enumeración por paginación: `?page=1&limit=10000`.
- Fuga en mensajes de error: trazas de pila / rutas internas / errores SQL.
- Recorrido anidado en GraphQL para acceder a datos sin autorización.
- Exposición de endpoints sensibles en la especificación OpenAPI.

## Fase 10: integración en CI/CD

- `Entropy --ci --watch`: reejecutar automáticamente cuando cambie la spec.
- `Escape DAST`: bloquear el build automáticamente según umbral de severidad.
- Persistir los hallazgos como pruebas de regresión.
- `StackHawk` (orientado a desarrolladores, motor ZAP).

## Cadena de herramientas

| Herramienta | Uso | Obtención |
|------|------|------|
| Vespasian | Tráfico → especificación OpenAPI/GraphQL | GitHub: praetorian-inc/vespasian |
| Entropy | Escenarios de ataque generados por LLM, 5 personas | GitHub: arjinexe/entropy-chaos |
| Escape DAST | Pruebas de seguridad de lógica de negocio | escape.tech |
| api.sh | Pipeline de ataque de 8 fases, todos los protocolos | GitHub: Sharon-Needles/api |
| FireTail | 12 pruebas específicas de GraphQL | firetail.ai |
| jwt_tool | Pruebas completas de JWT | GitHub: ticarpi/jwt_tool |
| Burp Autorize | Comparación de autorización con doble sesión | Burp BApp Store |

## Referencias

- `references/rest-graphql-testing.md` — pruebas profundas de REST + GraphQL.
- `references/jwt-oauth-testing.md` — pruebas de seguridad de JWT + OAuth.

## Autocomprobación antes de declarar completado (MUST)

- [ ] ¿Ejecuté cada paso del flujo (no solo leí)?
- [ ] ¿Usé rutas reales de herramientas según `tool-index`?
- [ ] ¿Produje evidencia reproducible (comandos/scripts/capturas/informe)?
- [ ] ¿Completé y escribí los ítems del Checklist exigidos por RULES?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/api-security/SKILL.md
Licencia: MIT.
