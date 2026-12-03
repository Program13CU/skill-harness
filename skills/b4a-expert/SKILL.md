---
name: b4a-expert
description: "Experto en desarrollo de apps Android nativas con B4A (Basic4Android) y el ecosistema B4X. Cubre la instalación y configuración del entorno (OpenJDK 19, Android SDK y recursos, B4A-Bridge), la anatomía de un proyecto B4A (.b4a, módulos Main/Starter/Class, layouts .bal, carpeta Files, Manifest Editor), la arquitectura moderna con B4XPages, la asincronía con Wait For, el acceso a red con OkHttpUtils2/HttpJob y JSONParser, la persistencia con SQLite y KeyValueStore, Firebase (Auth, Firestore, FCM) y servicios en segundo plano, la detección de SMS entrantes con receivers estáticos y permisos en tiempo de ejecución, la supervivencia al reinicio del dispositivo (BOOT_COMPLETED, servicios en primer plano con tipo declarado y optimización de batería), el diseño de interfaces modernas con enfoque CSS sin WebView (B4XYogaLayout/Flexbox, B4XDaisyUIKit inspirado en DaisyUI y Tailwind, iconos y componentes Material 3), la creación y el consumo de librerías (.b4xlib y .jar/.xml) y Custom Views con #DesignerProperty y #Event, los flujos asistidos por IA con el servidor MCP-B4A, y la firma y publicación de APK/AAB en Google Play. Actívala cuando el usuario pida crear, ampliar, depurar, rediseñar, empaquetar o publicar una app Android con B4A, migrar Activities a B4XPages, conectar APIs REST, usar SQLite o Firebase, crear librerías/Custom Views, interceptar SMS entrantes, hacer que la app arranque tras un reinicio, o automatizar B4A con MCP."
---

# Experto en B4A (Basic4Android)

Skill para llevar una app Android nativa de principio a fin con **B4A**: instalar el entorno, estructurar el proyecto, diseñar la interfaz, integrar datos y servicios, empaquetar librerías y publicar. El tono es operativo: primero se decide la arquitectura, después se escribe código B4X idiomático y se verifica en dispositivo real.

**Convención de citas.** Cada dato técnico lleva una referencia `【n†localizador】`, donde `n` es el número de la fuente en la sección [Fuentes](#fuentes) y `localizador` indica la sección, el archivo o el bloque concreto de esa fuente (por ejemplo `【6†ciclo de vida】` o `【19†HyperLink.bas】`). Cuando el localizador se omite, la referencia cubre la fuente completa.

---

## 1. Cuándo usar esta skill

Actívala cuando el usuario:

- Quiera **empezar con B4A**: instalar el IDE, configurar rutas, conectar un dispositivo, crear el primer proyecto.
- Pida **diseñar o rediseñar pantallas** (Material Design, DaisyUI/Tailwind, Flexbox, temas claro/oscuro, edge-to-edge).
- Necesite **conectar una API REST**, parsear JSON, descargar archivos o imágenes.
- Necesite **persistencia**: SQLite, KeyValueStore, migraciones de esquema.
- Quiera integrar **Firebase** (Auth, Firestore, Cloud Messaging) o **servicios en segundo plano**.
- Pida **crear o consumir una librería**: `.b4xlib`, `.jar` + `.xml`, wrappers Java, **Custom Views**.
- Mencione **MCP-B4A** o quiera **automatizar** compilación, despliegue y verificación visual con un agente de IA.
- Tenga que **migrar** un proyecto de Activities sueltas a **B4XPages** o poner orden arquitectónico.
- Necesite **reaccionar a SMS entrantes** o **arrancar tras un reinicio** del dispositivo.
- Luche con **trabajo en segundo plano**: servicios que mueren, Doze, permisos en tiempo de ejecución.
- Vaya a **publicar**: firma, App Bundle, permisos del Manifest, requisitos de Google Play.

No la uses para desarrollo Android con Kotlin/Java nativo ni para apps híbridas basadas solo en WebView: aquí el objetivo es UI nativa con B4X.

---

## 2. Conocimiento esencial

### 2.1 Entorno: instalación y configuración

B4A es gratuito, también para uso comercial, y se distribuye como un IDE para Windows【1†FAQ】. La instalación se compone de tres piezas que **no requieren instalador**, y se recomienda descomprimir con 7-Zip porque el ZIP integrado de Windows falla a menudo con paquetes grandes【1†Instalación】:

1. **OpenJDK 19 + OpenJFX** (`jdk-19.0.2.zip`). Se descomprime, por ejemplo, en `C:\java`. No hay que instalar nada【1†1.OpenJDK 19】.
2. **Android SDK Command line tools** (build `13114758` en la revisión actual) descomprimido en una carpeta como `C:\Android`, **más** el paquete de **recursos requeridos** (`resources_7_25.zip`), que va en la misma carpeta. Android Studio no es necesario【1†2.Android SDK】.
3. **El IDE B4A** (`B4A.exe`). Al abrirlo, `Tools > Configure Paths`: apuntar `javac.exe` a `C:\java\jdk-19.0.2\bin\javac.exe` y `android.jar` a `C:\Android\platforms\android-36\android.jar`【1†3.B4A】.

Para depurar, **B4A-Bridge** (Google Play, APK directo o Huawei AppGallery) conecta el IDE con el dispositivo por red inalámbrica; el modo USB también está soportado【1†4.B4A-Bridge】. El `B4A Sdk Manager` solo hace falta para el emulador o para componentes adicionales【1†2.Android SDK】. Si al arrancar aparece el error `0xc0000135`, falta Microsoft .NET Framework 4+【1†FAQ】.

Versiones de referencia a fecha de esta skill: **B4A v14.20** (con optimizador R8), B4i v10.3, B4J v10.7, B4R v4.20【1†Latest Versions】【33†notas de versión】.

### 2.2 Anatomía de un proyecto B4A

Un proyecto B4A vive en su propia carpeta y contiene【3†project folder】:

- **`Proyecto.b4a`** — archivo de proyecto: declara las **librerías** (`Library1=b4xpages`…), los **módulos** (`Module1=|relative|..\B4XMainPage`…), el número de cada colección y la versión del formato. Es también donde se aloja el **Manifest Editor**【19†tmdb.b4j】.
- **`Proyecto.b4a.meta`** — metadatos que usa el depurador【3†project folder】.
- **Módulos `.bas`**: `Main` (la Activity anfitriona en B4A), `Starter` (un *service module*, punto de entrada para trabajo en segundo plano【3†service module】), **Class modules** (una clase por pantalla/lógica) y **Code modules** (utilidades sin estado).
- **Layouts `.bal`** — formato binario propietario del diseñador visual. Los agentes deben convertirlos a JSON para leerlos o editarlos, nunca tratarlos como texto (ver §2.10).
- **Carpeta `Files`** — recursos de la app; lo que se añade desde la ventana *Files* del Designer acaba aquí y se lee con `File.DirAssets`【4†Files】.

**Manifest Editor** (dentro del `.b4a`): las APIs habituales son `AddPermission(Permission)` (evita duplicados), `RemovePermission`, `AddApplicationText`, `AddManifestText`, `AddActivityText`, `AddServiceText`, `AddReceiverText`, `SetApplicationAttribute`, `SetActivityAttribute` y `AddReplacement`. Ojo con los escapes: una **coma se duplica** (`,,`) y un **paréntesis se duplica** (`))`)【32†Manifest Editor】. Ejemplo típico de permiso y de tráfico en claro:

```b4x
'Manifest Editor
AddPermission(android.permission.INTERNET)
AddPermission(android.permission.ACCESS_NETWORK_STATE)
SetApplicationAttribute(android:usesCleartextTraffic, "true")
```

### 2.3 Arquitectura: B4XPages + Starter

**Usa B4XPages en todo proyecto nuevo.** Es una librería interna de B4A, B4i y B4J con dos propósitos: resolver casi todos los problemas del ciclo de vida de las Activities de Android, y ofrecer una capa multiplataforma sobre las APIs de navegación【6†intro】. Con B4XPages, una página es un **objeto normal que nunca se pausa, nunca se destruye y es accesible desde cualquier sitio**; en B4A cada página es un **Panel dentro de una única Activity**【6†What is a B4XPage】.

Se crea con `File > New Project > B4XPages`, que genera los tres proyectos (B4A, B4i, B4J) ya cableados【6†paso 1】; el booklet *B4XPages – Cross Platform Projects* desarrolla el flujo completo cuando la app debe compilarse también para iOS y escritorio【7†booklet】. Reglas:

- Debe existir **una clase llamada `B4XMainPage`**, normalmente la primera en mostrarse; el id de la página principal es `"MainPage"`【6†pasos 3 y 6】.
- Los **ids de página son cadenas case-insensitive**【6†paso 6】.
- El layout se carga en **`B4XPage_Created`**, que se dispara una sola vez, antes de que la página se haga visible【6†paso 4】.

Plantilla de página (verbatim del tutorial oficial)【6†paso 2】:

```b4x
Sub Class_Globals
    Private Root As B4XView 'ignore
    Private xui As XUI 'ignore
End Sub

Public Sub Initialize

End Sub

'This event will be called once, before the page becomes visible.
Private Sub B4XPage_Created (Root1 As B4XView)
    Root = Root1
    'load the layout to Root

End Sub
```

**Ciclo de vida**: además de `B4XPage_Created`, están `B4XPage_Appear`, `B4XPage_Disappear`, `B4XPage_Background`, `B4XPage_Foreground`, `B4XPage_Resize`, `B4XPage_CloseRequest`, `B4XPage_MenuClick`, `B4XPage_PermissionResult` (B4A), `B4XPage_KeyboardStateChanged` (B4i) y `B4XPage_IconifiedChanged` (B4J). El nombre de evento siempre empieza por `B4XPage`【6†lista de eventos】.

**Navegación y acceso**:

```b4x
Dim Page2 As B4XPage2
Page2.Initialize
B4XPages.AddPage("Page 2", Page2)          ' registrar
B4XPages.ShowPage("Page 3")                 ' mostrar
Dim p3 As B4XPage3 = B4XPages.GetPage("Page 3")   ' acceder a la instancia
p3.Button1.Text = "abc"
B4XPages.SetTitle(Me, "Draw Something")     ' título de la página actual
```

Para reiniciar la pila de navegación se usa `B4XPages.ShowPageAndRemovePreviousPages("MainPage")`【6†navegación】. En B4A los menús se crean con `B4XPages.AddMenuItem(Me, "Example")`, que devuelve un `B4AMenuItem` (`AddToBar`, `Bitmap`)【6†menú】.

**Trabajo en segundo plano**: `B4XPages.GlobalContext` existe precisamente para una instancia de clase inicializada en `Service_Create` del **Starter service**; es el sitio correcto para tareas que también deben correr en segundo plano【6†paso 13】.

**Limitación que hay que respetar**: en B4A la Activity que contiene todas las páginas **debe bloquearse a una única orientación**【6†limitaciones】.

### 2.4 Asincronía: `Wait For`

`Sleep` y `Wait For` equivalen, desde el punto de vista del sub que llama, a un `Return`: el sub se reanuda cuando llega el evento【8†tip de flujo】. Reglas prácticas:

- Declara el `HttpJob` como **variable local** y pasa el filtro de emisor (`Me`): así el mismo sub puede llamarse varias veces y cada evento llega a su sitio【8†sender filter】.
- El **nombre** del job puede quedar vacío (`""`) porque `Wait For` ya no lo necesita【8†comentario】.
- **Libera siempre** el job con `j.Release` al terminar.

### 2.5 Red: OkHttpUtils2, HttpJob y JSON

`HttpUtils2` se apoyaba en la librería `Http` (Apache HttpClient) que Google dejó de actualizar y retiró en Android M; por eso el IDE usa **OkHttp / OkHttpUtils2**, basadas en OkHttp (SNI, PATCH, mejor rendimiento)【9†OkHttp reemplaza Http】. En las versiones actuales el IDE incluye `okhttp.jar` + `okhttputils2.b4xlib` y `OkHttpUtils2` es una **librería interna**【8†intro】. Detalle relevante: desde **v3.02**, `HttpUtils2Service` ya no es un *service* sino un **receiver**, porque en Android actual no se pueden iniciar services en segundo plano【9†v3.02】.

API de `HttpJob` que se usa a diario (todas verificadas en ejemplos oficiales):

| Miembro | Uso |
|---|---|
| `j.Initialize("", Me)` | crear el job; nombre vacío + `Me` como filtro【8†ejemplo】 |
| `j.Download(url)` | GET que descarga a memoria (`GetString`, `GetBitmap`, `GetInputStream`)【8†ejemplo】 |
| `j.PostString(url, body)` | POST con cuerpo en texto (p. ej. JSON)【19†Simple Call GPT-4】 |
| `j.GetRequest.SetContentType(...)` / `.SetHeader(...)` | cabeceras; **antes** de lanzar la petición【19†Simple Call GPT-4】 |
| `Wait For (j) JobDone(j As HttpJob)` | esperar el resultado en el mismo sub【8†ejemplo】 |
| `j.Success`, `j.GetString` | comprobar y leer la respuesta【8†ejemplo】 |
| `j.Release` | liberar el job (obligatorio)【8†ejemplo】 |

**JSON**: la librería `JSON` es interna. `JSONParser` convierte **objetos JSON en `Map` y arrays JSON en `List`**; si el nivel superior es un array se llama a `NextArray`【13†JSONParser】. Para generar, `JSONGenerator.Initialize(Map)` (o `Initialize2(List)`) y `.ToString`【13†JSONGenerator】.

### 2.6 Persistencia

**SQLite** (`SQL` es una librería interna; el objeto **debe declararse en `Process_Globals`**)【10†SQL】:

- `SQL1.Initialize(Dir, FileName, CreateIfNecessary)` — crea la base de datos si no existe y el tercer argumento es `True`【10†Initialize】.
- `ExecNonQuery(sql)` para DDL y sentencias sueltas【10†ExecNonQuery】.
- `ExecNonQuery2(sql, Array As Object(...))` y `ExecQuery2(sql, Array As String(...))` **con parámetros `?`** para evitar inyección y errores de escapado【10†ExecNonQuery2】【11†código】.
- `ExecQuerySingleResult(2)`, `ExecQueryAsync` (con `Wait For ... SQL_QueryComplete`) y `ExecNonQueryBatch` para operaciones masivas【10†API】.
- **Transacciones**: si vas a encadenar muchas escrituras, usa `BeginTransaction` / `EndTransaction`; "se ejecutará significativamente más rápido". `TransactionSuccessful` marca la transacción como correcta【10†transacciones】.

**KeyValueStore (KVS, XUI)** es la opción para preferencias ligeras y es **librería interna**; la antigua `KeyValueStore2` está desaconsejada【14†intro】. API: `Initialize(xui.DefaultFolder, "kvs.dat")`, `Put`, `Get`, `GetDefault`, `PutBitmap`/`GetBitmap`, `Remove`【14†ejemplo】.

### 2.7 Firebase y servicios en segundo plano

Integración genérica: descargar `google-services.json` y colocarlo en la carpeta del proyecto siguiendo el tutorial de integración de servicios de Firebase【25†paso 1】.

- **Cloud Messaging (FCM)**: desde 2023 el método antiguo está obsoleto; la API actual es **FCM API v1**. En B4A la notificación se construye en el **receiver `FirebaseMessaging`** (en depuración solo funciona con la app en ejecución); el envío se hace con la herramienta B4J + cuenta de servicio (JSON con clave privada) y el `ProjectId`【25†notas】.
- **Librerías oficiales** con código publicado por AnywhereSoftware: `FirebaseAuth`, `FirebaseNotifications`, `FirebaseStorage`, `FirebaseAnalytics` y `FirebaseAdMob`【26†Libs_Firebase*】.
- **Firestore** existe como **librería de la comunidad** (`B4X FirebaseFirestore`) con demos de chat multiplataforma【26†Firestore】. **Realtime Database no tiene librería oficial**: la vía práctica es la API REST de Firebase, o bien Java en línea con `#AdditionalJar: com.google.firebase:firebase-database` más macros del Manifest Editor【26†RTDB】.
- **Segundo plano**: el Starter service sigue siendo el lugar para inicializar objetos globales, y `B4XPages.GlobalContext` el gancho previsto para tareas que corren en background【6†paso 13】.

### 2.8 Diseño moderno con enfoque CSS (sin WebView)

La idea central: **reproducir la semántica de CSS/Flexbox con vistas nativas**, no meter una WebView.

- **B4XYogaLayout** — envuelve el motor **Yoga** (el de React Native): "su única responsabilidad es determinar tamaño y posición de las cajas… trae la potencia de CSS Flexbox" a B4X, de forma nativa y sin dibujar nada【21†hilo】. Se instala como `.b4xlib` y se usa con estilos tipo hoja:

```b4x
Dim fc As YogaFlexContainer
fc.Initialize(Root, Me, False)
fc.SetStyle(Styles.Get("screen"))
fc.CreatePanel("shell", Styles.Get("shell"))
fc.Root.AddChild(shell)
fc.CalculateAndApply
' hoja de estilos: flexDirection, justifyContent, alignItems, gap...
Dim Styles As Map = YogaStyle.StyleSheet(Array( _
    CreateMap("screen": CreateMap("flexDirection": "column", "justifyContent": "center"))))
```

- **B4XDaisyUIKit** — "componentes UI nativos para B4A inspirados en la semántica de DaisyUI y Tailwind CSS: **104 clases nativas, cero WebView, B4A puro**". Requiere B4A 13.70+, licencia MIT, y **30+ temas DaisyUI** con claro/oscuro en tiempo de ejecución. Se instala copiando el contenido de la carpeta `Libraries` (`B4XDaisyUIKit.b4xlib` + dependencias) a *Additional Libraries*【22†overview】:

```b4x
' En B4XPage_Created
Dim card As B4XDaisyCard
card.Initialize(Me, "card")
card.AddToParent(Root, 16dip, 16dip, Root.Width - 32dip, 180dip)
card.Title = "Stock Count"
card.Variant = "neutral"
```

  Aviso del propio proyecto: cuatro primitivas de layout (`FlexItem`, `FlexLayout`, `FlexPanel`, `Grid`) están **vetadas** por sus guardarraíles; en su lugar se usa `B4XDaisyPageScroll` con un cursor `y`【22†catalog】.

- **MiniCSS-B4X** — genera hojas de estilo **CSS de verdad** desde código B4X (API fluida, variables, media queries, keyframes, presets y minificado)【23†features】. **Limitación importante**: es un *generador de texto CSS* (`GenerateCSS`, `ExportToFile`), no un motor de UI nativo; para verse necesita WebView/BANano【23†API】.
- **Iconos**: `UIIconFont` no existe como librería autónoma verificable; hoy se resuelve con **M3B4A** (Material Symbols integrados, ~40 familias de Custom Views, B4A 14.0, licencia Apache 2.0)【24†M3B4A】, con la librería de iconos de Material Design del foro, o con Elevate UI【24†iconos】.
- **Material 3**: `B4A-Material-Design-3-Components` (wrappers Java de componentes individuales) y **M3B4A** (Custom Views B4X repartidos como `M3B4A.jar`/`.xml` + `M3B4Aext.jar`/`.xml` en *Additional Libraries*)【24†M3B4A】. No existe una librería oficial llamada "material components ext"【24†M3B4A】.

**Layout responsivo con el Designer**【4†anchors】:

- `HorizontalAnchor` (`LEFT` por defecto, `RIGHT`, `BOTH`) y `VerticalAnchor` (`TOP`, `BOTTOM`, `BOTH`). Con `RIGHT` se usa *Right Edge Distance* y desaparece `Left`; con `BOTH` desaparece `Width`. El `AnchorChecker` detecta combinaciones incoherentes.
- Dos avisos que ahorran horas: los **anclajes no funcionan en vistas añadidas por código**, y **no son válidos dentro de Designer Scripts** (ahí se usa `SetLeftAndRight`).
- **Variantes**: ventana *Variants* con `Script-General` y `Script-Variant`; típicamente se centra un panel con `pnlToolBox.HorizontalCenter = 50%x` en retrato y `pnlToolBox.VerticalCenter = 50%y` en apaisado, ajustando con `AutoScaleRate(0.5)` + `AutoScaleAll`, y anidando layouts con `pnl.LoadLayout("Top")`.

**Edge-to-edge**: B4A **v13.7** añadió "soporte para `targetSdkVersion=36` y modo EdgeToEdge", con el atributo `EdgeToEdgeOldDevices` para dispositivos antiguos【31†v13.7】. En versiones previas (13.4) el modo se desactivó por defecto y se reactivaba quitando `CreateResourceFromFile(Macro, Themes.LightTheme)` y forzando `setSystemUiVisibility` desde `Activity_WindowFocusChanged`【31†snippet E2E】.

### 2.9 Librerías y Custom Views

**Formatos.** Una **`.b4xlib`** es "un simple archivo zip" con módulos de código (de cualquier tipo, incluidas Activities y Services), archivos (incluidos layouts) y un **manifest opcional**; se soporta desde B4A 8.80 y el código fuente se puede extraer【15†intro】. Una **librería clásica** produce dos archivos: "un `.jar` con el código compilado y un `.xml` con los metadatos que necesita el IDE"【17†salida】.

**Metadatos de librería clásica** (verbatim de un proyecto de librería real)【19†tmdb.b4j】:

```b4x
#Region Project Attributes
    #LibraryAuthor: Michal Knychalski
    #LibraryName: TMDB
    #LibraryVersion: 1.0
#End Region
```

**`manifest.txt` de una `.b4xlib`** — opcional, se escribe a mano (no hay generación automática)【15†manifest】. Campos verificados: `Version`, `DependsOn` (por plataforma) y las plataformas soportadas【15†manifest】:

```
Version=2.00
B4J.DependsOn=jXUI, jDateUtils
B4A.DependsOn=XUI, DateUtils
B4i.DependsOn=iXUI, iDateUtils
```

**Empaquetado sin herramientas externas**: se puede crear la `.b4xlib` con una macro del IDE que llama a `jar.exe`【16†macro】:

```b4x
#Macro: Title, Create B4xLib, ide://run?file=%JAVABIN%\jar.exe&WorkingDirectory=..&args=-cMf&args=..\release\%PROJECT_NAME%.b4xlib&args=*.bas&args=manifest.txt&args=LICENSE
```

Reglas de instalación: copiar la librería a la carpeta *Additional Libraries* (`Additional Libraries\B4X` para las multiplataforma) y **refrescar el Libraries Manager**; tras reempaquetar una `.b4xlib`, conviene volver a marcar la casilla en la lista de librerías del proyecto para que el IDE cargue la versión nueva【16†nota】. Para envolver código Java/Android, el camino es un **wrapper** compilado con Android Studio siguiendo el tutorial paso a paso (que parte de las librerías `Core.jar` y `B4AShared.jar` de la instalación de B4A)【18†pasos】, y el booklet oficial **B4X JavaObject-NativeObject** explica `JavaObject`/`NativeObject`【2†JavaObject】.

**Custom Views.** Directivas declarativas en la cabecera de la clase: `#Event : NombreEvento (args)` (y `#RaisesSynchronousEvents`) y `#DesignerProperty : Key: ..., DisplayName: ..., FieldType: ..., DefaultValue: ..., Description: ...`, con `MinRange`/`MaxRange` para números y `List: a|b|c` para desplegables【5†directivas】. Anatomía verificada en fuentes reales【5†plantilla】【19†HyperLink.bas】:

```b4x
#Event: Clicked (link As String)
#DesignerProperty: Key: Text, DisplayName: Text, FieldType: String, DefaultValue: Text
#DesignerProperty: Key: Color, DisplayName: Color, FieldType: Color, DefaultValue: 0xFF0000FF, Description: ...
Sub Class_Globals
    Private mEventName As String 'ignore
    Private mCallBack As Object 'ignore
    Private mBase As Panel
End Sub

Public Sub Initialize (Callback As Object, EventName As String)
Public Sub DesignerCreateView (Base As Panel, Lbl As Label, Props As Map)
```

En la variante **CustomView (XUI)** — la recomendada para código compartido — el tipo de `Base` es **`Object`** y no `Panel`/`Pane`, los colores se convierten con `xui.PaintOrColorToColor(...)` y el redimensionado se atiende en `Base_Resize (Width As Double, Height As Double)`; el resto de principios son idénticos【5†XUI】. Nota práctica: el nombre de evento que el Designer asigna a la vista base es **`Base`**, de ahí `Base_Resize` y `Base_Click`【19†HyperLink.bas】.

### 2.10 MCP-B4A: desarrollo asistido por IA

**MCP-B4A** puentea cualquier cliente MCP con el ecosistema B4A y expone **31 herramientas**【20†intro】:

| Grupo | Herramientas |
|---|---|
| Configuración (2) | `b4a_get_config`, `b4a_set_config` |
| Compilar y desplegar (5) | `b4a_build`, `b4a_build_and_install`, `b4a_get_build_log`, `b4a_get_signing_info`, `b4a_install_apk` |
| Proyecto (4) | `b4a_read_project`, `b4a_list_project_files`, `b4a_project_context`, `b4a_list_recent_projects` |
| Layouts (3) | `b4a_read_layout`, `b4a_write_layout`, `b4a_list_layouts` |
| Librerías (3) | `b4a_list_libraries`, `b4a_get_library_docs`, `b4a_search_library` |
| Módulos fuente (2) | `b4a_read_bas`, `b4a_edit_bas` |
| Manifest (2) | `b4a_read_manifest`, `b4a_write_manifest` |
| Dispositivo (7) | `b4a_screenshot`, `b4a_pixel_scan`, `b4a_tap`, `b4a_swipe`, `b4a_launch_app`, `b4a_key_event`, `b4a_input_text` |
| Sprites (1) | `b4a_sprite_cleanup` |
| ADB (2) | `b4a_get_logcat`, `b4a_list_devices` |

**Requisitos**: .NET 8 Runtime (o el build autocontenido `B4aMcp.exe` de la página de releases, que no lo necesita), el IDE de B4A instalado (imprescindible para compilar) y Android SDK Platform Tools para las herramientas ADB【20†prereqs】.

**Instalación**:

```bash
claude mcp add b4a C:\path\to\B4aMcp.exe
```

o, en la configuración MCP del cliente【20†install】:

```json
{
  "mcpServers": {
    "b4a": { "command": "C:\\path\\to\\B4aMcp.exe", "args": [] }
  }
}
```

**Primera configuración**: el servidor **autodetecta** las rutas desde `b4xV5.ini` del IDE; si B4A está en una ruta no estándar, se fija a mano. La configuración vive en `%APPDATA%\mcp-b4a\config.json`【20†first-time】:

```
b4a_set_config(key="b4aPath", value="C:\\B4A")
b4a_set_config(key="additionalLibrariesPath", value="C:\\B4A\\SharedLibs")
```

**Ventaja clave para la UI**: los layouts `.bal`/`.bil` son binarios propietarios, y el servidor incluye un port del `BalConverter` oficial que hace **conversión sin pérdidas binario ↔ JSON**, con validación y copia `.bak` antes de escribir【20†layouts】. Eso permite editar la interfaz como datos, no a ciegas.

**Trampas que el servidor ya documenta** (y que conviene tener presentes incluso sin MCP):

- En el JSON de layout, un **`EditText` necesita `inputType` (string, nunca número) y `password`**; el runtime de B4A no los protege frente a `null` y **crashea si faltan**. `inputType` debe ser constante con nombre (`TEXT`, `NUMBERS`, `DECIMAL_NUMBERS`, `PHONE`, `NONE`) porque B4A resuelve `INPUT_TYPE_<valor>` por reflexión【20†EditText】.
- **`Canvas.DrawText` interpreta el tamaño de fuente en `dp`, no en píxeles**, así que mezclar contenedores en píxeles fijos con fuentes que escalan por DPI desborda texto en pantallas de baja densidad. Regla: **toda dimensión de UI proporcional a `100%x` / `100%y`**, nunca `Dim btnW As Int = 200`【20†DrawText】.
- `b4a_build` solo acepta rutas a `.b4a` existentes, todas las escrituras dejan `.bak`, y las contraseñas de firma nunca se exponen【20†security】. El transporte es **stdio**: no abre puertos de red【20†dev】.

### 2.11 Detección de SMS entrantes

Para escuchar SMS se usa un **receptor estático** declarado en el manifiesto, no un servicio ni un receptor dinámico. El tutorial de referencia de Erel abre con la advertencia "Old tutorial. Don't use services. Use receivers."【34†intro】

La diferencia importa【34†static vs dynamic】:

- Los **receptores dinámicos** —la librería `BroadcastReceiver` y los objetos `PhoneEvents` y `SmsInterceptor` de la librería `Phone`— escuchan **solo mientras el proceso está vivo**: si Android mata la app, dejan de recibir.
- Los **receptores estáticos** "siempre funcionan": si el proceso no está corriendo, el sistema **lo crea** para entregar el intent.

Desde **B4A 12.2** el IDE tiene un tipo de módulo propio, **Receiver** (el *static Broadcast Receiver* de Java), con este esqueleto【35†código por defecto】:

```b4x
Sub Process_Globals

End Sub

'Called when an intent is received.
'Do not assume that anything else, including the starter service, has run before this method.
Private Sub Receiver_Receive (FirstTime As Boolean, StartingIntent As Intent)

End Sub
```

**Manifiesto**: permiso + filtro de intención【34†manifiesto】:

```b4x
AddPermission(android.permission.RECEIVE_SMS)
AddReceiverText(SmsReceiver,
<intent-filter>
    <action android:name="android.provider.Telephony.SMS_RECEIVED" />
</intent-filter>)
```

Donde `SmsReceiver` es el nombre del módulo Receiver. Con eso, el componente se inicia **cada vez que llega un SMS, esté o no la app en ejecución**【34†manifiesto】.

**Permiso en tiempo de ejecución** (Android 6 / API 23+). `RECEIVE_SMS` es un permiso *peligroso*: se concede en ejecución y solo se puede pedir si está declarado en el manifiesto【37†reglas】. El patrón `rp.CheckAndRequest(rp.PERMISSION_RECEIVE_SMS)` es exactamente el que usa el ejemplo oficial de verificación por SMS【41†código】:

```b4x
Private Sub PedirPermisoSms
    rp.CheckAndRequest(rp.PERMISSION_RECEIVE_SMS)
    ' En B4XPages: B4XPage_PermissionResult ; en un proyecto clásico: Activity_PermissionResult
    Wait For B4XPage_PermissionResult (Permission As String, Result As Boolean)
    If Result Then
        Log("permiso de SMS concedido")
    End If
End Sub
```

Notas de la documentación oficial: `CheckAndRequest` **solo se puede llamar desde una Activity**; `Check` consulta desde cualquier módulo, pero lo recomendable es llamar siempre a `CheckAndRequest`. Los permisos peligrosos aparecen con `*` en el botón **List Permissions** de la pestaña Logs, y **pedir un permiso que no está en el manifiesto no funciona**【37†CheckAndRequest】.

**Decodificar los mensajes**: el intent trae los PDU y se leen con `Reflector`【34†ParseSmsIntent】:

```b4x
Public Sub ParseSmsIntent (in As Intent) As List
    Dim res As List
    res.Initialize
    If in.HasExtra("pdus") = False Then Return res
    Dim pdus() As Object = in.GetExtra("pdus")
    Dim r As Reflector
    For i = 0 To pdus.Length - 1
        r.Target = r.RunStaticMethod("android.telephony.SmsMessage", "createFromPdu", _
            Array As Object(pdus(i)), Array As String("[B"))
        res.Add(CreateMap("address": r.RunMethod("getOriginatingAddress"), _
                          "body": r.RunMethod("getMessageBody")))
    Next
    Return res
End Sub
```

Reglas prácticas:

- **No asumas que el Starter service ya corrió**: el receiver puede ser lo primero que arranca, también tras un reinicio【35†notes】. Inicializa dentro del receiver lo mínimo (por ejemplo la base de datos) o comprueba si ya está listo.
- Un SMS largo llega como **varios PDU en el mismo intent**: agrupa por remitente y ordena antes de mostrarlo.
- **No hagas trabajo largo dentro del receiver**: los receptores se ejecutan "un rato corto" y no tienen equivalente a un servicio en primer plano【35†Q&A】; delega en el flujo de §2.12.
- **Google Play trata los permisos de SMS como sensibles**: una app que declara `RECEIVE_SMS` debe justificar el uso y encajar en una categoría admitida (gestor de SMS por defecto u otras); la ficha pasa por revisión adicional y puede ser rechazada. La política cambia: revísala en Play Console → *Política* → *Contenido de la app* antes de cada release. Si solo necesitas avisar al usuario, `FCM`/push evita el permiso por completo.

### 2.12 Supervivencia a reinicios y trabajo en segundo plano

**Regla de oro**: para "hacer algo cuando el teléfono arranca" se usa un **Receiver** con `BOOT_COMPLETED`; los servicios solo sirven para **continuar** un trabajo mientras la app pasa a segundo plano (música, navegación)【35†intro】.

Manifiesto para arrancar al reiniciar【35†manifiesto】:

```b4x
AddPermission(android.permission.RECEIVE_BOOT_COMPLETED)
AddReceiverText(BootReceiver,
<intent-filter>
<action android:name="android.intent.action.BOOT_COMPLETED"/>
</intent-filter>)
```

**Por qué no un servicio**: arrancar un servicio desde segundo plano hace **crashear la app en Android 12+** con `ForegroundServiceStartNotAllowedException` ("startForegroundService() not allowed...")【35†Q&A】.

**El atributo clásico `#StartAtBoot`**: los módulos Service llevan un bloque de atributos donde `#StartAtBoot: False` es el valor por defecto【19†Starter.bas】; ponerlo a `True` hace que el servicio arranque con el dispositivo. En Android moderno no basta por sí solo y puede chocar con las restricciones anteriores, así que si el arranque en pantalla apagada provoca el crash por falta de tipo de servicio en primer plano, la corrección documentada es declarar el tipo y atender `Service_Timeout`【40†snippet】:

```b4x
'Manifest Editor
SetServiceAttribute(Starter, android:foregroundServiceType, shortService)

'En el módulo Starter
Private Sub Service_Timeout(Params As Map)
    Service.StopForeground(51042) 'id de la notificación automática de primer plano
End Sub
```

**Servicios en primer plano** cuando de verdad necesitas seguir trabajando: desde **Android 14 (API 34)** todo servicio en primer plano debe declarar un **tipo** en el manifiesto【36†tipos】:

```b4x
AddPermission(android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK)
SetServiceAttribute(MyMusicService, android:foregroundServiceType, "mediaPlayback")
```

- Estos permisos **no son peligrosos**: no se piden en ejecución【36†permisos】.
- El tipo **`shortService`** concede unos **3 minutos** de trabajo en segundo plano; al agotarse llega `Service_Timeout` y, si no llamas a `Service.StopForeground`, **la app crashea**【36†short service】.
- El tipo **`specialUse`** es flexible pero **necesita aprobación del revisor de Google Play**【36†special use】.
- La idoneidad del tipo puede revisarla el equipo de Play (irrelevante si distribuyes fuera de Play)【36†tipos】.

**Tareas programadas**: `StartReceiverAt` es **inexacto** a propósito para que el sistema pueda optimizar. Para una hora exacta hacen falta permiso y comprobación en ejecución【39†pasos】:

```b4x
AddPermission(android.permission.SCHEDULE_EXACT_ALARM)
' ...
StartServiceAtExact(ScheduledReceiver, DateTime.Now + 10 * DateTime.TicksPerSecond, True)
```

El método se llama `StartServiceAtExact` aunque reciba un **receiver**; antes hay que comprobar `canScheduleExactAlarms` y, si es `False`, abrir `android.settings.REQUEST_SCHEDULE_EXACT_ALARM`【39†código】. `CancelScheduledService` también cancela lo programado con `StartReceiverAt`【35†notes】.

**Batería y Doze**: si la app debe sobrevivir con la pantalla apagada, el sistema puede aplazarla. Se puede pedir la exclusión de optimizaciones (`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` + `isIgnoringBatteryOptimizations`), pero Erel advierte que **es probable que Google Play no acepte la app con esa petición**: sirve sobre todo para distribución propia o empresarial【38†intro】:

```b4x
AddPermission(android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS)
' ... Intent("android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS", "package:" & Application.PackageName)
```

**Nota de campo** (no cubierta por la documentación oficial): además de Doze, varios fabricantes (Xiaomi/MIUI, Huawei/EMUI, Samsung, Oppo/Vivo) aplican gestores de "autostart" propios que matan la app aunque esté en la lista blanca de Android. No hay API estándar: hay que guiar al usuario a activar el arranque automático en los ajustes del fabricante y probarlo en un dispositivo real por cada marca objetivo.
### 2.13 Publicación

**Firma.** La clave se configura en `Tools > Private Sign Key`, o por código con `#SignKeyFile`, `#SignKeyPassword` y `#SignKeyAlgorithm`【27†firma】. Bloque típico para el App Bundle, tomado del tutorial oficial de AAB (la clave debe ser **RSA**, requisito de Google Play para apps nuevas)【28†pasos】:

```b4x
#if AAB
    #SignKeyFile: C:\keyfile\my-release-key.keystore
    #SignKeyPassword: 12345678
    #SignKeyAlgorithm: -digestalg SHA1 -sigalg SHA256withRSA
#end if
```

```bash
keytool -genkey -v -keystore my-release-key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias b4a
```

**App Bundle**. El `.aab` se genera con `Project > Build App Bundle` (el archivo queda en `objects`), y `bundletool.jar` debe estar en `<android sdk>\tools\bin`【28†pasos】. Desde agosto de 2021 el App Bundle es obligatorio para publicar en Play【28†AAB obligatorio】.

**Google Play App Signing**: Google guarda la clave de firma y el desarrollador firma con una **clave de subida** distinta; la ventaja es poder regenerar la clave de subida si se pierde, y **una vez inscrito no se puede salir**. La inscripción implica subir la clave original cifrada con `pepk.jar`, crear la clave de subida y exportar el certificado con `keytool -export -rfc`【27†pasos】. Alternativa manual: compilar sin firmar (`B4ABuilder.exe -task=Build -NoSign=True`), alinear con `zipalign` y firmar con `apksigner`【27†firma manual】. **Consejo operativo**: si no te inscribes, haz copia de seguridad de la clave; sin ella no podrás actualizar la app【27†intro】.

**Requisitos de Play que hay que vigilar al publicar**:

- **Nivel de API objetivo**: desde el **31-08-2025** las actualizaciones deben apuntar a **API 35** (Android 15) o superior; antes de esa fecha bastaba API 34【30†requisito】. B4A v13.7 ya soporta `targetSdkVersion=36`【31†v13.7】.
- **Alineación a páginas de 16 KB**: Play avisa de librerías nativas no alineadas. El diagnóstico se hace en Play Console → *Test and release* → *View bundle* → *Memory page size* → *Show details*, que lista los `.so` culpables (por ejemplo `libsqlcipher.so`)【29†procedimiento】.
- **Verificación de desarrollador (2026)**: para las apps nuevas hay que crear el archivo `adi-registration.properties` en la carpeta Assets (`B4A/Files`) con el identificador único que entrega Google, o el APK de revisión no se puede generar【42†cambio principal】.
- **Permisos**: añadir solo los necesarios en el Manifest Editor; `INTERNET` para red y `usesCleartextTraffic` solo si de verdad hay endpoints HTTP en claro【32†Manifest Editor】.

---

## 3. Patrones de código útiles

### 3.1 GET de una API REST y parseo de un array JSON

```b4x
Sub DescargarCotizaciones
    Dim j As HttpJob
    j.Initialize("", Me)                     ' nombre vacío: no hace falta con Wait For
    j.Download("https://api.ejemplo.com/cotizaciones")
    Wait For (j) JobDone(j As HttpJob)
    If j.Success Then
        Dim jp As JSONParser
        jp.Initialize(j.GetString)
        Dim items As List = jp.NextArray     ' array JSON -> List de Maps
        For Each item As Map In items
            Log(item.Get("simbolo") & " = " & item.Get("precio"))
        Next
    Else
        Log("Error de red: " & j.ErrorMessage)
    End If
    j.Release
End Sub
```

### 3.2 POST con JSON

```b4x
Sub EnviarLogin (Usuario As String, Clave As String)
    Dim j As HttpJob
    j.Initialize("", Me)
    Dim gen As JSONGenerator
    gen.Initialize(CreateMap("usuario": Usuario, "clave": Clave))
    j.PostString("https://api.ejemplo.com/login", gen.ToString)
    j.GetRequest.SetContentType("application/json")   ' antes de lanzar la petición
    j.GetRequest.SetHeader("Accept", "application/json")
    Wait For (j) JobDone(j As HttpJob)
    If j.Success Then
        Dim p As JSONParser
        p.Initialize(j.GetString)
        Dim root As Map = p.NextObject
        Log("token = " & root.Get("token"))
    Else
        Log("Error HTTP: " & j.ErrorMessage)
    End If
    j.Release
End Sub
```

### 3.3 Descargar una imagen y asignarla a una vista

```b4x
Sub DescargarImagen (Link As String, iv As ImageView)
    Dim j As HttpJob
    j.Initialize("", Me)
    j.Download(Link)
    Wait For (j) JobDone(j As HttpJob)
    If j.Success Then iv.Bitmap = j.GetBitmap
    j.Release
End Sub
```

### 3.4 SQLite: crear, insertar con parámetros y transacción

El patrón de abrir la base de datos en `xui.DefaultFolder`, comprobar antes si el archivo existe y consultar con `ExecQuery2` es el que usa el ejemplo oficial *SQL + xCLV*【12†B4XPage_Created】.

```b4x
' Process_Globals del módulo Starter:  Public SQL1 As SQL
Sub InitDB
    Dim dbName As String = "app.db"
    Dim existe As Boolean = File.Exists(xui.DefaultFolder, dbName)
    SQL1.Initialize(xui.DefaultFolder, dbName, True)   ' True = crear si no existe
    If existe = False Then
        SQL1.ExecNonQuery("CREATE TABLE IF NOT EXISTS usuarios (" & _
            "id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, edad INTEGER)")
    End If
End Sub

Sub InsertarUsuario (Nombre As String, Edad As Int)
    ' parámetros '?': nada de concatenar SQL del usuario
    SQL1.ExecNonQuery2("INSERT INTO usuarios (nombre, edad) VALUES (?, ?)", _
        Array As Object(Nombre, Edad))
End Sub

Sub ImportarLote (Filas As List)
    SQL1.BeginTransaction
    Try
        For Each f As Map In Filas
            SQL1.ExecNonQuery2("INSERT INTO usuarios (nombre, edad) VALUES (?, ?)", _
                Array As Object(f.Get("nombre"), f.Get("edad")))
        Next
        SQL1.TransactionSuccessful
    Catch
        Log("Rollback: " & LastException)
    End Try
    SQL1.EndTransaction
End Sub

Sub ContarUsuarios As Int
    Dim rs As ResultSet = SQL1.ExecQuery("SELECT COUNT(*) AS n FROM usuarios")
    rs.NextRow
    Dim n As Int = rs.GetInt("n")
    rs.Close
    Return n
End Sub
```

### 3.5 KeyValueStore para preferencias

```b4x
' Process_Globals:  Private kvs As KeyValueStore   (librería interna de XUI)
Sub InitPrefs
    kvs.Initialize(xui.DefaultFolder, "config.dat")
End Sub

Sub GuardarToken (Token As String)
    kvs.Put("token", Token)
End Sub

Sub LeerToken As String
    Return kvs.GetDefault("token", "")
End Sub
```

### 3.6 Página B4XPages completa y navegación

```b4x
' ===== Class module: B4XPageProductos =====
Sub Class_Globals
    Private Root As B4XView
    Private xui As XUI
    Private clv As CustomListView
End Sub

Public Sub Initialize
End Sub

Private Sub B4XPage_Created (Root1 As B4XView)
    Root = Root1
    Root.LoadLayout("Productos")            ' el layout se carga una sola vez
    B4XPages.SetTitle(Me, "Productos")
End Sub

Private Sub B4XPage_Appear
    CargarProductos                          ' refrescar cada vez que la página aparece
End Sub

Private Sub CargarProductos
    ' ... SQL1.ExecQuery2 + clv.Add ...
End Sub

' ===== En B4XMainPage: registrar y mostrar =====
Private Sub AbrirProductos
    Dim p As B4XPageProductos
    p.Initialize
    B4XPages.AddPage("Productos", p)
    B4XPages.ShowPage("Productos")
End Sub
```

### 3.7 Custom View mínimo (chip con color, texto y evento)

```b4x
' ===== Class module: ChipView (Custom View) =====
#Event: Click (Tag As String)
#DesignerProperty: Key: Text, DisplayName: Texto, FieldType: String, DefaultValue: Chip
#DesignerProperty: Key: TextColor, DisplayName: Color de texto, FieldType: Color, DefaultValue: 0xFFFFFFFF
#DesignerProperty: Key: BackColor, DisplayName: Color de fondo, FieldType: Color, DefaultValue: 0xFF2563EB

Sub Class_Globals
    Private mBase As Panel
    Private mLbl As Label
    Private mEventName As String 'ignore
    Private mCallBack As Object 'ignore
End Sub

Public Sub Initialize (Callback As Object, EventName As String)
    mEventName = EventName
    mCallBack = Callback
End Sub

Public Sub DesignerCreateView (Base As Panel, Lbl As Label, Props As Map)
    mBase = Base
    mLbl = Lbl
    mBase.Color = Props.Get("BackColor")
    mLbl.TextColor = Props.Get("TextColor")
    mLbl.Text = Props.GetDefault("Text", "")
    mLbl.Gravity = Bit.Or(Gravity.CENTER, Gravity.CENTER_VERTICAL)
End Sub

' El Designer nombra la vista base "Base": de ahí Base_Click / Base_Resize
Private Sub Base_Click
    If SubExists(mCallBack, mEventName & "_Click") Then
        CallSub2(mCallBack, mEventName & "_Click", mLbl.Text)
    End If
End Sub

Public Sub setText (s As String)
    mLbl.Text = s
End Sub

Public Sub getText As String
    Return mLbl.Text
End Sub

Public Sub GetBase As Panel
    Return mBase
End Sub
```

### 3.8 Layout Flexbox con B4XYogaLayout

```b4x
Sub ConstruirPantalla (Root As B4XView)
    Dim fc As YogaFlexContainer
    fc.Initialize(Root, Me, False)
    fc.SetStyle(Styles.Get("screen"))
    fc.CreatePanel("shell", Styles.Get("shell"))
    fc.CreatePanel("botonera", Styles.Get("row"))
    fc.Root.AddChild(shell)
    fc.CalculateAndApply
End Sub
```

### 3.9 `manifest.txt` para una `.b4xlib`

```
Version=1.20
B4A.DependsOn=XUI, OkHttpUtils2, JSON
```

---

### 3.10 Receptor de SMS entrante

```b4x
' ===== Módulo Receiver: SmsReceiver =====
Sub Process_Globals

End Sub

Private Sub Receiver_Receive (FirstTime As Boolean, StartingIntent As Intent)
    If StartingIntent.Action <> "android.provider.Telephony.SMS_RECEIVED" Then Return
    Dim msgs As List = ParseSmsIntent(StartingIntent)
    If msgs.Size = 0 Then Return
    ' El receiver puede ser lo primero en arrancar: abre aquí lo que necesites
    For Each m As Map In msgs
        Log("SMS de " & m.Get("address") & ": " & m.Get("body"))
    Next
End Sub

Private Sub ParseSmsIntent (in As Intent) As List
    Dim res As List
    res.Initialize
    If in.HasExtra("pdus") = False Then Return res
    Dim pdus() As Object = in.GetExtra("pdus")
    Dim r As Reflector
    For i = 0 To pdus.Length - 1
        r.Target = r.RunStaticMethod("android.telephony.SmsMessage", "createFromPdu", _
            Array As Object(pdus(i)), Array As String("[B"))
        res.Add(CreateMap("address": r.RunMethod("getOriginatingAddress"), _
                          "body": r.RunMethod("getMessageBody")))
    Next
    Return res
End Sub
```

### 3.11 Receptor de arranque (BOOT_COMPLETED)

```b4x
' ===== Módulo Receiver: BootReceiver =====
Sub Process_Globals

End Sub

Private Sub Receiver_Receive (FirstTime As Boolean, StartingIntent As Intent)
    If StartingIntent.Action <> "android.intent.action.BOOT_COMPLETED" Then Return

    ' Autosuficiente: no dependas del Starter service ni de una Activity
    Dim xui As XUI
    Dim kvs As KeyValueStore
    kvs.Initialize(xui.DefaultFolder, "config.dat")
    kvs.Put("ultimo_arranque", DateTime.Now)

    ' Si además quieres una comprobación periódica, programa el propio receiver:
    ' StartReceiverAt(BootReceiver, DateTime.Now + 60 * DateTime.TicksPerSecond, False)
End Sub
```
## 4. Buenas prácticas y errores comunes

| Haz esto | Evita esto | Por qué |
|---|---|---|
| Empezar proyectos nuevos con la plantilla **B4XPages**【6†paso 1】 | Multiplicar Activities con lógica duplicada | Las páginas nunca se pausan ni destruyen; el código es compartible con B4i/B4J【6†intro】 |
| Inicializar bases de datos y objetos globales en el **Starter service** y exponerlos con `B4XPages.GlobalContext`【6†paso 13】 | Inicializar en el `Activity_Create` de cada pantalla | Evita reinicializaciones y pérdidas de estado |
| Declarar el objeto `SQL` en **`Process_Globals`**【10†Initialize】 | Crear un `SQL` nuevo en cada sub | La doc oficial lo exige y evita múltiples aperturas del archivo |
| Usar `ExecNonQuery2` / `ExecQuery2` con `?`【10†ExecNonQuery2】 | Concatenar SQL con datos del usuario | Inyección SQL y fallos de escapado |
| Envolver escrituras masivas en `BeginTransaction` / `TransactionSuccessful` / `EndTransaction`【10†transacciones】 | Insertar fila a fila sin transacción | La doc oficial: "se ejecutará significativamente más rápido" |
| **OkHttpUtils2 / `HttpJob`** con `Wait For` y variable local【8†sender filter】 | `HttpUtils2` antiguo sobre Apache HttpClient【9†intro】 | HttpClient está retirado y sin mantenimiento desde Android M |
| `j.Release` siempre【8†ejemplo】 | Dejar jobs sin liberar | Fugas de memoria y conexiones |
| Dimensionar la UI en proporción a **`100%x` / `100%y`** y con anchos de diseñador【20†DrawText】 | Píxeles fijos (`Dim btnW As Int = 200`) mezclados con fuentes en `dp` | `DrawText` usa `dp`: el texto desborda en pantallas de baja densidad【20†DrawText】 |
| Usar **anclajes y variantes** del Designer y probar varias densidades【4†anchors】 | Asumir una sola resolución | Los anclajes no aplican a vistas creadas por código ni en Designer Scripts【4†anchors】 |
| En Custom Views, base tipada `Object` si se usa **XUI**【5†XUI】 | Tipar `Base As Panel` en un CustomView XUI | La firma XUI documentada es `DesignerCreateView (Base As Object, ...)`【5†XUI】 |
| Leer/escribir layouts `.bal` con herramientas que hagan **round-trip binario↔JSON** y respaldo `.bak`【20†layouts】 | Editar `.bal` como si fuera texto | Es un formato binario propietario【20†layouts】 |
| Dejar `password` e `inputType` no nulos en los **EditText** del layout【20†EditText】 | Omitir `password` o poner `inputType` numérico | El runtime de B4A crashea con `NoSuchFieldException`【20†EditText】 |
| Fijar `targetSdkVersion` actualizado (API 35+; B4A 13.7 permite 36)【30†requisito】【31†v13.7】 | Publicar con un nivel de API viejo | Play rechaza las actualizaciones desde el 31-08-2025【30†requisito】 |
| Firmar con keystore **RSA** y guardar copia de seguridad de la clave【27†intro】【28†pasos】 | Perder la clave o usar algoritmos antiguos | Sin la clave no se puede actualizar la app; Play exige RSA en apps nuevas【28†pasos】 |
| Revisar la alineación a 16 KB antes de subir【29†procedimiento】 | Ignorar los avisos de Play Console | Librerías `.so` sin alinear bloquean la publicación【29†procedimiento】 |
| Escuchar SMS con un módulo **Receiver** estático【34†manifiesto】 | Usar `PhoneEvents`/`SmsInterceptor` para algo que debe servir en segundo plano | Los receptores dinámicos dejan de escuchar cuando el proceso muere【34†static vs dynamic】 |
| Pedir `RECEIVE_SMS` en ejecución con `rp.CheckAndRequest`【37†CheckAndRequest】 | Suponer que el permiso se concede al instalar | Android 6+ concede los permisos peligrosos en tiempo de ejecución【37†intro】 |
| Inicializar dentro del receiver lo que necesites【35†notes】 | Asumir que el Starter ya corrió | El receiver puede ser lo primero que arranca【35†notes】 |
| Declarar `foregroundServiceType` y atender `Service_Timeout`【36†tipos】【40†snippet】 | Arrancar servicios "a la antigua" desde segundo plano | `ForegroundServiceStartNotAllowedException` en Android 12+【35†Q&A】 |
| Arrancar tras reinicio con `BOOT_COMPLETED` en un Receiver【35†manifiesto】 | Confiar solo en `#StartAtBoot` del servicio | El arranque de servicios desde background está restringido【19†Starter.bas】【35†Q&A】 |

---

## 5. Flujo de trabajo recomendado con MCP-B4A

1. **Reconocer el terreno** — `b4a_project_context` da de una sola llamada la info de la app, las librerías, los módulos y el último error de compilación; `b4a_list_recent_projects` ayuda a localizar el proyecto【20†Project】.
2. **Verificar el entorno** — `b4a_get_config` para confirmar rutas autodetectadas; si B4A está en una ruta no estándar, `b4a_set_config` con `b4aPath` y `additionalLibrariesPath`【20†first-time】.
3. **Consultar antes de escribir** — `b4a_search_library` y `b4a_get_library_docs` para conocer la API real de una librería (métodos, propiedades y eventos) en lugar de inventarla【20†Libraries】.
4. **Editar con precisión** — `b4a_read_bas` para leer un módulo con números de línea y `b4a_edit_bas` para un reemplazo exacto (respeta indentación, normaliza saltos de línea, crea `.bak` y **rechaza coincidencias ambiguas** salvo `replace_all=true`)【20†Source】. Para la UI: `b4a_read_layout` → editar el JSON → `b4a_write_layout`【20†Layouts】. Para permisos: `b4a_read_manifest` / `b4a_write_manifest`【20†Manifest】.
5. **Compilar** — `b4a_build` (o `b4a_build_and_install` para un solo paso) y, si falla, `b4a_get_build_log` con el error concreto【20†Build】.
6. **Desplegar** — `b4a_list_devices` para confirmar el dispositivo y `b4a_install_apk` para instalarlo【20†ADB】.
7. **Verificar visualmente en el dispositivo** — `b4a_launch_app`, `b4a_screenshot` (admite recorte y retardo), `b4a_pixel_scan` para comprobar colores concretos, `b4a_tap` / `b4a_swipe` / `b4a_input_text` / `b4a_key_event` para navegar por la app【20†Device】.
8. **Diagnosticar** — `b4a_get_logcat` (filtrado por la etiqueta de B4A) para leer los errores en tiempo de ejecución【20†ADB】.
9. **Iterar** — repetir 4→7 hasta que la captura y el logcat confirmen el comportamiento, no hasta que "parezca correcto" en el código.

Sin MCP, el ciclo equivalente es: editar en el IDE → `Release` o `Debug` → B4A-Bridge/USB → logcat. MCP simplemente automatiza los pasos 1-8 dentro del agente.

---

## 6. Recursos de referencia

**Oficiales**

- Descarga e instalación de B4A: <https://www.b4x.com/b4a.html>
- Documentación y booklets: <https://www.b4x.com/android/documentation.html>
- Foro B4X: <https://www.b4x.com/android/forum/>
- Recursos del foro en GitHub (espejo oficial con tutoriales y código): <https://github.com/AnywhereSoftware/B4X_Forum_Resources>
- Código publicado por AnywhereSoftware (librerías Firebase, etc.): <https://github.com/AnywhereSoftware/B4A>

**Booklets clave** (desde la página de documentación)【2†Guides】

- B4X Getting Started · B4X Language · B4X IDE · B4X Visual Designer
- B4XPages – Cross Platform Projects · B4X XUI · B4X Custom Views
- B4X SQLite Database · B4X JavaObject-NativeObject · B4X Graphics

**UI moderna**

- B4XYogaLayout (Flexbox nativo): <https://github.com/Mashiane/B4XYogaLayout> · hilo 170563
- B4XDaisyUIKit (DaisyUI/Tailwind nativo): <https://github.com/Mashiane/Sithaso-B4XDaisy-UIKit---Native-Android-Components-inspired-by-DaisyUI>
- MiniCSS-B4X (generador de CSS): <https://github.com/pyhoon/MiniCSS-B4X>
- M3B4A (Material 3 + Material Symbols): hilo 172219

**Herramientas de IA**

- MCP-B4A: <https://github.com/unmateria/MCP-B4A> · fork para B4X: <https://github.com/jakebullet70/MCP-B4J>

---

## 7. Fuentes

Cada número corresponde a una fuente consultada durante la elaboración de esta skill. El localizador de las citas (`【n†…】`) apunta a la sección, el archivo o el bloque concreto dentro de esa fuente.

1. **B4A – The simple way to develop native Android apps** (instalación, requisitos, FAQ, versiones) — <https://www.b4x.com/b4a.html>
2. **B4A Documentation** (índice de booklets oficiales) — <https://www.b4x.com/android/documentation.html>
3. **B4X Getting Started** (booklet) — <https://www.b4x.com/guides/B4XGettingStarted.html>
4. **B4X Visual Designer** (booklet: anclajes, variantes, autoscale, carpeta Files) — <https://www.b4x.com/guides/B4XVisualDesigner.html>
5. **B4X Custom Views** (booklet: `#Event`, `#DesignerProperty`, CustomView XUI) — <https://www.b4x.com/guides/B4XCustomViews.html>
6. **B4XPages – Cross platform and simple framework for managing multiple pages** (Erel) — <https://www.b4x.com/android/forum/threads/118901/> · espejo: `B4X/Tutorials/B4XPages - Cross platform and simple framework for managing multiple pages/readme.md`
7. **B4XPages – Cross Platform Projects** (booklet) — <https://www.b4x.com/guides/B4XPagesCrossPlatformProjects.html>
8. **OkHttpUtils2 with Wait For** (Erel) — <https://www.b4x.com/android/forum/threads/79345/>
9. **OkHttp replaces the Http library** y notas de versión de OkHttpUtils2 (v3.02) — <https://www.b4x.com/android/forum/threads/54723/> · <https://www.b4x.com/android/forum/threads/146185/>
10. **SQL library** (documentación oficial: `Initialize`, `ExecNonQuery2`, `ExecQuery2`, transacciones) — <https://www.b4x.com/android/help/sql.html>
11. **Using SQLite** (fragmento de código oficial, Cadenzo) — <https://www.b4x.com/android/forum/threads/163877/>
12. **[B4XPages] SQL + xCLV Example** (Erel) — <https://www.b4x.com/android/forum/threads/131888/>
13. **JSON library** (`JSONParser`, `JSONGenerator`) — <https://www.b4x.com/android/help/json.html>
14. **B4X KVS – KeyValueStore** (Erel) — <https://www.b4x.com/android/forum/threads/120234/>
15. **b4xlib – a new type of library** (Erel; contenido y `manifest.txt`) — <https://www.b4x.com/android/forum/threads/100383/>
16. **Create B4xLib (only 1 easy click)** y **Automatically package b4xlib libraries** — <https://www.b4x.com/android/forum/threads/169014/> · <https://www.b4x.com/android/forum/threads/166115/>
17. **Library compilation – compile your project to a library** — <https://www.b4x.com/android/forum/threads/24750/>
18. **Create a B4X library with Android Studio – Step by step** — <https://www.b4x.com/android/forum/threads/137737/>
19. **B4X_Forum_Resources** (espejo oficial; código de referencia: `B4J/Libraries/HyperLink/HyperLink.bas`, `B4X/Libraries/TMDB/B4J/tmdb.b4j`, `B4A/Code snippets/Simple Call GPT-4/readme.md`) — <https://github.com/AnywhereSoftware/B4X_Forum_Resources>
20. **MCP-B4A** (README: 31 herramientas, instalación, `.bal`↔JSON, trampas de EditText y `DrawText`) — <https://github.com/unmateria/MCP-B4A>
21. **B4XYogaLayout** (Flexbox nativo; hilo 170563) — <https://github.com/Mashiane/B4XYogaLayout> · <https://www.b4x.com/android/forum/threads/170563/> · <https://www.yogalayout.dev/>
22. **B4XDaisyUIKit** (DaisyUI/Tailwind nativo; instalación, 104 clases, temas) — <https://github.com/Mashiane/Sithaso-B4XDaisy-UIKit---Native-Android-Components-inspired-by-DaisyUI>
23. **MiniCSS-B4X** (generador de CSS desde B4X) — <https://github.com/pyhoon/MiniCSS-B4X> · hilo: <https://www.b4x.com/android/forum/threads/170299/>
24. **Material 3 / iconos en B4A** — M3B4A: <https://www.b4x.com/android/forum/threads/172219/> · componentes M3: <https://www.b4x.com/android/forum/threads/171985/> · Elevate UI: <https://www.b4x.com/android/forum/threads/162072/>
25. **Firebase Push Notifications 2023+ (FCM API v1)** e **Integrating Firebase services** — <https://www.b4x.com/android/forum/threads/148715/> · <https://www.b4x.com/android/forum/threads/67692/>
26. **Firebase en B4A**: librerías oficiales publicadas por AnywhereSoftware — <https://github.com/AnywhereSoftware/B4A> · FirebaseFirestore (librería de la comunidad): <https://www.b4x.com/android/forum/threads/156968/> · demo: <https://www.b4x.com/android/forum/threads/158346/> · Realtime Database con Java en línea: <https://www.b4x.com/android/forum/threads/172376/>
27. **Google Play App Signing – A Definitive Guide** (Erel) — <https://www.b4x.com/android/forum/threads/91703/>
28. **App Bundle – Publishing NEW apps using AAB to play store with New keystore** — <https://www.b4x.com/android/forum/threads/129163/> · obligatoriedad del AAB: <https://www.b4x.com/android/forum/threads/129161/>
29. **Libraries that do not support 16kb alignment?** — <https://www.b4x.com/android/forum/threads/168440/>
30. **App must target Android 15 (API level 35) or higher** — <https://www.b4x.com/android/forum/threads/167594/>
31. **B4A Change Log / notas de versión** (v13.7: `targetSdkVersion=36` y EdgeToEdge; snippet de retorno a edge-to-edge en 13.4) — <https://github.com/AnywhereSoftware/B4X_Forum_Resources/tree/main/B4A/Tutorials/B4A%20Change%20Log%20(versions%20history)> · <https://www.b4x.com/android/forum/threads/171756/>
32. **Manifest Editor** (API y reglas de escape) — <https://www.b4x.com/android/forum/threads/13818/>
33. **Notas de la versión B4A v14.2 / v14.20** — <https://www.b4x.com/android/forum/threads/172285/>
34. **Intent Filters – Intercepting SMS messages in the background** (Erel; receptores estáticos y decodificación de PDU) — <https://www.b4x.com/android/forum/threads/20103/>
35. **Receivers and Services in 2023+** (Erel; módulo Receiver, `BOOT_COMPLETED` y límites de Android 12+) — <https://www.b4x.com/android/forum/threads/145370/>
36. **Android 14 / targetSdkVersion 34 and Services** (Erel; tipos de servicio en primer plano, `shortService`, `specialUse`) — <https://www.b4x.com/android/forum/threads/162140/>
37. **Runtime Permissions (Android 6.0+ Permissions)** (Erel) — <https://www.b4x.com/android/forum/threads/67689/>
38. **Request ignore battery optimizations** (Erel; Doze y el riesgo con Google Play) — <https://www.b4x.com/android/forum/threads/167008/>
39. **Start receiver at exact time** (Erel; `StartServiceAtExact` y `SCHEDULE_EXACT_ALARM`) — <https://www.b4x.com/android/forum/threads/148185/>
40. **Starter service and the missing foreground service type crash** (Erel) — <https://www.b4x.com/android/forum/threads/167999/>
41. **Self SMS Verification** (Hamied Abou Hulaikah; uso real de `rp.CheckAndRequest(rp.PERMISSION_RECEIVE_SMS)`) — <https://www.b4x.com/android/forum/threads/129350/>
42. **Requirements for New Apps on the Play Store** (asales, 2026; verificación de desarrollador y `adi-registration.properties`) — <https://www.b4x.com/android/forum/threads/170837/>
