---
name: android-clean-architecture
description: "Estructura proyectos Android y Kotlin Multiplatform con Clean Architecture: fronteras de módulos, reglas de dependencia, UseCases, repositorios, DataSources, inyección con Koin o Hilt y capa de datos con Room, SQLDelight y Ktor. Úsala cuando haya que 'repartir esto en capas', 'decidir qué va en domain', 'montar módulos en KMP' o resolver dependencias circulares entre módulos."
category: desarrollo-movil
tags: ["android", "kotlin", "arquitectura", "kmp", "room", "hilt", "koin", "modulos"]
---

# Clean Architecture en Android y KMP

Patrones de arquitectura limpia para proyectos Android y Kotlin Multiplatform: fronteras de módulos, inversión de dependencias, UseCase y Repository, y capa de datos con Room, SQLDelight y Ktor.

## Cuándo usar
- Repartir un proyecto Android o KMP en módulos y capas.
- Implementar UseCases, repositorios o DataSources y no saber dónde ponerlos.
- Diseñar el flujo de datos entre dominio, datos y presentación.
- Montar inyección de dependencias con Koin (KMP) o Hilt (solo Android).
- Integrar Room, SQLDelight o Ktor dentro de una arquitectura por capas.
- Resolver un módulo que creció de más y ya depende de todo.

Si el encargo es pantalla y componentes Compose, no es esta skill. Si es compilación, versiones de Gradle o CI, tampoco.

## Estructura de módulos
```
project/
├── app/                  # punto de entrada Android, wiring de DI, Application
├── core/                 # utilidades compartidas, clases base, tipos de error
├── domain/               # UseCases, modelos de dominio, interfaces (Kotlin puro)
├── data/                 # implementaciones de repositorio, DataSources, BD, red
├── presentation/         # pantallas, ViewModels, modelos de UI, navegación
├── design-system/        # componentes Compose reutilizables, tema, tipografía
└── feature/              # módulos por funcionalidad (auth/, settings/, profile/)
```

- `domain` alberga reglas de negocio y contratos; no conoce Android ni infraestructura.
- `data` implementa esos contratos y traduce entre modelos externos y de dominio.
- `presentation` consume UseCases y expone estado de UI; no habla con la base de datos.

## Reglas de dependencia
```
app → presentation, domain, data, core
presentation → domain, design-system, core
data → domain, core
domain → core (o ninguna dependencia)
core → (nada)
```

**Crítico**: `domain` no debe depender nunca de `data`, de `presentation` ni de ningún framework. Contiene Kotlin puro.
- Si `data` necesita algo de `presentation`, el diseño está invertido: sube el contrato a `domain`.
- Si dos módulos se necesitan mutuamente, extrae lo común a `core` o invierte una dependencia con una interfaz.
- Un módulo `feature` puede depender de `domain` y del módulo de diseño, nunca de otro `feature`.

## Capa de dominio
Un UseCase por operación de negocio, con `operator fun invoke` para llamadas limpias:

```kotlin
class GetItemsByCategoryUseCase(private val repository: ItemRepository) {
    suspend operator fun invoke(category: String): Result<List<Item>> =
        repository.getItemsByCategory(category)
}
class ObserveUserProgressUseCase(private val repository: UserRepository) {
    operator fun invoke(userId: String): Flow<UserProgress> = repository.observeProgress(userId)
}
data class Item(val id: String, val title: String, val description: String,
                val tags: List<String>, val status: Status, val category: String)
interface ItemRepository {
    suspend fun getItemsByCategory(category: String): Result<List<Item>>
    suspend fun saveItem(item: Item): Result<Unit>
    fun observeItems(): Flow<List<Item>>
}
```

Los modelos de dominio son data classes Kotlin sin anotaciones de framework, y las interfaces de repositorio se declaran aquí y se implementan en `data`.

## Capa de datos
El repositorio coordina fuente local y remota y mapea en la frontera:

```kotlin
class ItemRepositoryImpl(
    private val localDataSource: ItemLocalDataSource,
    private val remoteDataSource: ItemRemoteDataSource
) : ItemRepository {
    override suspend fun getItemsByCategory(category: String): Result<List<Item>> =
        runCatching {
            val remote = remoteDataSource.fetchItems(category)
            localDataSource.insertItems(remote.map { it.toEntity() })
            localDataSource.getItemsByCategory(category).map { it.toDomain() }
        }

    override fun observeItems(): Flow<List<Item>> =
        localDataSource.observeAll().map { entities -> entities.map { it.toDomain() } }
}
```

- Los mappers son funciones de extensión junto a los modelos de datos: `ItemEntity.toDomain()` deshace el formato de almacenamiento (`tags.split("|")`) y `ItemDto.toEntity()` lo aplica (`tags.joinToString("|")`).
- Android con Room: `@Entity(tableName = "items")` sobre `ItemEntity`, un `@Dao` con `@Query`, `@Upsert` y `observeAll(): Flow<List<ItemEntity>>`, y `@PrimaryKey` sobre el id de texto.
- KMP con SQLDelight: un archivo `.sq` con `CREATE TABLE`, la consulta `getByCategory` con `?`, `INSERT OR REPLACE` para el upsert y `SELECT *` para el flujo.
- KMP con Ktor: un `ItemRemoteDataSource(client: HttpClient)` que llama `client.get("api/items") { parameter("category", category) }.body()`, con `ContentNegotiation` y `json(Json { ignoreUnknownKeys = true })` en el cliente.

## Inyección de dependencias
Koin, apto para KMP:

```kotlin
val domainModule = module {
    factory { GetItemsByCategoryUseCase(get()) }
    factory { ObserveUserProgressUseCase(get()) }
}
val dataModule = module {
    single<ItemRepository> { ItemRepositoryImpl(get(), get()) }
    single { ItemLocalDataSource(get()) }
    single { ItemRemoteDataSource(get()) }
}
```

Hilt, solo Android, permite además `viewModelOf(::ItemListViewModel)` y `@HiltViewModel` con constructor `@Inject`.

## Manejo de errores
Usa `Result<T>` o un tipo sellado propio para propagar fallos sin perder el tipo:

```kotlin
sealed interface AppError {
    data class Network(val message: String) : AppError
    data class Database(val message: String) : AppError
    data object Unauthorized : AppError
}

viewModelScope.launch {
    when (val result = getItems(category)) {
        is Try.Success -> _state.update { it.copy(items = result.value, isLoading = false) }
        is Try.Failure -> _state.update { it.copy(error = result.error.toMessage(), isLoading = false) }
    }
}
```

- Traduce el error en el borde de la capa de datos; la UI no debería leer códigos HTTP.
- Un fallo de red con caché disponible devuelve datos locales y marca el estado como obsoleto.

## Plugins de convención (Gradle)
En KMP, un plugin en `build-logic/src/main/kotlin/kmp-library.gradle.kts` aplica `org.jetbrains.kotlin.multiplatform`, declara `androidTarget()`, los targets de iOS y los source sets. Cada módulo se limita a `plugins { id("kmp-library") }`.

## Anti-patrones
- Importar clases del framework Android en `domain`: rompe la pureza y bloquea el test.
- Exponer entidades de base de datos o DTOs a la UI: mapea siempre a modelos de dominio.
- Meter lógica de negocio en el ViewModel: extráela a un UseCase.
- Usar `GlobalScope` o corrutinas sin estructura: usa `viewModelScope` o concurrencia estructurada.
- Dependencias circulares entre módulos: si A depende de B, B no puede depender de A.

## Errores típicos
- Crear un UseCase por cada método del repositorio y dejar `domain` como pasamanos.
- Devolver `Flow` desde un UseCase de escritura, donde basta un `suspend`.
- Modelos de dominio con anotaciones de Room o de serialización.
- Repositorio que devuelve la entidad y deja el mapeo a la UI.
- Módulo `data` importando `presentation` para reutilizar un modelo de pantalla.
- Inyectar el `HttpClient` con `Logging` en nivel BODY en producción.
- Olvidar `ignoreUnknownKeys` y romper la app cuando el backend añade un campo.
- `GlobalScope.launch` en un ViewModel que sobrevive a la pantalla.

## Checklist antes de entregar
1. ¿`domain` compila sin ningún artefacto de Android ni de infraestructura?
2. ¿El grafo de dependencias entre módulos respeta las reglas y no tiene ciclos?
3. ¿Cada UseCase corresponde a una operación de negocio y no a un método del repositorio?
4. ¿Los modelos de dominio son data classes puras, sin anotaciones de framework?
5. ¿Las interfaces de repositorio viven en `domain` y las implementaciones en `data`?
6. ¿Existen mappers explícitos entre DTO, entidad y modelo de dominio?
7. ¿Los errores se traducen una sola vez y llegan a la UI como estado tipado?
8. ¿Las corrutinas usan `viewModelScope` o un scope estructurado equivalente?
9. ¿La configuración de Gradle está centralizada en plugins de convención?

## Continuar el trabajo
- **android-native-development-pro**
- **auditoria-de-codigo**
- **seguridad-estandares**
- **devsecops**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `android-clean-architecture-1783628257328` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/android-clean-architecture/SKILL.md