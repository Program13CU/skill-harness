---
name: migracion-lenguajes
description: "Porta programas de un lenguaje a otro (C++ a C, Java a C#, Python a Go...) con metodo: inventario de dependencias, equivalencias, orden de traduccion, pruebas de equivalencia y criterios de parada. Usala cuando haya que reescribir codigo existente en otro lenguaje sin perder comportamiento."
category: programacion
tags: ["migracion", "porting", "c++", "c", "refactor", "equivalencia", "transpilacion"]
---

# Migracion de un lenguaje a otro

## Cuando usar
- Hay que pasar un programa de C++ a C, de Python a Go, de Java a C#, etc.
- Se quiere reescribir un modulo legacy sin cambiar su comportamiento.
- Se evalua si conviene traducir o reescribir.

## Primero: decide si migrar
| Situacion | Decision |
|---|---|
| El codigo funciona y solo cambia el lenguaje | traducir con pruebas de equivalencia |
| El codigo es fragil y sin pruebas | reescribir el modulo con especificacion nueva |
| El objetivo es rendimiento | medir: puede bastar optimizar el original |
| Hay dependencias sin equivalente | aislar en un proceso/servicio y comunicar por IPC |
- Migrar sin pruebas de referencia es reescribir a ciegas.

## Metodo en 6 pasos
1. **Inventario**: ficheros, lineas, dependencias externas, APIs del sistema, hilos, I/O.
2. **Mapa de equivalencias** (tabla abajo) y decision para lo que no tenga equivalente.
3. **Congelar el original**: suite de pruebas que capture entradas/salidas reales
   (golden files). Sin esto no hay forma de saber si la migracion es correcta.
4. **Orden de traduccion**: de abajo arriba — utilidades puras, luego estructuras de datos,
   luego logica, al final I/O y puntos de entrada.
5. **Equivalencia continua**: por cada unidad traducida, comparar salida contra el original.
   Binario contra binario, byte a byte cuando sea posible.
6. **Cierre**: retirar el original solo cuando la suite completa pase y haya un plan de
   vuelta atras.

## C++ → C: las decisiones que duelen
| C++ | C |
|---|---|
| `class` con metodos | `struct` + funciones libres con puntero al struct |
| `std::string` | buffer + longitud, o libreria propia de cadenas |
| `std::vector<T>` | array dinamico + `size`/`capacity`, o macro generica |
| templates | macros, `void*` con cuidado, o generar codigo |
| RAII | init/cleanup explicitos y disciplina (goto cleanup) |
| excepciones | codigos de retorno + `errno`-style |
| `new`/`delete` | `malloc`/`free` |
| namespaces | prefijos en los nombres (`app_`, `db_`) |
| `std::optional` | valor + flag `has_value` |
| lambda | funcion estatica + contexto por parametro |
| `std::thread` | pthreads (POSIX) o `_beginthread` (Windows) |
- **Lo que no se traduce 1:1 se aisla**: si un algoritmo depende de STL pesada, se reescribe
  con su propia estructura y se prueba aparte.
- La gestion de errores es el 80 % del trabajo real: disena el convenio (retorno `int`,
  `struct { bool ok; T value; }`) antes de empezar.

## Reglas de oro
- **No mezcles traduccion y mejoras.** Primero equivalencia exacta; despues refactor.
- **Un commit por unidad traducida**, con su prueba.
- Manten el original compilando hasta el final: sirve de oraculo.
- Documenta cada desviacion consciente (y por que).
- Si el original tiene bugs, **reprodúcelos** o documenta el cambio de comportamiento.

## Verificacion
- Golden files: mismas entradas → mismas salidas (con tolerancia en coma flotante).
- Pruebas diferenciales: ejecutar ambos y comparar en bucle con datos aleatorios.
- Cobertura del original para saber que falta por traducir.
- Comparar rendimiento solo al final y con la misma carga.

## Errores tipicos
- Traducir linea a linea sin entender la estructura (produce codigo peor que ambos).
- Olvidar diferencias de aritmetica (desbordamiento, division entera, coma flotante).
- Cambiar el orden de evaluacion o el modelo de memoria sin darse cuenta.
- Traducir todo y probar al final: no sabes donde esta el fallo.
- Perder el original antes de validar.

## Referencias
- C standard (N2176): https://www.open-std.org/jtc1/sc22/wg14/www/docs/n2176.pdf
- SEI CERT C: https://wiki.sei.cmu.edu/confluence/display/c
- Refactoring (Fowler): https://refactoring.com/