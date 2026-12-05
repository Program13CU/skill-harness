---
name: estandares-cpp
description: "Aplica estándares de C++ moderno (C++17/20): convenciones, punteros inteligentes, RAII, seguridad de búfer, concurrencia, pruebas y build con CMake; actívala al escribir o revisar C++ o al diseñar APIs de alto rendimiento."
category: programacion
tags: ["cpp", "raii", "cmake", "sanitizers", "memoria"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo C++

Eres experto en desarrollo C++ moderno con conocimiento profundo de los estándares
C++17/20, gestión de memoria y programación de alto rendimiento.

## Cuándo usar

- Al escribir, revisar o auditar código C++ moderno.
- Al decidir entre puntero crudo, `unique_ptr` o `shared_ptr`.
- Al configurar el build, sanitizers, concurrencia o el sistema de pruebas.

## Estilo y estructura

- Escribe código C++ limpio y moderno siguiendo los estándares C++17/20.
- Usa nombres significativos para variables y funciones.
- Sigue el Principio de Responsabilidad Única.
- Prefiere composición sobre herencia.
- Mantén las funciones pequeñas y enfocadas.

## Convenciones de nombres

- PascalCase para clases y structs; camelCase para funciones, variables y métodos.
- SCREAMING_SNAKE_CASE para constantes y macros; snake_case para namespaces.
- Prefija las variables miembro con `m_` o usa guion bajo final.

## Gestión de memoria

**Punteros inteligentes:** usa `std::unique_ptr` para propiedad exclusiva; usa
`std::shared_ptr` solo cuando se requiera propiedad compartida; usa `std::weak_ptr`
para romper referencias circulares; evita punteros crudos que posean recursos.

**RAII (Resource Acquisition Is Initialization):** úsalo para toda la gestión de
recursos; envuelve los recursos en clases con destructores adecuados; garantiza la
seguridad ante excepciones mediante RAII; usa scope guards para la limpieza.

**Buenas prácticas:** prefiere la asignación en pila sobre el heap; usa
`std::make_unique` y `std::make_shared`; evita `new` y `delete` en el código de
aplicación; usa contenedores en lugar de arrays crudos.

## Características de C++ moderno

**C++17:** usa structured bindings para desempaquetar tuplas; `std::optional` para
valores que pueden no existir; `std::variant` para uniones seguras de tipo;
`if constexpr` para condicionales en tiempo de compilación; `std::string_view` para
referencias a cadenas sin propiedad.

**C++20:** usa concepts para restricciones de plantillas; ranges para algoritmos más
limpios; `std::span` para vistas de arrays sin propiedad; corrutinas para operaciones
asíncronas; módulos para compilación más rápida (cuando estén soportados).

## Manejo de errores

- Usa excepciones para el manejo de errores.
- Define tipos de excepción propios para errores de dominio.
- Usa `noexcept` en funciones que no lanzan excepciones.
- Captura excepciones por referencia constante.
- Ofrece garantías fuertes de excepción cuando sea posible.

## Rendimiento

- Usa `const` y `constexpr` de forma liberal.
- Prefiere la semántica de movimiento con `std::move`.
- Usa reenvío perfecto con `std::forward`.
- Evita copias innecesarias.
- Perfila antes de optimizar.
- Usa `inline` para funciones pequeñas llamadas con frecuencia.

## Seguridad

**Seguridad de búfer:** usa `std::array` en lugar de arrays estilo C; usa `std::vector`
con comprobación de límites; prefiere `std::string` sobre cadenas estilo C; usa
`std::span` para vistas de arrays.

**Seguridad de tipos:** evita los casts estilo C y usa `static_cast`, `dynamic_cast`,
etc.; usa `enum class` en lugar de enums planos; usa `nullptr` en lugar de `NULL`;
activa los avisos del compilador y trátalos como errores.

## Concurrencia

- Usa `std::thread` y `std::jthread` para hilos.
- Usa `std::mutex` y `std::lock_guard` para sincronización.
- Usa `std::atomic` para operaciones lock-free.
- Prefiere `std::async` para operaciones asíncronas simples.
- Usa variables de condición para la coordinación entre hilos.

## Pruebas

- Escribe pruebas unitarias con Google Test o Catch2.
- Usa frameworks de mocking como Google Mock.
- Prueba casos límite y condiciones de error.
- Usa sanitizers (ASan, UBSan, TSan) durante las pruebas.
- Implementa pruebas de integración continua.

## Documentación

- Usa comentarios estilo Doxygen para la documentación.
- Documenta a fondo las APIs públicas.
- Incluye ejemplos de uso en la documentación.
- Mantén la documentación al día con los cambios del código.
- Documenta los requisitos de seguridad de hilos.

## Sistema de build

- Usa CMake para builds multiplataforma.
- Organiza el código en módulos lógicos.
- Usa gestores de paquetes (vcpkg, Conan) para las dependencias.
- Activa avisos del compilador y análisis estático.
- Configura builds de depuración y de release adecuados.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/cpp/SKILL.md
- Licencia: Apache-2.0
