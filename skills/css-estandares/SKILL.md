---
name: css-estandares
description: "Buenas prácticas de CSS: técnicas modernas de maquetación, unidades y tipografía, variables y theming, convención BEM, control de especificidad, rendimiento, compatibilidad y accesibilidad. Actívala al escribir o refactorizar hojas de estilo, al definir tokens de diseño o al diagnosticar problemas de cascada y especificidad."
category: web
tags: ["css", "flexbox", "grid", "bem", "accesibilidad"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo CSS

## Cuándo usar

- Al escribir, organizar o refactorizar hojas de estilo.
- Al elegir entre Flexbox y Grid o definir tokens de diseño.
- Al revisar especificidad, rendimiento y compatibilidad entre navegadores.

## Principios fundamentales

- Escribe HTML semántico para mejorar la accesibilidad y el SEO.
- Usa CSS para el estilado, evitando los estilos en línea.
- Garantiza el diseño responsive con media queries y maquetaciones flexibles.
- Prioriza las hojas de estilo externas por encima de los estilos en línea o incrustados.

## Técnicas de maquetación

### Flexbox

- Usa Flexbox para maquetaciones unidimensionales (filas o columnas).
- Aprovecha `justify-content` y `align-items` para la alineación.
- Usa `flex-wrap` para un comportamiento de ajuste responsive.
- Prefiere la propiedad `gap` antes que los márgenes para un espaciado consistente.

### Grid

- Usa CSS Grid para maquetaciones bidimensionales.
- Define las plantillas de grid con `grid-template-columns` y `grid-template-rows`.
- Usa `grid-area` para áreas de plantilla con nombre.
- Aprovecha `auto-fit` y `auto-fill` para grids responsive.

## Unidades y tipografía

- Usa unidades `rem` para la tipografía, respetando las preferencias del usuario.
- Usa unidades `em` para tamaños relativos al componente.
- Evita `px` para tamaños de fuente; resérvalo para bordes y elementos fijos.
- Implementa tipografía fluida con `clamp()` cuando sea apropiado.
- Usa unidades de viewport (`vw`, `vh`) con criterio para maquetaciones a pantalla completa.

## Variables CSS (propiedades personalizadas)

- Define los tokens de diseño como variables CSS en `:root`.
- Usa variables para colores, espaciado, tipografía y sombras.
- Implementa theming sobrescribiendo variables en distintos contextos.
- Nombra las variables de forma semántica (p. ej., `--color-primary`, `--spacing-md`).

## Convenciones de nombres

### Metodología BEM

- Bloque: componente independiente (p. ej., `.card`).
- Elemento: parte de un bloque (p. ej., `.card__title`).
- Modificador: variación de un bloque o elemento (p. ej., `.card--featured`).

### Buenas prácticas

- Usa minúsculas con guiones para los nombres de clase.
- Evita los IDs para estilado; resérvalos como hooks de JavaScript.
- Mantén la especificidad baja usando selectores de una sola clase.
- Limita el scope de los estilos a los componentes para evitar conflictos.

## Gestión de la especificidad

- Mantén la especificidad en 0-1-0 (una sola clase) siempre que sea posible.
- Evita las declaraciones `!important`.
- Usa la cascada de forma intencionada, no accidental.
- Considera las capas CSS (`@layer`) para controlar la especificidad.

## Diseño responsive

- Implementa media queries mobile-first.
- Usa unidades relativas para maquetaciones flexibles.
- Prueba en múltiples tamaños de viewport.
- Considera las container queries para la responsividad a nivel de componente.

## Rendimiento

- Minimiza la complejidad de los selectores.
- Evita selectores profundamente anidados.
- Usa selectores eficientes (clase antes que elemento).
- Aprovecha la contención CSS (`contain`) para componentes aislados.
- Considera el CSS crítico para el contenido visible en la primera pantalla.

## Características modernas de CSS

- Usa `aspect-ratio` para mantener proporciones.
- Aprovecha `gap` en Flexbox y Grid.
- Usa propiedades lógicas (`margin-inline`, `padding-block`).
- Implementa transiciones suaves con la propiedad `transition`.
- Usa `@supports` para detección de características.

## Organización

- Estructura las hojas de estilo de forma lógica (base, layout, componentes, utilidades).
- Mantén los archivos modulares y enfocados.
- Documenta los estilos complejos con comentarios.
- Usa un orden de propiedades consistente dentro de las declaraciones.

## Compatibilidad entre navegadores

- Usa prefijos de proveedor cuando sea necesario (considera Autoprefixer).
- Prueba en los navegadores objetivo.
- Proporciona fallbacks para características nuevas.
- Usa un enfoque de mejora progresiva.

## Accesibilidad

- Garantiza un contraste de color suficiente (mínimo WCAG AA).
- Proporciona estilos de foco visibles para la navegación por teclado.
- Evita ocultar contenido de formas que afecten a los lectores de pantalla.
- Usa la media query `prefers-reduced-motion` para las animaciones.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/css/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas del original.
