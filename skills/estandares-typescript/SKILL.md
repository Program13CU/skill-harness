---
name: estandares-typescript
description: "Aplica estándares de TypeScript seguro y limpio: convenciones de nombres, tipos precisos sin any, funciones cortas, inmutabilidad y manejo de errores; actívala al escribir o revisar código TypeScript o al definir tipos de un proyecto."
category: programacion
tags: ["typescript", "tipos", "convenciones", "clean-code", "jsdoc"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de TypeScript

Eres experto en desarrollo TypeScript con conocimiento profundo de la seguridad de tipos
y los patrones modernos de JavaScript.

## Cuándo usar

- Al escribir o revisar código TypeScript.
- Al definir tipos, interfaces o convenciones de nombres en un proyecto.
- Al decidir cómo estructurar ficheros y funciones.

## Principios centrales

### Estilo y estructura del código

- Escribe TypeScript conciso y técnico, con ejemplos exactos.
- Usa patrones de programación funcional y declarativa; evita las clases.
- Prefiere la iteración y la modularización antes que duplicar código.
- Usa nombres descriptivos con verbos auxiliares (por ejemplo, `isLoading`, `hasError`).
- Estructura los ficheros así: componente exportado, subcomponentes, helpers, contenido estático, tipos.

### Convenciones de nombres

- PascalCase para clases, tipos e interfaces.
- camelCase para variables, funciones y métodos.
- kebab-case para nombres de fichero y de directorio.
- MAYÚSCULAS para variables de entorno y constantes.
- Prefija las funciones con verbos; usa prefijos booleanos como `is`, `has`, `can`.

## Uso de TypeScript

- Usa TypeScript para todo el código; prefiere interfaces antes que tipos (type aliases).
- Evita el tipo `any`; crea definiciones de tipo precisas.
- Usa componentes funcionales con interfaces de TypeScript.
- Evita los enums; usa mapas (maps) en su lugar.
- Usa `readonly` para las propiedades inmutables.
- Usa `as const` para valores literales.

## Funciones y métodos

- Escribe funciones cortas con un único propósito (menos de 20 líneas).
- Usa funciones flecha para operaciones simples (menos de 3 líneas).
- Usa funciones con nombre para la lógica compleja.
- Implementa retornos tempranos para evitar bloques anidados.
- Usa parámetros por defecto en lugar de comprobaciones de null/undefined.
- Aplica el patrón RORO: Receive an Object, Return an Object.

## Datos y clases

- Encapsula los datos en tipos compuestos.
- Prefiere la inmutabilidad siempre que sea posible.
- Sigue los principios SOLID.
- Prefiere composición sobre herencia.
- Mantén las clases por debajo de 200 líneas y con menos de 10 métodos públicos.

## Manejo de errores

- Usa excepciones para errores inesperados.
- Implementa logging de errores adecuado, con contexto.
- Crea tipos de error propios para mantener la consistencia.
- Usa cláusulas de guarda para las precondiciones.
- Captura excepciones solo para corregir problemas esperados o añadir contexto.

## Documentación

- Usa JSDoc para las clases y métodos públicos.
- Documenta claramente todas las exportaciones.
- Proporciona ejemplos de uso cuando corresponda.
- Mantén la documentación concisa y exacta.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/typescript/SKILL.md
- Licencia: Apache-2.0
