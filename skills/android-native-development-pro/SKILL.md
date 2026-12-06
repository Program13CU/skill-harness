---
name: android-native-development-pro
description: "Guía de desarrollo Android nativo con Kotlin, Jetpack Compose y Material 3: evaluación del proyecto, configuración de Gradle y variantes, normas de código, corrutinas, recursos e iconos, diagnóstico de errores de compilación y especificaciones de interfaz. Úsala antes de empezar 'una app Android nativa', al 'montar un proyecto nuevo de Android', al 'arreglar un error de Gradle' o al 'revisar el diseño de una pantalla'."
category: desarrollo-movil
tags: ["android", "kotlin", "compose", "gradle", "material3", "movil", "accesibilidad"]
---

# Desarrollo Android nativo

Orden de trabajo: dejar el proyecto compilando antes de escribir lógica de negocio. Si `./gradlew assembleDebug` no pasa, ningún diseño ni arquitectura importa todavía.

## Cuándo usar

- Hay que crear o completar un proyecto Android nativo (Kotlin, Compose, Material 3).
- Falla el build y hay que distinguir entre error de código, de dependencias o de recursos.
- Hay que definir variantes de compilación por entorno o por nivel de suscripción.
- Se revisa una pantalla contra las reglas de Material 3 y de accesibilidad.
- Si la app es un APK ajeno que hay que inspeccionar, usa `apk-apktool` o `apk-reverse`. Si el encargo es solo diseño visual, `diseno-ui` y `sistemas-de-diseno`.

## Evaluar el estado del proyecto

| Escenario | Señales | Qué hacer |
|---|---|---|
| Directorio vacío | sin ficheros | inicialización completa, incluido el wrapper de Gradle |
| Con wrapper | existen `gradlew` y `gradle/wrapper/` | construir con `./gradlew` directamente |
| Proyecto de Android Studio | estructura completa, a veces sin wrapper | comprobar wrapper y ejecutar `gradle wrapper` si falta |
| Proyecto incompleto | faltan ficheros | completar la configuración antes de tocar código |

Ficheros mínimos: `gradle.properties`, `settings.gradle.kts`, `build.gradle.kts` raíz, `app/build.gradle.kts`, `AndroidManifest.xml`, `MainActivity.kt`, `res/values/` y `res/mipmap-*/`. Si falta `gradle.properties`, créalo primero con AndroidX activado.

## Configuración del proyecto

```properties
android.useAndroidX=true
android.enableJetifier=true
org.gradle.parallel=true
kotlin.code.style=official
# org.gradle.jvmargs=-Xmx4096m -Dfile.encoding=UTF-8
```

- Memoria de la JVM: 2048m en proyectos pequeños, 4096m en medios, 8192m o más en grandes. Un `OutOfMemoryError` en el build casi siempre se arregla subiendo `-Xmx`.
- Dependencias de Compose: usa el BOM para fijar versiones en bloque (`androidx.compose:compose-bom:2024.02.00`) y declara `ui` y `material3` sin versión propia.

### Variantes y sabores

- Los sabores se agrupan en dimensiones (`environment`, `tier`) y producen combinaciones como `devFreeDebug` o `prodRelease`.
- Cada sabor puede cambiar `applicationIdSuffix`, `versionNameSuffix`, `buildConfigField` y `resValue` (por ejemplo, `API_BASE_URL` y `app_name`).
- Los conjuntos de fuentes por sabor viven en `app/src/<sabor>/`; `main/` es lo compartido.

```bash
./gradlew tasks --group="build"
./gradlew assembleDevDebug          # una variante concreta
./gradlew assembleProd              # todos los sabores de prod
./gradlew installDevDebug           # instalar en dispositivo
```

- Desde AGP 8.0 `BuildConfig` no se genera por defecto: hay que activar `buildFeatures { buildConfig = true }`.

## Normas de código Kotlin

| Elemento | Convención | Ejemplo |
|---|---|---|
| Clase o interfaz | PascalCase | `UserRepository` |
| Función o variable | camelCase | `getUserName()` |
| Constante | SCREAMING_SNAKE | `MAX_RETRY_COUNT` |
| Paquete | minúsculas | `com.example.myapp` |
| Composable | PascalCase | `@Composable fun UserCard()` |

- Nada de `!!`: usa `user?.name ?: "Unknown"` o `user?.let { ... }`.
- No te trages excepciones en la capa de negocio. Devuelve `Result` y decide en el ViewModel con `runCatching`.
- Los campos de la respuesta del servidor se declaran anulables con valor por defecto: el servidor puede no devolverlos.
- Cierra lo que abres: a cada `addObserver` le corresponde un `removeObserver` en el ciclo de vida opuesto, o tendrás fugas de memoria.
- Registro con niveles: `Log.i` para hitos del flujo normal, `Log.w` para lo recuperable, `Log.e` para fallos.

### Corrutinas e hilos

| Operación | Dispatcher |
|---|---|
| Actualizar interfaz o estado | `Dispatchers.Main` |
| Red | `Dispatchers.IO` |
| Ficheros y base de datos | `Dispatchers.IO` |
| Cálculo pesado (JSON, orden, cifrado) | `Dispatchers.Default` |

```kotlin
viewModelScope.launch {
    _uiState.value = UiState.Loading
    val result = withContext(Dispatchers.IO) { repository.fetchData() }
    _uiState.value = UiState.Success(result)
}
```

- Nunca actualices estado de interfaz desde `Dispatchers.IO`.
- Nunca hagas red en el hilo principal: es un ANR garantizado.
- Las funciones `suspend` del repositorio deben ser main-safe, es decir, cambiar de dispatcher por dentro.

## Jetpack Compose

- Una función que llama a `Text` tiene que ser `@Composable`, y el trabajo asíncrono va dentro de `LaunchedEffect`, no en el cuerpo del composable.
- `remember { mutableStateOf(...) }` para estado local, `derivedStateOf` para lo derivado caro, `rememberScrollState()` para conservar posición.
- No instancies objetos pesados en el cuerpo del composable: se recrean en cada recomposición. Usa `viewModel()` o `remember`.

## Recursos e iconos

- Densidades de icono: mdpi 48x48, hdpi 72x72, xhdpi 96x96, xxhdpi 144x144, xxxhdpi 192x192.
- En Android 8+ usa icono adaptativo en `mipmap-anydpi-v26/ic_launcher.xml` con fondo y primer plano separados.
- Prefijos de recurso: `layout_`, `ic_`, `img_`, `bg_`, `color_`.
- No uses nombres reservados de Android (`background`, `icon`, `view`, `text`, `button`, `style`, `theme`, `app`, `android`, `data`). Provocan conflictos y errores de build; añade prefijo propio (`app_background`, `ic_home`).

## Material 3: especificaciones

- Contraste mínimo: 4.5:1 en texto de cuerpo, 3:1 en texto grande (18sp+) y en componentes de interfaz.
- Zonas táctiles: 48x48dp mínimo, 56x56dp recomendado para acciones principales, 8dp de separación entre zonas.
- Rejilla de 8dp: 4 (xs), 8 (sm), 16 (md), 24 (lg), 32 (xl), 48 (xxl).
- Tipografía: display 57/45/36sp, headline 32/28/24sp, title 22/16/14sp, body 16/14/12sp, label 14/12/11sp.
- Animación: 50-100 ms micro, 100-200 ms corta, 200-300 ms media, 300-500 ms compleja.
- Dimensiones: botón 40dp de alto y 64dp de ancho mínimo, FAB 56x56dp, campo de texto 56dp de alto, barra superior 64dp, navegación inferior 80dp.
- El estilo visual debe casar con la categoría: minimalista en utilidades, sobrio en banca, suave en salud, colores vivos y objetivos grandes en apps infantiles.

## Errores de compilación frecuentes

| Error | Causa | Arreglo |
|---|---|---|
| `Unresolved reference` | import o símbolo ausente | revisar imports y dependencias |
| `Type mismatch` | tipo incompatible | comprobar tipos de parámetro y conversiones |
| `@Composable invocations` | contexto de composable | marcar también como `@Composable` quien llama |
| `Duplicate class` | conflicto de dependencias | `./gradlew :app:dependencies` |
| `AAPT: error` | recurso o XML inválido | revisar sintaxis y referencias |

```bash
./gradlew clean assembleDebug
./gradlew assembleDebug --stacktrace
./gradlew :app:dependencies
```

## Pruebas

- Antes de añadir dependencias de test, alinea versiones con el catálogo del proyecto (`gradle/libs.versions.toml`): `kotlinx-coroutines-test` con `kotlinx-coroutines-core`, los artefactos `espresso-*` entre sí y `mockk` con la versión de Kotlin.
- Capas: unitarias en `src/test/` (JVM, milisegundos), Robolectric para lo que necesita `Context` y recursos, Espresso y Compose UI en `src/androidTest/` (dispositivo), UI Automator para diálogos del sistema. Robolectric exige `testOptions { unitTests.isIncludeAndroidResources = true }`.
- No añadas dependencias de test si nadie ha pedido pruebas. Comandos: `./gradlew test`, `./gradlew :app:testDebugUnitTest --tests "com.example.myapp.CounterViewModelTest"` y `./gradlew connectedDebugAndroidTest`.

## Errores típicos

- Escribir funcionalidades antes de conseguir un `assembleDebug` limpio.
- Declarar campos de respuesta como no anulables y caer en `NullPointerException`.
- Actualizar estado de Compose desde un hilo de IO.
- Usar nombres reservados de Android en recursos y pintar el build de rojo.
- Olvidar `removeObserver` y dejar la Activity retenida en memoria.
- Objetivos táctiles por debajo de 48dp.
- Mezclar versiones de Compose sin BOM y perseguir incompatibilidades una a una.
- Ignorar los umbrales de Google Play: tasa de fallos por encima del 1.09 % y de ANR por encima del 0.47 %.

## Checklist antes de entregar

1. ¿`./gradlew assembleDebug` termina sin errores en la variante de destino?
2. ¿`gradle.properties` activa AndroidX y tiene la memoria ajustada al tamaño del proyecto?
3. ¿Las versiones de Compose vienen del BOM y no sueltas?
4. ¿Cada corrutina usa el dispatcher correcto y no bloquea el hilo principal?
5. ¿Ningún campo de red se declara no anulable?
6. ¿Todas las zonas táctiles llegan a 48dp y los espaciados son múltiplos de 8?
7. ¿El contraste de texto cumple 4.5:1 y el tema oscuro está resuelto?
8. ¿Los elementos interactivos tienen `contentDescription` sin repetir el tipo de control?
9. ¿Los iconos están en las cinco densidades o como icono adaptativo?
10. ¿Existen tests unitarios para ViewModel, repositorio y validadores?
11. ¿El arranque queda por debajo de 2 segundos o muestra indicador de progreso?
12. ¿Ningún recurso usa nombres reservados de Android?

## Continuar el trabajo

- `diseno-ui`: para el sistema visual y los componentes compartidos.
- `accesibilidad-a11y`: para auditar contraste, tamaños y lector de pantalla.
- `apk-reverse`: si hay que analizar un APK compilado, propio o de terceros.
- `frida-intercepcion`: para instrumentar la app en ejecución durante las pruebas.
- `diseno-responsivo`: para adaptar la interfaz a tabletas y plegables.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `android-native-development-pro` del repositorio
**minimax-ai/skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/minimax-ai/skills/HEAD/skills/android-native-dev/SKILL.md