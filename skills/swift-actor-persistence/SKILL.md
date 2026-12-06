---
name: swift-actor-persistence
description: "Persistencia segura en Swift con el modelo de actores: repositorio actor genérico sobre Codable e Identifiable que combina caché en memoria con escritura atómica en fichero, con API mínima de operaciones de dominio y consumo desde un ViewModel @Observable. Úsala cuando haya que 'guardar datos en Swift', 'quitar data races', 'sustituir NSLock o DispatchQueue', 'montar una capa offline-first' o diseñar una caché local en iOS o macOS."
category: desarrollo-movil
tags: ["swift", "actores", "concurrencia", "persistencia", "ios", "offline-first", "data-races", "arquitectura"]
---

# Persistencia segura con actores en Swift

Un actor serializa el acceso a su propio estado y el compilador lo verifica, así que la capa de persistencia deja de necesitar locks manuales. El patrón que funciona: caché en memoria, volcado a disco con escritura atómica y carga síncrona en el `init`.

## Cuándo usar
- Capa de persistencia nueva en Swift 5.5 o superior.
- Estado mutable compartido al que acceden a la vez varias partes de la app.
- Quieres eliminar sincronización manual con `NSLock` o `DispatchQueue`.
- App offline-first con almacenamiento local y sincronización posterior.
- Migrar una capa antigua basada en colas a concurrencia moderna.

Si lo que hay que decidir es entre SwiftData, Core Data o CloudKit, empieza por `ios-developer-pro`. Esta skill entra cuando la persistencia concreta debe ser segura frente a carreras de datos.

## El actor como repositorio

```swift
public actor LocalRepository<T: Codable & Identifiable> where T.ID == String {
    private var cache: [String: T] = [:]
    private let fileURL: URL

    public init(directory: URL = .documentsDirectory, filename: String = "data.json") {
        self.fileURL = directory.appendingPathComponent(filename)
        // Carga sincrona en init: la isolation del actor aun no esta activa
        self.cache = Self.loadSynchronously(from: fileURL)
    }

    public func save(_ item: T) throws {
        cache[item.id] = item
        try persistToFile()
    }

    public func delete(_ id: String) throws {
        cache[id] = nil
        try persistToFile()
    }

    public func find(by id: String) -> T? {
        cache[id]
    }

    public func loadAll() -> [T] {
        Array(cache.values)
    }

    private func persistToFile() throws {
        let data = try JSONEncoder().encode(Array(cache.values))
        try data.write(to: fileURL, options: .atomic)
    }

    private static func loadSynchronously(from url: URL) -> [String: T] {
        guard let data = try? Data(contentsOf: url),
              let items = try? JSONDecoder().decode([T].self, from: data) else {
            return [:]
        }
        return Dictionary(uniqueKeysWithValues: items.map { ($0.id, $0) })
    }
}
```

El diccionario indexado por `id` da lecturas O(1) y el genérico sirve para cualquier modelo que sea `Codable` e `Identifiable`.

## API y uso

Toda llamada a un método del actor es asíncrona por isolation, aunque dentro del cuerpo el acceso sea síncrono:

```swift
let repository = LocalRepository<Question>()

// Lectura: O(1) desde la cache en memoria
let question = await repository.find(by: "q-001")
let allQuestions = await repository.loadAll()

// Escritura: actualiza cache y persiste de forma atomica
try await repository.save(newQuestion)
try await repository.delete("q-001")
```

## Integración con un ViewModel observable

```swift
@Observable
final class QuestionListViewModel {
    private(set) var questions: [Question] = []
    private let repository: LocalRepository<Question>

    init(repository: LocalRepository<Question> = LocalRepository()) {
        self.repository = repository
    }

    func load() async {
        questions = await repository.loadAll()
    }

    func add(_ question: Question) async throws {
        try await repository.save(question)
        questions = await repository.loadAll()
    }
}
```

El ViewModel queda en el hilo principal y delega todo el acceso al estado compartido en el actor.

## Decisiones de diseño

| Decisión | Motivo |
|---|---|
| Actor y no clase con lock | Seguridad de hilos verificada por el compilador, sin sincronización manual |
| Caché en memoria más fichero | Lecturas rápidas desde caché y escrituras durables a disco |
| Carga síncrona en `init` | Evita la complejidad de un inicializador asíncrono |
| Diccionario indexado por ID | Búsquedas O(1) por identificador |
| Genérico sobre `Codable & Identifiable` | Reutilizable con cualquier modelo |
| Escritura con `.atomic` | Evita ficheros a medias si la app se cierra a mitad |

## Reglas en las fronteras del actor

- Todo dato que cruce la frontera del actor debe ser `Sendable`.
- Mantén la API pública al mínimo: expón operaciones de dominio, no detalles de persistencia.
- Escribe siempre con `.atomic` para no corromper el fichero ante un cierre inesperado.
- Carga de forma síncrona en `init`: un `init` asíncrono añade complejidad y aporta poco con ficheros locales.
- Combina el repositorio con `@Observable` para que la interfaz reaccione a los cambios.

## Migrar desde locks y colas

- Sustituye `DispatchQueue` y `NSLock` por actores en el código nuevo de concurrencia: el compilador asume la parte que antes se olvidaba.
- No expongas el diccionario interno de la caché a quien llama: cualquier acceso externo debe pasar por un método del actor.
- No uses `nonisolated` para saltarte la isolation; anula el motivo por el que existe el actor.
- Recuerda el `await` en cada llamada: el código que consume el repositorio tiene que vivir en un contexto asíncrono.
- Si el actor crece con demasiadas responsabilidades, divídelo por área de dominio antes de añadir más métodos.

## Errores típicos
- Usar `DispatchQueue` o `NSLock` en código nuevo en lugar de actores.
- Devolver la referencia interna de la caché y romper la isolation por la puerta de atrás.
- Hacer el `init` asíncrono cuando basta con cargar el fichero de forma síncrona.
- Olvidar el `await` al llamar a un método del actor y perder el contexto asíncrono.
- Marcar métodos como `nonisolated` para esquivar la serialización.
- Escribir sin `.atomic` y dejar un JSON truncado si la app muere a mitad.
- Permitir una `fileURL` configurable sin validar la ruta de destino.
- Cruzar la frontera con un tipo que no es `Sendable`.
- Guardar en el actor lógica de presentación que pertenece al ViewModel.

## Checklist antes de entregar
1. ¿El tipo almacenado cumple `Codable` e `Identifiable` con `ID == String`?
2. ¿Todas las escrituras usan `options: .atomic`?
3. ¿La carga inicial ocurre en `init` y no en un método asíncrono aparte?
4. ¿La API pública solo expone operaciones de dominio?
5. ¿Todos los tipos que cruzan la frontera son `Sendable`?
6. ¿Hay un solo actor dueño del estado compartido, sin cachés paralelas?
7. ¿Los errores de persistencia se propagan con `throws` y no se silencian?
8. ¿El ViewModel que lo consume está marcado con `@Observable` y actualiza la interfaz tras escribir?
9. ¿Se probó el caso de fichero inexistente y el de JSON corrupto?
10. ¿Queda algún `NSLock` o `DispatchQueue` del código nuevo que se pueda retirar?

## Continuar el trabajo
- `ios-developer-pro`: para la app completa, la elección de persistencia y la entrega.
- `mobile-testing-frameworks`: para probar la capa de datos y los flujos de la app.
- `firebase-basics`: si el respaldo remoto acaba siendo Firebase.
- `accesibilidad-a11y`: cuando la interfaz que consume estos datos debe cumplir requisitos de acceso.
- `android-native-development-pro`: si el mismo repositorio se replica en Android.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `swift-actor-persistence-1783631420984` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/swift-actor-persistence/SKILL.md
