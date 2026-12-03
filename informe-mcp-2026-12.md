# Informe técnico: Model Context Protocol (MCP) para un servidor local Node.js/TypeScript en Windows

**Fecha de consulta:** 2026-12-03 · **Revisión de protocolo vigente:** `2026-07-28`

## Nota metodológica (leer primero)

- `web_search` **no está disponible** en esta sesión (falla por falta de `DEEPSEEK_API_KEY`). Todo lo que sigue se obtuvo con `web_fetch` sobre documentación oficial, el repositorio de la especificación, npm y PyPI.
- **La documentación cambió de forma importante**: `modelcontextprotocol.io` sirve hoy la versión `2026-07-28` (rutas `/docs/2026-07-28/...` y `/specification/2026-07-28/...`). Casi todos los tutoriales de 2025 que circulan por blogs están desactualizados en un punto crítico: **el handshake `initialize` ya no existe en la revisión vigente**.
- `cursor.com` y `code.visualstudio.com` **no son accesibles desde este entorno** (403 / error de red). Por eso, el formato de `.cursor/mcp.json` y `.vscode/mcp.json` se documenta a partir de la **documentación oficial del SDK de TypeScript** (que los cubre explícitamente) y se marca como `[NO VERIFICADO]` todo detalle adicional (por ejemplo, `cwd`, o la ruta global de Cursor).
- Cada afirmación lleva su URL. Lo que no pude confirmar con una URL concreta está marcado `[NO VERIFICADO]`.

---

## 1. Qué es MCP

**Definición.** MCP es un protocolo abierto para conectar aplicaciones de IA ("hosts") con servidores que aportan contexto y acciones. Se compone de: la especificación, los SDK, las herramientas de desarrollo (MCP Inspector) y las implementaciones de referencia ([modelcontextprotocol.io/docs/2026-07-28/learn/architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture)). El alcance es **solo el intercambio de contexto**: MCP no dicta cómo la aplicación usa el LLM ni cómo gestiona ese contexto (misma URL).

**Arquitectura cliente-servidor y participantes.**

- **MCP Host**: la aplicación de IA que coordina y gestiona uno o varios clientes MCP (p. ej. Claude Desktop, VS Code).
- **MCP Client**: componente que mantiene **una** conexión dedicada con **un** servidor MCP.
- **MCP Server**: programa que provee contexto y capacidades a los clientes.

El host crea un cliente por cada servidor. Los servidores locales por `stdio` suelen servir a un único cliente; los remotos por Streamable HTTP sirven a muchos ([architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture)).

**Dos capas.**

- **Data layer**: protocolo JSON-RPC 2.0 con descubrimiento de versión/capacidades y las primitivas (tools, resources, prompts, notificaciones).
- **Transport layer**: `stdio` y Streamable HTTP; incluye framing y autorización.

**Capacidades que negocia cada lado (revisión 2026-07-28).** El servidor declara en `DiscoverResult` sus `capabilities` (`tools`, `resources`, `prompts`, `extensions`…); el cliente declara las suyas **en cada petición** dentro de `_meta` (`io.modelcontextprotocol/clientCapabilities`), típicamente `elicitation` ([architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture), [server-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts)).

**Primitivas.** Del lado servidor: **tools** (las controla el modelo), **resources** (las controla la aplicación) y **prompts** (los controla el usuario) ([server-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts)). Del lado cliente: **elicitation**. `roots`, `sampling` y `logging` están **deprecados** desde `2026-07-28` ([client-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/client-concepts), [deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)).

**Estatalidad.** En `2026-07-28` MCP es **stateless**: cada petición lleva toda la información necesaria (versión de protocolo y capacidades del cliente en `_meta`), y el servidor no infiere nada de peticiones previas ([architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture)).

---

## 2. Versiones del protocolo y soporte del SDK de TypeScript

### 2.1 Versión vigente

- **La versión actual es `2026-07-28`** ([docs/learn/versioning](https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning)). Formato `YYYY-MM-DD` = fecha del último cambio incompatible.
- Estados de una revisión: **Draft** (en progreso), **Current** (vigente, admite cambios compatibles), **Final** (cerrada) (misma URL).
- **Política de deprecación**: una feature deprecada permanece en la spec ≥12 meses (o ≥90 días en la excepción acelerada) antes de poder eliminarse ([versioning](https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning), [feature-lifecycle](https://modelcontextprotocol.io/community/feature-lifecycle)).
- Existe un **registro de features deprecadas** con la ruta de migración y la fecha mínima de eliminación ([deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)).

### 2.2 Historial de revisiones (verificado en los changelogs oficiales)

| Revisión | Cambios principales | Fuente |
|---|---|---|
| `2024-11-05` | Primera revisión publicada; transporte HTTP+SSE | [changelog 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/changelog) |
| `2025-03-26` | **Streamable HTTP** sustituye a HTTP+SSE; **framework de autorización OAuth 2.1**; *batching* JSON-RPC; **anotaciones de herramientas** (read-only/destructive); contenido `audio`; capability `completions` | [changelog](https://modelcontextprotocol.io/specification/2025-03-26/changelog) |
| `2025-06-18` | Elimina *batching*; **structured tool output**; **elicitation**; **resource links**; MCP servers como *OAuth Resource Servers* + RFC 8707; header `MCP-Protocol-Version` obligatorio en HTTP | [changelog](https://modelcontextprotocol.io/specification/2025-06-18/changelog) |
| `2025-11-25` | `icons`; consentimiento incremental de scopes vía `WWW-Authenticate`; **URL mode elicitation**; *tool calling* en sampling; OIDC Discovery; Client ID Metadata Documents; **tasks** experimentales; JSON Schema 2020-12 como dialecto por defecto | [changelog](https://modelcontextprotocol.io/specification/2025-11-25/changelog) |
| `2026-07-28` | **Protocolo stateless**: se elimina `initialize`/`notifications/initialized` y `Mcp-Session-Id`; aparece **`server/discover`**; **MRTR** (Multi Round-Trip Requests); **`subscriptions/listen`**; `resultType` obligatorio; se elimina resumability (`Last-Event-ID`); deprecación de **roots, sampling y logging**; SSE heredado reclasificado como Deprecated; política de códigos de error; `ttlMs`/`cacheScope`; `x-mcp-header` | [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |

### 2.3 Cambios clave de `2026-07-28` (detalle)

1. **Sin sesiones**: se elimina `Mcp-Session-Id` del transporte; `tools/list` y compañía ya no varían por conexión. El estado entre llamadas se pasa con *handles* opacos como argumentos normales ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [tools §state](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2. **Sin `initialize`**: la versión va en `_meta` (`io.modelcontextprotocol/protocolVersion`); desajuste ⇒ `UnsupportedProtocolVersionError` (-32022).
3. **`server/discover`**: RPC obligatorio del servidor que devuelve versiones soportadas, capacidades e identidad ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
4. **`subscriptions/listen`** reemplaza al GET SSE y a `resources/subscribe`/`unsubscribe`.
5. **MRTR**: las peticiones servidor→cliente (sampling, roots, elicitation) se sustituyen por un `InputRequiredResult` (`resultType: "input_required"`) con `inputRequests`, y el cliente **reintenta** la petición original con `inputResponses` y `requestState`.
6. **`resultType` obligatorio** en todos los resultados (`"complete"` / `"input_required"`). Los clientes deben tratar la ausencia del campo como `"complete"` (compatibilidad).
7. **Deprecaciones**: roots, sampling, logging; DCR (OAuth Dynamic Client Registration); transporte HTTP+SSE ([deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)).

### 2.4 Qué soporta el SDK de TypeScript

Hay **dos líneas** y esto es lo más importante para tu diseño:

| Línea | Paquete(s) npm | Versión actual | Spec que implementa |
|---|---|---|---|
| **v2 (estable)** | `@modelcontextprotocol/server` y `@modelcontextprotocol/client` | **2.4.0** (ambos) | **`2026-07-28`** + era *legacy* |
| **v1 (mantenimiento)** | `@modelcontextprotocol/sdk` | **1.32.2** | hasta `2025-11-25` |

- README de v2: *"v2 of the SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`), the stable release line, implementing the 2026-07-28 MCP spec"* ([README main](https://github.com/modelcontextprotocol/typescript-sdk)).
- v1: *"It implements the MCP spec up to 2025-11-25. Support for the 2026-07-28 spec is not planned for v1.x"*, con soporte de bugs/seguridad ≥6 meses tras el release de v2 (2026-07-27) ([README v1.x](https://github.com/modelcontextprotocol/typescript-sdk/blob/v1.x/README.md)).
- Versiones exactas: [`registry.npmjs.org/@modelcontextprotocol/server/latest`](https://registry.npmjs.org/@modelcontextprotocol/server/latest) → `2.4.0`; ídem `client` → `2.4.0`; [`@modelcontextprotocol/sdk/latest`](https://registry.npmjs.org/@modelcontextprotocol/sdk/latest) → `1.32.2`.
- **Eras**: el SDK v2 habla `legacy` (`2024-10-07`…`2025-11-25`, con `initialize`) y `modern` (`2026-07-28`). El **modo por defecto del cliente es `legacy`**; con `versionNegotiation: { mode: 'auto' }` sondea con `server/discover` y cae a `initialize` si hace falta ([protocol-versions.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/protocol-versions.md)).
- `serveStdio(factory)` sirve **ambas eras** desde la misma fábrica salvo que se pase `legacy: 'reject'` ([stdio.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/serving/stdio.md), [protocol-versions.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/protocol-versions.md)).
- SDKs oficiales y tiers: TypeScript, Python, C#, Go, Rust y Ruby son **Tier 1**; Java Tier 2; Swift/PHP/Kotlin Tier 3 ([docs/sdk](https://modelcontextprotocol.io/docs/2026-07-28/sdk)).

> **Consecuencia práctica:** si quieres soporte de la spec vigente, usa `@modelcontextprotocol/server@2.x`. Si necesitas compatibilidad con clientes antiguos que solo hablan `initialize`, el v2 ya la cubre por defecto en `serveStdio`.

---

## 3. Transportes

### 3.1 `stdio` (el que te interesa para Windows)

Reglas normativas ([spec stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)):

- El cliente **lanza el servidor como subproceso**; el servidor lee JSON-RPC de `stdin` y escribe en `stdout`.
- **Cada mensaje es una línea**: delimitados por saltos de línea y **MUST NOT contener saltos de línea embebidos**.
- El servidor **MAY** escribir UTF-8 en `stderr` para logs; el cliente **MAY** capturarlo/ignorarlo y **SHOULD NOT** asumir que `stderr` implica error.
- **El servidor MUST NOT escribir en `stdout` nada que no sea un mensaje MCP válido.** (Es la causa nº1 de servidores "rotos": un `console.log`.)
- El cliente **MUST NOT** escribir en `stdin` nada que no sea un mensaje MCP.
- El framing no depende de los streams: funciona igual sobre Unix sockets o TCP.
- **Cancelación**: `notifications/cancelled` (solo stdio; en HTTP se cierra el stream SSE).
- **Apagado**: el cliente cierra el `stdin` del hijo, espera su salida y, si no termina, lo mata. En **Windows**, donde no hay señales POSIX, la spec sugiere `TerminateProcess` o **Job Objects** ([stdio §shutdown](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)). Los servidores **SHOULD** salir cuando `stdin` llega a EOF.
- **Terminación inesperada**: el cliente **SHOULD** reiniciar el proceso; al ser stateless, las peticiones en vuelo se pierden y se reintentan.
- **Compatibilidad**: un cliente moderno **SHOULD** sondear con `server/discover` antes de cualquier otra petición; si el servidor responde con error desconocido (típicamente -32601/-32602) o no responde, se cae al `initialize` legacy.

**Ventajas para un servidor local en Windows:** sin red ni puertos (no hay firewall ni DNS rebinding), sin OAuth, ciclo de vida atado al host, permisos del usuario, latencia mínima ([architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture)).

**Problemas conocidos en Windows y cómo tratarlos:**

1. **`npx` no es un ejecutable nativo**: es un shim `.cmd`. Node documenta que en Windows los `.bat`/`.cmd` **no se pueden lanzar** con `execFile`/`spawn` sin terminal y hay que hacer `spawn('cmd.exe', ['/c', 'my.bat'])`, citando el nombre si contiene espacios ([Node.js child_process §Spawning .bat and .cmd files on Windows](https://nodejs.org/api/child_process.html#spawning-bat-and-cmd-files-on-windows)). De ahí el patrón `"command": "cmd", "args": ["/c", "npx", ...]` en clientes que no envuelven el spawn en un shell. **Nota:** los clientes modernos suelen resolverlo internamente; `[NO VERIFICADO]` que Claude Desktop lo requiera hoy.
2. **Directorio de trabajo indefinido**: la doc de debugging avisa de que el `cwd` de un servidor lanzado por un cliente "puede ser indefinido" y hay que **usar rutas absolutas** en la configuración ([debugging](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging)).
3. **Rutas con espacios**: en JSON, usa rutas absolutas y entrecomilla si van dentro de un shell; en `args` no hace falta comillas (van como elementos separados del array), pero sí escapar `\` como `\\` o usar `/` (la doc de MCP lo dice explícitamente: *"On Windows, remember to use double backslashes (`\\`) or forward slashes (`/`) in the JSON path"*) ([build-server](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server)).
4. **Matar el proceso hijo**: en Windows no hay `SIGTERM`; usa `TerminateProcess`/Job Objects o confía en el cierre de `stdin` ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)). Claude Code documenta que en Windows cierra `stdin` y, si el proceso sigue vivo 300 ms después, termina el árbol de procesos ([Claude Code MCP](https://code.claude.com/docs/en/mcp)).
5. **CRLF**: la spec exige mensajes sin saltos embebidos y delimitados por saltos de línea, pero **no** garantiza que los clientes toleren `\r\n`. Emite siempre `JSON.stringify(msg) + "\n"` (el SDK ya lo hace). `[NO VERIFICADO]` el comportamiento exacto de cada cliente con CRLF.
6. **Buffering**: si escribes `stdout` con buffering propio, haz `flush` por mensaje; con el SDK no es tu problema.

### 3.2 Streamable HTTP

Diseño en `2026-07-28` ([spec streamable-http](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)):

- **Un único endpoint** (p. ej. `https://example.com/mcp`) que acepta **POST**; cada mensaje JSON-RPC es un POST propio.
- El cliente **MUST** enviar `Accept: application/json, text/event-stream`.
- Respuesta a una *notification*: `202 Accepted` sin cuerpo. A una *request*: un JSON único **o** un stream SSE (`text/event-stream`) con notificaciones de la petición y la respuesta final.
- **Servidor → cliente** ya no se hace con peticiones sueltas: va embebido en `InputRequiredResult` (MRTR). Las notificaciones de cambio van por `subscriptions/listen`.
- Seguridad: validar `Origin` (403 si es inválido) para evitar **DNS rebinding**; en local, bind a `127.0.0.1`; autenticación recomendada con OAuth (misma URL).
- **Cambios de `2026-07-28`**: se elimina el endpoint GET, las sesiones (`Mcp-Session-Id`) y la resumabilidad (`Last-Event-ID`); un stream roto pierde la petición y el cliente debe reenviarla con un `id` nuevo ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).

**Lo que había antes (2025-03-26 → 2025-11-25)** y aún puedes encontrar en servidores desplegados: `Mcp-Session-Id` asignado por el servidor y terminado con `DELETE`, stream GET independiente para mensajes servidor→cliente, peticiones JSON-RPC del servidor en streams SSE y reanudación con `Last-Event-ID` ([streamable-http §Earlier revisions](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).

### 3.3 SSE heredado (deprecado)

HTTP+SSE de `2024-11-05`: GET para abrir el stream (evento `endpoint` inicial) + POST a ese endpoint. **Deprecado desde `2025-03-26`** y reclasificado como Deprecated en `2026-07-28`; se puede eliminar en una revisión futura. Migración: Streamable HTTP ([spec](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http), [deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)). En el SDK v2 el transporte SSE de servidor vive congelado en `@modelcontextprotocol/server-legacy/sse` ([troubleshooting](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/troubleshooting.md)).

---

## 4. Primitivas del servidor (y del cliente)

### 4.1 Tools — controladas por el modelo

Definición: interfaces con esquema que el LLM invoca; pueden tener efectos secundarios; pueden requerir consentimiento ([tools spec](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

Métodos: `tools/list` (paginado, cacheable) y `tools/call`.

Campos de una tool:
- `name` (1–128 chars; solo `A-Za-z0-9_-.`; único por servidor; **case-sensitive**),
- `title` (nombre legible),
- `description`,
- `icons`,
- `inputSchema` (JSON Schema 2020-12 por defecto; **MUST** ser un objeto válido; para tools sin parámetros se recomienda `{"type":"object","additionalProperties":false}`),
- `outputSchema` (opcional; JSON Schema del resultado estructurado),
- `annotations` (pistas de comportamiento).

**`outputSchema` + `structuredContent`.** Si declaras `outputSchema`, el servidor **MUST** devolver `structuredContent` que lo cumpla y el cliente **SHOULD** validarlo; por compatibilidad conviene devolver además el JSON serializado en un bloque `text` ([tools §structured content](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

**`annotations`.** El esquema `ToolAnnotations` sigue definiendo `readOnlyHint`, `destructiveHint`, `idempotentHint` y `openWorldHint` ([schema/2026-07-28/schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/schema/2026-07-28/schema.ts)); se introdujeron en `2025-03-26` ([changelog](https://modelcontextprotocol.io/specification/2025-03-26/changelog)). Ojo: la página de la spec de `2026-07-28` ya solo dice "`annotations`: Optional properties describing tool behavior" y **no las enumera**; el SDK v2 las acepta con esos nombres ([tools.md del SDK](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)). Semántica (según el esquema): `readOnlyHint` (default `false`), `destructiveHint` (default `true`), `idempotentHint` (default `false`, relevante solo si `readOnlyHint == false`), `openWorldHint` (default `true`). Los clientes **MUST** tratar las anotaciones como no confiables salvo que el servidor sea de confianza ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

**Estado entre llamadas.** Como no hay sesión, si necesitas estado (un "carrito", un cursor de importación) usa un **handle opaco** devuelto por una tool y pasado como argumento a la siguiente; documenta su caducidad en la descripción ([tools §state](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

### 4.2 Resources — controladas por la aplicación

Datos de solo lectura identificados por **URI** ([resources spec](https://modelcontextprotocol.io/specification/2026-07-28/server/resources)).

- `resources/list` (paginado), `resources/templates/list`, `resources/read`.
- Campos: `uri`, `name`, `title`, `description`, `icons`, `mimeType`, `annotations`, `size`.
- **Plantillas**: `uriTemplate` en formato **RFC 6570** (p. ej. `file:///{path}`, `users://{userId}/profile`), con `name`, `title`, `description`, `mimeType`, `annotations`.
- **Contenidos**: `text` o `blob` (base64), ambos con `uri` y `mimeType`.
- **Anotaciones** (compartidas con prompts y bloques de contenido): `audience` (`"user"`/`"assistant"`), `priority` (0.0–1.0), `lastModified` (ISO 8601).
- **Suscripciones**: `capabilities.resources.subscribe`; con `2026-07-28` se hace vía `subscriptions/listen` con `resourceSubscriptions`; `notifications/resources/updated` avisa del cambio.
- Esquemas de URI comunes: `https://` (solo si el cliente puede cargarlo por su cuenta), `file://`, `git://`, y esquemas propios RFC 3986.
- Errores: recurso inexistente ⇒ `-32602` (Invalid params); los clientes antiguos usaban `-32002`, que se acepta por compatibilidad.

### 4.3 Prompts — controlados por el usuario

Plantillas de mensajes que el usuario elige explícitamente (menús, *slash commands*) ([prompts spec](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts)).

- `prompts/list`, `prompts/get` (con `arguments`), autocompletado vía `completion/complete`.
- Definición: `name`, `title`, `description`, `arguments[]` (`name`, `description`, `required`), `icons`.
- Devuelve `messages[]` con `role` (`user`/`assistant`) y un bloque de contenido (`text`, `image`, `audio`, `resource_link`, `resource`).
- Errores: nombre inválido o argumentos faltantes ⇒ `-32602`.

### 4.4 Utilidades y primitivas del cliente

- **Logging**: `notifications/message` + `logging/setLevel`. **Deprecado en `2026-07-28`**: el nivel se pasa por petición en `_meta` (`io.modelcontextprotocol/logLevel`) y, en stdio, lo recomendado es **loguear a `stderr`** ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)).
- **Completion**: `completion/complete` para autocompletar argumentos de prompts y valores de recursos ([prompts](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts), [prompts.md SDK](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/prompts.md)).
- **Roots** (cliente): lista de directorios raíz que el servidor puede usar. **Deprecado**; alternativa: pasar directorios por parámetros de tools, URIs de resources o configuración del servidor.
- **Sampling** (cliente): el servidor pide al cliente una completion del LLM. **Deprecado**; alternativa: integrarse directamente con la API del proveedor. No hay reemplazo en el protocolo ([client-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/client-concepts)).
- **Elicitation** (cliente): el servidor pide información al usuario. Dos modos: **form** (esquema que el cliente renderiza y valida) y **url** (el usuario abre una URL; los datos nunca pasan por el cliente, apto para credenciales/OAuth). En `2026-07-28` se implementa con **MRTR**: el servidor responde `InputRequiredResult` (`resultType: "input_required"`) con `inputRequests`, y el cliente reintenta con `inputResponses` + `requestState` ([client-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/client-concepts)). Regla de privacidad: en modo form **no** se piden contraseñas, API keys, tokens ni datos de pago.

### 4.5 Tools vs Resources: cuándo usar cada una

| Criterio | Tool | Resource |
|---|---|---|
| Quién decide | El **modelo** | La **aplicación** (o el usuario) |
| Efecto | Acción, puede mutar estado | Lectura, solo datos |
| Identidad | `name` + `inputSchema` | `uri` + `mimeType` |
| Descubrimiento | `tools/list` | `resources/list` + `resources/templates/list` |
| Ejemplo | `send_email`, `create_issue` | `file:///repo/README.md`, `db://schema` |

Regla práctica: **si el usuario querría "adjuntarlo" al chat, es resource; si el modelo debe "hacer algo", es tool.** Un esquema de base de datos, un README o un JSON de configuración son resources; consultar la base o escribir el fichero son tools ([server-concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts)).

---

## 5. Ciclo de vida

### 5.1 Era `legacy` (2024-10-07 … 2025-11-25) — el "initialize" clásico

1. **`initialize`** (cliente → servidor): `protocolVersion`, `capabilities` (p. ej. `roots`, `sampling`, `elicitation`), `clientInfo` (`name`, `title`, `version`, `description`, `icons`, `websiteUrl`).
2. **Respuesta**: `protocolVersion` elegida, `capabilities` del servidor (`logging`, `prompts`, `resources` con `subscribe`/`listChanged`, `tools`, `tasks`…), `serverInfo`.
3. **`notifications/initialized`** (cliente → servidor).
4. **Operación**: solo se usan capacidades negociadas.
5. **Shutdown**: no hay mensaje específico; se cierra el transporte (en stdio: cerrar `stdin` del hijo, esperar, `SIGTERM`/`SIGKILL`).

Además: **timeouts** por petición con `notifications/cancelled`, y error de versión no soportada con `data.supported` / `data.requested` ([lifecycle 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)).

### 5.2 Era `modern` (`2026-07-28`) — sin handshake

- No hay `initialize` ni `notifications/initialized` ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
- **Cada petición** lleva en `_meta`:
  - `io.modelcontextprotocol/protocolVersion` (obligatorio),
  - `io.modelcontextprotocol/clientCapabilities` (obligatorio),
  - `io.modelcontextprotocol/clientInfo` (recomendado).
- Cada **resultado** lleva `resultType` (`"complete"` | `"input_required"`) y el servidor se identifica en `_meta.io.modelcontextprotocol/serverInfo`.
- **`server/discover`**: obligatorio en servidores; devuelve `supportedVersions`, `capabilities` e identidad. El cliente puede llamarlo para elegir versión o como sonda de compatibilidad ([versioning](https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning)).
- Si la versión no está soportada: **`UnsupportedProtocolVersionError` (-32022)** con la lista de versiones soportadas; el cliente reintenta con una común o falla.
- Una petición sin los campos obligatorios de `_meta` es *malformed*: **-32602**, y en HTTP `400 Bad Request` ([basic/index](https://modelcontextprotocol.io/specification/2026-07-28/basic/index)).
- **Compatibilidad**: el cliente moderno sondea con `server/discover`; si el servidor es legacy (error desconocido o silencio), cae a `initialize` ([stdio §backward compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio)).

**Manejo de capacidades:** declara solo lo que implementas; el receptor **MUST NOT** usar una capacidad no declarada. En `2026-07-28` las capacidades viajan por petición, así que pueden variar por credencial (p. ej. scopes), pero **no** por conexión ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

---

## 6. Tipos de contenido en resultados de tools

Un resultado de `tools/call` es `{ content: [...], structuredContent?, isError? }` ([tools §tool result](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)):

| Tipo | Campos | Notas |
|---|---|---|
| `text` | `type`, `text`, `annotations?` | Markdown o JSON serializado |
| `image` | `type`, `data` (base64), `mimeType`, `annotations?` | `mimeType` obligatorio |
| `audio` | `type`, `data` (base64), `mimeType`, `annotations?` | introducido en `2025-03-26` |
| `resource_link` | `type`, `uri`, `name`, `description?`, `mimeType?`, `annotations?` | el cliente hace `resources/read` si quiere el contenido |
| `resource` | `type`, `resource: { uri, mimeType, text \| blob }`, `annotations?` | contenido embebido, sin round-trip |

- Todos los tipos admiten **anotaciones** (`audience`, `priority`, `lastModified`) con el mismo formato que los resources.
- `structuredContent` es un **valor JSON cualquiera** (objeto, array, string, número, booleano o null) que cumple `outputSchema` si existe. No tiene relación con los "structured outputs" del LLM.
- `isError: true` marca error de ejecución (ver §7).

---

## 7. Errores

### 7.1 Códigos JSON-RPC estándar

`-32700` parse error · `-32600` invalid request · `-32601` method not found · `-32602` invalid params · `-32603` internal error ([basic/index §error codes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index)).

### 7.2 Partición del rango reservado (nuevo en `2026-07-28`)

- `-32000`…`-32019`: **legacy** (no asignar códigos nuevos; no asumir significado, salvo `-32002`).
- `-32020`…`-32099`: **reservado por la spec**. Definidos:
  - `-32020` `HeaderMismatch`
  - `-32021` `MissingRequiredClientCapability`
  - `-32022` `UnsupportedProtocolVersion`
- `-32002` (resource not found) queda como **tolerado en recepción**; el servidor debe responder `-32602`.
- Códigos nuevos propios: fuera del rango reservado JSON-RPC (`-32768`…`-32000`).

([basic/index](https://modelcontextprotocol.io/specification/2026-07-28/basic/index), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog))

El SDK añade `-32042` `UrlElicitationRequired` ([errors.md SDK](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/errors.md)).

### 7.3 Error de herramienta vs error de protocolo

| | Error de protocolo | Error de herramienta |
|---|---|---|
| Forma | respuesta `error` JSON-RPC | `result` con `isError: true` |
| Quién lo ve | el código del host | **el modelo** |
| Cuándo | tool desconocida, petición malformada, fallo del servidor | validación de entrada, fallo de API, regla de negocio |
| Recuperable por el modelo | rara vez | sí, con el texto adecuado |

Ejemplo de error de herramienta:

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "Invalid departure date: must be in the future. Current date is 08/08/2025." }],
    "isError": true
  }
}
```

Buenas prácticas ([tools §error handling](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [errors.md SDK](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/errors.md)):

1. **Errores de validación de entrada ⇒ error de herramienta**, no de protocolo (SEP-1303), para que el modelo se autocorrija.
2. El **texto del error es la única información** que el modelo recibe: incluye **qué falló y cómo arreglarlo** (ids válidos, rango permitido, fecha actual).
3. En resources/prompts **no hay canal `isError`**: lanza un `ProtocolError`; en el SDK, `ResourceNotFoundError` produce `-32602` con `data.uri`.
4. No filtres secretos, tokens ni rutas internas en los mensajes; no devuelvas stack traces al modelo.
5. Timeouts y cancelación: `notifications/cancelled` en stdio; cerrar el stream en HTTP.
6. Un handler de tool **nunca** produce error de protocolo: el SDK convierte cualquier excepción en `isError: true` (la única excepción es `UrlElicitationRequiredError`).

---

## 8. Registro en clientes (con foco en Windows)

### 8.1 Claude Desktop

Fichero: `%APPDATA%\Claude\claude_desktop_config.json` en Windows (`~/Library/Application Support/Claude/...` en macOS, `~/.config/Claude/...` en Linux) ([connect-local-servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)).

**Servidor Node compilado, ruta absoluta (recomendado en Windows):**

```json
{
  "mcpServers": {
    "weather": {
      "command": "node",
      "args": ["C:\\Users\\Administrador\\mcp-weather\\dist\\index.js"],
      "env": {
        "NWS_USER_AGENT": "mcp-weather/1.0 (tu-correo@example.com)"
      }
    }
  }
}
```

**Variante con `npx` (sin build, usando `tsx`):**

```json
{
  "mcpServers": {
    "weather": {
      "command": "npx",
      "args": ["-y", "tsx", "C:\\Users\\Administrador\\mcp-weather\\src\\index.ts"]
    }
  }
}
```

**Variante con `cmd /c` (si el cliente no resuelve el shim `.cmd` de `npx`):**

```json
{
  "mcpServers": {
    "weather": {
      "command": "cmd",
      "args": ["/c", "npx", "-y", "tsx", "C:\\Users\\Administrador\\mcp-weather\\src\\index.ts"]
    }
  }
}
```

Justificación del `cmd /c`: Node documenta que `.bat`/`.cmd` no se pueden lanzar directamente en Windows y hay que usar `cmd.exe /c` ([Node docs](https://nodejs.org/api/child_process.html#spawning-bat-and-cmd-files-on-windows)). **`[NO VERIFICADO]`** que la versión actual de Claude Desktop lo necesite; pruébalo primero sin `cmd /c`.

**Variante Python con `uv` (documentada oficialmente):**

```json
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": ["--directory", "C:\\ABSOLUTE\\PATH\\TO\\PARENT\\FOLDER\\weather", "run", "weather.py"]
    }
  }
}
```

> La doc advierte: puede hacer falta la ruta completa al ejecutable `uv` (sale con `where uv`), y en Windows hay que usar `\\` o `/` en las rutas ([build-server](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server)).

**Variante `uvx` (paquete publicado):** `{"command": "uvx", "args": ["<paquete-mcp>"]}` — patrón habitual, pero **`[NO VERIFICADO]`** para un paquete concreto en la doc oficial actual; usa `uv --directory ... run` si el servidor es local.

**Notas específicas de Windows:**

- Si aparece un error `ENOENT` con `${APPDATA}` en la ruta, añade el valor expandido en `env`: `"APPDATA": "C:\\Users\\<usuario>\\AppData\\Roaming"` ([connect-local-servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)).
- `npx` puede fallar si npm no está instalado globalmente; comprueba que existe `%APPDATA%\npm`.
- **`cwd` no está documentado** en `claude_desktop_config.json`; el `cwd` del servidor "puede ser indefinido", así que **usa rutas absolutas** ([debugging](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging)). **`[NO VERIFICADO]`** que Claude Desktop acepte una clave `cwd`.
- Para reiniciar de verdad: salir desde la bandeja del sistema (cerrar la ventana no basta) ([connect-local-servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)).
- Logs: `type "$env:AppData\Claude\logs\mcp*.log"` en PowerShell.

### 8.2 Cursor

`.cursor/mcp.json` en la raíz del proyecto, con clave **`mcpServers`** ([real-host.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/real-host.md)):

```json
{
  "mcpServers": {
    "weather": {
      "command": "npx",
      "args": ["tsx", "src/index.ts"]
    }
  }
}
```

En Windows, con ruta absoluta y `node`:

```json
{
  "mcpServers": {
    "weather": {
      "command": "node",
      "args": ["C:\\Users\\Administrador\\mcp-weather\\dist\\index.js"],
      "env": { "LOG_LEVEL": "debug" }
    }
  }
}
```

`[NO VERIFICADO]`: la ruta global `~/.cursor/mcp.json`, el soporte de `cwd`, y si Cursor en Windows necesita `cmd /c`. La doc de Cursor no fue accesible desde este entorno (403).

### 8.3 VS Code (GitHub Copilot)

`.vscode/mcp.json` en la raíz del workspace, con clave **`servers`** (no `mcpServers`) y `"type": "stdio"` ([real-host.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/real-host.md)):

```json
{
  "servers": {
    "weather": {
      "type": "stdio",
      "command": "npx",
      "args": ["tsx", "src/index.ts"]
    }
  }
}
```

Variante Windows con `node` y variables de entorno:

```json
{
  "servers": {
    "weather": {
      "type": "stdio",
      "command": "node",
      "args": ["C:\\Users\\Administrador\\mcp-weather\\dist\\index.js"],
      "env": { "NWS_USER_AGENT": "mcp-weather/1.0" }
    }
  }
}
```

Requiere VS Code ≥ 1.99 con la extensión GitHub Copilot y el chat en modo **Agent**; `MCP: List Servers` y `MCP: Reset Cached Tools` son los comandos útiles ([real-host.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/real-host.md)). `[NO VERIFICADO]`: `cwd` y la sintaxis exacta de `env` en VS Code (la doc oficial de VS Code no fue accesible).

### 8.4 Claude Code

```bash
claude mcp add weather -- npx tsx src/index.ts
```

o un `.mcp.json` en la raíz del proyecto (misma forma `mcpServers`):

```json
{
  "mcpServers": {
    "weather": {
      "command": "npx",
      "args": ["tsx", "src/index.ts"],
      "env": { "NWS_USER_AGENT": "mcp-weather/1.0" }
    }
  }
}
```

Detalles verificados: todo lo que va tras `--` es el comando de lanzamiento; Claude Code define `CLAUDE_PROJECT_DIR` en el entorno del servidor; los servidores de proyecto requieren aprobación; `claude mcp list` / `/mcp` muestran el estado ([Claude Code MCP](https://code.claude.com/docs/en/mcp)).

### 8.5 Resumen de claves por cliente

| Cliente | Fichero | Clave raíz | `type` |
|---|---|---|---|
| Claude Desktop | `%APPDATA%\Claude\claude_desktop_config.json` | `mcpServers` | no |
| Cursor | `.cursor/mcp.json` | `mcpServers` | no |
| VS Code | `.vscode/mcp.json` | `servers` | sí (`stdio`) |
| Claude Code | `.mcp.json` / `claude mcp add` | `mcpServers` | no |

---

## 9. SDK de TypeScript

### 9.1 Paquetes y versiones

- **v2 (recomendado, spec `2026-07-28`)**: `@modelcontextprotocol/server@2.4.0` + `@modelcontextprotocol/client@2.4.0` ([npm server](https://registry.npmjs.org/@modelcontextprotocol/server/latest), [npm client](https://registry.npmjs.org/@modelcontextprotocol/client/latest)).
- **v1 (mantenimiento, hasta `2025-11-25`)**: `@modelcontextprotocol/sdk@1.32.2`.
- Paquetes opcionales: `@modelcontextprotocol/node`, `-express`, `-fastify`, `-hono` (adaptadores finos) y `@modelcontextprotocol/server-legacy` (SSE y helpers OAuth congelados) ([README](https://github.com/modelcontextprotocol/typescript-sdk), [troubleshooting](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/troubleshooting.md)).
- **Requisitos**: Node.js **20+** ("Every `@modelcontextprotocol/*` package requires Node.js 20"), **ESM only** (`"type": "module"`) ([troubleshooting](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/troubleshooting.md), [first-server](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-server.md)).
- **Schemas**: Zod v4 (o cualquier librería compatible con [Standard Schema](https://standardschema.dev/): Valibot, ArkType). El SDK deriva el JSON Schema, valida y tipa el handler desde **un solo** `z.object(...)`.

### 9.2 APIs clave (v2)

| v1 | v2 |
|---|---|
| `server.tool(name, desc, shape, cb)` | `server.registerTool(name, config, cb)` |
| `server.resource(...)` | `server.registerResource(name, uriOrTemplate, config, cb)` |
| `server.prompt(...)` | `server.registerPrompt(name, config, cb)` |
| `new StdioServerTransport()` + `server.connect(t)` | `serveStdio(factory)` |
| `StreamableHTTPServerTransport` | `createMcpHandler(factory)` |
| `McpError` / `ErrorCode` | `ProtocolError` / `ProtocolErrorCode` |

`server.tool()` existía en v1 y **v2 lo sustituye por `registerTool`** (hay codemod) ([tools.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)). En v1 `registerTool` ya era la forma recomendada; `tool()` seguía disponible.

### 9.3 Servidor mínimo completo (tool + resource)

`src/index.ts` (probado contra la API documentada de v2):

```ts
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const NWS_API = 'https://api.weather.gov';

interface AlertsResponse {
  features: { properties: { event?: string; headline?: string } }[];
}

function createServer(): McpServer {
  const server = new McpServer({ name: 'weather', version: '1.0.0' });

  // --- TOOL: la controla el modelo ---
  server.registerTool(
    'get-alerts',
    {
      title: 'Get active weather alerts',
      description:
        'Get the active weather alerts for a US state. Use it when the user asks about ' +
        'weather warnings or advisories in a US state.',
      inputSchema: z.object({
        state: z.string().length(2).describe('Two-letter US state code, e.g. CA')
      }),
      annotations: { readOnlyHint: true, openWorldHint: true }
    },
    async ({ state }) => {
      const code = state.toUpperCase();
      const res = await fetch(`${NWS_API}/alerts/active?area=${code}`, {
        headers: { 'User-Agent': 'mcp-weather/1.0 (tu-correo@example.com)' }
      });
      if (!res.ok) {
        return {
          content: [{ type: 'text' as const, text: `NWS API error: HTTP ${res.status}. Retry later or check the state code.` }],
          isError: true
        };
      }
      const { features } = (await res.json()) as AlertsResponse;
      if (features.length === 0) {
        return { content: [{ type: 'text' as const, text: `No active alerts for ${code}.` }] };
      }
      const lines = features.map(f => f.properties.headline ?? f.properties.event ?? 'Unnamed alert');
      return { content: [{ type: 'text' as const, text: lines.join('\n') }] };
    }
  );

  // --- RESOURCE: la controla la aplicación ---
  server.registerResource(
    'about',
    'weather://about',
    { title: 'About this server', description: 'Data source and usage notes', mimeType: 'text/plain' },
    async uri => ({
      contents: [
        {
          uri: uri.href,
          mimeType: 'text/plain',
          text: 'Alert data comes from the US National Weather Service (api.weather.gov). US locations only.'
        }
      ]
    })
  );

  return server;
}

void serveStdio(createServer);
console.error('weather MCP server running on stdio');
```

Puntos verificados de este patrón: `registerTool(name, config, handler)` con `inputSchema` Zod; `registerResource(name, uri, config, readCb)` devolviendo `{ contents: [...] }` con `text` o `blob`; `serveStdio(factory)` como entrada stdio; **`console.error` para logs y nunca `console.log`** ([first-server](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-server.md), [resources.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/resources.md), [stdio.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/serving/stdio.md)).

Variante con **salida estructurada** (útil para que el cliente no tenga que parsear texto):

```ts
server.registerTool(
  'alerts-count',
  {
    description: 'Count active weather alerts for a US state',
    inputSchema: z.object({ state: z.string().length(2) }),
    outputSchema: z.object({ state: z.string(), count: z.number().int() })
  },
  async ({ state }) => {
    const count = 3; // ... tu lógica
    const output = { state: state.toUpperCase(), count };
    return {
      content: [{ type: 'text' as const, text: JSON.stringify(output) }],
      structuredContent: output
    };
  }
);
```

El SDK valida `structuredContent` contra `outputSchema` **en runtime** antes de enviarlo, y comprueba el tipo en compilación; con `outputSchema` tipado puedes omitir `content` y el SDK envía el JSON como bloque `text` ([tools.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)).

### 9.4 Cliente mínimo

```ts
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'my-first-client', version: '1.0.0' });

const transport = new StdioClientTransport({
  command: 'node',
  args: ['C:\\Users\\Administrador\\mcp-weather\\dist\\index.js']
});

await client.connect(transport);

const { tools } = await client.listTools();
console.log(tools.map(t => t.name));

const result = await client.callTool({ name: 'get-alerts', arguments: { state: 'CA' } });
for (const block of result.content) {
  if (block.type === 'text') console.log(block.text);
}

const { contents } = await client.readResource({ uri: 'weather://about' });
console.log(contents);

await client.close(); // termina el proceso hijo
```

([first-client.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-client.md))

> Por defecto el cliente v2 negocia la era **legacy** (`initialize`). Para forzar/sondear `2026-07-28`: `new Client(info, { versionNegotiation: { mode: 'auto' } })` ([protocol-versions.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/protocol-versions.md)).

### 9.5 `package.json` y `tsconfig.json`

```json
{
  "name": "mcp-weather",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "engines": { "node": ">=20" },
  "scripts": {
    "dev": "tsx src/index.ts",
    "build": "tsc -p tsconfig.json",
    "start": "node dist/index.js",
    "inspect": "npx @modelcontextprotocol/inspector node dist/index.js"
  },
  "dependencies": {
    "@modelcontextprotocol/server": "^2.4.0",
    "zod": "^4.2.0"
  },
  "devDependencies": {
    "@types/node": "^24.0.0",
    "tsx": "^4.20.0",
    "typescript": "^5.9.0"
  }
}
```

```json
{
  "compilerOptions": {
    "target": "ES2023",
    "lib": ["ES2023"],
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "types": ["node"],
    "rootDir": "src",
    "outDir": "dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "sourceMap": true
  },
  "include": ["src/**/*.ts"]
}
```

`"type": "module"` es obligatorio ("the SDK ships ES modules only") y Node 20+ es el mínimo ([first-server](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-server.md), [troubleshooting](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/troubleshooting.md)). El `tsconfig` concreto es **recomendación de ingeniería** (no hay uno canónico en la doc); `module: NodeNext` es lo coherente con ESM + Node.

### 9.6 Errores y validación en el SDK

- Argumentos inválidos → **resultado `isError: true`** con el mensaje de Zod (no excepción) ([tools.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)).
- Excepción en el handler → también `isError: true` con `error.message`.
- `ProtocolError(code, message, data?)` y `ProtocolErrorCode` (`ParseError`, `InvalidRequest`, `MethodNotFound`, `InvalidParams`, `InternalError`, `MissingRequiredClientCapability`, `UnsupportedProtocolVersion`, `UrlElicitationRequired`).
- `ResourceNotFoundError(uri)` → `-32602` con `data.uri`.
- Límites: `maxToolInputElements` (desactivado por defecto) y `maxRequestBodySize` (4 MiB por defecto en el transporte) ([tools.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)).

---

## 10. Seguridad para servidores locales

### 10.1 Modelo de confianza de `stdio`

> "the client and a stdio server share one trust domain… the protocol and the SDKs do not defend one against the other — a server already has code execution on your machine by virtue of being launched". El transporte **no es un sandbox** ([local-server-security](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/local-server-security)).

Amenazas que la guía oficial enumera: servidor malicioso (typosquatting), servidor que recolecta de más, dependencia comprometida, **catálogo de tools envenenado** (tool poisoning / shadowing, con *rug pull* si cambian las descripciones después de aprobarlo) y servidor/bridge vulnerable (misma URL).

### 10.2 Controles concretos

1. **Mínimo privilegio**: el servidor corre con tu cuenta; limita por diseño qué puede tocar. Directorios concretos, solo lectura cuando sea posible, sin herencia del entorno del shell (credenciales por servidor en `env`).
2. **Validación de entrada**: `inputSchema` Zod en cada tool; el SDK rechaza antes del handler. No confíes en `arguments` sin schema.
3. **No ejecutar comandos arbitrarios**: si necesitas un ejecutable, allowlist de comandos y argumentos, nunca `exec(userInput)`.
4. **Sandbox de rutas** (patrón oficial del SDK): resolver con `realpath` y comprobar prefijo antes de leer:

```ts
import { readFile, realpath } from 'node:fs/promises';
import path from 'node:path';

const DOCS_ROOT = path.resolve('./docs');

const requested = await realpath(path.join(DOCS_ROOT, String(file)));
if (!requested.startsWith(DOCS_ROOT + path.sep)) {
  throw new Error(`${uri.href} resolves outside the docs root`);
}
return { contents: [{ uri: uri.href, text: await readFile(requested, 'utf8') }] };
```

El `realpath` colapsa `..` y symlinks; comparar rutas reales, nunca las cadenas del cliente ([resources.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/resources.md)). La spec exige además sanear rutas para evitar *directory traversal* en resources `file://` ([resources §security](https://modelcontextprotocol.io/specification/2026-07-28/server/resources)).

5. **Límites de tamaño**: `maxToolInputElements`, `maxRequestBodySize`; límites propios en respuestas (no devolver blobs de 100 MB).
6. **Confirmación humana** para operaciones destructivas: `annotations: { destructiveHint: true }` + confirmación en el host; puede reforzarse con `elicitation` en el propio servidor.
7. **Gestión de tokens**: nunca en `args` ni en descripciones; en `env` por servidor; no loguear; rotar. En remoto, OAuth con Resource Indicators (RFC 8707) y validación de `iss` ([security_best_practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)).
8. **Si expones HTTP en local**: valida `Origin` (403 si es inválido) y `Host`, bind a `127.0.0.1`, autenticación; si no, DNS rebinding permite a una web hablar con tu servidor ([streamable-http §security](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
9. **Inyección de prompt**: el contenido que devuelve el servidor es entrada no confiable para el modelo; no devuelvas instrucciones ejecutables desde datos de terceros.
10. **Cadena de suministro**: fija versiones (`@modelcontextprotocol/server-filesystem@2.4.1` y no `@latest`), revisa procedencia y considera contenedor/VM para servidores de terceros ([connect-local-servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers), [local-server-security](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/local-server-security)).

Checklist oficial resumido: saber qué servidores tienes, eliminar los que no usas, fijar versiones, aislar terceros, credenciales por servidor, filesystem acotado, egress restringido, revisar descripciones de tools y re-aprobación cuando cambian ([local-server-security §checklist](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/local-server-security)).

---

## 11. Alternativa en Python

- **Paquete oficial**: `mcp` en PyPI, **versión 2.3.0** (publicada el 2026-10-02) ([pypi.org/project/mcp](https://pypi.org/project/mcp/)).
- **Requisitos**: el README declara **Python 3.11+**; la ficha de PyPI indica 3.10+ y clasificadores 3.10–3.14. **Discrepancia** entre README y PyPI; usa 3.11+ para curarte en salud ([README python-sdk](https://github.com/modelcontextprotocol/python-sdk), [PyPI](https://pypi.org/project/mcp/)).
- **Instalación**: `uv add "mcp[cli]"` (el extra `cli` añade `mcp dev`, `mcp run`, `mcp install`).
- **API v2** (sin `FastMCP` como nombre de clase; ahora `MCPServer`, con la misma familia de decoradores):

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"
```

- Inspector: `uv run mcp dev server.py`. Cliente: `from mcp import Client`, `client.call_tool(...)`, `result.structured_content` ([README](https://github.com/modelcontextprotocol/python-sdk)).
- **FastMCP**: el nombre histórico de la capa de alto nivel del SDK; hoy el SDK oficial expone `MCPServer`. Existe además el proyecto independiente **FastMCP**, cuya versión actual **`[NO VERIFICADO]`** (no pude consultar PyPI para `fastmcp` en esta sesión).
- **Pros de Python en Windows**: menos fricción con `uv`/`uvx` (ejecutable nativo, sin shims `.cmd`), arranque simple, ecosistema de datos. **Contras**: el SDK oficial va por detrás en la spec respecto a TS en algunos momentos, tipado menos estricto, y el empaquetado/`uv` añade otra herramienta al stack. **Pros de TS**: mismo lenguaje que el resto de tu app, Zod, tipos estrictos, v2 ya soporta `2026-07-28`, y es Tier 1. **Contras**: ESM obligatorio, Node 20+, y el problema de `npx`/`.cmd` en Windows.

---

## 12. Buenas prácticas de diseño de herramientas

1. **Nombres**: la spec **SHOULD** 1–128 caracteres, solo `A-Za-z0-9_-.`, sin espacios, únicos por servidor, *case-sensitive*; ejemplos válidos: `getUser`, `DATA_EXPORT_v2`, `admin.tools.list` ([tools §names](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). `snake_case` y `kebab-case` son **ambos válidos**; elige uno y sé consistente (la doc oficial usa `get-alerts` y `get_alerts` en distintos ejemplos). Añade `title` legible.
2. **Descripciones orientadas al agente**: qué hace, **cuándo usarla y cuándo no**, formato de salida, límites, y qué hacer en caso de error. Es lo único que el modelo ve junto al esquema; `.describe()` en cada campo de Zod se propaga al JSON Schema ([tools.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)).
3. **Granularidad atómica**: una tool = una operación. Evita `do_everything(mode: ...)`; compón tools pequeñas y encadenables.
4. **Idempotencia**: si la operación es reintentable, hazla idempotente y decláralo con `idempotentHint`; usa claves de idempotencia como argumento cuando el efecto no lo sea.
5. **Paginación**: usa `cursor`/`nextCursor` en `*/list` y en tools que devuelvan colecciones; no devuelvas 10 000 filas de golpe ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
6. **Salida estructurada y compacta**: prefiere `outputSchema` + `structuredContent` y un `text` resumen en Markdown/JSON; nunca blobs enormes ni base64 innecesario. Para datos grandes, devuelve un `resource_link` y deja que el cliente lea lo que necesite.
7. **Límites de contexto**: trunca con un mensaje explícito ("mostrando 50 de 1200; usa `offset`"), resume, y ofrece parámetros de filtrado.
8. **Orden determinista**: la spec **SHOULD** que `tools/list` sea determinista, para caché del cliente y *prompt caching* ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
9. **Errores accionables**: texto con la corrección posible (ver §7), sin secretos.
10. **Anotaciones honestas**: `readOnlyHint`/`destructiveHint`/`idempotentHint`/`openWorldHint` deben reflejar la realidad; los hosts las usan para auto-aprobar o pedir confirmación ([tools.md SDK](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md)).
11. **Estado explícito**: handles opacos con caducidad documentada, en vez de estado implícito de conexión ([tools §state](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
12. **Versiona y prueba**: MCP Inspector (`npx @modelcontextprotocol/inspector`) para probar sin host ([debugging](https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging)).

---

## Fuentes consultadas

**Documentación MCP (vigente, `2026-07-28`)**
- https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture
- https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts
- https://modelcontextprotocol.io/docs/2026-07-28/learn/client-concepts
- https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning
- https://modelcontextprotocol.io/docs/2026-07-28/sdk
- https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server
- https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers
- https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging
- https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/local-server-security
- https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices

**Especificación**
- https://modelcontextprotocol.io/specification/2026-07-28/changelog
- https://modelcontextprotocol.io/specification/2026-07-28/deprecated
- https://modelcontextprotocol.io/specification/2026-07-28/basic/index
- https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio
- https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
- https://modelcontextprotocol.io/specification/2026-07-28/server/tools
- https://modelcontextprotocol.io/specification/2026-07-28/server/resources
- https://modelcontextprotocol.io/specification/2026-07-28/server/prompts
- https://modelcontextprotocol.io/specification/2025-11-25/changelog
- https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle
- https://modelcontextprotocol.io/specification/2025-06-18/changelog
- https://modelcontextprotocol.io/specification/2025-03-26/changelog
- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/schema/2026-07-28/schema.ts
- https://modelcontextprotocol.io/community/feature-lifecycle

**SDK de TypeScript**
- https://github.com/modelcontextprotocol/typescript-sdk
- https://github.com/modelcontextprotocol/typescript-sdk/blob/v1.x/README.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-server.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-client.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/real-host.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/tools.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/resources.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/prompts.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/servers/errors.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/serving/stdio.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/serving/http.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/protocol-versions.md
- https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/troubleshooting.md
- https://registry.npmjs.org/@modelcontextprotocol/server/latest
- https://registry.npmjs.org/@modelcontextprotocol/client/latest
- https://registry.npmjs.org/@modelcontextprotocol/sdk/latest
- https://ts.sdk.modelcontextprotocol.io/v2/

**Clientes**
- https://code.claude.com/docs/en/mcp

**Python**
- https://pypi.org/project/mcp/
- https://github.com/modelcontextprotocol/python-sdk

**Otros**
- https://nodejs.org/api/child_process.html#spawning-bat-and-cmd-files-on-windows
- https://github.com/modelcontextprotocol/servers
- https://github.com/modelcontextprotocol/inspector

**No accesibles desde este entorno:** `https://cursor.com/docs/context/mcp` (403), `https://code.visualstudio.com/docs/copilot/customization/mcp-servers` (error de red).