# appinventor-offline-mcp

Servidor **MCP local (stdio)** para leer y editar proyectos de **MIT App Inventor offline (AI2Offline)** en Windows, trabajando directamente sobre ficheros `.aia`.

No necesita internet, no abre puertos y no habla con el navegador: opera sobre el `.aia` que exportas desde el editor.

- **Especificación completa:** [`../references/mcp-appinventor-offline.md`](../references/mcp-appinventor-offline.md)
- **Skill que lo acompaña:** [`../SKILL.md`](../SKILL.md)

---

## Requisitos

| Requisito | Versión |
|---|---|
| Node.js | 20 o superior |
| AI2Offline | cualquiera reciente (probado con 7.8) |
| Un proyecto `.aia` | exportado desde el editor |

## Instalación

```powershell
cd <ruta>\skills\appinventor-offline\mcp
npm install
npm run build
```

Se genera `dist/index.js`. Compruébalo:

```powershell
node dist\index.js
# imprime en stderr la carpeta de proyectos y el estado de escritura, y queda
# esperando JSON-RPC por stdin (Ctrl+C para salir)
```

## Configuración

La única variable obligatoria es **`AI2_PROJECTS_DIR`**: la carpeta donde guardas tus `.aia` exportados. **No** es la carpeta de instalación de AI2Offline.

| Variable | Por defecto | Para qué |
|---|---|---|
| `AI2_PROJECTS_DIR` | *(obligatoria)* | Raíz permitida de lectura y escritura |
| `AI2_INSTALL_DIR` | — | Carpeta de AI2Offline (`C:\AI2Offline7.8`), para `ai2_server_status` |
| `AI2_ALLOW_WRITE` | `0` | `1` activa las herramientas de escritura |
| `AI2_ALLOW_OUTSIDE` | `0` | `1` desactiva el sandbox de rutas (no recomendado) |
| `AI2_SERVER_URL` | `http://127.0.0.1:8888` | Servidor de App Inventor |
| `AI2_STARTER_URL` | `http://127.0.0.1:8004` | `aiStarter` |
| `AI2_MAX_TEXT_BYTES` | `262144` | Tope de texto devuelto por `ai2_read_asset` |

## Registrar el servidor

**Claude Desktop** — `%APPDATA%\Claude\claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "appinventor-offline": {
      "command": "node",
      "args": ["C:\\Users\\<tú>\\AppData\\Local\\dsh\\skills\\appinventor-offline\\mcp\\dist\\index.js"],
      "env": {
        "AI2_PROJECTS_DIR": "C:\\Users\\<tú>\\AppInventor",
        "AI2_INSTALL_DIR": "C:\\AI2Offline7.8",
        "AI2_ALLOW_WRITE": "0"
      }
    }
  }
}
```

**Cursor** — `.cursor/mcp.json`, misma forma.

**VS Code** — `.vscode/mcp.json`, con la clave `servers` y `"type": "stdio"`. Hay un ejemplo completo en [`mcp.example.json`](mcp.example.json).

> Usa rutas absolutas: el cliente no garantiza el directorio de trabajo. En JSON, duplica las barras invertidas.

## Herramientas

**Lectura** (siempre disponibles):

| Herramienta | Para qué |
|---|---|
| `ai2_list_projects` | Ver qué `.aia` hay |
| `ai2_project_info` | Ficha: paquete, pantallas, extensiones, recursos |
| `ai2_read_screen` | Árbol de componentes + resumen de bloques |
| `ai2_list_extensions` | Extensiones y su API (métodos/eventos/propiedades) |
| `ai2_list_assets` | Recursos con tamaño |
| `ai2_read_asset` | Leer HTML/CSS/JS del proyecto |
| `ai2_validate_aia` | Validar la estructura |
| `ai2_server_status` | ¿Está vivo AI2Offline? |

**Escritura** (requieren `AI2_ALLOW_WRITE=1`):

| Herramienta | Para qué |
|---|---|
| `ai2_create_project` | Crear un `.aia` desde cero |
| `ai2_add_component` | Añadir un componente a una pantalla |
| `ai2_add_blocks` | Insertar bloques Blockly |
| `ai2_write_screen` | Reescribir `.scm`/`.bky` completos |
| `ai2_update_project_properties` | Cambiar `pkgName`, `aname`, versión… |
| `ai2_import_asset` | Añadir un recurso a `assets/` |
| `ai2_clear_blocks` | Vaciar los bloques de una pantalla |

## Garantías

- **Solo lectura por defecto.** Sin `AI2_ALLOW_WRITE=1` las herramientas de escritura se niegan con un mensaje que explica cómo activarlas.
- **Sandbox de rutas.** Todo se resuelve con `realpath` y se compara por prefijo con separador contra `AI2_PROJECTS_DIR`.
- **Nunca sobrescribe.** La salida es un fichero nuevo (`<nombre>.edit.aia` por defecto); se rechaza `output == input`.
- **Revalida siempre.** Cada escritura vuelve a pasar el validador y devuelve los errores encontrados.
- **No ejecuta código.** Ni `child_process`, ni `eval`, ni control del navegador.

## Flujo recomendado

```
exportar .aia en AI2Offline
  → ai2_project_info        ¿qué hay?
  → ai2_read_screen         nombres reales de componentes
  → ai2_add_component / ai2_add_blocks / ai2_import_asset
  → ai2_validate_aia        ¿sigue siendo válido?
  → importar el .aia en AI2Offline y probar en el Companion
```

## Pruebas

```powershell
# solo lectura, contra proyectos reales
$env:AI2_PROJECTS_DIR = "C:\Users\<tú>\AppInventor"
node test\smoke.mjs

# escritura, en una carpeta temporal
$env:AI2_PROJECTS_DIR = "<carpeta-de-trabajo>\ai2-test"
$env:AI2_ALLOW_WRITE = "1"
node test\roundtrip.mjs
```

Ambas terminan con `TODO CORRECTO` y código 0. `roundtrip.mjs` comprueba además que se rechazan el nombre duplicado, la ruta que escapa del sandbox y la sobrescritura del `.aia` original.

## Estructura

```
mcp/
├── src/
│   ├── index.ts     arranque: configuración + serveStdio
│   ├── config.ts    variables de entorno, ToolError, guardas de rutas
│   ├── aia.ts       ZIP, .scm, project.properties, extensiones, validación
│   ├── bky.ts       Blockly XML: resumen, validación de fragmentos, inserción
│   └── server.ts    las 15 herramientas, 4 recursos y 2 prompts
├── test/
│   ├── smoke.mjs    prueba de solo lectura
│   └── roundtrip.mjs prueba de escritura de ida y vuelta
├── package.json
├── tsconfig.json
└── mcp.example.json
```

## Limitaciones conocidas

- **No habla con el editor en vivo.** AI2Offline guarda los proyectos en el blobstore de App Engine (`war/WEB-INF/appengine-generated`), no en carpetas; el `.aia` es la interfaz estable.
- **No compila APK.** Para eso está el build server de AI2Offline (`WinStartBuildServer.cmd`).
- **No firma ni publica.** El APK se firma con el keystore del servidor y no sirve para actualizar una app publicada.
- **Sin `outputSchema`** todavía: todas las respuestas son texto Markdown accionable.

## Licencia

MIT.