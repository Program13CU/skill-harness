# Especificación — `appinventor-offline-mcp`

Servidor **MCP local por stdio** que expone a un agente de IA las capacidades de MIT App Inventor en modo offline (AI2Offline), trabajando sobre `.aia` en disco.

- **Implementación de referencia:** `skills/appinventor-offline/mcp/` (Node.js 20+, TypeScript, ESM).
- **Estado:** implementado y verificado contra proyectos reales de AI2Offline 7.8 (`plantillas.aia`, `gearpost.aia`, 80 componentes y 11 extensiones).
- **Licencia:** MIT.

---

## 1. Por qué un MCP propio

Los MCP públicos para App Inventor resuelven el problema **online**, no el offline.

| Proyecto | Cómo funciona | Por qué no sirve aquí |
|---|---|---|
| `appinventor-mcp` / `appinventor-axi`<sup>[1](#ref1)</sup> | Extensión de Chrome + demonio local + WebSocket `:8765`; controla la pestaña abierta en `ai2.appinventor.mit.edu` | Depende del editor online y de las tripas GWT/Blockly. Sus propios límites: *«It controls a live browser tab. It is not an offline App Inventor editor»* |
| `appinventor-autonomous`<sup>[2](#ref2)</sup> | Conduce el editor: diseñador, bloques, build de APK, emulador | Mismo enfoque de conductor del editor online |
| `AI2OfflineBuildTool`<sup>[3](#ref3)</sup> | Intenta compilar `.aia` offline | Su README marca como pendiente compilar proyectos de usuario: solo hace `aiplayapp.aia` |
| MCP basados en archivos `.scm`/`.bky` | Manipulan el ZIP en disco | El concepto es el correcto, pero asumen rutas y estructura de la versión online |

**Decisión:** operar sobre el **`.aia` exportado**, sin depender del navegador. Es la única interfaz estable y documentada que AI2Offline ofrece de verdad (§ 4.1 del `SKILL.md`: el almacén vivo del servidor es un blobstore de App Engine, no una carpeta).

**Coste asumido:** el ciclo incluye un paso manual (exportar/importar en el editor). **Beneficio:** cero dependencia de GWT, Blockly, Chrome o de la versión del servidor.

---

## 2. Arquitectura

```
┌──────────────┐   JSON-RPC 2.0 / stdio   ┌──────────────────────────┐
│  Cliente MCP │◄────────────────────────►│ appinventor-offline-mcp  │
│ (Claude,     │   newline-delimited      │  Node 20+ · ESM          │
│  Cursor,     │                          │                          │
│  VS Code…)   │                          │  config.ts  ─ guardas    │
└──────────────┘                          │  aia.ts     ─ ZIP, .scm  │
                                          │  bky.ts     ─ Blockly    │
                                          │  server.ts  ─ herramientas│
                                          └───────────┬──────────────┘
                                                      │ fs (sandbox)
                                                      ▼
                                    ┌─────────────────────────────────┐
                                    │ AI2_PROJECTS_DIR/*.aia          │
                                    │  youngandroidproject/…          │
                                    │  src/<pkg>/<Proyecto>/*.scm|bky │
                                    │  assets/…                       │
                                    └─────────────────────────────────┘
```

### 2.1 Decisiones de diseño

| Decisión | Alternativa descartada | Motivo |
|---|---|---|
| **stdio** | Streamable HTTP | Servidor local de un solo usuario: el cliente gestiona el ciclo de vida del proceso. Sin puertos, sin CORS, sin sesiones. |
| **Entrada = ruta a `.aia`** | Ruta a directorio de proyecto | El `.aia` es lo único que AI2Offline produce y consume de forma estable. |
| **SDK `@modelcontextprotocol/server` v2**<sup>[4](#ref4)</sup> | `@modelcontextprotocol/sdk` v1 | v2 es la línea estable, habla la revisión vigente y sirve también clientes antiguos. |
| **`jszip` en lugar de ZIP nativo** | Shell-out a `Expand-Archive` | Node no trae ZIP; PowerShell no preserva rutas POSIX y es frágil con nombres largos. |
| **Escritura sobre fichero nuevo** | Modificar in-place | Un `.aia` corrupto no se detecta hasta abrirlo en el editor; el original es la red de seguridad. |
| **Sin `outputSchema` en v0.1** | Structured output completo | El contenido textual ya es accionable y evita fricción de tipos; se añadirá cuando un cliente lo aproveche. |

### 2.2 Modelo de datos interno

`aia.ts` expone el `.aia` como un `JSZip` en memoria más utilidades que respetan el formato:

| Función | Contrato |
|---|---|
| `loadAia(buffer)` | Valida que es ZIP; devuelve `{ zip, entries }`. Lanza `AiaFormatError` si no lo es. |
| `scmToJson(texto)` | Extrae el JSON entre `$JSON` y `|#`, tolerando ficheros antiguos con bloque `$Properties` previo. |
| `jsonToScm(obj)` | Serializa como `#|\n$JSON\n{…}\n|#`, exactamente lo que emite `YoungAndroidProjectService`<sup>[5](#ref5)</sup>. |
| `walkComponents(props)` | Recorre `$Components` en profundidad; devuelve lista plana con `path`, `parent`, `children` y referencia **mutable** al nodo. |
| `readExtensions(aia)` | Lee `assets/external_comps/<id>/components.json` y resume tipo, versión, visibilidad, métodos, eventos y propiedades. |
| `validateAia(aia)` | Devuelve `ValidationIssue[]` con `severity`, `code`, `message`, `hint`. |

---

## 3. Catálogo de herramientas

Quince herramientas con prefijo `ai2_`. Convención de nombres: `snake_case`, verbo al final o al principio según el recurso (`ai2_read_screen`, `ai2_add_component`).

### 3.1 Resumen

| # | Herramienta | Tipo | `readOnlyHint` | `destructiveHint` |
|---|---|---|---|---|
| 1 | `ai2_list_projects` | lectura | ✅ | — |
| 2 | `ai2_project_info` | lectura | ✅ | — |
| 3 | `ai2_read_screen` | lectura | ✅ | — |
| 4 | `ai2_list_extensions` | lectura | ✅ | — |
| 5 | `ai2_list_assets` | lectura | ✅ | — |
| 6 | `ai2_read_asset` | lectura | ✅ | — |
| 7 | `ai2_validate_aia` | lectura | ✅ | — |
| 8 | `ai2_server_status` | lectura | ✅ | — |
| 9 | `ai2_create_project` | escritura | ❌ | ❌ |
| 10 | `ai2_add_component` | escritura | ❌ | ❌ |
| 11 | `ai2_add_blocks` | escritura | ❌ | ❌ |
| 12 | `ai2_write_screen` | escritura | ❌ | ✅ |
| 13 | `ai2_update_project_properties` | escritura | ❌ | ❌ |
| 14 | `ai2_import_asset` | escritura | ❌ | ❌ |
| 15 | `ai2_clear_blocks` | escritura | ❌ | ✅ |

Todas llevan `openWorldHint: false`: no hacen peticiones salientes salvo `ai2_server_status`, que solo habla con `127.0.0.1`.

---

### 3.2 Lectura

#### `ai2_list_projects`

**Descripción.** Lista los `.aia` de una carpeta dentro de `AI2_PROJECTS_DIR`. Es el punto de entrada: sin saber qué proyectos hay, cualquier otra llamada es a ciegas.

**Entrada**

```json
{
  "type": "object",
  "properties": {
    "directory":  { "type": "string",  "description": "Subcarpeta relativa a AI2_PROJECTS_DIR. Por defecto, la raíz." },
    "recursive":  { "type": "boolean", "default": false, "description": "Busca .aia también en subcarpetas (máx. 6 niveles)." }
  }
}
```

**Lógica.** Resuelve `directory` con la guarda de rutas; recorre con `readdirSync` y `withFileTypes`; filtra por extensión `.aia`; ordena por `mtime` descendente.

**Salida.** Tabla Markdown `| Fichero | Tamaño | Modificado |`, con rutas relativas a la raíz.

**Errores.** `ToolError` si la carpeta no existe o no es un directorio. Si no hay `.aia`, devuelve un texto con la instrucción de cómo exportar uno (no es error).

---

#### `ai2_project_info`

**Descripción.** Ficha del proyecto: `name`, `main`, `pkgName`, `aname`, versión, tema, `sizing`, `editManifest`, `cleartextTrafficPermitted`, número de pantallas, componentes totales, extensiones y recursos, más una tabla por pantalla.

**Entrada**

```json
{
  "type": "object",
  "properties": { "project": { "type": "string", "description": "Ruta del .aia relativa a AI2_PROJECTS_DIR (con o sin .aia)." } },
  "required": ["project"]
}
```

**Lógica.** Abre el ZIP → lee `project.properties` → `findScreens()` → por cada pantalla, `scmToJson` + `walkComponents` + `summarizeBlocks`. Los fallos por pantalla no abortan la ficha: se marca `(ilegible)`.

**Salida.** Markdown con dos tablas (claves y pantallas).

**Errores.** `ToolError` si falta el fichero. Aviso explícito si `project.properties` está vacío o ausente.

---

#### `ai2_read_screen`

**Descripción.** Devuelve el diseño de una pantalla y el resumen de sus bloques. Es la llamada que evita que el agente **invente nombres de componentes**.

**Entrada**

```json
{
  "type": "object",
  "properties": {
    "project": { "type": "string" },
    "screen":  { "type": "string", "default": "Screen1" },
    "includeRawJson": { "type": "boolean", "default": false, "description": "Añade el JSON completo del .scm." },
    "includeComponentProperties": { "type": "boolean", "default": true, "description": "Lista las propiedades de cada componente (HomeUrl, Text, Width…)." }
  },
  "required": ["project"]
}
```

**Lógica.** `findScreens` → `scmToJson` → `getFormProperties` → `walkComponents`. Para los bloques, `summarizeBlocks` cuenta bloques, detecta eventos (`<mutation … event_name="…">`), variables globales y tipos por frecuencia.

**Salida.** Secciones Markdown: propiedades de pantalla, tabla de componentes (`Nombre | Tipo | Versión | Padre | Hijos`), lista de propiedades por componente, y resumen de bloques.

**Errores.** `ToolError` con la lista de pantallas disponibles si el nombre no existe. Si no hay `.bky`, lo dice explícitamente.

---

#### `ai2_list_extensions`

**Descripción.** Lista las extensiones importadas con su identificador, tipo, versión, visibilidad y número de métodos/eventos/propiedades. Permite a un agente **conocer la API de una extensión sin internet**, leyendo el `components.json` que viaja en el `.aia`.

**Entrada**

```json
{ "type": "object", "properties": { "project": { "type": "string" } }, "required": ["project"] }
```

**Lógica.** Agrupa las entradas `assets/external_comps/<id>/…` por `<id>`; por cada una lee `components.json` (array de descriptores) y cuenta `methods`, `events`, `properties`.

**Salida.** Tabla `| Id | Tipo | Versión | Tipo de componente | Métodos | Eventos/Propiedades |`.

**Errores.** Ninguno propio: si faltan metadatos se informa `_(sin components.json)_`.

---

#### `ai2_list_assets`

**Descripción.** Lista los recursos de `assets/` con tamaño, incluyendo opcionalmente las extensiones. Sirve para comprobar que el HTML de un `WebViewer` viaja de verdad dentro del APK.

**Entrada**

```json
{
  "type": "object",
  "properties": {
    "project": { "type": "string" },
    "prefix":  { "type": "string", "description": "Filtra por prefijo de ruta, p. ej. \"assets/js\"." },
    "includeExtensions": { "type": "boolean", "default": false }
  },
  "required": ["project"]
}
```

**Lógica.** Filtra `entries` por `assets/`, excluye `assets/external_comps/` salvo que se pida, aplica el prefijo y ordena.

**Salida.** Tabla `| Ruta | Tamaño |`.

---

#### `ai2_read_asset`

**Descripción.** Devuelve el contenido de un recurso de texto (`.html`, `.css`, `.js`, `.json`, `.txt`). Rechaza binarios y trunca por `AI2_MAX_TEXT_BYTES`.

**Entrada**

```json
{
  "type": "object",
  "properties": {
    "project":  { "type": "string" },
    "path":     { "type": "string", "description": "Ruta interna, p. ej. \"assets/index.html\"." },
    "maxBytes": { "type": "integer", "minimum": 1, "maximum": 2000000 }
  },
  "required": ["project", "path"]
}
```

**Lógica.** Busca la entrada; si no existe sugiere rutas parecidas por `basename`; rechaza extensiones binarias conocidas; devuelve el texto en un bloque de código con aviso de truncado.

**Errores.** `ToolError` si no existe (con sugerencias) o si es un binario.

---

#### `ai2_validate_aia`

**Descripción.** Validador estructural. Es la herramienta que convierte «creo que está bien» en «está bien».

**Entrada**

```json
{ "type": "object", "properties": { "project": { "type": "string" } }, "required": ["project"] }
```

**Comprobaciones**

| Código | Severidad | Qué detecta |
|---|---|---|
| `MISSING_PROJECT_PROPERTIES` | error | Falta `youngandroidproject/project.properties` |
| `PROPERTIES_MISSING_KEY` | error / warning | Faltan `main`, `name` (error) o `source`, `assets`, `build`, `versioncode`, `versionname` (warning) |
| `MAIN_NOT_SCREEN1` | warning | `main` no apunta a `*.Screen1` |
| `NO_SCREENS` | error | Ningún `.scm` bajo `src/` |
| `NO_SCREEN1` | warning | No existe pantalla `Screen1` |
| `SCM_NO_HEADER` | warning | El `.scm` no empieza por `#|` |
| `SCM_NO_NAME` | error | `Properties` sin `$Name` |
| `SCM_NO_YAVERSION` | warning | Falta `YaVersion` |
| `COMPONENT_NO_NAME` / `COMPONENT_NO_TYPE` | error | Componente incompleto |
| `COMPONENT_DUPLICATE_NAME` | error | Nombre repetido (App Inventor compara sin distinguir mayúsculas) |
| `COMPONENT_NO_VERSION` | warning | Falta `$Version` |
| `SCM_INVALID` | error | JSON no parseable |
| `BKY_NO_XML_ROOT` / `BKY_UNCLOSED` | error / warning | `.bky` mal formado |
| `BKY_ABSENT` | info | Pantalla sin bloques |
| `YAIL_ABSENT` | info | Sin `.yail` — **es lo normal**, se genera al compilar |

**Salida.** Cabecera ✅/❌ con recuento, y listas por severidad. `isError: true` si hay algún `error`.

---

#### `ai2_server_status`

**Descripción.** Comprueba si el AI2Offline local está vivo. Solo hace peticiones a `127.0.0.1`.

**Entrada.** `{}` (sin argumentos).

**Lógica.**

1. `GET {AI2_SERVER_URL}/` con `AbortSignal.timeout(2500)`.
2. `GET {AI2_STARTER_URL}/ping/` — endpoint real de `aiStarter.py`<sup>[6](#ref6)</sup>, que responde `{"status":"OK","version":…}`.
3. Comprueba `AI2_INSTALL_DIR/war/WEB-INF/appengine-generated/local_db.bin`.

**Salida.** Tabla con el resultado de cada sonda y una nota explicando que los proyectos del editor **no** son ficheros sueltos.

**Errores.** No lanza: un fallo de conexión se reporta como `sin respuesta (ECONNREFUSED…)`.

---

### 3.3 Escritura (requieren `AI2_ALLOW_WRITE=1`)

Todas comparten: guarda `requireWrite` → `resolveInside` → escritura a **fichero nuevo** → revalidación → resumen con la ruta de salida.

#### `ai2_create_project`

```json
{
  "type": "object",
  "properties": {
    "projectName":    { "type": "string", "pattern": "^[A-Za-z][A-Za-z0-9_]{0,62}$" },
    "androidPackage": { "type": "string", "pattern": "^[a-z][a-z0-9_]*(\\.[a-z][a-z0-9_]*)+$" },
    "aiPackage":      { "type": "string", "pattern": "^[a-z][a-z0-9_]*(\\.[a-z][a-z0-9_]*)+$" },
    "appName":        { "type": "string" },
    "directory":      { "type": "string" }
  },
  "required": ["projectName"]
}
```

Genera `project.properties` + `Screen1.scm` + `Screen1.bky` con los valores por defecto verificados de AI2Offline (`YaVersion` 231, `$Version` 31, `cleartextTrafficPermitted=True`, `editManifest=False`, `main=<aiPackage>.<Proyecto>.Screen1`). **Falla si el destino ya existe** — no sobrescribe.

#### `ai2_add_component`

```json
{
  "type": "object",
  "properties": {
    "project":    { "type": "string" },
    "screen":     { "type": "string", "default": "Screen1" },
    "type":       { "type": "string", "description": "Button, WebViewer, HorizontalArrangement…" },
    "name":       { "type": "string", "description": "Nombre único del componente." },
    "parent":     { "type": "string", "description": "Contenedor padre; por defecto la pantalla." },
    "properties": { "type": "object", "additionalProperties": { "type": ["string", "number", "boolean"] } },
    "version":    { "type": "integer", "minimum": 1, "default": 1 },
    "output":     { "type": "string" }
  },
  "required": ["project", "type", "name"]
}
```

**Lógica.** Rechaza nombres inválidos (`^[A-Za-z][A-Za-z0-9_]{0,62}$`) y duplicados; localiza el contenedor o usa la raíz; normaliza `true/false` → `"True"/"False"`; asigna un `Uuid` de 32 bits con signo; inserta y revalida.

#### `ai2_add_blocks`

```json
{
  "type": "object",
  "properties": {
    "project":         { "type": "string" },
    "screen":          { "type": "string", "default": "Screen1" },
    "blocksXml":       { "type": "string", "minLength": 10, "description": "Uno o más <block> de nivel superior, sin <xml>." },
    "replaceExisting": { "type": "boolean", "default": false },
    "output":          { "type": "string" }
  },
  "required": ["project", "blocksXml"]
}
```

**Lógica.** `validateBlockFragment` (rechaza `<xml>`, `<yacodeblocks>`, `<?xml` y etiquetas desbalanceadas) → `insertBlocks` (inserta antes de `<yacodeblocks>`, o antes de `</xml>`) → recalcula el resumen → revalida.

**Por qué insertar antes de `<yacodeblocks>`.** Es el orden que usa App Inventor: los bloques de nivel superior cuelgan de `<xml>` y `<yacodeblocks>` cierra el documento.

#### `ai2_write_screen`

Reescritura completa de `.scm` y/o `.bky`. `destructiveHint: true` porque sustituye el diseño entero. Valida que `scmJson` sea un objeto con `Properties` y que `bky` tenga raíz `<xml>`.

#### `ai2_update_project_properties`

```json
{
  "type": "object",
  "properties": {
    "project":    { "type": "string" },
    "properties": { "type": "object", "additionalProperties": { "type": "string" } },
    "output":     { "type": "string" }
  },
  "required": ["project", "properties"]
}
```

Conserva comentarios y orden; valida las claves con `^[A-Za-z][A-Za-z0-9._-]*$`; avisa de que cambiar `pkgName` rompe la actualización de una app ya instalada.

#### `ai2_import_asset`

Copia un fichero local a `assets/`. **Rechaza nombres con separadores**: App Inventor aplana los recursos, así que `css/app.css` no es una ruta válida. Con `overwrite: false` por defecto.

#### `ai2_clear_blocks`

Vacía el `.bky` dejándolo válido. `destructiveHint: true`, `idempotentHint: true`.

---

## 4. Recursos y prompts

### 4.1 Recursos

| URI | Tipo | Contenido |
|---|---|---|
| `ai2://projects` | estático | Lista de `.aia` del directorio configurado |
| `ai2://reference/format` | estático | Referencia del formato `.aia` / `.scm` / `.bky` |
| `ai2://project/{project}` | plantilla | Ficha del proyecto |
| `ai2://project/{project}/screen/{screen}` | plantilla | JSON del `.scm` + resumen del `.bky` |

**Criterio tools vs. resources.** Un *recurso* es contenido identificable por URI que el cliente puede inyectar en contexto sin que el modelo decida llamar (ficha del proyecto, formato). Una *herramienta* es una acción con parámetros y validación (leer una pantalla concreta con opciones, escribir). Los recursos son de solo lectura por definición; todo lo que muta es herramienta.

### 4.2 Prompts

| Nombre | Argumentos | Para qué |
|---|---|---|
| `crear-app-webview` | `objetivo`, `pantalla?` | Guion de 7 pasos para montar una app con `WebViewer` + HTML/CSS/JS |
| `migrar-a-offline` | `proyecto` | Revisión de un `.aia` online antes de importarlo en AI2Offline |

Ambos codifican el conocimiento del `SKILL.md` en instrucciones ejecutables: qué herramienta llamar en cada paso y qué comprobaciones no se pueden saltar.

---

## 5. Seguridad

### 5.1 Modelo de amenazas

El usuario es local y de confianza; el riesgo real es **que un agente estropee un proyecto por accidente**, no un atacante remoto. Las defensas se centran en eso.

| Riesgo | Mitigación implementada |
|---|---|
| El agente sobrescribe el `.aia` bueno | `outputPath()` rechaza `output == input`; sin `output`, escribe `<nombre>.edit.aia` |
| El agente escribe fuera de la carpeta de proyectos | `resolveInside()` con `realpath` + comparación por prefijo con separador |
| Un `.aia` a medio descargar se interpreta como bueno | `loadAia` valida el ZIP y lanza `AiaFormatError` con pista |
| Escrituras silenciosas no deseadas | `AI2_ALLOW_WRITE` debe valer `1`; sin él las herramientas se niegan **explicando cómo activarlas** |
| Rutas con enlaces simbólicos | `realpathSync` cuando el fichero existe |
| Un `.aia` gigante agota la memoria | Límite de 512 MB antes de cargar |
| `ai2_read_asset` devuelve megabytes al contexto | `AI2_MAX_TEXT_BYTES` (256 KB por defecto) + aviso de truncado |
| Bloqueo de la UI por una petición colgada | `AbortSignal.timeout(2500)` en las sondas HTTP |

### 5.2 Lo que el servidor **no** hace

- **No ejecuta código.** No hay `child_process`, ni `eval`, ni `RunJavaScript` contra el editor.
- **No habla con el servidor de AI2Offline** salvo el `GET` de estado.
- **No toca el blobstore** del servidor (`war/WEB-INF/appengine-generated`): solo se consulta su existencia.
- **No descarga nada.** Sin red, sin telemetría, sin actualizaciones automáticas.

### 5.3 Endurecimiento recomendado en producción

1. `AI2_PROJECTS_DIR` apuntando a una carpeta dedicada, no a `C:\Users\<tú>`.
2. `AI2_ALLOW_WRITE=0` por defecto; activarlo solo en la sesión en la que se vaya a editar.
3. Copia de seguridad del `.aia` antes de lotes de cambios (el servidor no la hace).
4. Revisar `git diff`/historial de la carpeta de proyectos si está versionada.

### 5.4 Comparación con la alternativa CDP

Controlar el editor con **Chrome DevTools Protocol** (`chrome.exe --remote-debugging-port=9222`) permitiría manipular el diseñador en vivo sobre `localhost:8888`, pero:

- Depende de detalles internos de GWT y Blockly, que cambian entre versiones de AI2Offline.
- Exige lanzar Chrome con un flag y mantener una pestaña concreta abierta.
- Un fallo deja el proyecto en un estado intermedio sin validación posible.

Por eso el MCP **no** incluye herramientas CDP: si el usuario las quiere, deben ir en un servidor aparte y marcadas como experimentales.

---

## 6. Configuración

### 6.1 Variables de entorno

| Variable | Obligatoria | Por defecto | Descripción |
|---|---|---|---|
| `AI2_PROJECTS_DIR` | **Sí** | — | Raíz permitida para leer y escribir. El servidor **no arranca** sin ella. |
| `AI2_INSTALL_DIR` | No | — | Carpeta de AI2Offline (para `ai2_server_status`). |
| `AI2_ALLOW_WRITE` | No | `0` | `1` activa las herramientas de escritura. |
| `AI2_ALLOW_OUTSIDE` | No | `0` | `1` desactiva la guarda de rutas. **No recomendado.** |
| `AI2_SERVER_URL` | No | `http://127.0.0.1:8888` | Servidor de App Inventor. |
| `AI2_STARTER_URL` | No | `http://127.0.0.1:8004` | `aiStarter`. |
| `AI2_MAX_TEXT_BYTES` | No | `262144` | Tope de texto devuelto por `ai2_read_asset`. |
| `AI2_DEFAULT_PACKAGE` | No | `com.ai2offline.test` | Paquete Java para `ai2_create_project`. |

### 6.2 Registro en clientes

**Claude Desktop** — `%APPDATA%\Claude\claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "appinventor-offline": {
      "command": "node",
      "args": ["C:\\Users\\yo\\AppData\\Local\\dsh\\skills\\appinventor-offline\\mcp\\dist\\index.js"],
      "env": {
        "AI2_PROJECTS_DIR": "C:\\Users\\yo\\AppInventor",
        "AI2_INSTALL_DIR": "C:\\AI2Offline7.8",
        "AI2_ALLOW_WRITE": "0"
      }
    }
  }
}
```

**Cursor** — `.cursor/mcp.json` (misma forma, clave `mcpServers`).

**VS Code** — `.vscode/mcp.json` (clave `servers`, con `type`):

```json
{
  "servers": {
    "appinventor-offline": {
      "type": "stdio",
      "command": "node",
      "args": ["C:\\…\\mcp\\dist\\index.js"],
      "env": { "AI2_PROJECTS_DIR": "C:\\Users\\yo\\AppInventor" }
    }
  }
}
```

Notas de Windows:

- Usa **rutas absolutas**: el directorio de trabajo del servidor lanzado por el cliente no está garantizado.
- Si el cliente no resuelve el shim `.cmd` de `npx`, la variante es `"command": "cmd", "args": ["/c", "npx", "-y", "tsx", "…\\src\\index.ts"]` — Node documenta que `.bat`/`.cmd` no se lanzan sin terminal.
- Duplica las barras invertidas en JSON o usa `/`.

---

## 7. Compilación y despliegue

### 7.1 `package.json`

```json
{
  "name": "appinventor-offline-mcp",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "bin": { "appinventor-offline-mcp": "dist/index.js" },
  "scripts": {
    "build": "tsc -p tsconfig.json",
    "typecheck": "tsc -p tsconfig.json --noEmit",
    "start": "node dist/index.js",
    "dev": "tsx src/index.ts"
  },
  "dependencies": {
    "@modelcontextprotocol/server": "^2.4.0",
    "jszip": "^3.10.2",
    "zod": "^4.6.7"
  },
  "devDependencies": {
    "@types/node": "^24.0.0",
    "tsx": "^4.20.0",
    "typescript": "^5.9.0"
  },
  "engines": { "node": ">=20" }
}
```

### 7.2 `tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "lib": ["ES2022"],
    "rootDir": "src",
    "outDir": "dist",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src/**/*.ts"]
}
```

`"type": "module"` y `module: Node16` obligan a escribir las importaciones relativas con extensión `.js` (`import … from './aia.js'`), aunque el fichero fuente sea `.ts`.

### 7.3 Comandos

```powershell
cd <ruta>\skills\appinventor-offline\mcp
npm install
npm run build            # genera dist/
npm run typecheck        # solo comprobación de tipos
node dist\index.js       # arranque manual (espera JSON-RPC por stdin)
```

### 7.4 Verificación

Dos pruebas incluidas, sin dependencias de test externas:

```powershell
# 1) Solo lectura: contra proyectos reales
$env:AI2_PROJECTS_DIR = "C:\Users\yo\AppInventor"
node test\smoke.mjs

# 2) Escritura: crea y edita un proyecto en una carpeta temporal
$env:AI2_PROJECTS_DIR = "<carpeta-de-trabajo>\ai2-test"
$env:AI2_ALLOW_WRITE = "1"
node test\roundtrip.mjs
```

`smoke.mjs` comprueba el handshake, las 15 herramientas, recursos, plantillas y cinco lecturas reales. `roundtrip.mjs` crea un proyecto, le añade `WebViewer`, inserta bloques, cambia `project.properties`, valida el resultado y verifica que se rechazan las operaciones peligrosas (nombre duplicado, ruta que escapa del sandbox, sobrescritura del original).

Salida esperada: `TODO CORRECTO` y código de salida 0.

---

## 8. Errores y formato de respuesta

### 8.1 Dos niveles

| Nivel | Cuándo | Cómo se ve |
|---|---|---|
| **Protocolo** (JSON-RPC) | Argumentos que no validan contra `inputSchema`, método inexistente | El SDK responde `-32602` / `-32601`; el manejador **no** se ejecuta |
| **Herramienta** | Todo lo demás: fichero ausente, `.aia` corrupto, escritura deshabilitada | Resultado con `isError: true` y un texto accionable |

Se prefiere siempre el segundo: un error de herramienta el modelo lo lee y puede corregirse; un error de protocolo suele romper el turno.

### 8.2 Forma del error

```markdown
**Ya existe un componente llamado "WebViewer1" en Screen1.**

_Nombres en uso: WebViewer1, BtnEnviar, Label1._
```

`ToolError(message, hint)` produce ese par: **qué pasó** y **qué hacer**. Ejemplos reales:

| Situación | Mensaje | Pista |
|---|---|---|
| Sin `AI2_PROJECTS_DIR` | «Falta la variable de entorno AI2_PROJECTS_DIR.» | Ruta de ejemplo y aclaración de que no es la carpeta de instalación |
| Sin `AI2_ALLOW_WRITE` | «Escritura bloqueada: … está en modo de solo lectura.» | Cómo activar el flag y recordatorio de que nunca pisa el original |
| Ruta fuera del sandbox | «Ruta fuera del directorio de proyectos permitido: …» | Qué es `AI2_PROJECTS_DIR` y qué hace `AI2_ALLOW_OUTSIDE` |
| `.aia` no ZIP | «El fichero no es un ZIP válido…» | Detalle del parser |
| `.scm` sin `$JSON` | «El .scm no contiene la sección $JSON.» | Abrir la pantalla en el diseñador y reexportar |
| Asset inexistente | «El recurso "assets/index.htm" no existe…» | Rutas parecidas encontradas por `basename` |

### 8.3 Errores que **no** existen por diseño

- **«No se pudo escribir porque el editor está abierto»**: el servidor no toca el editor. Si un `.aia` está bloqueado por otro proceso, el error es del sistema de ficheros y se propaga tal cual.
- **«Conflicto de versión del proyecto»**: no hay control de versiones; el agente debe exportar antes de editar y comparar.

---

## 9. Extensión futura: hablar con el servidor local

AI2Offline sirve una aplicación web de App Engine. Si en el futuro se quiere **importar un `.aia` sin pasar por la UI**, el camino es descubrir los endpoints que usa el editor:

1. Abrir `http://localhost:8888` en Chrome con DevTools → **Network**.
2. Filtrar por `XHR`/`Fetch`.
3. Importar un `.aia` a mano y observar la petición resultante (familia `/ode/…`, típicamente `application/x-www-form-urlencoded` con el fichero en un campo multipart).
4. Repetir la petición con `curl` o `fetch` y comprobar que el proyecto aparece.

**Marcado como no verificado.** En esta especificación **no se afirma ningún endpoint concreto**: no se ha inspeccionado el tráfico del servidor de AI2Offline, y los nombres pueden cambiar entre versiones. Lo único verificado por código fuente son los endpoints de **aiStarter** en el puerto 8004 (`/ping/`, `/utest/`, `/echeck/`, `/start/`, `/emulatorreset/`, `/reset/`, `/replstart/<device>`), que sí implementa `ai2_server_status`<sup>[6](#ref6)</sup>.

Si algún día se añade esa capacidad, debe ir como **herramientas nuevas y opcionales**, con `openWorldHint: false` y una variable `AI2_SERVER_WRITE=1` separada: hablar con el servidor es un salto de confianza distinto de escribir un fichero.

---

## 10. Limpieza

`AI2OfflineBuildTool` y otros proyectos del ecosistema se han descartado deliberadamente por no soportar proyectos de usuario<sup>[3](#ref3)</sup>. La línea de evolución prevista:

| Versión | Alcance |
|---|---|
| 0.1 (actual) | Lectura + escritura de `.aia`, validación, estado del servidor |
| 0.2 | `outputSchema` + `structuredContent` en las herramientas de lectura; compresión selectiva al reescribir |
| 0.3 | Comparación entre dos `.aia` (`ai2_diff_projects`) para revisar cambios de un agente |
| 1.0 | Empaquetado seguro con copia de seguridad automática y `ai2_restore_backup` |

---

## Referencias

<a id="ref1"></a>**[1]** `appinventor-mcp` / `appinventor-axi` — <https://github.com/rhyumiranda/appinventor-mcp>
<a id="ref2"></a>**[2]** `appinventor-autonomous` — <https://github.com/reyi06/appinventor-autonomous>
<a id="ref3"></a>**[3]** `AI2OfflineBuildTool` — <https://github.com/jewelshkjony/AI2OfflineBuildTool>
<a id="ref4"></a>**[4]** MCP TypeScript SDK v2 (`@modelcontextprotocol/server`) — <https://github.com/modelcontextprotocol/typescript-sdk>
<a id="ref5"></a>**[5]** `YoungAndroidProjectService.java` (formato `"#|\n$JSON\n"`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/appengine/src/com/google/appinventor/server/project/youngandroid/YoungAndroidProjectService.java>
<a id="ref6"></a>**[6]** `aiStarter.py` (puerto 8004 y rutas) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/misc/emulator-support/aiStarter.py>
<a id="ref7"></a>**[7]** Especificación MCP vigente — <https://modelcontextprotocol.io/specification/2026-07-28>
<a id="ref8"></a>**[8]** AI2Offline en SourceForge — <https://sourceforge.net/projects/ai2offline/>