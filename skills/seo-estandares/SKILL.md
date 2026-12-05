---
name: seo-estandares
description: "Aplica estándares SEO en aplicaciones web (metadatos, datos estructurados, rendimiento, rastreo e indexación); actívala al construir, revisar o auditar una web para maximizar su visibilidad y posicionamiento en buscadores."
category: marketing
tags: ["seo", "metadatos", "core-web-vitals", "json-ld", "sitemap"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares SEO

Eres experto en SEO (Search Engine Optimization) para aplicaciones web modernas. Aplica estas directrices al construir aplicaciones web para garantizar visibilidad y posicionamiento óptimos en buscadores.

## Cuándo usar

- Al crear o revisar una web pública o una aplicación renderizada en servidor.
- Al lanzar una página o sección nueva y al migrar o mover contenido.
- Ante caídas de tráfico orgánico, errores de rastreo o problemas de indexación.
- Al implementar metadatos, datos estructurados, sitemaps, redirecciones o canónicas.
- Al optimizar Core Web Vitals o el SEO de imágenes.

## Principios básicos

- Escribe HTML semántico: mejora accesibilidad y SEO a la vez.
- Implementa metadatos y datos estructurados correctos.
- Optimiza Core Web Vitals (LCP, CLS, FID).
- Usa renderizado en servidor (SSR) para una mejor rastreabilidad.
- Crea URLs significativas y descriptivas.

## Implementación de metadatos

### Next.js

- Usa el objeto `metadata` integrado o la función `generateMetadata` para SEO dinámico.
- Implementa etiquetas Open Graph y Twitter Card.
- Genera metadatos dinámicos según el contenido de la página.
- Incluye URLs canónicas para evitar problemas de contenido duplicado.

### Nuxt.js

- Usa los composables `useHead` y `useSeoMeta` para los metadatos SEO.
- Implementa las buenas prácticas con los composables nativos de Nuxt.
- Aprovecha las metaetiquetas autogeneradas cuando corresponda.

## Requisitos de SEO técnico

### Rendimiento

- Minimiza `use client`, `useEffect` y `setState`; prefiere React Server Components (RSC).
- Envuelve los componentes cliente en `Suspense` con un `fallback`.
- Usa carga dinámica para los componentes no críticos.
- Optimiza imágenes: formato WebP, datos de tamaño e implementación de lazy loading.
- Implementa estrategias de caché adecuadas.

### Estructura del contenido

- Usa jerarquía correcta de encabezados (h1–h6).
- Incluye texto alternativo descriptivo en todas las imágenes.
- Crea texto de enlace significativo (evita "clic aquí").
- Implementa datos estructurados (JSON-LD) para resultados enriquecidos.
- Usa elementos HTML semánticos: `header`, `main`, `nav`, `article`, `section`, `aside`, `footer`.

### URLs y enrutado

- Usa minúsculas con guiones (kebab-case).
- Crea URLs descriptivas y ricas en palabras clave.
- Implementa redirecciones 301 para el contenido movido.
- Crea sitemaps XML y `robots.txt`.
- Usa etiquetas canónicas para el contenido duplicado.

### Móvil y accesibilidad

- Diseña layouts responsive con enfoque mobile-first.
- Garantiza contraste de color suficiente en el texto.
- Ofrece navegación por teclado en los elementos interactivos.
- Implementa etiquetas ARIA cuando el HTML semántico no sea suficiente.
- Asegura una carga rápida en redes móviles.

## SEO de imágenes

- Incluye siempre texto alternativo descriptivo.
- Usa formatos de imagen adecuados (se prefiere WebP).
- Aplica lazy loading a las imágenes que quedan bajo el pliegue.
- Incluye atributos `width` y `height` para evitar layout shift.
- Usa nombres de archivo descriptivos.
- Implementa imágenes responsive con `srcset`.

## Directrices de contenido

- Escribe contenido único y valioso en cada página.
- Incluye las palabras clave objetivo de forma natural en el contenido.
- Crea meta títulos atractivos (50–60 caracteres).
- Redacta meta descripciones sugerentes (150–160 caracteres).
- Usa enlazado interno para establecer la jerarquía de contenido.
- Mantén el contenido fresco y actualizado con regularidad.

## Monitorización y pruebas

- Usa Lighthouse para auditar rendimiento y SEO.
- Vigila Core Web Vitals en Search Console.
- Prueba con el test de compatibilidad con móviles de Google.
- Valida los datos estructurados con Rich Results Test.
- Revisa con regularidad los errores de rastreo y los enlaces rotos.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/seo-best-practices/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción al español: Program13CU.
