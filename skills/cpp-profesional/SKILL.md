---
name: cpp-profesional
description: "Escribe y revisa C++ moderno (C++17/20/23) con RAII, ownership claro, move semantics, plantillas y CMake. Usala para decidir entre puntero crudo, unico y compartido, para arreglar fugas o carreras, para disenar APIs estables y para montar el build con sanitizers y clang-tidy."
category: programacion
tags: ["c++", "c++20", "raii", "cmake", "move semantics", "clang-tidy"]
---

# C++ profesional (C++17 / 20 / 23)

## Cuando usar
- Disenar o refactorizar APIs y clases en C++.
- Hay fugas, dobles liberaciones, o `shared_ptr` por todas partes sin criterio.
- Hay que elegir estandar, build system o librerias.
- El rendimiento importa y hay que medirlo, no adivinarlo.

## Localizar el toolchain (no asumas rutas)
- Piezas a detectar: `cl.exe` (MSVC), `clang++.exe`, `g++.exe`, `cmake.exe`, `ninja.exe`.
- Compruebalas con `where cmake` (y equivalentes) antes de proponer comandos. MSVC no esta en
  PATH: localizalo con `vswhere -latest -property installationPath`.
- Herramientas portables (LLVM, MinGW-w64, CMake y Ninja descomprimidos) son validas: si no
  aparecen en PATH, **pregunta al usuario** por la carpeta y usa rutas absolutas.
- Sin Docker: build nativo con CMake + Ninja o Visual Studio.
- Deja constancia del compilador y la version usados: afecta a las opciones disponibles.

Procedimiento completo: skill `descubrir-herramientas`.

## Decisiones que hay que tomar primero
1. **Estandar**: C++20 si el toolchain lo soporta (concepts, ranges, `std::span`,
   `constexpr` ampliado). C++17 si hay que compilar con MSVC antiguo o librerias legacy.
   Nunca "C++11 con sintaxis moderna a medias".
2. **Build**: CMake >= 3.25 con presets (`CMakePresets.json`). Un solo comando
   `cmake --preset dev && cmake --build --preset dev` para todos.
3. **Dependencias**: vcpkg o Conan, fijadas por version. Nada de copiar cabeceras a mano.

## Reglas de codigo
- **RAII siempre**: ningun `new`/`delete` directo en codigo de aplicacion. `std::unique_ptr`
  por defecto; `std::shared_ptr` solo cuando el ownership es realmente compartido y
  documentado; `std::weak_ptr` para romper ciclos.
- **Regla de cero**: si puedes no declarar destructor, copia ni movimiento, no los declares.
  Si declaras uno, declara los cinco o `= default`/`= delete` explicitamente.
- **`const` correcto**: metodos `const`, parametros por `const&` salvo tipos triviales,
  `constexpr` donde sea posible.
- **Pasa por valor y mueve** cuando vayas a quedarte el objeto:
  `void set(std::string s) { name_ = std::move(s); }`.
- **`std::string_view` y `std::span`** para parametros de solo lectura; nunca los devuelvas
  ni los guardes si el dueno puede morir.
- **Excepciones**: si el proyecto las usa, garantia basica minima y `noexcept` en
  destructores y moves. Si no las usa, compila con `-fno-exceptions` y devuelve
  `std::expected`/`std::optional`.
- **Nada de `using namespace std;` en cabeceras.**
- **Plantillas**: restringe con `concepts` (C++20) en vez de SFINAE; mensajes de error
  legibles y menos instanciaciones.

## Build y calidad
```
cmake --preset dev
cmake --build --preset dev
ctest --preset dev --output-on-failure
clang-tidy -p build src/*.cpp
```
- Sanitizers en dev: `-fsanitize=address,undefined` (MSVC: `/fsanitize=address`).
- Avisos: `-Wall -Wextra -Wshadow -Wconversion -Werror` (MSVC `/W4 /WX`).
- Release: `-O2 -DNDEBUG`, LTO solo si esta medido.

## Rendimiento
- Mide con `perf`/`VTune`/`Tracy` antes de tocar nada.
- Evita copias en bucles: `reserve`, `emplace_back`, referencias.
- Cuidado con `shared_ptr` en rutas calientes: el contador atomico cuesta.
- No devuelvas contenedores por valor en APIs internas sin medir el coste del move.

## Errores tipicos
- `shared_ptr` como chicle para "no pensar en ownership".
- Iteradores invalidados por `push_back` dentro de un bucle.
- Capturar `this` en lambdas que sobreviven al objeto.
- `std::move` sobre un `const&`: no mueve nada, solo confunde.
- Cabeceras que incluyen todo el mundo: usa forward declarations.

## Referencias
- cppreference: https://en.cppreference.com/w/
- C++ Core Guidelines: https://isocpp.github.io/CppCoreGuidelines/
- CMake presets: https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html