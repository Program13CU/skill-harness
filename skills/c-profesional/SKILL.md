---
name: c-profesional
description: "Desarrolla y revisa C99/C11/C17 en Windows: build reproducible con MSVC/clang/MinGW, gestion de memoria y ownership, comportamiento indefinido (UB), sanitizers y depuracion. Usala cuando haya que escribir, corregir, auditar o portar codigo C, o cuando un programa C falle de forma rara."
category: programacion
tags: ["c", "c11", "clang", "msvc", "asan", "valgrind", "undefined behavior"]
---

# C profesional (C99 / C11 / C17)

## Cuando usar
- Escribir o modificar codigo C de cualquier tamaño.
- Un programa C crashea, filtra memoria o da resultados distintos en cada ejecucion.
- Hay que portar codigo entre MSVC, clang y GCC, o preparar un build reproducible.
- Hay que demostrar que no hay UB ni fugas antes de entregar.

## Localizar el compilador (no asumas rutas)
- Compiladores habituales: `cl.exe` (MSVC), `clang.exe`, `gcc.exe` (MinGW).
- Detectalos antes de proponer comandos: `where cl`, `where clang`, `where gcc` (Windows) o
  `command -v cc gcc clang` (Linux/macOS). MSVC no esta en PATH por defecto: localizalo con
  `vswhere -latest -property installationPath` o en `%ProgramFiles%\Microsoft Visual Studio\*`.
- Toolchains portables (MinGW-w64, LLVM, TDM-GCC) son validas: si no aparecen en PATH,
  **pregunta al usuario** por la carpeta y usa rutas absolutas durante la sesion.
- Sin Docker: todo se compila y ejecuta nativo. Para valgrind en Windows no hay soporte
  nativo; se usa `AddressSanitizer` de clang/MSVC o `dr.memory`.
- Deja constancia del compilador y la version usados: el comportamiento cambia entre ellos.

Procedimiento completo: skill `descubrir-herramientas`.

## Flujo de trabajo
1. **Fija el estandar primero**: `-std=c11` (clang/gcc) o `/std:c11` (MSVC 16.7+).
   No mezcles extensiones de GNU si el codigo va a ser portable.
2. **Compila con avisos como errores**: `-Wall -Wextra -Wpedantic -Werror`
   (MSVC: `/W4 /WX`). Un build limpio es el primer test.
3. **Anade sanitizers en local**: `-fsanitize=address,undefined -fno-omit-frame-pointer`
   (MSVC: `/fsanitize=address`). Ejecuta la suite completa con ellos.
4. **Perfil antes de optimizar**: `-O2 -g` + `perf`/`VTune`; nunca optimices a ciegas.
5. **Cierra con un test ejecutable**: cada bug corregido deja un caso en la bateria.

## Reglas de codigo
- **Un ownership explicito**: quien asigna libera. Documenta en cada funcion si devuelve
  memoria del llamante o prestada. Prohibido `malloc` sin `free` en la misma funcion
  salvo que la API lo devuelva documentado.
- **Inicializa siempre**: `T x = {0};` o `= { .campo = valor }`. Las variables sin
  inicializar son la causa nº1 de UB silencioso.
- **Nada de `gets`, `strcpy`, `strcat`, `sprintf`**. Usa `snprintf`, `strlcpy`/`memcpy`
  con tamano verificado, o las variantes `_s` de MSVC si el proyecto es Windows-only.
- **Comprueba TODOS los retornos**: `read`, `write`, `fopen`, `malloc`, `pthread_*`.
  Un `-1` sin comprobar es un bug esperando.
- **`size_t` para tamanos, `ptrdiff_t` para diferencias**. No mezcles con `int` en
  comparaciones: `-Wsign-compare` existe por algo.
- **Casts explicitos y minimos**: cada cast oculta un error de tipo.
- **Cabeceras autocontenidas** con include guards o `#pragma once`; nada de `#include`
  dentro de funciones.

## UB: lista de comprobacion rapida
| Sospechoso | Que revisar |
|---|---|
| Aritmetica de punteros | fuera del objeto, `one-past-the-end` solo como fin |
| `free` doble o usar tras `free` | pone a `NULL` tras liberar, revisa rutas de error |
| Aliasing | `restrict` mal puesto, punteros de tipos distintos |
| Desbordamiento de entero con signo | usa `unsigned` o `__builtin_add_overflow` |
| Shift >= ancho del tipo | `x << 32` en `int` es UB |
| Acceso a union de otro miembro | usa `memcpy` o reestructura |
| `char` con signo | texto UTF-8: usa `unsigned char` |

## Verificacion
```
clang -std=c11 -Wall -Wextra -Wpedantic -Werror -g -fsanitize=address,undefined -o app.exe src/*.c
app.exe
clang-tidy src/*.c -- -std=c11
```
- `-fstack-protector-strong`, `/GS` y `/DYNAMICBASE` en builds de release.
- Comprueba el binario final: `dumpbin /headers app.exe` (MSVC) o `objdump -p` (MinGW).

## Errores tipicos
- Copiar buffers con `strcpy` en rutas de error que nadie prueba.
- Liberar en el camino feliz y olvidarlo en los `goto cleanup`.
- `printf("%d", size_t)` → usa `%zu`.
- Compilar con `-O3` y sin sanitizers "porque va mas rapido": esconde el bug, no lo evita.

## Referencias
- C17 draft (N2176): https://www.open-std.org/jtc1/sc22/wg14/www/docs/n2176.pdf
- SEI CERT C: https://wiki.sei.cmu.edu/confluence/display/c
- clang sanitizers: https://clang.llvm.org/docs/AddressSanitizer.html