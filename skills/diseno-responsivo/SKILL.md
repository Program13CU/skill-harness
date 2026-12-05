---
name: diseno-responsivo
description: "Directrices de diseño web responsive (enfoque mobile-first, layouts flexibles, media queries, imágenes adaptativas y objetivos táctiles); actívala al maquetar o revisar una interfaz para que funcione en cualquier tamaño de pantalla."
category: diseno
tags: ["responsive", "mobile-first", "media-queries", "css-grid", "imagenes-responsive"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---
# Diseño responsive

## Cuándo usar

- Al maquetar una página o componente que debe funcionar en varios tamaños de pantalla.
- Al revisar una interfaz que se rompe o desborda en móvil.
- Al definir breakpoints, escalas tipográficas fluidas o rejillas adaptables.
- Al optimizar imágenes para distintas densidades y anchos de pantalla.
- Al verificar ventanas gráficas, objetivos táctiles y zoom.

## Principios básicos

- Escribe HTML semántico para mejorar accesibilidad y SEO.
- Usa CSS para los estilos, evitando estilos en línea.
- Asegura el diseño responsive con media queries y layouts flexibles.
- Prioriza la accesibilidad usando roles y atributos ARIA.
- Diseña mobile-first y luego mejora para pantallas mayores.

## Enfoque mobile-first

- Empieza con los estilos para la ventana gráfica más pequeña.
- Añade complejidad mediante mejora progresiva.
- Los estilos base deben funcionar sin media queries.
- Las media queries añaden características para pantallas mayores.
- Ventajas: obliga a priorizar el contenido esencial, mejora el rendimiento en móviles, garantiza que la funcionalidad básica funciona en todas partes y reduce la complejidad del CSS y los problemas de especificidad.

```css
/* Estilos base para móvil */
.container { padding: 1rem; }
/* Tablet y superior */
@media (min-width: 768px) { .container { padding: 2rem; } }
/* Escritorio y superior */
@media (min-width: 1024px) { .container { max-width: 1200px; margin: 0 auto; } }
```

## Layouts flexibles

- **Flexbox**: para layouts unidimensionales (fila o columna); aprovecha `flex-wrap` para el ajuste responsive, usa `gap` para un espaciado consistente y combínalo con media queries para cambiar el layout.
- **CSS Grid**: para layouts bidimensionales; aprovecha `auto-fit` y `auto-fill` para rejillas responsive, usa `minmax()` para dimensionar pistas de forma flexible y combina unidades `fr` con mínimos fijos.
- **Container queries**: estiliza los componentes según el tamaño de su contenedor y no de la ventana gráfica; úsalas para componentes realmente reutilizables y declara los contenedores con `container-type`.

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1rem;
}
```

## Tipografía responsive

- Usa `clamp()` para tamaños de fuente responsive, con valores mínimo, preferido y máximo.
- Evita texto demasiado pequeño en móvil o demasiado grande en escritorio.
- Usa `rem` para tipografía escalable, basado en la configuración del navegador del usuario.
- Usa `em` para tamaños relativos al componente.
- Evita valores fijos en `px` para tamaños de fuente.

```css
h1 { font-size: clamp(1.5rem, 4vw + 1rem, 3rem); }
```

## Imágenes responsive

- Usa `srcset` para ofrecer varias resoluciones de imagen.
- Usa `sizes` para indicar el tamaño de visualización en cada breakpoint.
- Deja que el navegador elija la imagen óptima.
- Usa `<picture>` para dirección de arte (recortes distintos según el tamaño), con respaldo en `<img>` y atributos `media` por breakpoint.
- Incluye los atributos `width` y `height` para evitar layout shift.
- Usa `loading="lazy"` en las imágenes bajo el pliegue y considera `aspect-ratio`.

```html
<img
  src="image-800.jpg"
  srcset="image-400.jpg 400w, image-800.jpg 800w, image-1200.jpg 1200w"
  sizes="(max-width: 600px) 100vw, (max-width: 1000px) 50vw, 800px"
  alt="Descripción"
>
```

## Media queries

- Breakpoints comunes: 320px (móviles pequeños), 480px (móviles grandes), 768px (tablets), 1024px (portátiles y escritorios), 1280px (pantallas grandes) y 1536px (extra grandes).
- Usa `@supports` para la detección de características y ofrece respaldos para las no soportadas.
- Preferencias: `prefers-color-scheme` (modo oscuro o claro), `prefers-reduced-motion` (animación) y `prefers-contrast` (contraste).

```css
@media (min-width: 320px) { }  /* móviles pequeños */
@media (min-width: 480px) { }  /* móviles grandes */
@media (min-width: 768px) { }  /* tablets */
@media (min-width: 1024px) { } /* portátiles y escritorios */
@media (min-width: 1280px) { } /* pantallas grandes */
@media (min-width: 1536px) { } /* extra grandes */
```

## Objetivos táctiles

- Mínimo 44x44 píxeles para los objetivos táctiles.
- Deja un espaciado adecuado entre objetivos.
- Ten en cuenta las zonas de alcance del pulgar en móvil.
- No dependas únicamente de los estados hover.
- Ofrece alternativas táctiles para las interacciones con hover.
- Usa `@media (hover: hover)` para dispositivos con puntero.

## Configuración de la ventana gráfica

- Incluye siempre la metaetiqueta viewport: `<meta name="viewport" content="width=device-width, initial-scale=1">`.
- No desactives el escalado del usuario (evita `user-scalable=no`).
- Prueba con el zoom por pellizco activado.
- Asegura que el contenido es usable al 200% de zoom.

## Pruebas

- Usa la emulación de dispositivos de las herramientas de desarrollo del navegador.
- Prueba en dispositivos reales cuando sea posible.
- Usa Lighthouse para auditar el rendimiento y los validadores del W3C para la calidad del código.
- Lista de comprobación: prueba en varios tamaños de ventana gráfica, en orientación horizontal y vertical, con entrada táctil y con ratón, con navegación por teclado y con el zoom del navegador; verifica que las imágenes cargan los tamaños adecuados, la legibilidad de la tipografía y que los objetivos táctiles son suficientes.

## Consideraciones de rendimiento

- Inserta en línea el CSS crítico de la parte superior y aplaza las hojas de estilo no críticas.
- Minimiza los recursos que bloquean el renderizado.
- Comprime las imágenes de forma adecuada y usa formatos modernos (WebP, AVIF).
- Aplica lazy load al contenido bajo el pliegue.
- Considera estrategias de carga responsive.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/responsive-design/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción al español: Program13CU.
