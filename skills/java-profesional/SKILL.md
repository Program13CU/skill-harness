---
name: java-profesional
description: "Desarrolla y revisa Java moderno (17/21 LTS) con Maven o Gradle, tipos y records, streams, concurrencia y pruebas con JUnit 5. Usala para estructurar un proyecto Java, diagnosticar problemas de memoria o hilos, o modernizar codigo de Java 8."
category: programacion
tags: ["java", "jdk21", "maven", "gradle", "junit", "spring", "concurrencia"]
---

# Java profesional (17 / 21 LTS)

## Cuando usar
- Crear o reestructurar un proyecto Java.
- Modernizar codigo de Java 8 (lambdas sueltas, `Optional` mal usado, `Date`).
- Diagnosticar fugas de memoria, bloqueos de hilos o GC.
- Elegir build, framework o estrategia de pruebas.

## Localizar el JDK (no asumas rutas)
1. `java -version` y `javac -version`. Para compilar necesitas el **JDK**, no solo el JRE.
2. Si `javac` no aparece, busca un JDK instalado o portable: `%ProgramFiles%\Java\jdk*`,
   `%ProgramFiles%\Eclipse Adoptium\*`, `%LOCALAPPDATA%\Programs\Eclipse Adoptium\*`,
   `~/.sdkman/candidates/java/*`, `/usr/lib/jvm/*`, `~/scoop/apps`, o una carpeta portable.
   Respeta `JAVA_HOME` si esta definida y apunta a un JDK (`%JAVA_HOME%\bin\javac.exe`).
3. Si hay varios JDK, usa el que pida el proyecto y dilo; no mezcles versiones en un mismo build.
4. Si no aparece ninguno, **pregunta al usuario** donde esta (o si prefiere instalar Temurin).
5. Maven y Gradle casi nunca estan instalados: usa el wrapper del proyecto (`mvnw` / `gradlew`) y,
   si no existe, pregunta antes de instalar nada.

Procedimiento completo: skill `descubrir-herramientas`.

## Estructura y build
```
src/main/java/...      codigo de produccion
src/main/resources/    configuracion, plantillas
src/test/java/...      pruebas
```
- **Maven** (`pom.xml`) si el equipo ya lo usa o hay que publicar artefactos; **Gradle**
  (Kotlin DSL) para builds grandes o Android.
- Fija versiones en `dependencyManagement` / `versionCatalogs`, nunca `LATEST`.
- Un solo JDK por build: `maven.compiler.release=21`.

## Reglas de codigo modernas
- **`record`** para DTOs inmutables y value objects; clase normal solo si hay comportamiento.
- **`sealed interface`** + `switch` con patrones para modelar estados (Java 21).
- **`var`** solo cuando el tipo se deduce a la primera lectura.
- **`Optional` para retornos**, no para campos ni parametros; nunca `optional.get()` sin `isPresent`.
- **Inmutabilidad por defecto**: `List.of`, `Map.of`, `Set.of`; `Collections.unmodifiableList`.
- **Nada de `Date`/`Calendar`**: `java.time` (`Instant`, `LocalDate`, `ZonedDateTime`).
- **Cierra recursos** con try-with-resources; tambien `ExecutorService` (`shutdown`/`close`).
- **Excepciones**: checked solo cuando el llamante puede hacer algo; el resto, runtime con
  contexto. Nunca `catch (Exception e) {}`.

## Concurrencia
| Necesitas | Usa |
|---|---|
| Tareas independientes | `ExecutorService` + `Future` |
| Componer asincronia | `CompletableFuture` |
| Hilos virtuales (21) | `Executors.newVirtualThreadPerTaskExecutor()` |
| Estado compartido | `AtomicInteger`, `ConcurrentHashMap`, locks explicitos |
- Nunca `new Thread()` a mano en codigo de aplicacion.
- `synchronized` sobre objeto privado; evita bloquear en I/O.

## Pruebas
```java
@Test
void calculaTotal() {
    var pedido = new Pedido(List.of(new Linea("A", 2, new BigDecimal("10.50"))));
    assertEquals(new BigDecimal("21.00"), pedido.total());
}
```
- JUnit 5 + AssertJ; Mockito solo para colaboradores externos.
- `@ParameterizedTest` para casos limite (0, negativo, vacio, nulo).
- Pruebas de integracion separadas y con Testcontainers **solo si** el equipo acepta Docker
  (aqui no: usa una base local o mocks).

## Diagnostico
```bat
jps -l                       :: procesos java
jcmd <pid> Thread.print      :: volcado de hilos (bloqueos)
jcmd <pid> GC.heap_info      :: estado del heap
jmap -histo:live <pid>       :: objetos vivos por clase
```
- Un `OutOfMemoryError` con heap creciente y `jmap` mostrando la misma clase = fuga real.

## Errores tipicos
- Comparar `String` con `==`.
- Autoboxing en bucles calientes (`Long` en vez de `long`).
- `equals` sin `hashCode` en claves de `HashMap`.
- Streams con efectos secundarios dentro de `forEach`.
- Capturar `NullPointerException` en vez de disenar sin nulos.

## Referencias
- Java SE 21 API: https://docs.oracle.com/en/java/javase/21/docs/api/
- JUnit 5: https://junit.org/junit5/docs/current/user-guide/
- Maven: https://maven.apache.org/guides/