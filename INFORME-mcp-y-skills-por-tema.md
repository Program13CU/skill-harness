# MCP y skills por tema

Documento de decisiones: para cada tema pedido, qué servidor MCP se eligió y qué skill lo acompaña.

**Regla aplicada en todo el informe:** queda descartado cualquier MCP cuya única vía de
instalación documentada sea **Docker** (imagen, `docker-compose`, devcontainer o contenedor
WSL). No hay Docker en este equipo y no se instalará.

**Entorno de referencia:** Windows 11 · Node v26.13.0 (`C:\laragon\bin\nodejs\node-v26.13.0-win-x64`) ·
Python 3.13 (`C:\laragon\bin\python\python-3.13`) · `uv` 0.13.12 (`%USERPROFILE%\.local\bin\uv.exe`) ·
Java, MySQL 8, Redis, PHP 8.1 y Apache (Laragon). Ninguno está en `PATH`, por eso los MCP se
registran con **rutas absolutas**.

> Detalle técnico importante: el plugin MCP Center lanza los servidores `stdio` en Windows como
> `cmd.exe /d /s /c "<comando> <args>"` heredando el entorno de DSH. Como el directorio de Node
> no está en `PATH`, todo servidor basado en `npx` necesita que se le inyecte `PATH` en `env`
> (si no, falla con `"node" no se reconoce...`).

## Tabla resumen

| # | Tema | MCP elegido | Estado | Skill |
|---|---|---|---|---|
| 1 | Programar en C | C++ Analyzer (`cplusplus_mcp`) | instalación manual (venv + libclang) | `c-profesional` |
| 2 | Programar en C++ | Serena (LSP) | pendiente de `uv tool install` | `cpp-profesional` |
| 3 | Programar en Python | Serena + `python_local` | pendiente de `uv` | `python-profesional` |
| 4 | Programar en PHP | Serena (no hay MCP PHP maduro) | pendiente de `uv` | `php-profesional` |
| 5 | GUI para programas de PC | **Tkinter MCP** | **conectado (16 tools)** | `gui-escritorio` |
| 6 | Diseño web UI/UX | shadcn MCP + Figma MCP | manual (requiere proyecto / API key) | `ui-ux-web` |
| 7 | Crear iconos e imágenes | **Iconify** + **LogoLoom** | **conectados (3 y 4 tools)** | `iconos-e-imagenes` |
| 8 | LottieFiles | **LottieFiles MCP** | **conectado (3 tools)** | `lottie-pro` |
| 9 | After Effects y buen diseño | After Effects MCP (IMT) | instalando | `after-effects` |
| 10 | Crear vídeos | FFmpeg MCP Lite | requiere FFmpeg instalado | `creacion-de-video` |
| 11 | Desensamblar/editar APK | `apktool-mcp-server` | instalación manual (release + uv) | `apk-apktool` |
| 12 | Frida | `frida-mcp` | instalando (con `mcp<2`) | `frida-intercepcion` |
| 13 | Reverse engineering | `pyghidra-lite` (Ghidra headless) | instalando (requiere Ghidra + JDK 21) | `ingenieria-inversa` |
| 14 | Ciberseguridad | **pentest-mcp-server** | **conectado (7 tools, offline)** | `ciberseguridad` |
| 15 | Auditar antivirus | `vt-mcp` (VirusTotal oficial) | instalado, **desactivado**: falta `VTAI_TOKEN` | `auditoria-antivirus` |
| 16 | Bases de datos | **DBHub** | instalado; requiere MySQL activo y credenciales | `bases-de-datos` |
| 17 | Integraciones API | **OpenAPI MCP** (remoto) + Postman MCP | OpenAPI conectado; Postman requiere API key | `integracion-apis` |
| 18 | VPS con Ubuntu | `ssh-mcp-server` | instalando | `vps-ubuntu` |
| 19 | ESP32 | `esp-idf-mcp` | instalación manual (ESP-IDF + `pip install .`) | `esp32` |
| 20 | Economía, negocios, ERP | `accounting-ai-mcp` | descargando vía `uvx` | `economia-negocios-erp` |
| 21 | Crear ERP profesionales | ERPNext MCP (rakeshgangwar) | manual (build con npm) | `construir-erp` |
| 22 | Criptomonedas | **CoinGecko MCP** | **conectado (8 tools, sin API key)** | `criptomonedas` |
| 23 | Web3 y tokens | **Solhint MCP** + Foundry MCP | Solhint **conectado (7 tools)**; Foundry requiere `forge` | `web3-tokens` |
| 24 | Pasarelas de pago | Stripe MCP remoto (OAuth) | manual: el plugin no hace OAuth | `pasarelas-de-pago` |
| 25 | Redes sociales | Ayrshare Social API | de pago; sin instalar | `redes-sociales` |
| 26 | Facebook/TikTok/YouTube/IG automático | Social Publish MCP | instalación manual (script PowerShell) | `automatizacion-redes` |
| 27 | Automatizar navegadores | **Playwright MCP (Microsoft)** | **conectado (25 tools)** | `automatizacion-navegadores` |

También quedaron conectados **Context7** (documentación de librerías, 2 tools) y los servidores
remotos que ya tenías (**OpenAPI**, **DeepWiki**, **MS Learn**).

## Descartados por Docker (explícitamente)

| Candidato | Tema | Motivo |
|---|---|---|
| Delamain (`xjoker/delamain`) | APK | "Single, fused Docker container" — su única vía es Docker |
| Pentest Toolkit (`KoaBrown`) | Ciberseguridad | "50 Kali Linux tools as an MCP server over Docker stdio" |
| Jumal | Auditoría antimalware | analiza muestras en un "isolated Docker environment" |
| HyperFrames MCP | Vídeo | descartado por plataforma: exige macOS con la app de escritorio |

En DBHub, Postgres MCP Pro y `mcp-accessibility-scanner` Docker aparece solo como alternativa
opcional, no como requisito: se mantienen.

## Instalaciones manuales (comandos exactos)

```bat
:: u Apktool MCP  (tema 11) — requiere Java y apktool.jar en PATH
:: 1) descargar el release del repo y descomprimir
:: 2) registrar en MCP Center:
::    command: <ruta>\uv.exe
::    args:    --directory <ruta>\apktool-mcp-server run apktool_mcp_server.py

:: Serena (temas 2,3,4)
uv tool install -p 3.13 serena-agent
serena init

:: C++ Analyzer (tema 1)
git clone https://github.com/kandrwmrtn/cplusplus_mcp
cd cplusplus_mcp && server_setup.bat
::    command: <ruta>\cplusplus_mcp\mcp_env\Scripts\python.exe
::    args:    -m mcp_server.cpp_mcp_server

:: pyghidra-lite (tema 13) — requiere Ghidra 11.x/12.x y JDK 21+
::    variable de entorno GHIDRA_INSTALL_DIR = <ruta>\ghidra_<version>_PUBLIC

:: esp-idf-mcp (tema 19) — requiere ESP-IDF
git clone https://github.com/Maty403/esp-idf-mcp && cd esp-idf-mcp && python -m pip install .

:: FFmpeg MCP Lite (tema 10)
winget install FFmpeg
uvx ffmpeg-mcp-lite

:: Postman (tema 17) — necesita POSTMAN_API_KEY
npx @postman/postman-mcp-server

:: Figma (tema 6) — necesita FIGMA_API_KEY
npx -y figma-developer-mcp --figma-api-key=<KEY> --stdio

:: Stripe (tema 24) — servidor remoto con OAuth
::    URL: https://mcp.stripe.com   (requiere flujo OAuth, que el plugin no implementa aún)
```

## Temas donde la skill es el entregable principal

En **erp-builder**, **economía/negocios**, **redes sociales** y **páginas de pago**, los MCP
disponibles añaden poco frente a tener el criterio por escrito: ahí la skill hace el trabajo, y
el MCP queda como apoyo. Es una decisión deliberada, no un hueco.

## Segunda tanda: 11 temas añadidos

| # | Tema | MCP | Estado | Skill |
|---|---|---|---|---|
| 28 | Redes con APIs **no oficiales** | — (riesgo de bloqueo; se documenta en la skill) | no se instala a propósito | `redes-apis-no-oficiales` |
| 29 | Comparador de antivirus | — (se resuelve con PowerShell + informes AV-TEST) | no aplica | `comparador-antivirus` |
| 30 | Compras en Alibaba/AliExpress/Temu/Shein | — (búsqueda por especificaciones; Playwright ayuda) | cubierto por `playwright` | `compras-tiendas-online` |
| 31 | Programar en Java | Serena (LSP Java) | pendiente de `uv` | `java-profesional` |
| 32 | Entrenar/crear modelos de IA | HuggingFace MCP (remoto) | por decidir tras investigación | `modelos-ia-entrenamiento` |
| 33 | Auditoría de seguridad web | **pentest** (ya instalado) + nuclei/ZAP locales | conectado | `auditoria-web-seguridad` |
| 34 | Auditoría SEO web | — (Screaming Frog / Search Console) | no aplica | `auditoria-seo` |
| 35 | Gestión SEO | — (Search Console) | no aplica | `gestion-seo` |
| 36 | Automatización de procesos | n8n MCP | por decidir tras investigación | `automatizacion-procesos` |
| 37 | Programar en .NET | — (CLI `dotnet` + skill) | no aplica | `net-profesional` |
| 38 | Migrar programas entre lenguajes | — (metodología y pruebas de equivalencia) | no aplica | `migracion-lenguajes` |

## Servidores que requieren un paso previo

Estos tres quedaron **registrados pero desactivados** para no llenar el panel de errores.
Se activan con el botón de encendido en cuanto se cumpla su requisito:

| Servidor | Requisito | Cómo obtenerlo |
|---|---|---|
| `ghidra` | Tener **Ghidra** instalado (y JDK 21+). Sin él, `pyghidra-lite` no arranca. | https://ghidra-sre.org/ — descarga el ZIP oficial, descomprímelo y apunta la variable `GHIDRA_INSTALL_DIR` a `ghidra_<versión>_PUBLIC` |
| `frida` | La primera ejecución de `uvx --with mcp==1.30.0 --from frida-mcp frida-mcp` debe terminar **una vez** (tarda varios minutos con esta conexión). Después arranca al instante. | `%USERPROFILE%\.local\bin\uvx.exe --with mcp==1.30.0 --from frida-mcp frida-mcp` |
| `accounting` | Igual: precalentar `uvx accounting-ai-mcp`. | `%USERPROFILE%\.local\bin\uvx.exe accounting-ai-mcp` |
| `virustotal` | Token **VTAI** (registro gratuito). Sin él, el servidor sale con error. | https://www.virustotal.com/ → cuenta → generar credencial VTAI y poner `VTAI_TOKEN` en `env` |
| `ssh` | Datos de tu VPS (host, puerto, usuario y clave). | Configúralo en el panel; los parámetros son `--host`, `--port`, `--username` y `--private-key` |
| `dbhub` | **MySQL en marcha** y credenciales reales. El DSN registrado es `mysql://root@127.0.0.1:3306/mysql` (sin contraseña). | Arranca MySQL desde Laragon y edita el DSN en el panel |

`aftereffects` sí quedó **conectado** (13 herramientas), pero para que sirva de algo necesitas
Adobe After Effects instalado, porque el servidor lanza `AfterFX.exe`:
https://www.adobe.com/products/aftereffects.html

> No se ha descargado ninguna de estas aplicaciones: solo se indica de dónde obtenerlas, tal
> como pediste.

## Skills publicadas

Las **38 skills** viven en `skills/<id>/SKILL.md` con frontmatter (`name`, `description`, `category`,
`tags`), están declaradas en `catalog.json` y se distribuyen bajo licencia MIT. Se agrupan en 8
categorías nuevas: `programacion`, `diseno`, `seguridad`, `datos`, `infraestructura`, `negocios`,
`web3-cripto` y `marketing`.
