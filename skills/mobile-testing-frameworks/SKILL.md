---
name: mobile-testing-frameworks
description: "Diseña e implementa la estrategia de pruebas de una app móvil: Detox y Maestro para end-to-end, XCUITest y Espresso para pruebas nativas, Appium y granjas de dispositivos para matriz cruzada, con puertas de cobertura, tolerancia a pruebas inestables y verificación de accesibilidad. Actívala con 'montar los tests de la app', 'pruebas end-to-end en iOS y Android', 'Detox', 'Maestro', 'XCUITest', 'Espresso' o 'cómo evito tests inestables en el pipeline'."
category: desarrollo-movil
tags: ["movil", "testing", "detox", "maestro", "appium", "espresso", "xcuitest", "ci"]
---

# Frameworks de pruebas móviles

## Cuándo usar

- Hay que montar la suite de pruebas de una app React Native, iOS o Android.
- Frases típicas: «montar los tests de la app», «pruebas end-to-end en iOS y Android», «Detox», «Maestro», «XCUITest», «Espresso», «cómo evito tests inestables en el pipeline».
- Se quiere cubrir el camino crítico del usuario y no solo unidades.
- Hay que integrar la ejecución en integración continua o en una granja de dispositivos.
- Si el trabajo es diseñar pantallas, usa **diseno-ui**; si es revisar la seguridad de la app, **apk-reverse** o **seguridad-estandares**.

## Elegir el framework

| Framework | Plataforma | Tipo | Cuándo |
|---|---|---|---|
| Detox | iOS y Android | End-to-end, caja gris | App React Native; sincroniza con la red y el runloop |
| Maestro | iOS y Android | End-to-end por YAML | Flujos legibles, humo rápido, sin código de test |
| XCUITest | iOS | Nativo Apple | App Swift/ObjC, control total del sistema |
| Espresso | Android | Nativo Google | App Kotlin/Java, incluida Compose |
| Appium | Ambas | End-to-end genérico | Matriz cruzada y apps híbridas o de terceros |
| Granjas | Ambas | Ejecución | Muchos dispositivos reales sin mantenerlos |

Empieza por el camino crítico: alta, inicio de sesión, compra, ajustes. Una prueba end-to-end del flujo de pago vale más que cuarenta pruebas de pantallas sueltas.

## Detox (React Native)

Configuración en `.detoxrc.js`, con cuatro variantes: `ios.debug`, `ios.release`, `android.debug`, `android.release`.

```javascript
module.exports = {
  testRunner: {
    args: { $0: 'jest', config: 'e2e/jest.config.js' },
    jest: { setupTimeout: 120000 },
  },
  apps: {
    'ios.debug': {
      type: 'ios.app',
      binaryPath: 'ios/build/Build/Products/Debug-iphonesimulator/MyApp.app',
      build: 'xcodebuild -workspace ios/MyApp.xcworkspace -scheme MyApp -configuration Debug -sdk iphonesimulator -derivedDataPath ios/build',
    },
    'android.debug': {
      type: 'android.apk',
      binaryPath: 'android/app/build/outputs/apk/debug/app-debug.apk',
      build: 'cd android && ./gradlew assembleDebug assembleAndroidTest -DtestBuildType=debug',
      reversePorts: [8081],
    },
  },
  devices: {
    simulator: { type: 'ios.simulator', device: { type: 'iPhone 15 Pro' } },
    emulator: { type: 'android.emulator', device: { avdName: 'Pixel_7_API_34' } },
  },
  configurations: {
    'ios.sim.debug': { device: 'simulator', app: 'ios.debug' },
    'android.emu.debug': { device: 'emulator', app: 'android.debug' },
  },
};
```

- `device.launchApp({ newInstance: true, permissions: { notifications: 'YES' } })` para arrancar con estado limpio y permisos concedidos.
- `device.reloadReactNative()` entre pruebas si el estado de React Native se filtra.
- `waitFor(element(by.id('home-screen'))).toBeVisible().withTimeout(5000)` en lugar de esperas fijas.
- `scrollTo('bottom')` sobre el contenedor de lista, no sobre los elementos.
- Mocks de módulos nativos, permisos, red y regresión visual: configúralos antes de multiplicar los flujos.
- Cada elemento que vayas a tocar necesita `testID`; sin identificador estable la suite se rompe con cada refactor.

## Maestro (flujos YAML)

```yaml
appId: com.example.myapp
---
- launchApp:
    clearState: true
- assertVisible: "Welcome"
- tapOn: "Email"
- inputText: "test@example.com"
- tapOn: "Password"
- inputText: "password123"
- tapOn: "Sign In"
- assertVisible: "Home"
- takeScreenshot: "home_after_login"
```

- `clearState: true` solo en el primer arranque del flujo; después encadena reinicios sin borrar.
- `assertVisible` sobre texto visible es frágil con traducciones: usa identificadores cuando el texto cambie de idioma.
- `takeScreenshot` en los puntos de fallo esperados deja evidencia adjunta al informe.

## Nativo: XCUITest y Espresso

| Aspecto | XCUITest | Espresso |
|---|---|---|
| Arranque | `XCUIApplication()`, `launchArguments`, `launch()` | `ActivityScenarioRule` o `createAndroidComposeRule` |
| Elementos | `app.textFields["email-input"]` | `onNodeWithTag("email-input")` |
| Acción | `.tap()`, `.typeText("...")` | `.performTextInput("...")`, `.performClick()` |
| Espera | `waitForExistence(timeout: 5)` | `waitUntil(5000) { ... }`, `IdlingResources` |
| Aserción | `XCTAssertTrue(...)` | `.assertIsDisplayed()` |

- Cierra `continueAfterFailure = false` en Swift o acumularás fallos en cascada.
- Con Hilt, `HiltAndroidRule` va antes del `ComposeTestRule` (`@get:Rule(order = 0)` y `order = 1`).
- En Compose, un tag por nodo probado; `hasTestTag` para desplazamientos largos.
- Espresso no adivina las tareas asíncronas: registra `IdlingResource` o la prueba se adelanta a la pantalla.

## Appium y granjas de dispositivos

- Appium: sesiones por capacidades (`platformName`, `appium:deviceName`, `appium:app`) y una sesión por plataforma; no mezcles ambas en el mismo driver.
- Firebase Test Lab:

```bash
gcloud firebase test android run \
  --type instrumentation \
  --app app/build/outputs/apk/debug/app-debug.apk \
  --test app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk \
  --device model=Pixel6,version=33 \
  --device model=Pixel7,version=34 \
  --timeout 15m
```

- Alternativas equivalentes: AWS Device Farm y BrowserStack. Comprueba el catálogo real de dispositivos antes de prometer una matriz.
- Ejecuta la matriz completa en la rama principal y una muestra corta en cada pull request: el coste por minuto de dispositivo se dispara.

## Puertas de calidad

| Métrica | Umbral | Medida |
|---|---|---|
| Cobertura unitaria | > 80 % | informe del runner |
| Cobertura de integración | > 60 % | informe del runner |
| Camino crítico end-to-end | 100 % | lista de flujos obligatorios |
| Pruebas inestables | < 2 % | reejecuciones sobre el total |
| Duración de la suite | < 15 min | tiempo de pared en CI |
| Accesibilidad | VoiceOver y TalkBack | revisión manual por release |
| Contraste y tamaño táctil | conforme | auditoría de contraste y áreas táctiles |

## Errores típicos

- Esperas fijas (`sleep`) en lugar de esperar por condición: la suite se vuelve lenta y frágil a la vez.
- Testear por texto visible cuando la app se traduce: usa `testID` o accesibilidad.
- Detox sin `testID` en los elementos: cualquier refactor de estilos rompe decenas de flujos.
- Arrancar la app con estado sucio entre pruebas y culpar al framework.
- Ejecutar la matriz completa de dispositivos en cada commit: minutos de granja sin valor añadido.
- Pruebas inestables ignoradas en lugar de cuarentenadas y arregladas: el equipo deja de mirar el rojo.
- Espresso sin `IdlingResource` en llamadas asíncronas: aserciones que pasan o fallan al azar.
- XCUITest con `continueAfterFailure` activo: un fallo inicial arrastra el informe entero.
- Cobertura end-to-end de pantallas sueltas y ninguna del flujo de compra o alta.

## Checklist antes de entregar

1. ¿Están escritos y verdes los flujos del camino crítico, no solo pantallas aisladas?
2. ¿Cada elemento interactuado tiene identificador estable (`testID`, accessibility id, tag)?
3. ¿Todas las esperas son por condición, con timeout explícito?
4. ¿La app arranca con estado limpio y permisos controlados en cada prueba?
5. ¿Detox compila debug y release para ambas plataformas?
6. ¿Maestro cubre un humo rápido que corre en cada pull request?
7. ¿Espresso registra `IdlingResource` donde hay asincronía?
8. ¿XCUITest corta en el primer fallo y espera con `waitForExistence`?
9. ¿La matriz de dispositivos está definida y su coste asumido?
10. ¿Los umbrales de cobertura, inestabilidad y duración están en el pipeline y fallan la build?
11. ¿Se verificó VoiceOver o TalkBack en el último release?
12. ¿Los artefactos de fallo (capturas, vídeo, informe) se guardan y se enlazan?

## Continuar el trabajo

- **accesibilidad-a11y** para auditar etiquetas, contraste y navegación asistida.
- **estandares-typescript** para la calidad del código de test de Detox y Jest.
- **devsecops** para encajar las pruebas en el pipeline y sus secretos.
- **auditoria-de-codigo** para revisar la mantenibilidad de la suite.
- **seguridad-estandares** si hay que probar almacenamiento local, red y autenticación.
- **diseno-ui** cuando los fallos vienen de la propia interfaz y no de la prueba.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `mobile-testing-frameworks` del repositorio
**a5c-ai/babysitter** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/a5c-ai/babysitter/HEAD/library/specializations/mobile-development/skills/mobile-testing/SKILL.md