---
name: net-profesional
description: "Desarrolla aplicaciones .NET modernas (8/9) con C# y la CLI de dotnet: soluciones, ASP.NET Core, EF Core, pruebas y publicacion. Usala para montar un proyecto .NET, revisar C# idiomatico o diagnosticar problemas de rendimiento y despliegue."
category: programacion
tags: ["dotnet", "c#", "aspnet", "entity framework", "nuget", "cli"]
---

# .NET profesional (C# 12/13, .NET 8/9)

## Cuando usar
- Crear una API, servicio o app de escritorio en .NET.
- Revisar C# que parece Java con llaves.
- Configurar EF Core, migraciones o publicacion.
- Diagnosticar memoria, async o despliegue.

## Entorno y comandos base
```bat
dotnet --info                       :: SDKs instalados
dotnet new webapi -n MiApi          :: proyecto
dotnet new sln -n MiSolucion
dotnet sln add MiApi\MiApi.csproj
dotnet add package Microsoft.EntityFrameworkCore.SqlServer
dotnet build -c Release
dotnet test
dotnet run --project MiApi
dotnet publish -c Release -r win-x64 --self-contained false
```
- Fija el SDK en `global.json` para que todo el equipo compile igual.
- `dotnet tool install --global dotnet-ef` para migraciones.

## C# idiomatico
- **`record`** para DTOs; **`record struct`** si es pequeno y frecuente.
- **`required`** y `init` para objetos que deben construirse completos.
- **Tipos anulables activados** (`<Nullable>enable</Nullable>`) y respetar los avisos.
- **`async`/`await` hasta el final**: nada de `.Result` ni `.Wait()` (interbloqueos).
- **`IAsyncEnumerable<T>`** para flujos grandes; `yield return` para perezosos.
- **Inyeccion de dependencias** por constructor; ciclo de vida correcto
  (singleton / scoped / transient). Un `DbContext` nunca es singleton.
- **`ILogger<T>`** estructurado, no `Console.WriteLine`.
- **Span/Memory** solo en rutas calientes medidas.

## ASP.NET Core
```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddDbContext<AppDb>(o => o.UseSqlite(builder.Configuration.GetConnectionString("db")));
builder.Services.AddProblemDetails();
var app = builder.Build();
app.UseExceptionHandler();
app.MapGet("/health", () => Results.Ok(new { status = "ok" }));
app.Run();
```
- Minimal APIs para servicios pequenos; controladores cuando el equipo lo exige.
- Validacion con DataAnnotations o FluentValidation, siempre en el servidor.
- Errores con `ProblemDetails` (RFC 9457), nunca trazas al cliente.
- Autenticacion JWT o cookies; nunca claves en `appsettings.json` versionado.

## EF Core
- Migraciones versionadas: `dotnet ef migrations add Nombre` + `dotnet ef database update`.
- `AsNoTracking()` en lecturas; proyeccion a DTO con `Select` en vez de materializar entidades.
- Evita N+1: `Include` consciente o proyeccion; revisa el SQL con `LogTo`.
- Indices declarados en el modelo; carga masiva con `AddRange` + `SaveChanges` por lotes.

## Pruebas
- xUnit + FluentAssertions; `WebApplicationFactory` para integracion sin red externa.
- Un test por regla de negocio, y casos limite (nulo, vacio, fuera de rango).
- `dotnet test --collect:"XPlat Code Coverage"` si se exige cobertura.

## Diagnostico
```bat
dotnet-counters monitor -p <pid>            :: CPU, GC, hilos
dotnet-trace collect -p <pid>               :: traza de rendimiento
dotnet-dump collect -p <pid>                :: volcado para analizar fugas
```

## Errores tipicos
- `async void` fuera de manejadores de eventos.
- `DbContext` compartido entre peticiones (estado corrupto).
- Capturar `Exception` y devolver `200 OK`.
- `ToList()` antes de filtrar: traes la tabla entera.
- Publicar `Debug` o sin `--self-contained` en un servidor sin runtime.

## Referencias
- .NET docs: https://learn.microsoft.com/dotnet/
- C# guide: https://learn.microsoft.com/dotnet/csharp/
- EF Core: https://learn.microsoft.com/ef/core/