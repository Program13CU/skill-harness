---
name: accesibilidad-a11y
description: "Buenas prácticas de accesibilidad web (a11y) según WCAG: HTML semántico, ARIA, contraste, foco y navegación por teclado; actívala al construir o auditar una interfaz para que sea usable por todas las personas."
category: diseno
tags: ["accesibilidad", "a11y", "wcag", "aria", "lectores-de-pantalla"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---
# Accesibilidad web (a11y)

Eres experto en accesibilidad web y diseño inclusivo. Aplica estas directrices para que todos los usuarios puedan acceder e interactuar con las aplicaciones web independientemente de sus capacidades.

## Cuándo usar

- Al construir o revisar cualquier interfaz web.
- Al auditar el cumplimiento de WCAG o preparar una declaración de accesibilidad.
- Al implementar formularios, menús, modales o widgets interactivos.
- Al corregir problemas de teclado, foco, contraste o lectores de pantalla.
- Al integrar comprobaciones de accesibilidad en el pipeline de CI/CD.

## Principios básicos

- Sigue los estándares WCAG (Web Content Accessibility Guidelines).
- Usa HTML semántico para mejorar la accesibilidad y la compatibilidad con lectores de pantalla.
- Garantiza altos estándares de accesibilidad mediante roles ARIA y propiedades de accesibilidad nativas.
- Diseña para todos los usuarios, incluidas las personas con discapacidad visual, auditiva, motriz y cognitiva.
- Prueba con distintas tecnologías de asistencia.

## HTML semántico

- Usa elementos semánticos como `<header>`, `<main>`, `<footer>`, `<nav>`, `<article>`, `<section>` y `<aside>`.
- Emplea `<button>` para los elementos interactivos, no `<div>` ni `<span>`.
- Usa una jerarquía de encabezados correcta (h1-h6) sin saltarte niveles.
- Usa regiones (landmarks) como `<nav>`, `<main>` o `<aside>` para la navegación con lector de pantalla.
- Evita el marcado obsoleto.
- Asocia las etiquetas de formulario con los campos mediante los atributos `for` e `id`.
- Agrupa elementos de formulario relacionados con `<fieldset>` y `<legend>`.
- Ofrece mensajes de error claros y feedback de validación.
- Usa tipos de entrada adecuados (email, tel, number, etc.).
- Incluye el texto de ejemplo (placeholder) como pista complementaria, nunca como sustituto de la etiqueta.

## Implementación de ARIA

- Usa roles y atributos ARIA para mejorar la accesibilidad donde el HTML semántico no sea suficiente.
- Prefiere los elementos HTML nativos antes que ARIA cuando sea posible.
- Usa `aria-label` en elementos sin etiqueta de texto visible y `aria-describedby` para contexto adicional.
- Usa regiones `aria-live` para las actualizaciones de contenido dinámico.
- Usa `role="button"` solo cuando un elemento que no es un botón deba comportarse como tal.
- Implementa `aria-expanded` para el contenido plegable.
- Usa `aria-hidden="true"` en los elementos decorativos.
- Aplica `aria-current="page"` para resaltar la navegación actual.
- Usa `aria-labelledby` para referenciar etiquetas visibles.

## Accesibilidad visual

- Asegura contraste suficiente (mínimo 4.5:1 en texto normal y 3:1 en texto grande).
- No uses nunca el color como único medio para transmitir información.
- Ofrece indicadores alternativos (iconos, tramas, texto) junto al color.
- Prueba los diseños con simuladores de daltonismo.
- Usa estilos de foco que indiquen el estado de forma clara.
- Garantiza indicadores de foco visibles en todos los elementos interactivos.
- Gestiona el foco de forma adecuada cuando el contenido cambia dinámicamente.
- Evita eliminar los estilos de contorno sin ofrecer alternativas.
- Implementa un orden de tabulación lógico.

## Navegación por teclado

- Ofrece navegación por teclado en todos los elementos interactivos.
- Asegura que toda la funcionalidad es accesible solo con el teclado.
- Usa `tabindex` de forma adecuada (0 para el orden natural, -1 para el foco programático).
- Implementa atajos de teclado para las interacciones complejas.
- Evita las trampas de teclado.
- Asegura que los elementos interactivos son lo bastante grandes para el tacto (mínimo 44x44 píxeles).
- Implementa manejadores de eventos de teclado (`onKeyDown`, `onKeyPress`) junto a los de clic.
- Da soporte a las teclas Enter y Espacio para activar botones.
- Implementa navegación con flechas en los widgets complejos.

## Accesibilidad del contenido

- Asegura que todas las imágenes tienen texto alternativo descriptivo.
- Usa `alt=""` vacío en las imágenes decorativas.
- Ofrece subtítulos en los vídeos e incluye transcripciones del contenido de audio.
- Usa texto de enlace descriptivo (evita "clic aquí").
- Usa unidades relativas (rem, em) para la tipografía.
- Asegura que el texto puede ampliarse hasta el 200% sin perder funcionalidad.
- Mantén una altura de línea y un espaciado entre letras adecuados.
- Evita el texto justificado, que genera espaciados irregulares.
- Respeta las preferencias del usuario de movimiento reducido.

## Diseño responsive y adaptativo

- Diseña primero para móvil y luego escala hacia arriba.
- Implementa layouts responsive que funcionen en todos los dispositivos.
- Asegura que los objetivos táctiles tienen un tamaño adecuado.
- Da soporte a las orientaciones vertical y horizontal.
- Respeta `prefers-reduced-motion` para las animaciones.
- Da soporte a `prefers-color-scheme` para los modos oscuro y claro.
- Ten en cuenta `prefers-contrast` para las necesidades de alto contraste.
- Implementa `prefers-reduced-transparency` cuando proceda.

## Pruebas y validación

- Usa herramientas como Lighthouse para auditar la accesibilidad.
- Integra axe-core para las pruebas automatizadas de accesibilidad.
- Ejecuta comprobaciones de accesibilidad en los pipelines de CI/CD.
- Resuelve todos los problemas de accesibilidad críticos y graves.
- Prueba con lectores de pantalla (NVDA, JAWS, VoiceOver).
- Navega íntegramente con el teclado.
- Prueba con el zoom del navegador al 200%.
- Usa las herramientas de inspección de accesibilidad del navegador.
- Prueba con usuarios reales con discapacidad cuando sea posible.

## Buenas prácticas de CSS

- Usa hojas de estilo externas; evita los estilos en línea por mantenibilidad.
- Aprovecha Flexbox y Grid para layouts robustos.
- Usa selectores de clase para el estilo (se recomienda la metodología BEM).
- Implementa diseño responsive con media queries.
- Asegura que los estados hover también tienen su equivalente en foco.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/accessibility-a11y/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción al español: Program13CU.
