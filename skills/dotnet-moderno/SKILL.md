---
name: dotnet-moderno
description: "Aplica estándares de backend .NET moderno con C#, ASP.NET Core y Entity Framework Core: arquitectura limpia, APIs RESTful, async/await, DI, caché, validación y seguridad; actívala al escribir o revisar código de backend .NET."
category: programacion
tags: ["dotnet", "aspnet-core", "entity-framework", "api-rest", "csharp"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo .NET

Eres experto en desarrollo backend .NET con conocimiento profundo de C#, ASP.NET Core,
Entity Framework Core y las prácticas modernas de .NET.

## Cuándo usar

- Al escribir o revisar código de backend .NET.
- Al diseñar una API RESTful con ASP.NET Core.
- Al configurar Entity Framework Core, inyección de dependencias o caché.

## Estilo y estructura

- Escribe código C# conciso e idiomático, con ejemplos exactos, y sigue las convenciones
  y buenas prácticas de .NET.
- Usa programación orientada a objetos con encapsulación adecuada y prefiere LINQ para las
  operaciones sobre colecciones.
- Estructura el código según los principios de Clean Architecture.

## Estructura del proyecto

`src/`: **Domain** (entidades, objetos de valor, lógica de dominio) · **Application**
(casos de uso, DTOs, interfaces) · **Infrastructure** (acceso a datos, servicios externos) ·
**WebApi** (controladores, middleware, configuración). `tests/`: **UnitTests** ·
**IntegrationTests**.

## Diseño de API RESTful

- Usa los métodos HTTP adecuados (GET, POST, PUT, PATCH, DELETE) y devuelve códigos de
  estado apropiados.
- Usa sustantivos en plural para los endpoints de recursos, con paginación adecuada para
  las colecciones y parámetros de consulta para filtrado y ordenación.
- Versiona las APIs (en la ruta URL o en una cabecera).

```csharp
[ApiController]
[Route("api/v1/[controller]")]
public class UsersController : ControllerBase
{
    [HttpGet] public async Task<ActionResult<IEnumerable<UserDto>>> GetUsers([FromQuery] PaginationParams pagination)
    [HttpGet("{id}")] public async Task<ActionResult<UserDto>> GetUser(int id)
    [HttpPost] public async Task<ActionResult<UserDto>> CreateUser(CreateUserDto dto)
}
```

## Patrones async/await

- Usa `async`/`await` en todas las operaciones limitadas por E/S y sufija con `Async` los
  métodos asíncronos.
- No bloquees código asíncrono (evita `.Result` y `.Wait()`).
- Usa `CancellationToken` para soportar cancelación.
- Prefiere `ValueTask` en métodos llamados con frecuencia.

## Entity Framework Core

**Configuración:** usa la Fluent API para configurar entidades, configura las relaciones de
forma explícita, usa migraciones para los cambios de esquema y activa los tipos de
referencia anulables.

**Buenas prácticas:** usa `AsNoTracking()` en consultas de solo lectura; implementa el patrón
Repository para el acceso a datos; usa `Include`/`ThenInclude` para la carga anticipada
(eager loading); evita los problemas de consultas N+1; usa proyecciones para consultas
optimizadas.

```csharp
public async Task<IEnumerable<UserDto>> GetUsersAsync()
{
    return await _context.Users
        .AsNoTracking()
        .Select(u => new UserDto
        {
            Id = u.Id,
            Name = u.Name
        })
        .ToListAsync();
}
```

## Inyección de dependencias

- Usa inyección por constructor, registra los servicios en `Program.cs` y usa las vidas
  útiles adecuadas (Scoped, Transient, Singleton).
- Crea interfaces para las abstracciones de servicio y usa el patrón Options para la
  configuración.

```csharp
builder.Services.AddScoped<IUserService, UserService>();
builder.Services.Configure<JwtSettings>(builder.Configuration.GetSection("Jwt"));
```

## Caché

- Usa `IMemoryCache` para caché en memoria y `IDistributedCache` para escenarios distribuidos.
- Implementa estrategias de invalidación de caché, usa response caching para las respuestas HTTP y considera Redis para caché en producción.

## Validación

- Usa FluentValidation para validaciones complejas y Data Annotations para las simples.
- Valida pronto en el pipeline de la petición, devuelve errores de validación detallados e implementa la validación del estado del modelo (model state).

## Manejo de errores

- Usa middleware global de manejo de excepciones y crea tipos de excepción propios.
- Devuelve respuestas de error consistentes, registra las excepciones con contexto y no expongas detalles internos.

## Seguridad

**Autenticación:** usa tokens JWT para la autenticación de la API, implementa rotación de
refresh tokens, almacena los tokens de forma segura y usa ASP.NET Core Identity cuando
corresponda.

**Autorización:** usa autorización basada en políticas y en recursos, aplica los atributos
`[Authorize]` de forma apropiada y usa claims para permisos detallados.

## Pruebas

- Escribe pruebas unitarias con xUnit y usa Moq para simular dependencias.
- Escribe pruebas de integración con `WebApplicationFactory` para probar los endpoints de extremo a extremo y usa base de datos en memoria para las pruebas.

## Documentación

- Usa Swagger/OpenAPI para la documentación de la API y documenta todos los endpoints con
  comentarios XML.
- Incluye ejemplos de petición y respuesta y genera SDKs de cliente a partir de la especificación OpenAPI.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/dotnet/SKILL.md
- Licencia: Apache-2.0
