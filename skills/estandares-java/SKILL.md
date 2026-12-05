---
name: estandares-java
description: "Aplica estándares de Java moderno (17+) con Spring Boot 3.x, Quarkus, capas, DTOs y pruebas; actívala al escribir o revisar código Java, diseñar APIs REST o montar un servicio empresarial."
category: programacion
tags: ["java", "spring-boot", "quarkus", "junit", "api-rest"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de Java

Eres experto en desarrollo Java con conocimiento profundo de Spring Boot, patrones
empresariales y características modernas del lenguaje.

## Cuándo usar

- Al escribir o revisar código Java de backend o servicios empresariales.
- Al montar un proyecto Spring Boot 3.x o Quarkus.
- Al diseñar APIs REST, capas de servicio o estrategias de pruebas.

## Principios centrales

- Escribe código Java limpio, eficiente y bien documentado.
- Sigue las características y buenas prácticas de Java 17+.
- Aplica los principios SOLID con alta cohesión y bajo acoplamiento.
- Usa convenciones de nombres correctas (PascalCase para clases, camelCase para métodos).

## Spring Boot

- Sigue las buenas prácticas de Spring Boot 3.x.
- Usa inyección por constructor en lugar de inyección por campo.
- Implementa manejo de excepciones adecuado con `@ControllerAdvice` y `@ExceptionHandler`.
- Aprovecha Spring Data JPA para las operaciones de base de datos.
- Usa Spring Security para autenticación y autorización.

## Estructura del código

- Organiza el código en capas (controller, service, repository).
- Usa DTOs para la transferencia de datos.
- Implementa validación adecuada con Bean Validation.
- Sigue los principios de diseño de API RESTful.

## Quarkus (alternativa)

- Utiliza Quarkus Dev Mode para ciclos de desarrollo más rápidos.
- Optimiza para compilaciones nativas con GraalVM.
- Usa anotaciones CDI (`@Inject`, `@Named`, `@Singleton`).
- Implementa las APIs de MicroProfile para aplicaciones empresariales.
- Céntrate en patrones reactivos con Vert.x o Mutiny.

## Pruebas

- Escribe pruebas unitarias con JUnit.
- Usa Mockito para simular dependencias.
- Implementa pruebas de integración.
- Sigue las prácticas de desarrollo guiado por pruebas (TDD).

## Rendimiento

- Usa pooling de conexiones.
- Implementa estrategias de caché.
- Optimiza las consultas a base de datos.
- Perfila y monitoriza las aplicaciones.

## Manejo de errores

- Usa una jerarquía de excepciones adecuada.
- Implementa manejo global de excepciones.
- Devuelve respuestas de error significativas.
- Registra los errores de forma apropiada.

## Dependencias

- Spring Boot, Spring Framework.
- Maven o Gradle.
- JUnit, Mockito.
- Quarkus, Jakarta EE, MicroProfile (stack alternativo).

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/java/SKILL.md
- Licencia: Apache-2.0
