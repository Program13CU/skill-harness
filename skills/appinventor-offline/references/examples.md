# Ejemplos completos — App Inventor offline

Ejemplos listos para copiar. Todo lo que aparece aquí se ha contrastado con el código de MIT App Inventor y con proyectos `.aia` reales exportados desde AI2Offline; los bloques llevan la forma exacta que App Inventor serializa.

---

## 1. App «web-first» completa con `WebViewer`

Objetivo: la interfaz entera vive en HTML/CSS/JS dentro de `assets`, y los bloques solo hacen de pegamento.

### 1.1 Estructura de archivos

Recuerda que App Inventor **aplana los nombres** de los recursos: nada de subcarpetas.

```
assets/
├── index.html
├── index.css
├── index.js
└── logo.png
```

### 1.2 `index.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Mi App</title>
  <link rel="stylesheet" href="index.css">
</head>
<body>
  <header class="cabecera">
    <img src="logo.png" alt="Logo" class="logo">
    <h1>Mi App</h1>
  </header>

  <main class="contenido">
    <section class="tarjeta">
      <h2>Datos del dispositivo</h2>
      <pre id="info">Consultando…</pre>
      <button id="btnConsultar" type="button">Consultar</button>
    </section>

    <section class="tarjeta">
      <h2>Mensajes de la app</h2>
      <ul id="log"></ul>
    </section>
  </main>

  <script src="index.js"></script>
</body>
</html>
```

### 1.3 `index.css`

```css
:root {
  --primario: #3f51b5;
  --acento: #ff4081;
  --fondo: #f5f6fa;
  --texto: #1b1b1f;
}

* { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }

body {
  margin: 0;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  background: var(--fondo);
  color: var(--texto);
  /* Espacio para la barra de estado de Android */
  padding-top: env(safe-area-inset-top);
}

.cabecera {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px;
  background: var(--primario);
  color: #fff;
}
.cabecera h1 { font-size: 20px; margin: 0; }
.logo { width: 36px; height: 36px; }

.contenido { padding: 16px; display: grid; gap: 16px; }

.tarjeta {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 1px 3px rgb(0 0 0 / 12%);
}
.tarjeta h2 { margin: 0 0 12px; font-size: 16px; }

button {
  width: 100%;
  padding: 12px;
  border: 0;
  border-radius: 8px;
  background: var(--acento);
  color: #fff;
  font-size: 16px;
  font-weight: 600;
}

pre { white-space: pre-wrap; word-break: break-word; margin: 0 0 12px; font-size: 13px; }

#log { list-style: none; margin: 0; padding: 0; font-size: 14px; }
#log li { padding: 6px 0; border-bottom: 1px solid #eee; }
```

### 1.4 `index.js`

```javascript
/* Puente con App Inventor.
 *
 * - App Inventor -> JS : lee window.AppInventor.getWebViewString() con polling
 *                        (no hay evento, el canal es una sola cadena).
 * - JS -> App Inventor : window.AppInventor.setWebViewString(texto) dispara
 *                        el evento WebViewStringChange en los bloques.
 *
 * Todos los mensajes llevan un campo "tipo" para que los bloques puedan
 * discriminar sin adivinar la forma del JSON.
 */
(function () {
  'use strict';

  var ultimoMensaje = null;
  var temporizador = null;

  function log(texto) {
    var lista = document.getElementById('log');
    var item = document.createElement('li');
    item.textContent = texto;
    lista.appendChild(item);
  }

  /** JS -> App Inventor */
  function enviar(tipo, datos) {
    if (!window.AppInventor || typeof window.AppInventor.setWebViewString !== 'function') {
      log('(sin puente: esto solo funciona dentro del WebViewer)');
      return;
    }
    window.AppInventor.setWebViewString(JSON.stringify({
      tipo: tipo,
      datos: datos || null,
      ts: Date.now()
    }));
  }

  /** App Inventor -> JS */
  function recibir(mensaje) {
    switch (mensaje.tipo) {
      case 'info':
        document.getElementById('info').textContent = mensaje.datos || '';
        break;
      case 'log':
        log(String(mensaje.datos));
        break;
      case 'tema':
        document.documentElement.style.setProperty('--primario', mensaje.datos);
        break;
      default:
        log('Mensaje no reconocido: ' + mensaje.tipo);
    }
  }

  function vigilarPuente() {
    if (!window.AppInventor || typeof window.AppInventor.getWebViewString !== 'function') return;

    temporizador = window.setInterval(function () {
      var actual = window.AppInventor.getWebViewString();

      // El valor inicial de WebViewString es " " (un espacio), no "".
      if (actual === ultimoMensaje || actual === null || actual.trim() === '') return;
      ultimoMensaje = actual;

      try {
        recibir(JSON.parse(actual));
      } catch (error) {
        // La app puede mandar texto plano; se muestra tal cual.
        recibir({ tipo: 'log', datos: actual });
      }
    }, 150);
  }

  function detener() {
    if (temporizador !== null) {
      window.clearInterval(temporizador);
      temporizador = null;
    }
  }

  document.getElementById('btnConsultar').addEventListener('click', function () {
    enviar('pedirInfo', { origen: 'boton' });
  });

  document.addEventListener('DOMContentLoaded', function () {
    vigilarPuente();
    enviar('listo', { version: 1 });
  });

  // Se expone para que los bloques puedan parar el polling con RunJavaScript
  // si hace falta ahorrar batería.
  window.detenerPuente = detener;
})();
```

### 1.5 Los bloques

**`Screen1.Initialize`** — saluda al WebViewer cuando la página ya está cargada:

```
when Screen1.Initialize
  set WebViewer1.WebViewString to
      join("{\"tipo\":\"info\",\"datos\":\"", get start value, "\"}")
```

En la práctica es más limpio construir el JSON con **listas** y `Web.JsonTextEncode`, que escapa las comillas por ti:

```
when Screen1.Initialize
  set global dispositivo to make a list
     "tipo"       "info"
     "datos"      join(get Android version, " / ", get Model)
  set WebViewer1.WebViewString to Web1.JsonTextEncode(global dispositivo)
```

**`WebViewer1.WebViewStringChange`** — recibe lo que manda el JavaScript:

```
when WebViewer1.WebViewStringChange (value)
  local mensaje  = Web1.JsonTextDecode(value)
  local tipo     = get value for key "tipo" in dictionary mensaje
  if tipo = "listo"
  then
     call Notifier1.ShowAlert("Interfaz lista")
  else if tipo = "pedirInfo"
  then
     set WebViewer1.WebViewString to Web1.JsonTextEncode(
        make a list "tipo" "info" "datos" join(get Android version, " / ", get Model))
  else if tipo = "log"
  then
     call Notifier1.LogMessage(get value for key "datos" in dictionary mensaje)
```

**XML equivalente**, con la forma real que serializa App Inventor (útil para `ai2_add_blocks` o para editar el `.bky` a mano):

```xml
<block type="component_event" id="evt1" x="40" y="40"><mutation xmlns="http://www.w3.org/1999/xhtml" component_type="WebViewer" is_generic="false" instance_name="WebViewer1" event_name="WebViewStringChange"></mutation><field name="COMPONENT_SELECTOR">WebViewer1</field><statement name="DO"><block type="component_method" id="m1"><mutation xmlns="http://www.w3.org/1999/xhtml" component_type="Notifier" method_name="LogMessage" is_generic="false" instance_name="Notifier1"></mutation><field name="COMPONENT_SELECTOR">Notifier1</field><value name="ARG0"><block type="lexical_variable_get" id="lv1"><mutation><eventparam name="value"></eventparam></mutation><field name="VAR">value</field></block></value></block></statement></block>
```

Puntos clave del XML, verificados sobre un `.bky` real:

- El evento es `type="component_event"` y el nombre del evento va en el atributo `event_name` del `<mutation>`, **no** en un `field`.
- El componente concreto va en `<field name="COMPONENT_SELECTOR">`.
- El cuerpo del evento es `<statement name="DO">`.
- El parámetro del evento se lee con `type="lexical_variable_get"` y `<mutation><eventparam name="value"/></mutation>`.
- Las llamadas a métodos son `type="component_method"` con `method_name` y argumentos `<value name="ARG0">`, `ARG1`…

### 1.6 Montarlo paso a paso

Con el CLI (sin Node):

```powershell
$cli = "scripts\aia_tool.py"
python $cli list C:\Users\yo\AppInventor
# Genera un proyecto nuevo y añade el WebViewer
python $cli add-comp C:\Users\yo\AppInventor\MiApp.aia Screen1 WebViewer WebViewer1 `
       --prop HomeUrl=http://localhost/index.html --prop Width=-2 --prop Height=-2 `
       --prop FollowLinks=false -o C:\Users\yo\AppInventor\MiApp.web.aia
python $cli validate C:\Users\yo\AppInventor\MiApp.web.aia
```

Con el MCP (§ 5 de este documento), el mismo flujo es:

```
ai2_create_project  { projectName: "MiApp" }
ai2_add_component   { project: "MiApp.aia", type: "WebViewer", name: "WebViewer1",
                      properties: { HomeUrl: "http://localhost/index.html", Width: "-2", Height: "-2" },
                      output: "MiApp.web.aia" }
ai2_import_asset    { project: "MiApp.web.aia", sourcePath: "index.html" }
ai2_import_asset    { project: "MiApp.web.aia", sourcePath: "index.css" }
ai2_import_asset    { project: "MiApp.web.aia", sourcePath: "index.js" }
ai2_add_blocks      { project: "MiApp.web.aia", blocksXml: "<block …>…</block>" }
ai2_validate_aia    { project: "MiApp.web.aia" }
```

Los ficheros de recursos hay que crearlos antes en disco (`sourcePath` es una ruta dentro de `AI2_PROJECTS_DIR` o absoluta dentro de él).

Después: **importar el `.aia` en AI2Offline y probar en el Companion**. El navegador del móvil no ejecuta el HTML, así que la interfaz solo se ve dentro del `WebViewer`.

---

## 2. Catálogo de bloques verificados

Formas reales extraídas de proyectos de AI2Offline. Sirven como plantilla para construir XML a mano o para que un agente sepa qué esperar al leer un `.bky`.

### 2.1 Evento de componente

```xml
<block type="component_event" id="ID" x="40" y="40">
  <mutation xmlns="http://www.w3.org/1999/xhtml" component_type="Form" is_generic="false" instance_name="Screen1" event_name="Initialize"></mutation>
  <field name="COMPONENT_SELECTOR">Screen1</field>
  <statement name="DO">
    <!-- bloques del manejador -->
  </statement>
</block>
```

### 2.2 Llamada a método con argumentos

```xml
<block type="component_method" id="ID">
  <mutation xmlns="http://www.w3.org/1999/xhtml" component_type="Web" method_name="JsonTextDecode" is_generic="false" instance_name="Web1"></mutation>
  <field name="COMPONENT_SELECTOR">Web1</field>
  <value name="ARG0"><!-- primer argumento --></value>
  <value name="ARG1"><!-- segundo argumento --></value>
</block>
```

### 2.3 Leer y escribir una propiedad

```xml
<!-- set Web1.Url to "…" -->
<block type="component_set_get" id="ID">
  <mutation xmlns="http://www.w3.org/1999/xhtml" component_type="Web" set_or_get="set" property_name="Url" is_generic="false" instance_name="Web1"></mutation>
  <field name="COMPONENT_SELECTOR">Web1</field>
  <field name="PROP">Url</field>
  <value name="VALUE"><!-- nuevo valor --></value>
</block>
```

Para **leer** la propiedad, `set_or_get="get"` y sin `<value name="VALUE">`.

### 2.4 Referencia a otro componente como argumento

```xml
<block type="component_component_block" id="ID">
  <mutation xmlns="http://www.w3.org/1999/xhtml" component_type="HorizontalArrangement" instance_name="DisposicionHorizontal1"></mutation>
  <field name="COMPONENT_SELECTOR">DisposicionHorizontal1</field>
</block>
```

### 2.5 Variables

```xml
<!-- Declaración global (nivel superior del .bky) -->
<block type="global_declaration" id="ID" x="40" y="200">
  <field name="NAME">contador</field>
  <value name="VALUE"><block type="math_number" id="N"><field name="NUM">0</field></block></value>
</block>

<!-- initialize global contador to 0   ó   set global contador to 5 -->
<block type="lexical_variable_set" id="ID">
  <field name="VAR">global contador</field>
  <value name="VALUE"><block type="math_number" id="N"><field name="NUM">5</field></block></value>
</block>

<!-- get global contador -->
<block type="lexical_variable_get" id="ID">
  <field name="VAR">global contador</field>
</block>

<!-- Parámetro de un evento -->
<block type="lexical_variable_get" id="ID">
  <mutation><eventparam name="responseContent"></eventparam></mutation>
  <field name="VAR">responseContent</field>
</block>
```

### 2.6 Control de flujo

```xml
<!-- if … then … else -->
<block type="controls_if" id="ID">
  <mutation else="1"></mutation>
  <value name="IF0"><!-- condición --></value>
  <statement name="DO0"><!-- rama then --></statement>
  <statement name="ELSE"><!-- rama else --></statement>
</block>

<!-- comparación: EQ, NEQ, LT, LTE, GT, GTE -->
<block type="logic_compare" id="ID">
  <field name="OP">EQ</field>
  <value name="A"><block type="math_number" id="N"><field name="NUM">200</field></block></value>
  <value name="B"><!-- otra expresión --></value>
</block>

<!-- and / or / not -->
<block type="logic_operation" id="ID"><field name="OP">AND</field>…</block>
<block type="logic_boolean" id="ID"><field name="BOOL">TRUE</field></block>
<block type="logic_negate" id="ID">…</block>
```

### 2.7 Texto, números y listas

```xml
<block type="text" id="ID"><field name="TEXT">hola</field></block>
<block type="math_number" id="ID"><field name="NUM">3.14</field></block>

<!-- join (n argumentos) -->
<block type="text_join" id="ID"><mutation items="3"></mutation>
  <value name="ADD0">…</value><value name="ADD1">…</value><value name="ADD2">…</value>
</block>

<!-- make a list (n elementos) -->
<block type="lists_create_with" id="ID"><mutation items="2"></mutation>
  <value name="ADD0">…</value><value name="ADD1">…</value>
</block>

<!-- look up in pairs -->
<block type="lists_lookup_in_pairs" id="ID">
  <value name="KEY">…</value><value name="LIST">…</value><value name="NOTFOUND">…</value>
</block>
```

### 2.8 Procedimientos

```xml
<!-- to R101 … (sin valor de retorno) -->
<block type="procedures_defnoreturn" id="ID" x="40" y="400">
  <field name="NAME">R101</field>
  <statement name="STACK"><!-- cuerpo --></statement>
</block>

<!-- llamada -->
<block type="procedures_callnoreturn" id="ID">
  <mutation name="R101"></mutation>
  <field name="PROCNAME">R101</field>
</block>
```

### 2.9 Bloques que **no** son de App Inventor

En proyectos protegidos aparecen tipos como `obfuscated_text` con `<mutation confounder="…">`:

```xml
<block type="obfuscated_text" id="ID">
  <mutation confounder="dklzgsby"></mutation>
  <field name="TEXT">https://ejemplo.cu/api</field>
</block>
```

**No son bloques estándar**: los inyecta una extensión de terceros (ofuscación de cadenas). Un agente que intente interpretarlos como texto normal obtendrá conclusiones falsas — el `TEXT` visible puede no ser el valor real en tiempo de ejecución.

---

## 3. Extensión Java completa (invisible, con permisos y evento)

`MiSaludo.java` — funciona con Rush, Bolt, FAST y el método Ant clásico. Categoría `EXTENSION`, base `AndroidNonvisibleComponent`.

```java
package com.ejemplo.misaludo;

import android.app.Activity;
import android.content.Context;
import android.os.Build;
import com.google.appinventor.components.annotations.DesignerComponent;
import com.google.appinventor.components.annotations.DesignerProperty;
import com.google.appinventor.components.annotations.SimpleEvent;
import com.google.appinventor.components.annotations.SimpleFunction;
import com.google.appinventor.components.annotations.SimpleObject;
import com.google.appinventor.components.annotations.SimpleProperty;
import com.google.appinventor.components.annotations.UsesPermissions;
import com.google.appinventor.components.common.ComponentCategory;
import com.google.appinventor.components.common.PropertyTypeConstants;
import com.google.appinventor.components.runtime.AndroidNonvisibleComponent;
import com.google.appinventor.components.runtime.ComponentContainer;
import com.google.appinventor.components.runtime.EventDispatcher;
import com.google.appinventor.components.runtime.util.YailList;

import java.util.ArrayList;
import java.util.List;

/**
 * Extensión de ejemplo: saluda, informa del dispositivo y devuelve listas.
 *
 * @DesignerComponent es obligatoria y declara el componente en la paleta.
 * nonVisible = true  -> componente no visual (no ocupa pantalla).
 * version            -> súbela en cada cambio: App Inventor la usa para
 *                       actualizar proyectos ya existentes.
 */
@DesignerComponent(
    version = 1,
    versionName = "1.0",
    description = "Extensión de ejemplo: saludos, datos del dispositivo y listas.",
    category = ComponentCategory.EXTENSION,
    nonVisible = true,
    iconName = "images/extension.png")
@SimpleObject(external = true)
@UsesPermissions(permissionNames = "android.permission.INTERNET")
public class MiSaludo extends AndroidNonvisibleComponent {

  private static final String LOG_TAG = "MiSaludo";

  /** Prefijo configurable desde el diseñador. */
  private String prefijo = "Hola";

  public MiSaludo(ComponentContainer container) {
    // La base AndroidNonvisibleComponent espera un Form, no un contenedor.
    super(container.$form());
  }

  // ------------------------------------------------------------------ //
  // Propiedad de diseñador + propiedad de bloque
  // ------------------------------------------------------------------ //

  /**
   * Prefijo que se antepone a los saludos.
   *
   * @DesignerProperty  -> editable en el panel de propiedades del diseñador.
   * @SimpleProperty    -> accesible desde los bloques (get y set).
   */
  @DesignerProperty(editorType = PropertyTypeConstants.PROPERTY_TYPE_STRING, defaultValue = "Hola")
  @SimpleProperty(description = "Prefijo que se antepone a los saludos.")
  public void Prefijo(String valor) {
    this.prefijo = valor;
  }

  @SimpleProperty(description = "Prefijo actual.")
  public String Prefijo() {
    return prefijo;
  }

  // ------------------------------------------------------------------ //
  // Métodos
  // ------------------------------------------------------------------ //

  /** Devuelve un saludo y dispara el evento {@link #Saludado(String)}. */
  @SimpleFunction(description = "Devuelve un saludo y lanza el evento Saludado.")
  public String Saludar(String nombre) {
    String mensaje = prefijo + ", " + (nombre == null || nombre.isEmpty() ? "mundo" : nombre) + "!";
    Saludado(mensaje);
    return mensaje;
  }

  /**
   * Lista de datos del dispositivo como listas de dos elementos.
   * Se devuelve un YailList para que en los bloques aparezca como lista nativa.
   */
  @SimpleFunction(description = "Datos del dispositivo: fabricante, modelo y versión de Android.")
  public YailList DatosDelDispositivo() {
    List<YailList> filas = new ArrayList<>();
    filas.add(YailList.makeList(new Object[] {"fabricante", Build.MANUFACTURER}));
    filas.add(YailList.makeList(new Object[] {"modelo", Build.MODEL}));
    filas.add(YailList.makeList(new Object[] {"android", Build.VERSION.RELEASE}));
    return YailList.makeList(filas);
  }

  /** Método que en los bloques aparece bajo la categoría "Experimental". */
  @SimpleFunction(description = "Devuelve el nombre del paquete de la aplicación.")
  public String Paquete() {
    Context contexto = form.$context();
    return contexto.getPackageName();
  }

  // ------------------------------------------------------------------ //
  // Eventos
  // ------------------------------------------------------------------ //

  /** Se dispara cada vez que se llama a Saludar. */
  @SimpleEvent(description = "Se dispara al saludar; recibe el mensaje generado.")
  public void Saludado(String mensaje) {
    // EventDispatcher es obligatorio: es lo que hace llegar el evento a los bloques.
    EventDispatcher.dispatchEvent(this, "Saludado", mensaje);
  }
}
```

Puntos que fallan si se olvidan:

| Detalle | Consecuencia si se omite |
|---|---|
| `super(container.$form())` | `NullPointerException` o el componente no ve la pantalla |
| `@DesignerComponent(version = …)` | No compila: `version` no tiene valor por defecto |
| `@SimpleObject(external = true)` | El componente no se registra correctamente en el `.aix` |
| `EventDispatcher.dispatchEvent(this, "Nombre", args…)` | El evento existe en los bloques pero nunca se dispara |
| `category = ComponentCategory.EXTENSION` | El componente aparece en la categoría equivocada de la paleta |
| Subir `version` al cambiar la extensión | Los proyectos existentes conservan la versión antigua |

### 3.1 Compilarlo

**Con Bolt** (lo más rápido en Windows):

```powershell
bolt create MiSaludo -l Java -p com.ejemplo.misaludo
# sustituye src\...\MiSaludo.java por el código de arriba
cd MiSaludo
bolt build
# -> .\out\com.ejemplo.misaludo.aix
```

**Con Rush**:

```powershell
rush create MiSaludo --package com.ejemplo.misaludo --language java --ide vscode
# sustituye el fichero generado por el código de arriba
cd MiSaludo
rush build
# -> .\out\com.ejemplo.misaludo.aix
```

**Con FAST**:

```powershell
fast create MiSaludo
# sustituye el fichero generado por el código de arriba
cd MiSaludo
fast build
# -> .\out\*.aix
```

**Con Ant clásico**: copia el `.java` a `appinventor/components/src/com/ejemplo/misaludo/` y ejecuta `ant extensions` desde `appinventor/`; el `.aix` queda en `appinventor/components/build/extensions/`.

### 3.2 Verificar la extensión sin abrir el editor

```powershell
# El .aix es un ZIP: comprueba su contenido
python -c "import zipfile;z=zipfile.ZipFile('out/com.ejemplo.misaludo.aix');print(z.namelist())"

# Y una vez importada en un proyecto, sus metadatos
python scripts\aia_tool.py extensions MiApp.aia
```

Un `.aix` sano contiene al menos `classes.jar`, `components.json` y `extension.properties`; si la extensión usa librerías o assets, también `files/` y `lib/`.

---

## 4. Añadir un recurso HTML grande y comprobar que viaja

```powershell
# 1. Copia el recurso al proyecto
python scripts\aia_tool.py add-comp MiApp.aia Screen1 WebViewer WebViewer1 `
       --prop HomeUrl=http://localhost/panel.html --prop Width=-2 --prop Height=-2 `
       -o MiApp.web.aia
# (el recurso se añade con el comando equivalente del MCP o reimportando el .aia en el editor)

# 2. Comprueba que está dentro del .aia y cuánto pesa
python -c "import zipfile;z=zipfile.ZipFile('MiApp.web.aia');print([(i.filename,i.file_size) for i in z.infolist() if i.filename.startswith('assets/')])"

# 3. Y que el proyecto sigue siendo válido
python scripts\aia_tool.py validate MiApp.web.aia
```

En el editor, el mismo recurso aparece en **Media**. Si un `.html` «no se ve» en el móvil:

1. Comprueba el nombre exacto (mayúsculas incluidas) contra la lista de `assets/`.
2. Confirma que el `HomeUrl` empieza por `http://localhost/` y termina en el nombre del fichero.
3. Verifica que el permiso **INTERNET** está marcado en las propiedades de la pantalla — en AI2Offline **no viene por defecto**.
4. Recuerda que el fichero se empaqueta en el APK: si editas el HTML después de compilar, el APK antiguo sigue con el contenido viejo.

---

## 5. Interacción mínima con el MCP

### 5.1 Configuración del cliente

`.mcp.json` / `claude_desktop_config.json` / `.cursor/mcp.json`:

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

`.vscode/mcp.json` usa la clave `servers` y un `type` explícito:

```json
{
  "servers": {
    "appinventor-offline": {
      "type": "stdio",
      "command": "node",
      "args": ["C:\\Users\\yo\\AppData\\Local\\dsh\\skills\\appinventor-offline\\mcp\\dist\\index.js"],
      "env": { "AI2_PROJECTS_DIR": "C:\\Users\\yo\\AppInventor", "AI2_ALLOW_WRITE": "0" }
    }
  }
}
```

### 5.2 Secuencia típica

```jsonc
// 1. ¿Qué hay?
{ "name": "ai2_list_projects", "arguments": { "recursive": true } }

// 2. ¿Está el editor arriba?
{ "name": "ai2_server_status", "arguments": {} }

// 3. Radiografía del proyecto
{ "name": "ai2_project_info", "arguments": { "project": "MiApp.aia" } }

// 4. Nombres reales de los componentes (no los inventes)
{ "name": "ai2_read_screen", "arguments": { "project": "MiApp.aia", "screen": "Screen1" } }

// 5. ¿Qué extensiones hay y qué exponen?
{ "name": "ai2_list_extensions", "arguments": { "project": "MiApp.aia" } }

// 6. Editar (requiere AI2_ALLOW_WRITE=1)
{ "name": "ai2_add_component",
  "arguments": { "project": "MiApp.aia", "type": "WebViewer", "name": "WebViewer1",
                 "properties": { "HomeUrl": "http://localhost/index.html", "Width": "-2" },
                 "output": "MiApp.web.aia" } }

// 7. Verificar SIEMPRE
{ "name": "ai2_validate_aia", "arguments": { "project": "MiApp.web.aia" } }
```

---

## 6. Migrar un `.aia` de la versión online a AI2Offline

```powershell
python scripts\aia_tool.py validate MiApp.online.aia     # estructura
python scripts\aia_tool.py info     MiApp.online.aia     # paquete, pantallas, extensiones
python scripts\aia_tool.py screen   MiApp.online.aia Screen1   # ¿hay AboutScreen?
```

Checklist de la migración:

| Comprobación | Cómo | Acción |
|---|---|---|
| `AboutScreen` vacío en todas las pantallas | `screen` de cada pantalla | Quitarlo y borrar sus bloques: AI2Offline eliminó la propiedad |
| Paquete Android | `info` → `pkgName` | Pasa de `appinventor.ai_<email>.<Proyecto>` a `com.<algo>.<Proyecto>`; ajústalo si te importa |
| Permiso INTERNET | propiedades de la pantalla en el editor | Marcarlo a mano |
| `FirebaseURL` relleno | `screen` → buscar `FirebaseURL` | Rellenarlo o quitar `FirebaseDB`: vacío provoca un `NullPointerException` al arrancar |
| Extensiones compatibles | `extensions` | Recompilar las que vengan de Kodular/Niotron o sustituirlas |
| `.yail` ausente | `validate` | Es normal, no hagas nada |

```powershell
# Aplicar los cambios de texto que sí son automatizables
python scripts\aia_tool.py set-prop MiApp.online.aia pkgName=cu.app.miapp -o MiApp.offline.aia
python scripts\aia_tool.py validate MiApp.offline.aia
```

---

## 7. Solución de problemas

| Síntoma | Causa probable | Comprobación |
|---|---|---|
| `localhost:8888` no abre | El servidor no está arrancado o `JAVA_HOME` está mal | `WinStartAIServer.cmd` y `java -version` |
| «Build failed! Connection refused: connect» | El build server no corre, o `C:\ai2tmp` no existe | `WinStartBuildServer.cmd`; `Test-Path C:\ai2tmp` |
| El Companion no conecta | Companion de Play Store, firewall, o redes separadas | `Invoke-RestMethod http://127.0.0.1:8004/ping/`; permitir `java.exe` y `aiStarter.exe` |
| Página en blanco en el `WebViewer` | Nombre de asset mal escrito → 404, o falta el permiso INTERNET | `ai2_list_assets`; propiedades de la pantalla |
| `NullPointerException` en `FirebaseDB.FirebaseURL` | `FirebaseURL` vacío tras migrar | `screen` y buscar `FirebaseURL` |
| Los bloques no reaccionan al JS | Nombre del evento o del componente distinto | `component_event` + `event_name` + `COMPONENT_SELECTOR` |
| El JS nunca recibe datos de la app | Falta el polling sobre `getWebViewString()` | `index.js` § 1.4 |
| `ant extensions` falla con bytecode incompatible | JDK distinto de 8 | `java -version`; § 7.5 del SKILL |
| El `.aix` no importa | Compilado contra un fork, o versión de AI2Offline más antigua | Importar en un proyecto vacío y mirar el error del editor |