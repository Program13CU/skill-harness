---
name: appinventor-offline
description: "Skill para operar MIT App Inventor en modo offline (AI2Offline) desde Windows: arrancar el servidor local y conectarlo al Companion, crear y editar proyectos, diseñar interfaces con WebViewer + HTML/CSS/JS, comunicar JavaScript con los bloques por WebViewString, empaquetar APK y crear extensiones (Rush, Bolt, FAST o Ant clásico). Actívala cuando el usuario mencione App Inventor offline, AI2Offline, trabajar sin internet con App Inventor, .aia, .scm, .bky, .aix, o quiera automatizar App Inventor con un agente."
---

# MIT App Inventor offline (AI2Offline) en Windows

Skill operativa para llevar un proyecto de **MIT App Inventor sin conexión a internet** de principio a fin: arrancar el servidor local, diseñar la interfaz, conectar JavaScript con los bloques, compilar el APK y construir extensiones. El tono es práctico: primero se comprueba el entorno real de la máquina, después se actúa, y cada paso se verifica.

**Convención de citas.** Cada dato técnico lleva una referencia `【n†localizador】`, donde `n` es el número de la fuente en la sección [Fuentes](#14-fuentes) y `localizador` indica la sección, el archivo o el fragmento concreto (por ejemplo `【12†getWebViewString】` o `【4†WinStartAIServer.cmd】`). Cuando el localizador se omite, la referencia cubre la fuente completa. Las marcas **[verificado en esta máquina]** señalan hechos comprobados directamente contra una instalación real de AI2Offline 7.8 y proyectos `.aia` exportados de ella.

---

## 1. Cuándo usar esta skill

Actívala cuando el usuario:

- Mencione **AI2Offline**, «App Inventor offline», «App Inventor sin internet» o el proyecto de SourceForge `ai2offline`.
- Quiera **arrancar o diagnosticar** el servidor local (`localhost:8888`), `aiStarter` o el build server.
- Pida **crear, inspeccionar o modificar un `.aia`** (pantallas, componentes, bloques, `project.properties`).
- Quiera **diseñar la interfaz con HTML/CSS/JS** dentro de un `WebViewer` y comunicarla con los bloques.
- Necesite **crear una extensión** (`.aix`) o entender por qué un `.aix` no importa.
- Vaya a **compilar un APK** o a diagnosticar por qué falla la compilación.
- Pida **automatizar** App Inventor con un agente de IA (MCP, scripts, CLI).

**No la uses** para App Inventor online (`ai2.appinventor.mit.edu`) si el matiz offline no importa: allí hay servicios en la nube, extensiones desde la galería y cuentas MIT que aquí no existen. Tampoco para desarrollo Android nativo con Kotlin/Java puro.

---

## 2. Requisitos y mapa real de la instalación

### 2.1 Qué es AI2Offline

AI2Offline («App Inventor, server offline without internet connection») es un empaquetado independiente del servidor de MIT App Inventor que permite usar el editor, los bloques y el compilador **sin red**. Lo mantiene el usuario **ramiro-pa** en SourceForge, se distribuye bajo **Apache-2.0** y soporta Linux, macOS y Windows【1】.

Estado del proyecto en la fecha de esta skill【2】:

| Dato | Valor |
|---|---|
| Última versión publicada | **8.3** (2026-11-21) |
| Fichero portable | `AI2Offline8.3.7z` · 347,9 MB |
| Instalador Windows x64 | `AI2Offline_x64.exe` · 529,4 MB |
| Companion propio | `AI2 Offline Companion.apk` · 18,5 MB |
| Historial | 8.2 (2026-11-08) · 8.1 (2026-10-19) · 8 (2026-08-30) · 7.8 (2026-03-28) · 7.7 · 7.6 · … · 4.0 (2022) |

Las funciones que el propio proyecto destaca frente a la versión online son: **tamaño de `.aia` hasta 50 MB**, **paquete personalizado** (`Custom Package Name`), **edición del manifest** (`Edit Manifest`) y **actualización continua**【1】.

> El proyecto **no publica documentación extensa**: la fuente de verdad de una instalación concreta es su propio `README.txt` y sus scripts de arranque. Empieza siempre por ahí (§2.3).

### 2.2 Instalación en Windows

1. Descarga `AI2Offline_x64.exe` (instalador) o `AI2Offline8.3.7z` (portable) desde la página de ficheros de SourceForge【2】.
2. **Instala un JDK 11.** El `README.txt` del paquete lo declara como única dependencia【3】:

   ```
   Dependencies
   ----------------------
   - JDK 11
   ```

   El `README` incluso sugiere la ruta de un JDK de Eclipse Adoptium y recuerda exportar `JAVA_HOME` y añadir `%JAVA_HOME%\bin` al `PATH`【3】. Las versiones 7.0 y 7.2 incluían carpetas `JDK` y `JDK-real` propias; **la 7.8 ya no las trae**, así que el JDK del sistema es obligatorio【verificado en esta máquina】.
3. Comprueba el JDK antes de nada:

   ```powershell
   $env:JAVA_HOME; java -version
   ```

   Debe ser **11**. Un JDK 17+ o 24 funciona para arrancar el servidor en muchos casos, pero es la causa número uno de fallos raros de compilación (§10).

> **Trampa frecuente:** la variable `_JAVA_OPTIONS` a nivel de usuario se hereda en todos los procesos Java e imprime una línea en `stderr` que rompe scripts que parsean la salida. Compruébala con `$env:_JAVA_OPTIONS` antes de culpar a AI2Offline【verificado en esta máquina】.

### 2.3 Mapa de carpetas de una instalación real

Estructura de una instalación 7.8 en Windows【verificado en esta máquina】:

```
C:\AI2Offline7.8\
├── AIStarter\                  (copia de trabajo del starter)
├── aiStarter-windows\          aiStarter.exe  -> habla con el Companion y el emulador
├── aiStarter-linux\
├── AppEngine\                  dev server de App Engine (lib\appengine-tools-api.jar)
├── BuildServer\                BuildServer.jar + todas las dependencias de compilación
├── war\                        la aplicación web de App Inventor
│   └── WEB-INF\
│       ├── appengine-generated\   <<< ALMACÉN DE PROYECTOS (ver §4)
│       ├── appengine-web.xml, web.xml, log4j.properties
│       ├── authkey\, keystore\, classes\, lib\, deploy\
│   ├── ode\ static\ templates\ reference\
│   └── index.jsp, login.jsp
├── AI2 Offline Companion.apk
├── README.txt
├── WinStartAIServer.cmd        arranca el servidor web  (puerto 8888)
├── WinStartAIStarter.cmd       arranca aiStarter       (puerto 8004)
├── WinStartBuildServer.cmd     arranca el compilador de APK
└── startAIServer.sh / startBuildServer.sh / startAIStarter.sh / startAll.sh   (Linux/macOS)
```

Las versiones 7.0 y 7.2 añaden además `JDK\`, `JDK-real\` y `startSERVER7.exe`【verificado en esta máquina】.

### 2.4 Los puertos, uno por uno

Los tres puertos que interesan no son intercambiables: cada uno es un proceso distinto.

| Puerto | Quién escucha | Para qué |
|---|---|---|
| **8888** | El servidor App Inventor (`DevAppServerMain` o Jetty) | **Aquí se abre el editor**: `http://localhost:8888` |
| **80** | No lo abre AI2Offline | Es el puerto donde un proxy inverso (Apache/Nginx) publicaría el 8888 |
| **8004** | `aiStarter.exe` | Puente con el Companion, el emulador y el USB |
| **8001** | `adb forward` | Canal del intérprete de bloques (REPL) hacia el Companion |

**8888 — el servidor.** El script de arranque de Windows lo dice literalmente【4】:

```bat
"%JAVA_HOME%\bin\java" -cp "%~dp0\AppEngine\lib\appengine-tools-api.jar" ^
    com.google.appengine.tools.KickStart ^
       com.google.appengine.tools.development.DevAppServerMain %* --port=8888 --address=0.0.0.0 war
```

El `README.txt` lo confirma: *«just run: WinStartAIServer.cmd (and go to url: localhost:8888)»*【3】. En el repositorio de App Inventor, **`appinventor/starter/README.txt` explica el papel del puerto 80**:

> «NOTE: The server will listen on port 8888. […] You can use a webserver such as Apache or Nginx to proxy port 80 to port 8888 if desired.»【5】

Es decir, **el puerto 80 solo aparece si tú publicas el servidor detrás de un proxy**; en una instalación local normal no se usa.

**8004 — aiStarter.** No es el servidor web: es el programa que conecta el editor con el dispositivo. En el código de App Inventor, `aiStarter.py` arranca un servidor [bottle] con `run(host='127.0.0.1', port=8004)` y expone estas rutas【6】:

| Ruta | Efecto |
|---|---|
| `/ping/` | Devuelve `{"status":"OK","version":…}`. **Es la comprobación de vida más rápida.** |
| `/utest/` | Comprueba si hay un dispositivo USB conectado |
| `/echeck/` | Comprueba si hay un emulador en marcha |
| `/start/` | Arranca el emulador |
| `/emulatorreset/` · `/reset/` | Reinicia el emulador / apaga todo |
| `/replstart/<device>` | Hace `adb forward tcp:8001 tcp:8001` y lanza el Companion |

El editor de bloques llama a `http://localhost:8004/start/` y `http://localhost:8004/ucheck/` desde `replmgr.js`【7】, y en el foro hay usuarios que ven el error *«the requested URL 'http://127.0.0.1:8004/' caused an error»* al abrir esa raíz en el navegador — normal, porque no existe la ruta `/`【22】.

> Regla mnemotécnica: **8888 es la web, 8004 es el cable, 8001 es el hilo de la consola.**

---

## 3. Arrancar AI2Offline y conectar el dispositivo

### 3.1 Los tres procesos

En Windows se arrancan **tres ventanas de consola distintas**, en este orden【3】【4】:

```bat
REM 1) El editor (obligatorio, sin él no hay interfaz)
C:\AI2Offline7.8\WinStartAIServer.cmd
REM    -> abre http://localhost:8888

REM 2) aiStarter (solo si vas a usar Companion o emulador por red/USB)
C:\AI2Offline7.8\WinStartAIStarter.cmd

REM 3) El compilador de APK (solo si vas a generar .apk)
C:\AI2Offline7.8\WinStartBuildServer.cmd
```

`WinStartBuildServer.cmd` hace tres cosas que conviene conocer porque explican casi todos los fallos de compilación【4】:

```bat
set ai2tmpDir=C:\ai2tmp                    REM crea la carpeta de trabajo
set "_JAVA_OPTIONS=-Xms2048m -Xmx2048m"    REM fuerza 2 GB de heap
set "dxcache=%ai2tmpDir%\dxcache"
cd BuildServer
java %_JAVA_OPTIONS% -Djava.io.tmpdir=C:\ai2tmp -cp "BuildServer.jar;..." ^
     -Dfile.encoding=UTF-8 com.google.appinventor.buildserver.BuildServer --dexCacheDir %dxcache%
```

- La **ruta `C:\ai2tmp` está fijada en el script**: si esa unidad no existe o no tienes permiso, la compilación falla. Cámbiala editando el `.cmd`.
- Necesita **2 GB de heap**: con menos RAM libre el build server muere sin mensaje claro.
- `-Dfile.encoding=UTF-8` es obligatorio para que los textos acentuados y los emojis del proyecto no rompan el empaquetado.

### 3.2 Conectar el Companion

1. Arranca `WinStartAIServer.cmd` y `WinStartAIStarter.cmd`.
2. Instala en el móvil **`AI2 Offline Companion.apk`** que viene en la carpeta de instalación (o el enlace del propio servidor). **No uses el Companion de la Play Store**: apunta a los servidores de MIT【2】.
3. Conecta el móvil y el PC a **la misma red Wi-Fi**.
4. En el editor, menú **Conectar → AI Companion** y escanea el QR (o introduce la IP local que muestra el diálogo).
5. Si no conecta: permite `java.exe` y `aiStarter.exe` en el **Firewall de Windows** para redes privadas; comprueba `http://127.0.0.1:8004/ping/`; y verifica que la Wi-Fi no esté en modo «aislamiento de clientes» (habitual en redes de invitados).

### 3.3 Emulador

El emulador se arranca desde el mismo menú **Conectar → Emulador**. Por debajo es `aiStarter` llamando a `run-emulator`, con `adb` incluido en `aiStarter-windows/from-Android-SDK/platform-tools/`【6】. Es la opción más lenta pero la única que no necesita un móvil físico.

### 3.4 Diagnóstico en un comando

```powershell
# ¿Está el editor arriba?
Invoke-WebRequest http://127.0.0.1:8888/ -UseBasicParsing -TimeoutSec 3 |
  Select-Object StatusCode
# ¿Está aiStarter arriba? (devuelve JSON)
Invoke-RestMethod http://127.0.0.1:8004/ping/ -TimeoutSec 3
# ¿Quién ocupa los puertos?
Get-NetTCPConnection -State Listen |
  Where-Object LocalPort -in 8888,8004,8001 |
  Select-Object LocalAddress,LocalPort,OwningProcess
```

Con el MCP de §11 esto es una sola llamada: `ai2_server_status`.

---

## 4. Dónde viven realmente los proyectos

Este es el punto que más confunde y el que decide la arquitectura de cualquier automatización.

### 4.1 El editor no guarda carpetas ni `.aia`

Los proyectos que abres en el navegador **no** están en una carpeta legible. AI2Offline es un servidor de App Engine, y App Inventor guarda cada proyecto en el **blobstore emulado**. En una instalación real eso se ve así【verificado en esta máquina】:

```
C:\AI2Offline7.8\war\WEB-INF\appengine-generated\
├── local_db.bin                                  (datastore del servidor)
├── datastore-indexes-auto.xml
├── encoded_gs_key_L2dzL2FwcF9kZWZhdWx0X2J1Y2tldC80NzQ5ODkwMjMxOTkyMzIwL2Fzc2V0cy9jYXJnYS5odG1s
├── encoded_gs_key_...  (241 blobs en una instalación de ejemplo)
└── ...
```

Cada nombre de fichero es **base64url** de una ruta interna. Decodificado, revela la estructura del proyecto:

```
/gs/app_default_bucket/<idProyecto>/src/<paquete>/<Proyecto>/Screen1.scm
/gs/app_default_bucket/<idProyecto>/src/<paquete>/<Proyecto>/Screen1.bky
/gs/app_default_bucket/<idProyecto>/src/<paquete>/<Proyecto>/Screen1.bky.2026-09-06T21:51:33-0400.backup
/gs/app_default_bucket/<idProyecto>/assets/<recurso>
/gs/app_default_bucket/<idProyecto>/assets/external_comps/<extId>/components.json
/gs/app_default_bucket/<idProyecto>/build/Android/<app>.apk
```

Se puede decodificar con Python sin dependencias:

```python
import base64, pathlib
for f in pathlib.Path(r"C:\AI2Offline7.8\war\WEB-INF\appengine-generated").glob("encoded_gs_key_*"):
    key = f.name.removeprefix("encoded_gs_key_")
    print(base64.urlsafe_b64decode(key + "=" * (-len(key) % 4)).decode("utf-8"))
```

> **No escribas en ese almacén.** No es un formato documentado, cambia entre versiones y un byte mal puesto deja el servidor sin proyectos. Es útil para **leer** (saber qué hay, recuperar un `.scm` que el usuario no exportó) y para **diagnosticar**, nunca para automatizar.

### 4.2 El `.aia` es la interfaz real para un agente

La vía correcta para que un agente lea o modifique proyectos es **el `.aia` exportado**:

```
Editor → Mis proyectos → (menú del proyecto) → Exportar .aia
```

y para devolver los cambios al editor: `Mis proyectos → Importar .aia`. Ese ciclo — exportar, editar el `.aia`, reimportar — es el que usan el MCP y el CLI de esta skill, y funciona **sin tocar el servidor**.

Los `.aia` exportados viven donde el usuario los guarde. En una máquina real aparecían en `Desktop\` y `Downloads\` con nombres como `AutoFB3.aia`, `gearpost.aia`, `plantillas.aia`【verificado en esta máquina】.

### 4.3 Formato interno de un `.aia`

Un `.aia` es un **ZIP** con esta estructura (verificada sobre `plantillas.aia` real, 10 entradas, 26 KB)【verificado en esta máquina】:

```
youngandroidproject/project.properties
src/com/ai2offline/test/plantillas/Screen1.scm
src/com/ai2offline/test/plantillas/Screen1.bky
assets/icons8-male-user-100.png
assets/external_comps/cn.kevinkun.KevinkunEnhance/classes.jar
assets/external_comps/cn.kevinkun.KevinkunEnhance/components.json
assets/external_comps/cn.kevinkun.KevinkunEnhance/files/AndroidRuntime.jar
assets/external_comps/cn.kevinkun.KevinkunEnhance/files/component_build_infos.json
```

**No hay `.yail`.** El `.yail` es una representación intermedia que solo existe durante la compilación y se regenera desde el `.bky`【21】. Que falte **no es un defecto**: el validador de esta skill lo reporta como `info`, no como error.

**`.scm` — el diseño.** Es un fichero de texto con un bloque JSON envuelto en comentarios Scheme:

```
#|
$JSON
{"authURL":["127.0.0.1"],"YaVersion":"231","Source":"Form","Properties":{"$Name":"Screen1","$Type":"Form","$Version":"31","ActionBar":"True","AppName":"1prueba","AppPackage":"cu.app.plantillas","Title":"Screen1","Uuid":"0","$Components":[{"$Name":"KevinkunEnhance1","$Type":"KevinkunEnhance","$Version":"5","Uuid":"-2023320575"}]}}
|#
```

Las claves que importan【17】【verificado en esta máquina】:

| Clave | Significado |
|---|---|
| `#|\n$JSON\n` … `\n|#` | Envoltorio exacto que espera App Inventor【17】【18】 |
| `YaVersion` | Versión del formato de App Inventor (`231` en AI2Offline 7.x) |
| `Source` | Siempre `"Form"` para el diseño de una pantalla |
| `Properties.$Name` / `$Type` / `$Version` | Identidad del componente raíz (`Form`) |
| `Properties.$Components` | Array de componentes; los contenedores anidan otro `$Components` |
| `AppPackage` | Paquete Android, reflejo de `pkgName` |
| `Uuid` | Entero de 32 bits con signo, único por componente |

**`.bky` — los bloques.** XML de Blockly con raíz `xmlns="https://developers.google.com/blockly/xml"`, los bloques de nivel superior como hijos directos y `<yacodeblocks>` al final:

```xml
<xml xmlns="https://developers.google.com/blockly/xml">
  <block type="component_event" id="..."><mutation component_type="Form" is_generic="false" instance_name="Screen1" event_name="Initialize"></mutation>…</block>
  <yacodeblocks ya-version="231" language-version="37"></yacodeblocks>
</xml>
```

**`project.properties`** — claves verificadas en un export de AI2Offline 7.x【verificado en esta máquina】:

```properties
actionbar=True
aname=1prueba                      # nombre visible de la app
assets=../assets
build=../build
cleartextTrafficPermitted=True     # específico de AI2Offline
color.accent=&HFFFF4081
color.primary=&HFF3F51B5
color.primary.dark=&HFF303F9F
defaultfilescope=App
editManifest=False                 # específico de AI2Offline
main=com.ai2offline.test.plantillas.Screen1
name=plantillas
pkgName=cu.app.plantillas          # paquete Android personalizado
showlistsasjson=True
sizing=Responsive
source=../src
theme=AppTheme.Light.DarkActionBar
useslocation=False
versioncode=1
versionname=1.0
```

> **Ojo con `main` y `pkgName`:** son dos paquetes distintos. `main` es la clase Java de App Inventor (`<paqueteAI2>.<Proyecto>.Screen1`); `pkgName` es el `applicationId` de Android. Cambiar `pkgName` hace que Android trate la app como **otra aplicación** y no pueda actualizar la anterior.

---

## 5. Crear y diseñar proyectos

### 5.1 Flujo recomendado

1. **Crear** el proyecto en el editor (o generarlo con `ai2_create_project`, §11).
2. **Diseñar** en el editor visual: arrastrar componentes, fijar propiedades, subir recursos.
3. **Programar** los bloques.
4. **Probar** en el Companion (iteración rápida) antes de compilar.
5. **Exportar** `.aia` si un agente va a intervenir; **reimportar** después.
6. **Compilar** el APK (§8).

> Para una app con interfaz web compleja, invierte el orden: primero el HTML/CSS/JS en local (fuera de App Inventor, donde puedes recargar en el navegador), y solo cuando funcione lo empaquetas como assets y lo cableas con los bloques.

### 5.2 Recursos (`assets`)

- Todo lo que se sube desde **Media** acaba en `assets/` del `.aia` y se referencia por **nombre plano**.
- App Inventor **aplana los nombres**: no admite subcarpetas en el gestor de media. `css/estilos.css` no es una ruta válida; usa `estilos.css`, `app.js`, `index.html`.
- Si necesitas varias pantallas web, nombra por prefijo: `index.html`, `index.css`, `index.js`, `admin.html`, `admin.css`.
- Límites prácticos: el proyecto destaca `.aia` de hasta **50 MB**【1】; los recursos cuentan para el tamaño del APK.
- Para llamar a los recursos desde el `WebViewer`, la ruta es `http://localhost/<archivo>` (§6).

### 5.3 Interfaz web con `WebViewer`

El `WebViewer` permite construir toda la UI en HTML/CSS/JS y usarlo como pantalla. Configuración típica en el diseñador:

| Propiedad | Valor | Motivo |
|---|---|---|
| `HomeUrl` | `http://localhost/index.html` | Resuelve contra `assets` en Companion **y** en APK (§6.1) |
| `Width` / `Height` | `Fill parent` (`-2`) | Que ocupe la pantalla |
| `FollowLinks` | `False` | Evita que un enlace saque al usuario de la app |
| `PromptforPermission` | según necesidad | Solo si usas geolocalización |

Advertencias del propio componente【16】:

> «**Warning:** This is not a full browser. For example, pressing the phone's hardware Back key will exit the app, rather than move back in the browser history.»

Ese detalle rompe la sensación de «app» en una SPA: hay que gestionar el botón atrás a mano (bloque `BackPressed` de la pantalla) o diseñar la navegación sin depender de él.

---

## 6. Comunicación WebView ↔ App Inventor

Es el corazón de cualquier app «web-first» en App Inventor, y donde más se falla por suposiciones.

### 6.1 Por qué `http://localhost/` y no `file://`

Desde la versión **nb184a**, un `HomeUrl` que empieza por `http://localhost/` sirve los recursos del proyecto **tanto en el Companion como en el APK compilado**. Antes había que usar `file:///android_asset/` en el APK y `/sdcard/AppInventor/assets/` en el Companion【12】.

El mecanismo está en el código: `HoneycombWebViewClient.shouldInterceptRequest` intercepta `http://localhost/…` y `file:///appinventor_asset/…`, extrae la ruta y la sirve con `getForm().openAsset(path)`【13】:

```java
if (url.startsWith("http://localhost/") || url.startsWith(ASSET_PREFIX)) {
  return handleAppRequest(url);
}
...
path = url.substring(url.indexOf("//localhost/") + 12);
stream = getForm().openAsset(path);
headers.put("Access-Control-Allow-Origin", "localhost");
```

Consecuencias prácticas:

- **Rutas relativas**: dentro de `index.html` puedes escribir `<link href="index.css">` y `<script src="app.js">`; el navegador pedirá `http://localhost/index.css` y se resolverá igual.
- **Si el recurso no existe**, el interceptor devuelve **404** con cuerpo `404 Not Found`. Un «página en blanco» suele ser un nombre de fichero mal escrito.
- **`file:///appinventor_asset/…`** es la alternativa más segura: bloquea las peticiones salientes de JavaScript desde tus assets, porque el origen no es `http://localhost`【12】.
- **MIME**: se deduce con `URLConnection.getFileNameMap()`. Extensiones poco comunes pueden servirse como `application/octet-stream` y el navegador no las ejecutará. Quédate en `.html`, `.css`, `.js`, `.json`, `.svg`, `.png`, `.woff2`.

### 6.2 El canal `WebViewString`

App Inventor inyecta un objeto `window.AppInventor` en el contexto JavaScript del `WebViewer`, con **dos** métodos【12】【16】:

```javascript
window.AppInventor.getWebViewString();       // devuelve la cadena actual
window.AppInventor.setWebViewString(texto);  // la cambia y dispara un evento en los bloques
```

Detalles de implementación que ahorran horas de depuración【12】:

| Detalle | Comportamiento real |
|---|---|
| Valor inicial | `" "` (¡un espacio!), no `""` |
| `setWebViewString(texto)` | Guarda el valor y lanza `WebViewStringChange` en el hilo de UI |
| `set WebViewString` desde bloques | Cambia el valor pero **no** dispara el evento (no hay bucle) |
| Evento en bloques | `WebViewer.WebViewStringChange(value)` |
| Inyección de JS desde bloques | `WebViewer.RunJavaScript(js)` → envuelve en `javascript:(function(){…})()` |

Consecuencias:

- **App → JS no tiene evento.** El JavaScript no recibe aviso; hay que **hacer polling** con `setInterval` leyendo `getWebViewString()`. Un intervalo de 100–200 ms es suficiente y barato.
- **JS → App sí tiene evento.** Es el camino limpio: el JS llama a `setWebViewString` y el bloque `WebViewStringChange` reacciona al instante.
- El canal transporta **una sola cadena**. Para estructuras, serializa a JSON (§6.3).

### 6.3 Enviar JSON de JS a App Inventor

```javascript
// app.js  —  de la web a los bloques
function enviarAlApp(tipo, datos) {
  const mensaje = JSON.stringify({ tipo: tipo, datos: datos, ts: Date.now() });
  window.AppInventor.setWebViewString(mensaje);
}
```

En los bloques, `WebViewStringChange` recibe la cadena y se decodifica con **`Web.JsonTextDecode`** (o `JsonObject.Decode` en proyectos antiguos), y de ahí se leen las claves:

```
when WebViewer1.WebViewStringChange (value)
  local obj = call Web1.JsonTextDecode(value)
  local tipo = call obj.get("tipo")            // "login", "pedido"…
  if tipo = "login" then
     set global usuario to call obj.get("datos").get("usuario")
```

El patrón robusto añade un **campo discriminante** (`tipo`) a cada mensaje: el manejador hace un `switch` sobre él en lugar de adivinar por la forma del JSON.

### 6.4 Enviar datos de App Inventor a JS

```javascript
// app.js  —  de los bloques a la web
let ultimo = null;
setInterval(() => {
  const actual = window.AppInventor.getWebViewString();
  if (actual !== ultimo && actual.trim() !== "") {
    ultimo = actual;
    try {
      const mensaje = JSON.parse(actual);
      despachar(mensaje);
    } catch (e) {
      despachar({ tipo: "texto", datos: actual });
    }
  }
}, 150);
```

En los bloques basta con `set WebViewer1.WebViewString to` la cadena JSON. `RunJavaScript` también sirve para llamar a una función concreta (`WebViewer1.RunJavaScript("recibirDatos(...)"`), pero es frágil con comillas y acentos: **prefiere siempre `WebViewString`**.

### 6.5 Límites del canal

- Es una **cadena única**: no hay cola. Dos `setWebViewString` seguidos pueden hacer que el consumidor solo vea el último. Si necesitas fiabilidad, envía un **array** con un contador de secuencia y confirma con un mensaje de vuelta.
- El polling consume batería; páralo cuando la pantalla no esté visible (`Screen.OtherScreenClosed` / `Screen.BackPressed`).
- No hay límite documentado de tamaño, pero pasar megabytes por `WebViewString` es una mala idea: usa assets o `TinyDB` para eso.
- `localStorage` del WebView **no** es de fiar entre ejecuciones en todas las versiones de Android; usa `TinyDB` si necesitas persistencia real.

En [references/examples.md](references/examples.md) hay un ejemplo completo y funcional (HTML + CSS + JS + árbol de bloques descrito paso a paso) listo para copiar.

---

## 7. Crear extensiones (`.aix`)

Una extensión es un `.aix` (un JAR con clases Java/Kotlin compiladas contra el runtime de App Inventor, más metadatos). Se importa desde el editor y aparece en la paleta.

### 7.1 Qué herramienta usar

| Herramienta | Mantenedor | Requisitos | Comandos | Ideal para |
|---|---|---|---|---|
| **Rush** | shreyashsaitwal【23】 | **JDK 17+** | `rush create`, `rush build` → `out/` | Proyectos nuevos, Kotlin, dependencias Maven, trabajo en equipo |
| **Bolt CLI** | TechHamara【24】 | **JRE/JDK 11+** (17 recomendado) | `bolt create`, `bolt build` → `out/` | Windows puro, builds rapidísimos, daemon, hot-reload |
| **FAST** | jewelshkjony【25】 | JRE 8–17+ | `fast create`, `fast build` → `out/` | Extensiones Java 8 con lambdas, `fast.yml` declarativo |
| **Ant clásico** | MIT【10】【19】 | **JDK 8**, Ant 1.10+ | `ant extensions` → `components/build/extensions/` | Reproducir el método oficial, extensiones de ejemplo del repo |

**Recomendación para Windows:** **Bolt** si el usuario ya tiene un JDK 11+ y quiere el ciclo más corto (compila en segundos y trae daemon); **Rush** si el proyecto va a crecer (Kotlin, Maven, R8, `AndroidManifest.xml`, recursos) o si se trabaja en equipo con agentes de IA. **FAST** es la opción más ligera cuando la extensión es Java 8 puro. **Ant clásico** solo si hay que tocar el árbol de `appinventor-sources` o reproducir un ejemplo oficial.

> No mezcles: cada herramienta tiene su propia estructura de proyecto. FAST **sí** migra automáticamente proyectos de Rush, `extension-template` y `appinventor-sources`【25】; las demás no.

### 7.2 Rush (recomendado para proyectos serios)

Instalación en PowerShell【23】:

```powershell
iwr https://raw.githubusercontent.com/shreyashsaitwal/rush-cli/main/scripts/install/install.ps1 -useb | iex
# abre una terminal NUEVA para que el PATH se refresque
rush --version
```

Ciclo de trabajo【23】:

```powershell
rush create mi_extension --package com.ejemplo --language kotlin --ide intellij
cd mi_extension
rush build          # el .aix aparece en .\out
```

Características que importan en Windows【23】:

- Java **17** con *desugaring* automático (records, `switch` expressions, text blocks).
- Dependencias Maven resueltas desde Maven Central y Google Maven.
- Cada librería se **renombra** dentro de la extensión para no chocar con App Inventor ni con otras extensiones.
- `AndroidManifest.xml` propio, fusionado con el de las AAR.
- R8 en cada build (minifica y opcionalmente ofusca).
- Documentación Markdown de bloques generada en cada build.
- **«Ready for AI coding agents: new projects include instructions that teach them to write, build and check extensions»**【23】 — los proyectos nuevos traen instrucciones para agentes.

### 7.3 Bolt CLI

Instalación en PowerShell【24】:

```powershell
iwr https://raw.githubusercontent.com/TechHamara/bolt-cli/main/scripts/install/install.ps1 -useb | iex

# variantes documentadas
& { $(iwr https://raw.githubusercontent.com/TechHamara/bolt-cli/main/scripts/install/install.ps1 -useb) } -InstallPath "D:\Tools\Bolt"
& { $(iwr https://raw.githubusercontent.com/TechHamara/bolt-cli/main/scripts/install/install.ps1 -useb) } -SkipJava
```

Solo necesita un **JRE/JDK 11+**: trae su propio compilador (`ecj.jar`), así que **no hace falta `javac`**【24】. Ciclo:

```powershell
bolt create MiExtension -l Java -p com.ejemplo      # -l Java|Kotlin, -p paquete
cd MiExtension
bolt build                                          # .aix en .\out
bolt generate helper int                            # genera un helper de bloque desplegable
```

Extras útiles【24】:

- **Daemon de compilación** en el puerto `19090`: `bolt daemon start|status|stop`. Cuando está activo, `bolt build` delega en él y baja de 3–4 segundos.
- `bolt create -t str|int` genera el *skeleton* con el helper ya cableado.
- `-r`/`--proguard`, `-s`/`--r8`, `-dx`/`--dex`, `--deannotate`.
- `bolt run` para *hot-reload* contra el Companion por Wi-Fi.

### 7.4 FAST

Instalación y ciclo (según su wiki)【25】:

```powershell
fast create MiExtension      # pide paquete, autor y lenguaje
cd MiExtension
fast build                   # .aix en .\out
```

- Configuración declarativa en **`fast.yml`** (dependencias, assets, manifest, JDK).
- **No requiere anotaciones a nivel de clase** salvo `@DesignerComponent` (o `@Component`), lo que permite **varios componentes por extensión**【25】.
- Acepta las anotaciones nuevas y las clásicas: `@Component`, `@Function`, `@Property`, `@Event`, `@Designer`【25】.
- Soporta Java 8 con lambdas, Kotlin, Xtend, AARs, recursos y `AndroidManifest.xml`【25】.

### 7.5 Ant clásico (método oficial)

Solo si necesitas el árbol completo de App Inventor o el `extension-template` oficial.

1. **JDK 8**, **Ant 1.10+**, **Git 2.3.10+**【19】.
2. Clona las fuentes:

   ```powershell
   git clone https://github.com/mit-cml/appinventor-sources.git
   cd appinventor-sources
   ```

   o, para una extensión suelta, el template oficial:

   ```powershell
   git clone --recurse-submodules https://github.com/mit-cml/extension-template.git mi-extension
   ```

3. Coloca el código en `appinventor/components/src/com/.../` (en el template, bajo `src/`) y las librerías en `lib/deps/`【19】.
4. Compila:

   ```powershell
   cd appinventor
   ant extensions
   ```

   El objetivo `extensions` limpia `components` y ejecuta `components:extensions`【9】, que compila, genera el `.jar`, lo procesa con el *annotation processor* y empaqueta cada extensión【10】.
5. **Dónde queda el `.aix`:** en `${local.build.dir}/extensions`, y `local.build.dir` es `${basedir}/build`【8】, es decir:

   ```
   appinventor\components\build\extensions\<NombreDeLaExtension>.aix
   ```

**Por qué se insiste en JDK 8.** En `appinventor/build-common.xml`, la versión de `-source`/`-target` se deriva del JDK que ejecuta Ant【8】:

```xml
<condition property="lang.version" value="8" else="${java.specification.version}">
  <matches pattern="1.\d+" string="${java.specification.version}" />
</condition>
```

Con JDK 8 la propiedad vale `"8"`; con JDK 17 o 24 vale `"17"`/`"24"`, y el bytecode generado deja de ser compatible con el runtime que espera el build server. El template oficial lo dice sin rodeos: *«Do not use Java 8 or newer features as our build system does not yet support this»*【19】.

### 7.6 Anotaciones

Las 31 clases del paquete `com.google.appinventor.components.annotations`【14】. Las que se usan de verdad:

| Anotación | Firma y parámetros reales | Obligatoria |
|---|---|---|
| `@DesignerComponent` | `version` (int, **sin valor por defecto**), `description`, `category`, `nonVisible` (`false`), `showOnPalette` (`true`), `iconName`, `helpUrl`, `androidMinSdk`, `versionName`, `dateBuilt`, `licenseName` | **Sí**, define el componente |
| `@SimpleFunction` | `description`, `userVisible` (`true`) | En cada método expuesto |
| `@SimpleProperty` | `description`, `category`, `userVisible` (`true`) | En cada propiedad expuesta |
| `@SimpleEvent` | `description`, `userVisible` (`true`) | En cada evento |
| `@DesignerProperty` | `editorType`, `defaultValue`, `alwaysSend` (`false`), `editorArgs` | En propiedades editables en el diseñador |
| `@SimpleObject` | — | Recomendada en la clase |
| `@UsesPermissions` | `permissionNames` (String) o `value` (String[]), `constraints` | Si necesitas permisos |
| `@UsesLibraries` | `libraries` (String) o `value` (String[]) | Si necesitas JARs propios |
| `@UsesAssets` | `fileNames` | Si la extensión trae assets |
| `@UsesActivities`, `@UsesServices`, `@UsesBroadcastReceivers`, `@UsesContentProviders`, `@UsesQueries`, `@UsesFeatures`, `@UsesNativeLibraries`, `@UsesXmls`, `@UsesApplicationMetadata`, `@UsesActivityMetadata` | según la clase | Solo para integración con Android |

> **Cuidado con las anotaciones que «todo el mundo cita» y no existen en App Inventor.** No hay `@UsesNonVisibleComponent` ni `@Weavable` en el paquete oficial【14】; la invisibilidad se declara con `@DesignerComponent(nonVisible = true)`. Esas anotaciones pertenecen a otros forks (Kodular/Niotron) y **no compilan** contra las fuentes de MIT.

En [references/examples.md](references/examples.md) hay una extensión Java mínima y completa, con la clase base correcta y todas las anotaciones en su sitio.

### 7.7 Importar la extensión

1. Compila y localiza el `.aix` (`out/` en Rush/Bolt/FAST; `components/build/extensions/` en Ant).
2. En el editor: **Paleta → Extensiones → Importar extensión** y selecciona el `.aix`.
3. La extensión queda dentro del proyecto en `assets/external_comps/<id>/` con `classes.jar`, `components.json`, `extension.properties` y `files/`【verificado en esta máquina】.
4. Para verificar sin abrir el editor, con el CLI de esta skill:

   ```powershell
   python scripts\aia_tool.py extensions MiApp.aia
   ```

### 7.8 Extensiones y AI2Offline

- La **galería pública de extensiones** de MIT no está disponible sin internet: los `.aix` hay que tenerlos en disco.
- Cualquier `.aix` compilado contra las fuentes de App Inventor **debería** importar en AI2Offline si la versión de AI2Offline es igual o más nueva que la que usó el autor. Un `.aix` compilado contra un fork (Kodular, Niotron) suele fallar.
- Si el build se queda bloqueado por una extensión, el error típico del foro es *«Extension blocking the build using ai2offline»*【2】: compila sin extensiones, añádelas de una en una y localiza la culpable.

---

## 8. Empaquetar APK

1. Los tres procesos en marcha: **servidor** (8888), **build server** y, si hace falta probar, **aiStarter**【3】【4】.
2. En el editor: **Compilar → App (APK)**. El `.apk` se descarga al navegador.
3. Si falla, revisa en este orden:
   - `C:\ai2tmp` existe y es escribible (§3.1).
   - Hay al menos 2 GB de RAM libre para el build server.
   - `JAVA_HOME` apunta a un JDK 11 funcional.
   - El proyecto **no** tiene un `AboutScreen` heredado de la versión online (§9).
   - No hay extensiones incompatibles.
4. **Firma:** el APK que genera AI2Offline se firma con el keystore del servidor (`war/WEB-INF/keystore/`)【verificado en esta máquina】. Eso sirve para instalar y probar, **no** para publicar en Google Play con actualizaciones: Play exige que la clave de firma sea tuya y **no se pueda perder**. AI2Offline no es un pipeline de publicación; para publicar, saca el `.aia` a la versión online o firma el APK por separado con `apksigner` y tu propio keystore.
5. **AAB:** AI2Offline compila **APK**. La versión online de App Inventor ofrece `.aab` en algunos flujos; si el usuario necesita un App Bundle para Play, indícalo como limitación y propón el camino alternativo (§10).

---

## 9. Diferencias entre AI2Offline y la versión online

| Aspecto | Online (`ai2.appinventor.mit.edu`) | AI2Offline |
|---|---|---|
| Edición del manifest | No | **Sí** (`Edit Manifest`)【1】 |
| Paquete personalizado | No (fijo `appinventor.ai_<email>.<Proyecto>`) | **Sí** (`pkgName`)【1】【20】 |
| Nombre del paquete por defecto | `appinventor.ai_<email>.<Proyecto>` | `com.<algo>.<Proyecto>`【20】 |
| Tamaño máximo de `.aia` | Según cuota de cuenta | **50 MB**【1】 |
| Permiso `INTERNET` | Activo por defecto | **Hay que marcarlo a mano** en las propiedades de la pantalla【19】 |
| `minSdkVersion` | El de la versión | **19** desde 4.6.2【19】 |
| Propiedad `AboutScreen` | Disponible | **Eliminada**: debe quedar vacía en todas las pantallas y no usarse en bloques【20】 |
| Galería de extensiones | Sí | No: `.aix` en disco |
| Cuentas | Cuenta MIT | Cuenta local del servidor |
| App Bundle (`.aab`) | Según flujo | No: APK |
| Servicios que requieren Google | Según componente | Muchos no funcionan offline (§10) |

Además, un `.aia` exportado desde el editor **online como usuario** no incluye `.yail`; solo lo incluye si se exporta desde una cuenta de administrador del servidor【21】. No cuentes con él.

---

## 10. Limitaciones conocidas y cómo mitigarlas

| Limitación | Síntoma | Mitigación |
|---|---|---|
| **`AboutScreen` eliminado** | La app compila pero se comporta raro, o falla al importar | Vaciar `AboutScreen` en todas las pantallas y quitar sus bloques【20】 |
| **`FirebaseDB.FirebaseURL` vacío** | `NullPointerException` en `FirebaseDB.FirebaseURL` al arrancar el APK | Rellenar la URL de Firebase o eliminar el componente si no se usa【20】 |
| **Permiso INTERNET desactivado** | `ERR_CACHE_MISS` o páginas en blanco en el `WebViewer` | Marcar `InternetPermission` en las propiedades de la pantalla【19】 |
| **JDK equivocado** | Fallos de compilación o bytecode incompatible | JDK 11 para el servidor; JDK 8 para el método Ant clásico (§7.5) |
| **`C:\ai2tmp` fijado** | `Build failed! Connection refused: connect` o errores de escritura | Editar `WinStartBuildServer.cmd` o crear la carpeta con permisos |
| **Companion de la Play Store** | «No se puede conectar» | Usar `AI2 Offline Companion.apk` del paquete【2】 |
| **Firewall** | Companion no conecta; `8004` no responde | Permitir `java.exe` y `aiStarter.exe` en red privada |
| **Componentes con servicios en la nube** | Mapas, `Firebase`, `CloudDB`, reconocimiento de voz online y traducción fallan o quedan a medias | Diseñar sin ellos, o usar alternativas locales (WebViewer propio, SQLite/`TinyDB`, extensiones offline) |
| **Sin App Bundle** | Play Console rechaza `.apk` en apps nuevas | Exportar el `.aia` a la versión online, o firmar y convertir por separado |
| **Almacén del servidor opaco** | No se pueden editar proyectos «en caliente» | Ciclo exportar → editar `.aia` → importar (§4.2) |
| **`.backup` acumulados** | El almacén crece con `Screen1.bky.<fecha>.backup` | Limpiar solo desde el editor; no tocar el blobstore a mano |

---

## 11. Automatizar con un agente: MCP y CLI

Esta skill trae **dos** formas de que un agente opere un proyecto, y **ninguna** necesita internet.

### 11.1 Servidor MCP `appinventor-offline-mcp`

Está en `mcp/` dentro de esta skill. Es un servidor MCP local por **stdio**, en Node.js/TypeScript, que lee y edita `.aia` en disco.

```powershell
cd <DSH_HOME>\skills\appinventor-offline\mcp
npm install
npm run build
```

Registro en Claude Desktop (`%APPDATA%\Claude\claude_desktop_config.json`), Cursor (`.cursor/mcp.json`) o VS Code (`.vscode/mcp.json`) — ver `mcp/mcp.example.json`:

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

Herramientas (todas con prefijo `ai2_`): `list_projects`, `project_info`, `read_screen`, `list_extensions`, `list_assets`, `read_asset`, `validate_aia`, `server_status` (solo lectura) y `create_project`, `add_component`, `add_blocks`, `write_screen`, `update_project_properties`, `import_asset`, `clear_blocks` (escritura, requieren `AI2_ALLOW_WRITE=1`).

Garantías de seguridad:

- **Solo lectura por defecto.** Sin `AI2_ALLOW_WRITE=1`, las herramientas de escritura se niegan con un mensaje que explica cómo activarlas.
- **Sandbox de rutas.** Todo se resuelve con `realpath` y se compara por prefijo con separador: `AI2_PROJECTS_DIR` es la única raíz permitida.
- **Nunca sobrescribe el original.** La salida es un fichero nuevo (`*.edit.aia` por defecto) y se rechaza que `output == input`.
- **Valida antes de creer.** Cada escritura revalida el `.aia` completo.

La especificación detallada (esquemas de entrada, lógica, errores, decisiones de diseño) está en [references/mcp-appinventor-offline.md](references/mcp-appinventor-offline.md).

### 11.2 CLI sin dependencias: `scripts/aia_tool.py`

Si no hay Node, o para un chequeo rápido desde PowerShell, está el CLI en Python puro (solo biblioteca estándar):

```powershell
python scripts\aia_tool.py list   C:\Users\yo\AppInventor
python scripts\aia_tool.py info   MiApp.aia
python scripts\aia_tool.py validate MiApp.aia
python scripts\aia_tool.py screen MiApp.aia Screen1
python scripts\aia_tool.py extensions MiApp.aia
python scripts\aia_tool.py add-comp MiApp.aia Screen1 WebViewer WebViewer1 `
       --prop HomeUrl=http://localhost/index.html --prop Width=-2 -o MiApp.v2.aia
python scripts\aia_tool.py set-prop MiApp.aia pkgName=cu.app.nueva -o MiApp.v2.aia
```

### 11.3 Flujo agente típico

```
exportar .aia en AI2Offline
  → ai2_project_info        (¿qué hay?)
  → ai2_read_screen         (nombres reales de componentes)
  → ai2_add_component / ai2_add_blocks / ai2_import_asset
  → ai2_validate_aia        (¿sigue siendo válido?)
  → importar el .aia nuevo en AI2Offline y probar en el Companion
```

### 11.4 Lo que NO automatiza nadie (y por qué)

Los MCP públicos para App Inventor se apoyan en el editor **vivo**:

- `appinventor-mcp` / `appinventor-axi` (★20) conecta un agente al proyecto abierto en Chrome mediante **una extensión de navegador + demonio local + WebSocket**, y lo dice en sus límites: *«It controls a live browser tab. It is not an offline App Inventor editor»*【27】. Depende de `ai2.appinventor.mit.edu` y de las tripas GWT/Blockly.
- `appinventor-autonomous` se describe como *«MCP server that drives MIT App Inventor: designer, blocks, APK builds and emulator tests»*【28】 — mismo enfoque de conductor del editor.
- `AI2OfflineBuildTool` intenta compilar `.aia` **offline** pero su propio README marca como pendiente compilar proyectos de usuario; solo hace `aiplayapp.aia`【26】.

Conclusión práctica: **ningún MCP público está diseñado para AI2Offline**. Para automatizar offline hay dos caminos reales:

1. **El `.aia` en disco** (lo que hace este MCP) — robusto, sin depender del navegador, pero exige exportar/importar.
2. **Chrome DevTools Protocol** contra el editor abierto con `--remote-debugging-port=9222` — funciona con `localhost:8888`, pero depende de las tripas de GWT/Blockly, se rompe con cada actualización y es frágil. Si se elige este camino, que sea como extra, nunca como base.

---

## 12. Buenas prácticas

**Proyecto y assets**

- Nombra los componentes en un idioma y estilo (inglés, `PascalCase`) y no los renombres después: los bloques guardan el nombre y un renombrado masivo rompe referencias.
- Recursos con **nombres planos** y en minúsculas; sin acentos ni espacios (`app.js`, no `mi app.js`).
- Versiona el proyecto en el propio `.aia` (`versioncode`, `versionname`) antes de cada entrega.
- Exporta un `.aia` de respaldo **antes** de que un agente escriba. Es la única red de seguridad real.

**WebView**

- Prefiere `http://localhost/…` para servir assets en Companion y APK; usa `file:///appinventor_asset/…` si el contenido es estático y no necesita salir a la red【12】.
- Sanitiza todo lo que venga de `getWebViewString()`: viene de una página que puede cargar contenido de terceros.
- No cargues URLs externas en el mismo `WebViewer` que expone `window.AppInventor`: cualquier script de esa página puede escribir en tus bloques.
- Comprueba el 404: si `index.html` está mal escrito, la pantalla queda en blanco sin error visible.
- Gestiona el botón atrás: el `WebViewer` no navega hacia atrás, cierra la app【16】.

**Extensiones**

- Compila contra la versión de App Inventor más cercana posible a la de AI2Offline del usuario; R8 en cada build para no engordar el `.aix`.
- Declara **todos** los permisos con `@UsesPermissions`: si falta uno, el fallo aparece en tiempo de ejecución en el móvil, no al compilar.
- No uses características de Java posteriores al objetivo: en Ant clásico, JDK 8 y ni una lambda【19】.
- Prueba el `.aix` importándolo en un proyecto vacío antes de integrarlo en el proyecto real.

**Errores y diagnóstico**

- Guarda el log de la consola del build server: es la única pista real cuando «Build failed» no dice nada.
- Si algo deja de funcionar tras una actualización de AI2Offline, compara `README.txt` y los `.cmd` de la nueva versión con la anterior: los puertos y la ruta `C:\ai2tmp` cambian entre versiones.
- Antes de culpar al proyecto, comprueba con un proyecto vacío si el entorno compila.

---

## 13. Recursos

**AI2Offline**

- Proyecto en SourceForge: <https://sourceforge.net/projects/ai2offline/>
- Ficheros y versiones: <https://sourceforge.net/projects/ai2offline/files/>
- Foro de soporte del proyecto: <https://sourceforge.net/p/ai2offline/discussion/>
- Tickets: <https://sourceforge.net/p/ai2offline/tickets/>
- Documentación local de la instalación: `README.txt` y `WinStart*.cmd` en la carpeta de AI2Offline

**App Inventor (MIT)**

- Fuentes: <https://github.com/mit-cml/appinventor-sources>
- Plantilla oficial de extensiones: <https://github.com/mit-cml/extension-template>
- Referencia de componentes: <https://ai2.appinventor.mit.edu/reference/components/>
- Foro de la comunidad (sirve también para dudas de AI2Offline, aunque el proyecto tenga el suyo): <https://community.appinventor.mit.edu/>

**Herramientas de extensiones**

- Rush: <https://github.com/shreyashsaitwal/rush-cli>
- Bolt CLI: <https://github.com/TechHamara/bolt-cli>
- FAST: <https://github.com/jewelshkjony/fast-cli>
- Template oficial: <https://github.com/mit-cml/extension-template>

**MCP**

- Especificación: <https://modelcontextprotocol.io/specification/latest>
- SDK de TypeScript: <https://github.com/modelcontextprotocol/typescript-sdk>
- Primer servidor (tutorial): <https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-server.md>

---

## 14. Fuentes

Cada número corresponde a una fuente consultada durante la elaboración de esta skill. El localizador de las citas (`【n†...】`) apunta a la sección, el archivo o el bloque concreto dentro de esa fuente.

1. **AI2Offline — página del proyecto en SourceForge** (mantenedor, licencia Apache-2.0, sistemas operativos, funciones destacadas: `.aia` 50 MB, Custom Package Name, Edit Manifest, Stays up to date) — <https://sourceforge.net/projects/ai2offline/>
2. **AI2Offline — ficheros publicados** (versiones 8.3 a 4.0 con fechas; `AI2Offline8.3.7z`, `AI2Offline_x64.exe`, `AI2 Offline Companion.apk`) — <https://sourceforge.net/projects/ai2offline/files/> · <https://sourceforge.net/projects/ai2offline/files/8.3/>
3. **AI2Offline — `README.txt` de la instalación** (dependencia de JDK 11, `WinStartAIServer.cmd`, `localhost:8888`, `WinStartBuildServer.cmd`, `JAVA_HOME`/`PATH`) — `C:\AI2Offline7.8\README.txt` [verificado en esta máquina]
4. **AI2Offline — scripts de arranque** (`WinStartAIServer.cmd`: `DevAppServerMain --port=8888 --address=0.0.0.0 war`; `WinStartBuildServer.cmd`: `C:\ai2tmp`, `-Xms2048m -Xmx2048m`, `-Dfile.encoding=UTF-8`, `--dexCacheDir`; `WinStartAIStarter.cmd`) — `C:\AI2Offline7.8\WinStart*.cmd` [verificado en esta máquina]
5. **App Inventor — `appinventor/starter/README.txt`** (el servidor escucha en 8888; el puerto 80 se usa solo detrás de un proxy Apache/Nginx; formato de `appinventor.ini`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/starter/README.txt>
6. **App Inventor — `appinventor/misc/emulator-support/aiStarter.py`** (`run(host='127.0.0.1', port=8004)`; rutas `/ping/`, `/utest/`, `/echeck/`, `/start/`, `/emulatorreset/`, `/reset/`, `/replstart/<device>`; `adb forward tcp:8001 tcp:8001`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/misc/emulator-support/aiStarter.py>
7. **App Inventor — `appinventor/blocklyeditor/src/replmgr.js`** (llamadas a `http://localhost:8004/start/` y `/ucheck/`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/blocklyeditor/src/replmgr.js>
8. **App Inventor — `appinventor/build-common.xml`** (`local.build.dir = ${basedir}/build`; regla `lang.version` que fija Java 8 solo en JDK 8; `ai.javac`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/build-common.xml>
9. **App Inventor — `appinventor/build.xml`** (objetivo `extensions`: limpia `components` y ejecuta `components:extensions`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/build.xml>
10. **App Inventor — `appinventor/components/build.xml`** (`Extensions.dir = ${local.build.dir}/extensions`; objetivos `extensions`, `jarAllExtensions`, `dexAllExtensions`, `packExtension`, `AnnotationProcessors`; ProGuard con `-Dproguard=1`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/components/build.xml>
11. **App Inventor — referencia del componente WebViewer** (`WebViewString`, `getWebViewString()`, `setWebViewString(text)`, `RunJavaScript`) — <https://github.com/mit-cml/appinventor-sources/blob/master/appinventor/docs/markdown/reference/components/userinterface.md>
12. **App Inventor — `WebViewer.java`** (`window.AppInventor`; `@JavascriptInterface`; valor inicial `" "`; `setWebViewString` lanza `WebViewStringChange` en el hilo de UI; `setWebViewStringFromBlocks` no lo lanza; `RunJavaScript` envuelve en `javascript:(function(){…})()`; desde nb184a `http://localhost/` sirve assets en Companion y APK; `file:///appinventor_asset/`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/components/src/com/google/appinventor/components/runtime/WebViewer.java>
13. **App Inventor — `HoneycombWebViewClient.java`** (`shouldInterceptRequest` intercepta `http://localhost/` y `file:///appinventor_asset/`; `getForm().openAsset(path)`; cabecera `Access-Control-Allow-Origin: localhost`; MIME por `URLConnection`; 404 si falta el recurso) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/components/src/com/google/appinventor/components/runtime/util/HoneycombWebViewClient.java>
14. **App Inventor — paquete `components.annotations`** (listado de las 31 clases: `DesignerComponent`, `DesignerProperty`, `SimpleFunction`, `SimpleProperty`, `SimpleEvent`, `SimpleObject`, `UsesPermissions`, `UsesLibraries`, `UsesAssets`, `UsesActivities`, `UsesServices`, `UsesBroadcastReceivers`, `UsesContentProviders`, `UsesQueries`, `UsesFeatures`, `UsesNativeLibraries`, `UsesXmls`, …) — <https://api.github.com/repos/mit-cml/appinventor-sources/contents/appinventor/components/src/com/google/appinventor/components/annotations?ref=master>
15. **App Inventor — firmas de las anotaciones** (`DesignerComponent`: `version` obligatorio, `nonVisible`, `showOnPalette`, `iconName`, `helpUrl`, `androidMinSdk`; `SimpleFunction`/`SimpleProperty`/`SimpleEvent`: `description`, `userVisible`; `DesignerProperty`: `editorType`, `defaultValue`, `alwaysSend`, `editorArgs`; `UsesPermissions`: `permissionNames`/`value`/`constraints`; `UsesLibraries`: `libraries`/`value`; `UsesAssets`: `fileNames`) — `appinventor/components/src/com/google/appinventor/components/annotations/*.java` en el repositorio anterior
16. **App Inventor — documentación del WebViewer** (aviso «this is not a full browser»; eventos `PageLoaded`, `BeforePageLoad`, `ErrorOccurred`, `WebViewStringChange`) — `WebViewer.java` y `docs/markdown/reference/components/userinterface.md`
17. **App Inventor — `YoungAndroidProjectService.java`** (construcción del `.scm` como `"#|\n$JSON\n" + …`; gestión del proyecto youngandroid) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/appengine/src/com/google/appinventor/server/project/youngandroid/YoungAndroidProjectService.java>
18. **App Inventor — `.scm` real del Companion** (`appinventor/aiplayapp/src/edu/mit/appinventor/aicompanion3/Screen1.scm`: envoltorio `#|\n$JSON\n…\n|#`, `YaVersion`, `Properties.$Components`) — <https://raw.githubusercontent.com/mit-cml/appinventor-sources/master/appinventor/aiplayapp/src/edu/mit/appinventor/aicompanion3/Screen1.scm>
19. **Foro MIT App Inventor — «WebView Page Loading Issue with AI2Offline»** (el permiso INTERNET ya no viene activado por defecto en AI2Offline: hay que marcar `InternetPermission` en las propiedades de Screen1; `minSdkVersion` 19 desde 4.6.2; respuesta del mantenedor Ramiro) — <https://community.appinventor.mit.edu/t/73844>
20. **Foro MIT App Inventor — «AI2OFFLINE custom package name»** (paquete `com.<x>.<Proyecto>` frente a `appinventor.ai_<email>.<Proyecto>`; `AboutScreen` eliminado en AI2Offline; `NullPointerException` en `FirebaseDB.FirebaseURL` cuando la URL está vacía) — <https://community.appinventor.mit.edu/t/47344>
21. **Foro MIT App Inventor — «AI2OfflineBuildTool»** (el `.aia` exportado por el usuario **no** contiene `.yail`; el `.yail` solo existe durante el build) — <https://community.appinventor.mit.edu/t/153892> · <https://github.com/jewelshkjony/AI2OfflineBuildTool>
22. **Foro MIT App Inventor — «Error: 405 Method Not Allowed (AI2Offline)»** (`http://127.0.0.1:8004/` no tiene ruta raíz: es aiStarter) — <https://community.appinventor.mit.edu/t/99292>
23. **Rush — README oficial** (JDK 17+, instalación en PowerShell con `iwr … install.ps1 -useb | iex`, `rush create --package --language --ide`, `rush build` → `out/`, Kotlin/Java 17, Maven, R8, `AndroidManifest.xml`, instrucciones para agentes de IA) — <https://github.com/shreyashsaitwal/rush-cli>
24. **Bolt CLI — README oficial** (JRE/JDK 11+ con JDK 17 recomendado, `ecj.jar` propio sin `javac`, instalación PowerShell con `-InstallPath`/`-SkipJava`, `bolt create -l -p`, `bolt build` → `out/`, `bolt generate helper`, daemon en `19090`, `bolt run` hot-reload) — <https://github.com/TechHamara/bolt-cli>
25. **FAST — README oficial** (`fast create`, `fast build` → `out/`, `fast.yml`, anotaciones `@Component`/`@Function`/`@Property`/`@Event`/`@Designer` con compatibilidad de las clásicas, Java 8 con lambdas, Kotlin, AARs, migración desde Rush/extension-template/appinventor-sources) — <https://github.com/jewelshkjony/fast-cli>
26. **`AI2OfflineBuildTool`** (intento de compilador offline; solo compila `aiplayapp.aia`, los proyectos de usuario están pendientes) — <https://github.com/jewelshkjony/AI2OfflineBuildTool>
27. **`appinventor-mcp` / `appinventor-axi`** (★20; puente por extensión de Chrome + demonio local + WebSocket `:8765`; comandos `tree`, `add`, `set`, `rm`, `blocks`, `screenshot`, `diagnostics`; límites declarados: *«It controls a live browser tab. It is not an offline App Inventor editor»*) — <https://github.com/rhyumiranda/appinventor-mcp>
28. **`appinventor-autonomous`** (descripción: *«MCP server that drives MIT App Inventor: designer, blocks, APK builds and emulator tests»*) — <https://github.com/reyi06/appinventor-autonomous>
29. **`cobinrox/ai2offline`** (alternativa basada en Docker para desarrollar AI2 offline en Windows; requiere Docker, Git y descarga inicial desde internet) — <https://github.com/cobinrox/ai2offline>
30. **MCP — SDK de TypeScript v2** (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`; ESM, Node 20+; `McpServer`, `registerTool`, `registerResource`, `registerPrompt`, `serveStdio`) — <https://github.com/modelcontextprotocol/typescript-sdk>
31. **MCP — «Build your first server»** (`registerTool(name, config, handler)`; `inputSchema` como único esquema Zod; `isError: true`; stdout es el protocolo y los logs van a `stderr`; Inspector) — <https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/get-started/first-server.md>
32. **MCP — especificación vigente** (revisión `2026-07-28`; sin `initialize`; versión y capacidades en `_meta`; MRTR con `input_required`; `subscriptions/listen`; roots/sampling/logging deprecados) — <https://modelcontextprotocol.io/specification/2026-07-28> · <https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning>
33. **Proyectos `.aia` reales de AI2Offline** (`plantillas.aia`, `gearpost.aia`: estructura ZIP, `#|\n$JSON\n…|#`, `project.properties` con `aname`/`pkgName`/`editManifest`/`cleartextTrafficPermitted`, `assets/external_comps/<id>/`, ausencia de `.yail`) — ficheros del usuario [verificado en esta máquina]
34. **Almacén de proyectos de AI2Offline** (`war/WEB-INF/appengine-generated/local_db.bin` + 241 blobs `encoded_gs_key_*` que decodifican a `/gs/app_default_bucket/<idProyecto>/src|assets|build/…`) — inspección directa de la instalación [verificado en esta máquina]