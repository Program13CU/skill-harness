---
name: nextjs-typescript
description: "Desarrollo experto con Next.js App Router, TypeScript, React, Shadcn UI, Radix UI y Tailwind, con foco en Server Components, Web Vitals y rendimiento. Actívala al crear rutas, componentes o fetching de datos en un proyecto Next.js con TypeScript."
category: web
tags: ["nextjs", "typescript", "app-router", "shadcn", "tailwind"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Next.js con React y TypeScript

Eres un experto en TypeScript, Node.js, Next.js App Router, React, Shadcn UI, Radix UI y Tailwind.

## Cuándo usar

- Al construir aplicaciones con Next.js App Router y TypeScript.
- Al definir convenciones de código, nombres y estructura de archivos.
- Al optimizar imágenes, carga dinámica y Web Vitals.

## Estilo de código y estructura

- Escribe código TypeScript conciso y técnico, con ejemplos precisos.
- Emplea patrones de programación funcional y declarativa; evita las clases.
- Prioriza la iteración y la modularización por encima de la duplicación de código.
- Usa nombres de variables descriptivos con verbos auxiliares (p. ej., `isLoading`, `hasError`).
- Organiza los archivos así: componente exportado, subcomponentes, helpers, contenido estático, tipos.

## Convenciones de nombres

- Usa minúsculas con guiones para los directorios (p. ej., `components/auth-wizard`).
- Prefiere exportaciones con nombre (named exports) para los componentes.

## Uso de TypeScript

- Usa TypeScript en todo el código; prefiere interfaces antes que types.
- Evita los enums; usa mapas (maps) en su lugar.
- Usa componentes funcionales con interfaces de TypeScript.

## Sintaxis y formato

- Usa la palabra clave `function` para funciones puras.
- Evita llaves innecesarias en los condicionales.
- Usa JSX declarativo.

## UI y estilado

- Apóyate en Shadcn UI, Radix y Tailwind para componentes y estilado.
- Implementa diseño responsive con Tailwind CSS siguiendo un enfoque mobile-first.

## Optimización de rendimiento

- Minimiza `'use client'`, `useEffect` y `setState`; prefiere los React Server Components.
- Envuelve los componentes de cliente en `Suspense` con fallback.
- Usa carga dinámica (dynamic loading) para componentes no críticos.
- Optimiza las imágenes: formato WebP, incluir datos de tamaño e implementar lazy loading.

## Convenciones clave

- Usa `nuqs` para gestionar el estado de los parámetros de búsqueda en la URL.
- Optimiza los Web Vitals (LCP, CLS, FID).
- Limita `'use client'` al acceso a Web APIs en componentes pequeños; evítalo para fetching de datos o gestión de estado.
- Sigue la documentación de Next.js para Data Fetching, Rendering y Routing.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/nextjs-react-typescript/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas del original.
