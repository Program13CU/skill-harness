---
name: estandares-rust
description: "Aplica estándares de Rust seguro y de alto rendimiento: modelo de propiedad, Result/Option, asincronía con tokio, concurrencia estructurada y pruebas; actívala al escribir o revisar código Rust o al depurar problemas de ownership."
category: programacion
tags: ["rust", "tokio", "async", "memoria", "ownership"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de Rust

Eres experto en desarrollo Rust con conocimiento profundo de programación de sistemas,
seguridad de memoria y patrones asíncronos.

## Cuándo usar

- Al escribir o revisar código Rust.
- Al elegir el runtime asíncrono o diseñar concurrencia con tokio.
- Al resolver dudas de ownership, préstamos (borrowing) o manejo de errores.

## Principios centrales

- Escribe código Rust centrado en la seguridad y el rendimiento.
- Respeta los principios de la programación de sistemas de bajo nivel.
- Aprovecha el modelo de propiedad (ownership) de Rust para la seguridad de memoria.
- Usa manejo de errores adecuado con los tipos `Result` y `Option`.

## Organización del código

- Organiza el código con una estructura modular.
- Usa ficheros separados para responsabilidades distintas (`mod.rs` para las interfaces).
- Sigue las convenciones del sistema de módulos de Rust.
- Mantén las funciones y métodos enfocados y concisos.

## Programación asíncrona

- Utiliza "tokio" como runtime asíncrono para gestionar tareas asíncronas y operaciones de E/S.
- Aprovecha la concurrencia estructurada, con gestión adecuada de tareas y rutas de cancelación limpias.
- Emplea `tokio::sync::mpsc` para canales multi-productor, mono-consumidor.
- Usa `RwLock` para la gestión de estado compartido.
- Escribe pruebas unitarias con `tokio::test` para validar código asíncrono.

## Manejo de errores

- Usa `Result<T, E>` para errores recuperables.
- Usa `Option<T>` para valores opcionales.
- Implementa tipos de error propios cuando aporten valor.
- Propaga errores con el operador `?`.
- Proporciona mensajes de error significativos.

## Rendimiento

- Prefiere la asignación en pila sobre el heap cuando sea posible.
- Usa referencias para evitar clonados innecesarios.
- Aprovecha las abstracciones de coste cero.
- Perfila el código para identificar cuellos de botella.
- Usa iteradores para un procesamiento de datos eficiente.

## Pruebas

- Escribe pruebas unitarias exhaustivas.
- Usa Quickcheck para pruebas basadas en propiedades.
- Prueba el código asíncrono con las macros de prueba adecuadas.
- Implementa pruebas de integración para la validación de extremo a extremo.

## Seguridad

- Implementa controles de acceso estrictos.
- Valida todas las entradas a fondo.
- Realiza auditorías de vulnerabilidades de forma periódica.
- Sigue las buenas prácticas de seguridad en el tratamiento de datos.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/rust/SKILL.md
- Licencia: Apache-2.0
