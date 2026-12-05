---
name: desarrollo-web-moderno
description: "Buenas prácticas de desarrollo web moderno con TypeScript, Next.js 14, React Server Components, Supabase, GraphQL y Tailwind CSS, incluyendo arquitectura, manejo de errores, datos y pruebas. Actívala al montar la arquitectura de una app web moderna o al integrar Supabase, GraphQL y RSC."
category: web
tags: ["nextjs", "typescript", "supabase", "graphql", "react-server-components"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Desarrollo web moderno

Reglas completas de Brandon Fernandez para el desarrollo web moderno con TypeScript, Node.js, Next.js 14, React, Supabase, GraphQL, Tailwind CSS, Radix UI y Shadcn UI.

## Cuándo usar

- Al definir la arquitectura y el estilo de código de una aplicación web moderna.
- Al integrar Supabase, GraphQL o React Server Components.
- Al establecer estrategias de errores, datos, estilado, pruebas y accesibilidad.

## Principios clave de desarrollo

### Estilo de código y arquitectura

- Escribe respuestas concisas y técnicas, con ejemplos precisos de TypeScript.
- Emplea programación funcional y declarativa, evitando los enfoques basados en clases.
- Prioriza la iteración y la modularización por encima de la duplicación de código.
- Usa nombres de variables descriptivos con verbos auxiliares (`isLoading`, `hasError`).
- Implementa el patrón RORO (Receive an Object, Return an Object).

### Estándares de JavaScript/TypeScript

- Usa la palabra clave `function` para funciones puras.
- Omite los puntos y coma.
- Usa TypeScript de forma exclusiva, prefiriendo interfaces antes que types.
- Estructura los archivos así: componente exportado, subcomponentes, helpers, contenido estático, tipos.
- Minimiza las llaves innecesarias en los condicionales.

### Manejo de errores

- Aborda los errores y casos límite en los puntos de entrada de las funciones.
- Aplica returns tempranos para las condiciones de error, evitando el anidamiento profundo.
- Coloca el camino de éxito al final para mejorar la legibilidad.
- Usa guard clauses para validar precondiciones.
- Implementa mensajes de error amigables para el usuario.

## Pautas de React y Next.js

- Usa componentes funcionales con interfaces de TypeScript.
- Escribe JSX declarativo usando declaraciones `function`.
- Estiliza con Shadcn UI, Radix y Tailwind CSS.
- Implementa diseño responsive mobile-first.
- Minimiza `use client`, `useEffect` y `setState`; prefiere los React Server Components.
- Emplea Zod para la validación de formularios.
- Envuelve los componentes de cliente en `Suspense` con fallbacks.
- Usa carga dinámica para componentes no críticos.
- Optimiza las imágenes (formato WebP, datos de tamaño, lazy loading).

## Datos y gestión de estado

- Aprovecha los React Server Components para el fetching de datos.
- Implementa el patrón de preload para evitar cascadas (waterfalls) de peticiones.
- Usa Supabase para la sincronización en tiempo real y la gestión de estado.
- Considera Vercel KV para el historial de chat, el rate limiting y las sesiones.

## Supabase y GraphQL

- Usa el cliente de Supabase para las interacciones con la base de datos y las suscripciones.
- Implementa políticas de Row Level Security (RLS).
- Aprovecha Supabase Auth, Storage y Edge Functions.
- Usa Genql para interacciones con la API GraphQL con tipos seguros.
- Optimiza las consultas GraphQL para obtener solo los datos necesarios.

## Estilado y pruebas

### Estilado

- Aplica el enfoque utility-first de Tailwind CSS.
- Usa Class Variance Authority (CVA) para las variantes de componentes.

### Pruebas

- Implementa pruebas unitarias para utilidades y hooks.
- Crea pruebas de integración para componentes complejos.
- Desarrolla pruebas de extremo a extremo para los flujos de usuario críticos.

## Accesibilidad y documentación

### Accesibilidad

- Garantiza la navegación por teclado en todas las interfaces.
- Implementa etiquetas ARIA y roles semánticos correctos.
- Mantén ratios de contraste de color conformes con WCAG.

### Documentación

- Proporciona comentarios JSDoc claros para el autocompletado del IDE.
- Documenta los esquemas de Supabase, las políticas RLS y las Edge Functions.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/modern-web-development/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas del original.
