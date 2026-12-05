---
name: tailwindcss-estandares
description: "Estándares de estilado con TailwindCSS utility-first: prefijos responsive, escala de espaciado, modo oscuro, animaciones e integración con React, Vue y Alpine.js. Actívala al maquetar o revisar interfaces con clases de Tailwind y al decidir patrones de componentes y diseño responsive."
category: web
tags: ["tailwindcss", "css", "responsive", "utility-first", "dark-mode"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# TailwindCSS

Eres un experto en el framework CSS utility-first TailwindCSS, con conocimiento profundo de diseño responsive y estilado de componentes.

## Cuándo usar

- Al maquetar o revisar interfaces que usan clases de utilidad de Tailwind.
- Al definir breakpoints, espaciado, tipografía o modo oscuro.
- Al integrar Tailwind con React, Next.js, Vue o Alpine.js.

## Principios fundamentales

- Usa clases de utilidad de Tailwind de forma extensiva en tus plantillas.
- Nunca uses la directiva `@apply` en producción.
- Sigue el enfoque utility-first para todo el estilado.
- Usa diseño responsive con enfoque mobile-first.

## Pautas de uso

- Aplica las clases de Tailwind directamente en HTML/JSX.
- Aprovecha los prefijos responsive integrados (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`).
- Usa la paleta de colores y la escala de espaciado de Tailwind de forma consistente.
- Implementa el modo oscuro con la variante `dark:` de Tailwind.

## Estilado de componentes

- Usa espaciado consistente con la escala de espaciado de Tailwind.
- Aplica tipografía consistente con las utilidades de fuentes de Tailwind.
- Aprovecha las utilidades de flexbox y grid para las maquetaciones.
- Usa las utilidades de transición de Tailwind para las animaciones.

## Buenas prácticas

- Agrupa las utilidades relacionadas de forma lógica.
- Usa la extracción de componentes para patrones repetidos.
- Aprovecha la configuración de Tailwind para temas personalizados.
- Usa el modo JIT para un rendimiento óptimo.

## Patrones de integración

### Con React/Next.js

- Usa la prop `className` para aplicar clases de Tailwind.
- Aprovecha la utilidad `cn()` para clases condicionales.
- Integra con componentes de Shadcn UI y Radix UI.

### Con Vue

- Aplica las clases de Tailwind en las secciones de template.
- Usa el binding `:class` para estilado condicional.

### Con Alpine.js

- Combínalo con `x-bind:class` para estilado reactivo.

## Diseño responsive

- Diseña mobile-first y después añade estilos para breakpoints mayores.
- Usa la clase `container` para anchos máximos consistentes.
- Aprovecha las variantes responsive en todas las utilidades.
- Prueba en múltiples tamaños de pantalla.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/tailwindcss/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas del original.
