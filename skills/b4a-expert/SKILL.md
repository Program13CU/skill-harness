---
name: b4a-expert
description: "Experto en desarrollo de aplicaciones Android nativas con Basic4Android (B4A). Cubre desde la creación de apps básicas hasta arquitecturas complejas con B4XPages, SQLite, HTTP asíncrono, Firebase, diseño moderno (B4XDaisyUIKit, B4XYogaLayout, CSS-like), creación de librerías (.b4xlib y .jar/.xml), y uso del servidor MCP-B4A para flujos asistidos por IA. Actívala cuando el usuario pida crear, depurar, diseñar o empaquetar una app Android con B4A, o cuando necesite integrar B4A con herramientas de IA (MCP)."
---

# B4A Expert

Skill para dominar el desarrollo de aplicaciones Android nativas con **Basic4Android (B4A)**. Proporciona guías, patrones de código, buenas prácticas y flujos de trabajo asistidos por IA.

## Cuándo usar esta skill

Actívala cuando el usuario:
- Quiera **empezar** con B4A (instalación, primer proyecto, Hola Mundo).
- Necesite **diseñar pantallas** modernas y profesionales (Material Design, DaisyUI/Tailwind, Flexbox).
- Pida **conectar una API REST**, usar **SQLite**, **Firebase** o servicios en segundo plano.
- Quiera **crear una librería** (`.b4xlib`, `.jar/.xml`) o un **Custom View**.
- Mencione **MCP-B4A** o quiera **automatizar** la compilación/despliegue con un agente de IA.
- Tenga que **migrar** un proyecto de Activity a **B4XPages** o **arquitecturar** una app compleja.

## Conocimiento esencial

### 1. Entorno y primer proyecto
- **Requisitos**: Windows, OpenJDK 19, Android SDK Command-line tools + recursos B4A. Configurar `javac.exe` y `android.jar` en `Tools > Configure Paths`[reference:35].
- **B4A-Bridge** para depuración inalámbrica; USB también soportado[reference:36].
- **Estructura**: `Main` (Activity), `Starter` (servicio para variables globales), módulos de clase, layouts `.bal`, `Libs`, `Files`.

### 2. Arquitectura recomendada
- **Starter Service** para inicializar SQL, bitmaps, variables globales; evita reinicios inesperados[reference:37].
- **B4XPages** para apps modernas: navegación, ciclo de vida gestionado, código compartido entre B4A/B4i/B4J. Cada página es una clase normal[reference:38].
- Separar lógica en **Class modules**; usar `Wait For` para asincronía (HTTP, diálogos).

### 3. Red y datos
- **OkHttpUtils2** (recomendado sobre HttpUtils2) para HTTP asíncrono con `HttpJob`[reference:39].
- **JSONParser** para parsear respuestas JSON.
- **SQLite**: `SQL.Initialize(File.DirInternal, "db.db", True)`, `ExecNonQuery2` con parámetros para evitar inyección[reference:40].
- **KeyValueStore** para preferencias ligeras.

### 4. Diseño moderno (CSS-like)
- **B4XYogaLayout**: motor Flexbox (Yoga) para layouts responsivos sin coordenadas manuales.
- **B4XDaisyUIKit**: 104 clases nativas con semántica DaisyUI/Tailwind, 30+ temas, modo claro/oscuro, sin WebView[reference:42].
- **MiniCSS-B4X**: generación de CSS desde B4X si se usa WebView o exportación[reference:43].
- **UIIconFont** para iconos Material Design / Font Awesome[reference:44].
- **Material 3 library ext** para componentes M3[reference:45].
- **Buenas prácticas**: usar `Anchor` y variantes del Designer; evitar tamaños fijos; probar múltiples resoluciones; edge-to-edge en B4A 13.4+.

### 5. Librerías
- **Uso**: seleccionar en `Libs`; librerías adicionales en carpeta configurada. Formatos `.jar`+`.xml` o `.b4xlib`[reference:47].
- **Creación de `.b4xlib`**: ZIP con clases `.bas` + `manifest.txt`, renombrar a `.b4xlib`.
- **Creación de librería clásica**: `Compile To Library` (Alt+5) genera `.jar` y `.xml`; definir `#LibraryName`, `#LibraryAuthor`, `#LibraryVersion`[reference:49].
- **Custom Views**: clase que extiende `CustomView`/`CustomView (XUI)`; propiedades con `#DesignerProperty`, eventos con `#Event`[reference:50].
- **JavaObject** para envolver JARs de terceros o APIs de Android no expuestas[reference:51].

### 6. MCP-B4A (asistencia por IA)
- Servidor MCP que expone 31 herramientas para compilar, leer/editar módulos y layouts, explorar librerías, desplegar APKs, capturar pantalla del dispositivo, etc.[reference:52].
- Instalación: clonar `unmateria/MCP-B4A`, compilar con .NET, configurar en el cliente MCP (Claude Code, LobeHub).
- Permite **vibe coding**: el agente puede iterar viendo la UI real en el dispositivo.

### 7. Publicación
- Firmar APK con keystore; generar AAB para Google Play.
- Revisar permisos en el Manifest; usar `AddPermission` y `AddApplicationText` según necesidad (ej. `INTERNET`, `usesCleartextTraffic`).

## Patrones de código útiles

### HTTP POST con JSON y `Wait For`
```basic4android
Sub EnviarDatos
    Dim job As HttpJob
    job.Initialize("api", Me)
    Dim payload As Map = CreateMap("user": txtUser.Text, "pass": txtPass.Text)
    job.PostString("https://api.ejemplo.com/login", payload.As(JSON).ToString)
    Wait For (job) JobDone(j As HttpJob)
    If j.Success Then
        Dim parser As JSONParser
        parser.Initialize(j.GetString)
        Dim root As Map = parser.NextObject
        Log("Token: " & root.Get("token"))
    Else
        Log("Error: " & j.ErrorMessage)
    End If
    j.Release
End Sub

SQLite básico
```basic4android

Sub InsertarUsuario(nombre As String)
    Dim sql As SQL
    sql.Initialize(File.DirInternal, "app.db", True)
    sql.ExecNonQuery("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
    sql.ExecNonQuery2("INSERT INTO users (name) VALUES (?)", Array As String(nombre))
End Sub

Custom View mínimo con propiedad de Designer
```basic4android

#DesignerProperty: Key: TextColor, DisplayName: Color de texto, FieldType: Color, DefaultValue: 0xFF000000
#Event: Click (Sender As Object)

Sub Class_Globals
    Private mBase As Panel
    Private mLabel As Label
End Sub

Public Sub Initialize (Callback As Object, EventName As String)
    mBase.Initialize("")
    mLabel.Initialize("mLabel")
    mBase.AddView(mLabel, 0, 0, 100dip, 40dip)
End Sub

Public Sub DesignerCreateView (Base As Panel, Lbl As Label, Props As Map)
    mBase = Base
    mLabel = Lbl
    If Props.ContainsKey("TextColor") Then mLabel.TextColor = Props.Get("TextColor")
End Sub

Buenas prácticas y errores comunes
Práctica	Evitar
Inicializar globales en Starter.Service_Create	Inicializar en Activity_Create de cada Activity
Usar Wait For en HTTP	Bloquear el hilo de UI con bucles de espera
Usar ExecNonQuery2 con parámetros	Concatenar SQL (riesgo de inyección)
Preferir B4XPages para apps nuevas	Multiplicar Activities con lógica duplicada
Usar anclajes/variantes en Designer	Coordenadas fijas en píxeles
Probar en varias resoluciones	Asumir una sola densidad de pantalla
Liberar HttpJob con Release	Dejar jobs sin liberar
Flujo de trabajo recomendado con MCP-B4A

    Inspeccionar: b4a_project_context para ver módulos, librerías y último error.

    Editar: b4a_edit_bas o b4a_write_layout para cambios quirúrgicos.

    Compilar: b4a_build (debug/release/bundle).

    Instalar: b4a_build_and_install o b4a_install_apk.

    Verificar: b4a_screenshot para validar la UI en el dispositivo.

    Iterar: repetir hasta que el resultado visual y funcional sea correcto.

Recursos de referencia

    Documentación oficial: https://www.b4x.com/android/documentation.html

    Foro B4X: https://www.b4x.com/android/forum/

    Recursos oficiales en GitHub: AnywhereSoftware/B4X_Forum_Resources

    MCP-B4A: https://github.com/unmateria/MCP-B4A

    B4XDaisyUIKit: https://github.com/Mashiane/Sithaso-B4XDaisy-UIKit---Native-Android-Components-inspired-by-DaisyUI

    B4XYogaLayout: https://github.com/Mashiane/B4XYogaLayout




### 2.2. Entrada para `catalog.json`

Añade este objeto dentro del array `skills[]` de tu `catalog.json`:

```json
{
  "id": "b4a-expert",
  "name": {
    "es": "Experto en B4A (Basic4Android)"
  },
  "summary": {
    "es": "Desarrollo Android nativo con B4A: desde apps básicas hasta arquitecturas B4XPages, diseño moderno CSS-like, librerías y MCP-B4A."
  },
  "category": "desarrollo-movil",
  "tags": ["b4a", "android", "basic4android", "b4xpages", "mcp", "librerías", "ui", "sqlite", "http"],
  "version": "1.0.0",
  "author": "Program13CU",
  "license": "MIT",
  "source": {
    "type": "harness",
    "repo": "Program13CU/skill-harness",
    "path": "skills/b4a-expert",
    "ref": "main"
  },
  "files": ["SKILL.md"]
}