---
name: ios-developer-pro
description: "Guía de desarrollo de apps nativas iOS con Swift 6 y SwiftUI: arquitectura, persistencia, red, rendimiento, privacidad, pruebas y distribución en App Store. Úsala cuando haya que 'crear una app iOS', 'migrar UIKit a SwiftUI', 'integrar Core Data o SwiftData', 'publicar en App Store' o resolver concurrencia estricta y accesibilidad en Apple."
category: desarrollo-movil
tags: ["ios", "swift", "swiftui", "xcode", "apps", "accesibilidad", "distribucion"]
---

# Desarrollo iOS profesional

Trabajo nativo sobre el ecosistema Apple: Swift 6, SwiftUI y las guías de interfaz de Apple como referencia por defecto. SwiftUI primero; UIKit cuando la plataforma lo exija.

## Cuándo usar
- Arrancar o continuar una app iOS nativa con Xcode 16.
- Migrar pantallas de UIKit a SwiftUI o mezclar ambos mundos.
- Elegir persistencia: SwiftData, Core Data, CloudKit, Keychain.
- Preparar una entrega: TestFlight, App Store Connect, revisión de Apple.
- Resolver activación de concurrencia estricta, errores tipados o rendimiento.

Si el destino es Android, usa `android-native-development-pro`. Si el problema es una API de servidor, `django-rest-api` o `seguridad-apis`.

## Base del proyecto
- Swift 6 con concurrencia estricta activada y `throws` tipados donde aporten precisión.
- Swift Package Manager para dependencias y para modularizar el código propio.
- Ciclo de vida basado en escenas y gestión explícita del estado en segundo plano.
- Configuración de compilación y esquemas separados para desarrollo, staging y producción.
- Firma automática y gestión de certificados antes de tocar la distribución.

## Arquitectura
| Patrón | Para qué |
| --- | --- |
| MVVM con SwiftUI y Combine | Pantallas con estado reactivo y lógica separada de la vista |
| Clean Architecture | Dominio estable frente a cambios de framework o de API |
| Coordinator | Navegación centralizada y testeable |
| Repository | Abstraer el origen de datos (red, caché, base local) |
| Inyección de dependencias | Swinject o contenedor propio; sustituir dobles en pruebas |
| Programación orientada a protocolos | Composición y tests sin herencia forzada |

- Organiza el proyecto en paquetes Swift por capa y por funcionalidad, no por tipo de fichero.
- Define los límites entre módulos antes de escribir pantallas: movimientos posteriores son caros.

## Interfaz: SwiftUI primero
- Estado con `@State`, `@Binding`, `@ObservedObject` y `@StateObject` según quién sea el dueño del dato.
- Combinaciones con Combine para flujos reactivos; modificadores y `ViewBuilder` propios para reutilizar estilo.
- Navegación por patrón coordinador en lugar de pantallas que se empujan unas a otras sin control.
- Previews y canvas como herramienta de trabajo diaria, no como adorno.
- Interoperabilidad con UIKit: envolver `UIViewController` y `UIView` cuando haga falta un control que SwiftUI no cubre.
- Auto Layout programático o Interface Builder en lo que quede en UIKit; `UICollectionViewDiffableDataSource` para listas y colecciones.
- Transiciones y animaciones de controlador personalizadas; tema y apariencia centralizados.
- Migra a SwiftUI por pantalla completa y con red de pruebas, no a saltos.

## Datos y red
- SwiftData en iOS 17 o superior; Core Data con `@FetchRequest` cuando ya existe el modelo.
- CloudKit para sincronización en la nube y Keychain para secretos y credenciales.
- `UserDefaults` solo para ajustes; operaciones de fichero y apps basadas en documentos aparte.
- SQLite o FMDB si el volumen o las consultas superan lo que cubre el ORM.
- `URLSession` con `async/await` como base; Combine cuando el flujo encadene varios orígenes.
- `Codable` para REST; Apollo iOS si el backend es GraphQL; WebSocket para tiempo real.
- Fijado de certificados, control de alcanzabilidad y `URLSession` en segundo plano para transferencias largas.
- Estrategia offline-first: caché local, invalidación clara y estado de red visible para el usuario.

## Rendimiento
- Instruments para memoria, CPU y animaciones antes de optimizar a ciegas.
- Cuidado con Core Animation y con las capas que fuerzan composición en cada fotograma.
- Imágenes con Kingfisher o SDWebImage: caché en disco y memoria, decodificación en segundo plano.
- Carga perezosa y paginación en listas largas; evita construir vistas que no se ven.
- Revisa retenidos y ciclos con ARC; `unowned` y `weak` donde correspondan.
- Concurrencia y GCD con criterio: trabajo pesado fuera del hilo principal y sin saltos innecesarios.
- Mide el consumo de batería de las tareas en segundo plano y de la localización.

## Privacidad, seguridad y accesibilidad
- Keychain para datos sensibles y autenticación biométrica con Face ID o Touch ID y su plan B por contraseña.
- App Transport Security configurado, sin excepciones abiertas; fijado de certificados donde el riesgo lo justifique.
- App Tracking Transparency integrado y etiquetas de privacidad coherentes con lo que la app recoge de verdad.
- VoiceOver, Dynamic Type, alto contraste y reducción de movimiento desde el diseño, no al final.
- Marcado semántico y rasgos de accesibilidad; navegación con teclado externo y compatibilidad con Voice Control y Switch Control.

## Pruebas y entrega
- XCTest para unidades e integración; XCUITest para la interfaz; TDD donde el dominio lo permita.
- Mocks y dobles mediante inyección de dependencias; pruebas de instantáneas para evitar regresiones visuales.
- Pruebas de rendimiento y comparación entre versiones antes de dar por buena una optimización.
- Xcode Cloud, GitHub Actions o Bitrise para integración y entrega continuas.
- Fastlane para firmar, archivar y distribuir sin pasos manuales frágiles.
- TestFlight para beta interna y externa; informes de fallos con Crashlytics o Sentry.
- Revisa las guías de revisión de App Store antes de enviar y automatiza metadatos y capturas.

## Errores típicos
- Elegir UIKit para todo un proyecto nuevo por costumbre.
- Activar concurrencia estricta en un proyecto maduro sin plan de migración.
- Guardar tokens o contraseñas en `UserDefaults`.
- Cargar imágenes en el hilo principal dentro de una lista.
- Duplicar el estado entre vista y modelo y desincronizarlos.
- Envolver UIKit en SwiftUI sin gestionar el ciclo de vida del controlador.
- Dejar la accesibilidad y el Dynamic Type para la última semana.
- Subir a App Store sin revisar las etiquetas de privacidad.
- Confiar en `latest` o versiones sin fijar en las dependencias.
- Probar solo en el simulador y no en dispositivos reales.

## Checklist antes de entregar
1. ¿El proyecto compila sin avisos relevantes en Xcode 16?
2. ¿La concurrencia estricta está activada en el código nuevo?
3. ¿La arquitectura separa dominio, datos y presentación?
4. ¿La persistencia elegida encaja con el volumen y la sincronización previstos?
5. ¿Toda credencial va a Keychain y no a `UserDefaults`?
6. ¿Las pantallas principales pasan VoiceOver y Dynamic Type?
7. ¿Hay pruebas de unidad e interfaz para los flujos críticos?
8. ¿Se perfiló memoria y rendimiento con Instruments?
9. ¿La firma y la configuración de compilación están automatizadas?
10. ¿TestFlight validó la versión antes del envío?
11. ¿Los metadatos y las etiquetas de privacidad coinciden con el comportamiento real?
12. ¿Se probó en dispositivo físico con la versión mínima soportada?

## Continuar el trabajo
- `android-native-development-pro`: si la app también debe existir en Android.
- `mobile-testing-frameworks`: para ampliar la estrategia de pruebas móviles.
- `seguridad-apis`: cuando la app consume una API que hay que endurecer.
- `firebase-basics`: si el backend es Firebase y no servicios propios.
- `diseno-ui`: para fijar la dirección visual antes de implementarla en SwiftUI.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `ios-developer-pro-4` del repositorio
**sickn33/agentic-awesome-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sickn33/agentic-awesome-skills/HEAD/plugins/agentic-awesome-skills/skills/ios-developer/SKILL.md
