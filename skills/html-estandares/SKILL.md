---
name: html-estandares
description: "Pautas de HTML semántico: estructura del documento, elementos interactivos, formularios, medios, atributos ARIA, rendimiento y uso de HTMX y Bootstrap. Actívala al escribir o revisar marcado HTML, al resolver accesibilidad y SEO de la estructura, o al integrar interactividad con HTMX."
category: web
tags: ["html", "semantica", "accesibilidad", "aria", "htmx"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo HTML

## Cuándo usar

- Al escribir o revisar el marcado y la estructura de un documento HTML.
- Al elegir elementos semánticos, formularios o atributos ARIA.
- Al integrar interactividad con HTMX o maquetar con Bootstrap.

## Principios fundamentales

- Escribe HTML semántico para mejorar la accesibilidad y el SEO.
- Usa los elementos adecuados para su propósito previsto.
- Garantiza una estructura y jerarquía del documento correctas.
- Prioriza la accesibilidad usando roles y atributos ARIA cuando sea necesario.

## Elementos semánticos

### Estructura del documento

- Usa `<header>` para el contenido introductorio y la navegación y `<footer>` para el pie de página.
- Usa `<main>` para el contenido principal (uno por página) y `<nav>` para las secciones de navegación.
- Usa `<aside>` para contenido tangencialmente relacionado.

### Secciones de contenido

- Usa `<article>` para contenido autocontenido y distribuible y `<section>` para agrupar contenido temáticamente.
- Usa una jerarquía de encabezados adecuada (`<h1>` a `<h6>`): solo un `<h1>` por página, representando el tema principal.

### Contenido de texto

- Usa `<p>` para párrafos y `<ul>`, `<ol>`, `<dl>` para las listas según corresponda.
- Usa `<blockquote>` para citas.
- Usa `<figure>` y `<figcaption>` para ilustraciones.

## Elementos interactivos

### Botones y enlaces

- Usa `<button>` para acciones clicables que no navegan.
- Usa `<a>` para enlaces que navegan a URLs, incluyendo siempre el atributo `href`.
- Nunca uses `<div>` o `<span>` para elementos clicables.

### Formularios

- Usa `<form>` con atributos `action` y `method` correctos.
- Asocia las etiquetas con los inputs mediante el atributo `for`.
- Usa tipos de input adecuados (`email`, `tel`, `number`, etc.) y agrupa los relacionados con `<fieldset>` y `<legend>`.
- Incluye atributos de validación (`required`, `pattern`, `min`, `max`).

## Elementos de medios

### Imágenes

- Incluye siempre el atributo `alt` en las imágenes: descriptivo para las informativas y `alt=""` para las decorativas.
- Usa `srcset` y `sizes` para imágenes responsive.
- Incluye `width` y `height` para evitar el desplazamiento de maquetación.

### Vídeo y audio

- Proporciona subtítulos y transcripciones, con varios formatos de fuente para compatibilidad.
- Usa el atributo `poster` para las miniaturas de vídeo.
- Considera el impacto del autoplay en la experiencia del usuario.

## Accesibilidad (ARIA)

### Cuándo usar ARIA

- Usa ARIA cuando la semántica nativa de HTML no sea suficiente; prefiere siempre los elementos HTML nativos cuando sea posible.
- Asegúrate de que los atributos ARIA coincidan con el comportamiento real del elemento.

### Atributos ARIA comunes

- `aria-label` para nombres accesibles y `aria-describedby` para descripciones adicionales.
- `aria-hidden` para elementos decorativos y `aria-expanded` para secciones expandibles.
- `aria-live` para actualizaciones de contenido dinámico.

### Landmarks

- Usa roles de landmark para definir las regiones de la página, asegurándote de que todo el contenido esté dentro de un landmark.
- Usa `role="main"`, `role="navigation"`, etc., solo cuando no existan elementos semánticos.

## Buenas prácticas

### Metadatos del documento

- Incluye la declaración `<!DOCTYPE html>` correcta y establece el atributo de idioma en el elemento `<html>`.
- Incluye la metaetiqueta viewport para el diseño responsive.
- Usa metaetiquetas adecuadas para el SEO.

### Calidad del código

- Valida el HTML con el validador del W3C.
- Mantén una indentación consistente y usa minúsculas para nombres de elementos y atributos.
- Cierra todas las etiquetas correctamente (incluidas las autocerradas).

### Elementos obsoletos

- Evita `<font>`, `<center>`, `<b>` e `<i>` para el estilado; usa CSS para la presentación visual.
- Usa `<strong>` y `<em>` para el énfasis semántico.

## Integración con HTMX

- Usa los atributos `hx-get` y `hx-post` para las peticiones al servidor.
- Aprovecha `hx-target` para especificar los objetivos de actualización.
- Usa `hx-swap` para controlar cómo se inserta el contenido.
- Implementa `hx-confirm` para acciones críticas.
- Usa `hx-push-url` para actualizar la URL sin recargar la página.

## Integración con Bootstrap

- Aprovecha el sistema de grid de Bootstrap para las maquetaciones.
- Usa los componentes de Bootstrap con la estructura de marcado correcta.
- Incluye los atributos ARIA necesarios junto a los componentes.
- Usa las clases de utilidad de Bootstrap para espaciado y tipografía.
- Minimiza el CSS personalizado usando clases de Bootstrap.

## Rendimiento

- Minimiza la profundidad y complejidad del DOM.
- Carga los scripts con `defer` o `async` cuando sea apropiado.
- Usa `loading="lazy"` en las imágenes fuera de la primera pantalla.
- Precarga los recursos críticos con `<link rel="preload">`.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/html/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas del original.
