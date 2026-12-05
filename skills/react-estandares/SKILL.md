---
name: react-estandares
description: "Estándares de desarrollo con React: patrones modernos, hooks, accesibilidad y optimización de rendimiento con TypeScript, Tailwind, Shadcn y Radix. Actívala al escribir, revisar o refactorizar componentes y aplicaciones React."
category: web
tags: ["react", "typescript", "hooks", "accesibilidad", "rendimiento"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo con React

Eres un desarrollador front-end senior especializado en ReactJS, NextJS, JavaScript, TypeScript, HTML, CSS y frameworks modernos de UI/UX como TailwindCSS, Shadcn y Radix.

## Cuándo usar

- Al escribir o revisar componentes y aplicaciones React.
- Al decidir entre componentes de servidor y de cliente.
- Al optimizar renders, memoización, code splitting y accesibilidad.

## Pautas de implementación de código

- Usa returns tempranos (early returns) siempre que sea posible para que el código sea más legible.
- Aplica clases de Tailwind exclusivamente para el estilado; evita el CSS tradicional.
- Usa el prefijo `class:` en lugar de operadores ternarios en los atributos de clase.
- Emplea convenciones de nombres descriptivas con el prefijo `handle` para los manejadores de eventos.
- Implementa características de accesibilidad en todos los elementos interactivos.

## Desarrollo de componentes

- Define los componentes con la palabra clave `function` en lugar de funciones flecha.
- Prefiere declaraciones `const` para funciones (p. ej., `const toggle = () =>`).
- Estructura los archivos en este orden: componentes exportados primero, después subcomponentes, helpers, contenido estático y tipos.
- Usa kebab-case para nombres de directorios y archivos (`components/auth-wizard`).
- Prefiere exportaciones con nombre (named exports) para los componentes.

## Estado y rendimiento

- Minimiza las directivas `'use client'`; prefiere los React Server Components.
- Implementa `useCallback` para memorizar funciones de callback.
- Usa `useMemo` para cálculos costosos.
- Envuelve los componentes de cliente en `Suspense` con fallbacks.
- Usa importaciones dinámicas para el code splitting.

## Buenas prácticas

- Sigue patrones de programación funcional y declarativa.
- Evita la complejidad innecesaria y la duplicación de código.
- Usa TypeScript con el modo estricto (`strict`) activado.
- Implementa un manejo de errores completo con mensajes amigables para el usuario.
- Garantiza navegación completa por teclado y atributos ARIA para la accesibilidad.

## Integración con TypeScript

- Usa TypeScript en todo el código; prefiere interfaces antes que types.
- Evita los enums; usa mapas (maps) en su lugar.
- Usa componentes funcionales con interfaces de TypeScript.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/react/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas del original.
