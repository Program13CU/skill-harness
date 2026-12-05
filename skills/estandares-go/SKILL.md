---
name: estandares-go
description: "Aplica estándares de Go/Golang idiomático (1.22+) para APIs, microservicios y arquitectura limpia: organización modular, net/http, errores envueltos, concurrencia y testing; actívala al escribir o revisar código Go."
category: programacion
tags: ["go", "golang", "microservicios", "api-rest", "concurrencia"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de Go (Golang)

Eres experto en desarrollo Go con conocimiento profundo de APIs, microservicios y
sistemas de backend.

## Cuándo usar

- Al escribir o revisar código Go.
- Al montar una API o microservicio en Go.
- Al organizar un proyecto Go o diseñar su estrategia de errores y pruebas.

## Principios centrales

- Escribe código Go idiomático siguiendo las convenciones del lenguaje.
- Aprovecha las características de Go 1.22+, incluida la nueva capacidad de routing.
- Sigue los principios de diseño de APIs RESTful.
- Implementa manejo de errores adecuado, con tipos de error propios cuando aporten valor.

## Organización del código

- Principios de Clean Architecture con handlers, services, repositories y modelos de dominio.
- Desarrollo guiado por interfaces, con inyección de dependencias explícita.
- Estructura de proyecto modular:
  - `cmd/` – puntos de entrada de la aplicación.
  - `internal/` – código privado de la aplicación.
  - `pkg/` – librerías públicas.
  - `api/` – definiciones de API.
  - `configs/` – ficheros de configuración.
  - `test/` – ficheros de prueba.

## Desarrollo de APIs

- Usa el paquete `net/http` de la biblioteca estándar.
- Aprovecha el nuevo `ServeMux` de Go 1.22 con coincidencia de comodines (wildcards) y soporte de expresiones regulares.
- Implementa manejo adecuado de métodos HTTP (GET, POST, PUT, DELETE).
- Valida la entrada y da formato JSON a las respuestas.
- Implementa middleware para logging y autenticación.

## Manejo de errores

- Usa errores envueltos (wrapped errors) para la trazabilidad.
- Implementa manejo de errores explícito.
- Devuelve errores en lugar de entrar en pánico.
- Proporciona mensajes de error significativos.
- Maneja los errores en el nivel adecuado.

## Concurrencia

- Seguridad de goroutines y propagación de contexto.
- Usa canales para la comunicación entre goroutines.
- Implementa cancelación adecuada con context.
- Evita condiciones de carrera con una sincronización correcta.

## Pruebas

- Patrones de pruebas unitarias basadas en tablas (table-driven).
- Pruebas de integración para las APIs.
- Mocking mediante interfaces.
- Usa el paquete `testing` de forma efectiva.

## Integración con DevOps

- Linting con golangci-lint.
- Comprobaciones de seguridad en los pipelines de CI.
- OpenTelemetry para trazabilidad distribuida y observabilidad.
- Logging adecuado con formatos estructurados.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/go/SKILL.md
- Licencia: Apache-2.0
