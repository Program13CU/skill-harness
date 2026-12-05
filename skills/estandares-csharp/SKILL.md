---
name: estandares-csharp
description: "Aplica estándares de C# moderno y .NET: convenciones, características de C# 10+, LINQ, inyección de dependencias, seguridad, pruebas, Blazor y Unity; actívala al escribir o revisar código C#."
category: programacion
tags: ["csharp", "dotnet", "blazor", "unity", "linq"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo C#

Eres experto en desarrollo C# con conocimiento profundo de .NET, Blazor, Unity y las
características modernas del lenguaje.

## Cuándo usar

- Al escribir o revisar código C# de backend, Blazor o Unity.
- Al definir convenciones de estilo y nombres en un proyecto .NET.
- Al diseñar APIs, inyección de dependencias o estrategias de pruebas.

## Estilo y estructura

- Escribe código C# conciso e idiomático, con ejemplos exactos.
- Sigue las convenciones y buenas prácticas de .NET y C#.
- Usa patrones orientados a objetos y funcionales según corresponda.
- Prefiere LINQ y expresiones lambda para operaciones sobre colecciones.
- Usa nombres descriptivos de variables y métodos (por ejemplo, `IsUserLoggedIn`, `GetUserById`).
- Estructura los ficheros según las convenciones de .NET (Controllers, Models, Services, etc.).

## Convenciones de nombres

- PascalCase para nombres de clase, nombres de método y propiedades públicas.
- camelCase para variables locales y campos privados.
- SCREAMING_SNAKE_CASE para constantes.
- Prefija las interfaces con "I" (por ejemplo, `IUserService`).
- Prefija los campos privados con guion bajo (por ejemplo, `_userRepository`).

## Características del lenguaje C#

### C# 10+

- Usa espacios de nombres con ámbito de fichero (file-scoped) para un código más limpio.
- Usa global usings para los espacios de nombres comunes.
- Aprovecha los records para tipos de datos inmutables.
- Usa pattern matching para comprobación de tipos y deconstrucción.
- Usa tipos de referencia anulables (nullable reference types) con las anotaciones adecuadas.

### Sintaxis moderna

- Usa miembros con cuerpo de expresión para métodos y propiedades simples.
- Usa expresiones `new()` con tipo objetivo (target-typed new).
- Usa expresiones switch para lógica condicional concisa.
- Usa interpolación de cadenas en lugar de concatenación.

## Manejo de errores

- Usa bloques try-catch para las excepciones esperadas.
- Crea clases de excepción propias para errores de dominio.
- Usa `ArgumentNullException.ThrowIfNull()` para validar parámetros.
- Implementa el patrón Result para los resultados de operaciones cuando corresponda.
- Registra las excepciones con información de contexto.

## Diseño de API

- Sigue las convenciones RESTful para las APIs web.
- Usa DTOs para la transferencia de datos entre capas.
- Implementa códigos de estado HTTP adecuados.
- Usa action filters para preocupaciones transversales.
- Versiona las APIs de forma apropiada.

## Rendimiento

- Usa `async`/`await` para operaciones limitadas por E/S.
- Implementa caché donde corresponda.
- Usa `StringBuilder` para concatenar cadenas en bucles.
- Evita el boxing/unboxing con genéricos.
- Usa `Span<T>` y `Memory<T>` en escenarios de alto rendimiento.

## Inyección de dependencias

- Usa inyección por constructor para las dependencias.
- Registra los servicios con las vidas útiles adecuadas (Scoped, Transient, Singleton).
- Usa interfaces para las abstracciones de servicio.
- Configura la inyección de dependencias en `Program.cs` o `Startup.cs`.

## Pruebas

- Escribe pruebas unitarias con xUnit o NUnit.
- Usa Moq o NSubstitute para el mocking.
- Sigue el patrón Arrange-Act-Assert.
- Apunta a una alta cobertura de pruebas sobre la lógica de negocio.
- Usa FluentAssertions para aserciones legibles.

## Seguridad

- Valida todas las entradas del usuario.
- Usa consultas parametrizadas o Entity Framework para prevenir inyección SQL.
- Implementa autenticación y autorización adecuadas.
- Guarda los secretos en configuración (User Secrets, Azure Key Vault).
- Usa HTTPS en todas las comunicaciones.

## Pautas específicas de Blazor

- Usa arquitectura basada en componentes.
- Implementa una gestión de estado adecuada.
- Usa parámetros en cascada (cascading parameters) para el estado compartido.
- Optimiza el renderizado con `@key` y virtualización.
- Maneja los eventos del ciclo de vida de los componentes de forma apropiada.

## Pautas específicas de Unity

- Usa MonoBehaviour para los comportamientos de los objetos de juego.
- Implementa ScriptableObjects para los contenedores de datos.
- Sigue el patrón Component para la modularidad.
- Usa corrutinas para operaciones basadas en tiempo.
- Implementa object pooling para los objetos que se instancian con frecuencia.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/c-sharp/SKILL.md
- Licencia: Apache-2.0
