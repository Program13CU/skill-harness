---
name: visual-design-foundations
description: "Sistemas visuales coherentes y accesibles para interfaces: escala tipográfica modular, escala de espaciado de 8 puntos, tokens de color semánticos, contraste WCAG, modo oscuro, tipografía fluida con clamp(), carga de fuentes sin saltos e iconografía, con los valores listos para pegar en CSS o Tailwind. Úsala cuando pidas 'define los tokens de diseño', 'monta la escala tipográfica', 'revisa el contraste de esta paleta', 'crea el sistema de espaciado' o 'prepara el modo oscuro'."
category: diseno
tags: ["diseno-visual", "tipografia", "espaciado", "color", "contraste", "wcag", "iconos", "tokens"]
---

# Fundamentos de diseño visual

## Cuándo usar

- Definir los tokens de diseño de un proyecto nuevo.
- Crear o ajustar la escala de espaciado y de tamaños.
- Elegir y emparejar tipografías, y fijar sus alturas de línea.
- Construir una paleta accesible y verificar sus contrastes.
- Diseñar el sistema de iconos o implementar modo oscuro y tematización.

Si el encargo es la arquitectura del sistema de componentes y su documentación, pasa a `sistemas-de-diseno`; si es accesibilidad de producto (teclado, lectores de pantalla, ARIA), pasa a `accesibilidad-a11y`; si es la dirección de una interfaz concreta, pasa a `diseno-ui` o `diseno-ux`.

## Escala tipográfica y alturas de línea

Escala modular por proporción: cada paso multiplica al anterior. Los valores van de 12 a 48 px.

```css
:root {
  --font-size-xs: 0.75rem; --font-size-sm: 0.875rem; --font-size-base: 1rem;
  --font-size-lg: 1.125rem; --font-size-xl: 1.25rem; --font-size-2xl: 1.5rem;
  --font-size-3xl: 1.875rem; --font-size-4xl: 2.25rem; --font-size-5xl: 3rem;
}
```

| Tipo de texto | Altura de línea |
|---|---|
| Titulares | 1.1 - 1.3 |
| Texto de cuerpo | 1.5 - 1.7 |
| Etiquetas de interfaz | 1.2 - 1.4 |

## Sistema de espaciado de 8 puntos

El estándar del sector: cada valor es múltiplo de 4 u 8 px, así que las piezas encajan sin números mágicos.

```css
:root {
  --space-1: 0.25rem; --space-2: 0.5rem; --space-3: 0.75rem;
  --space-4: 1rem; --space-5: 1.25rem; --space-6: 1.5rem;
  --space-8: 2rem; --space-10: 2.5rem; --space-12: 3rem; --space-16: 4rem;
}
```

## Tokens de color semánticos

Nombra por función, no por apariencia: el mismo token debe servir en claro y en oscuro.

| Token | Valor | Token | Valor |
|---|---|---|---|
| primary | #2563eb | success | #16a34a |
| primary-hover | #1d4ed8 | warning | #ca8a04 |
| primary-active | #1e40af | error | #dc2626 |
| gray-50 | #f9fafb | info | #0891b2 |
| gray-100 | #f3f4f6 | gray-600 | #4b5563 |
| gray-200 | #e5e7eb | gray-700 | #374151 |
| gray-300 | #d1d5db | gray-800 | #1f2937 |
| gray-400 | #9ca3af | gray-500 | #6b7280 |
| gray-900 | #111827 | | |

## Contraste WCAG y modo oscuro

| Elemento | Mínimo exigido |
|---|---|
| Texto de cuerpo | 4.5:1 (AA) |
| Texto grande (18 px o más) | 3:1 (AA) |
| Componentes de interfaz | 3:1 (AA) |
| Nivel reforzado | 7:1 (AAA) |

```css
:root {
  --bg-primary: #ffffff; --bg-secondary: #f9fafb; --border: #e5e7eb;
  --text-primary: #111827; --text-secondary: #6b7280;
}
[data-theme="dark"] {
  --bg-primary: #111827; --bg-secondary: #1f2937; --border: #374151;
  --text-primary: #f9fafb; --text-secondary: #9ca3af;
}
```

Comprueba el contraste antes de dar la paleta por buena: luminancia relativa con corrección gamma y relación `(claro + 0.05) / (oscuro + 0.05)`, comparada contra la tabla anterior.

## Tokens en Tailwind

```js
// tailwind.config.js
module.exports = {
  theme: { extend: {
    fontFamily: {
      sans: ["Inter", "system-ui", "sans-serif"],
      mono: ["JetBrains Mono", "monospace"],
    },
    fontSize: {
      xs: ["0.75rem", { lineHeight: "1rem" }], sm: ["0.875rem", { lineHeight: "1.25rem" }],
      base: ["1rem", { lineHeight: "1.5rem" }], lg: ["1.125rem", { lineHeight: "1.75rem" }],
      xl: ["1.25rem", { lineHeight: "1.75rem" }], "2xl": ["1.5rem", { lineHeight: "2rem" }],
    },
    colors: { brand: { 50: "#eff6ff", 500: "#3b82f6", 600: "#2563eb" } },
    spacing: { 18: "4.5rem", 88: "22rem" },
  } },
};
```

## Tipografía fluida y carga de fuentes

```css
h1 { font-size: clamp(2rem, 5vw + 1rem, 3.5rem); line-height: 1.1; }
p  { font-size: clamp(1rem, 2vw + 0.5rem, 1.125rem); line-height: 1.6; max-width: 65ch; }
@font-face {
  font-family: "Inter"; src: url("/fonts/Inter.woff2") format("woff2");
  font-display: swap; font-weight: 400 700;
}
```

Emparejamientos seguros: Inter con Inter (una familia); Playfair Display con Source Sans Pro (contraste); Space Grotesk con IBM Plex Sans (geométrica).

## Iconografía, espaciado de componentes y ritmo vertical

Escala de iconos: 12, 16, 20, 24 y 32 px. El componente recibe nombre y tamaño y pinta un SVG que oculta los iconos decorativos a la tecnología de asistencia.

- Relleno de tarjeta: 16-24 px.
- Separación entre secciones: 32-64 px.
- Separación entre campos de formulario: 16-24 px.
- Relleno de botón: 8-16 px en vertical, 16-24 px en horizontal.
- Separación entre icono y texto: 8 px.

```css
.prose > * + *  { margin-top: var(--space-4); }
.prose > h2 + * { margin-top: var(--space-2); }
.prose > * + h2 { margin-top: var(--space-8); }
```

## Errores típicos

- Espaciados inconsistentes por no usar una escala definida.
- Contraste insuficiente que incumple los mínimos WCAG.
- Sobrecarga de fuentes: demasiadas familias o pesos.
- Números mágicos en lugar de tokens.
- Estados incompletos: falta hover, foco o deshabilitado.
- Modo oscuro improvisado al final, en vez de planificado desde el principio.
- Colores nombrados por apariencia, que se rompen al cambiar de tema.
- Iconos sin tamaño del sistema, cada uno a su medida.

## Checklist antes de entregar

1. ¿Todos los tamaños salen de la escala tipográfica y de la de espaciado?
2. ¿Cada tipo de texto tiene su altura de línea según la tabla?
3. ¿El contraste de texto, texto grande y componentes cumple AA?
4. ¿Los tokens de color están nombrados por función y no por apariencia?
5. ¿El modo oscuro redefine tokens y no reglas sueltas?
6. ¿La familia tipográfica se limita a dos o tres pesos como máximo?
7. ¿Los iconos usan el mismo conjunto de tamaños y ocultan los decorativos?
8. ¿Se documentan las decisiones en una guía viva, no solo en el chat?
9. ¿Se respetó el ancho de línea de lectura (en torno a 65 caracteres)?
10. ¿Se derivó a otra skill cuando el encargo era de componentes, accesibilidad o dirección de interfaz?

## Continuar el trabajo

- `sistemas-de-diseno` para convertir estos tokens en sistema de componentes.
- `accesibilidad-a11y` para la auditoría completa más allá del color.
- `iconos-e-imagenes` para producir el conjunto de iconos y recursos.
- `diseno-ui` y `diseno-ux` para aplicar los fundamentos a pantallas concretas.
- `tailwindcss-estandares` y `css-estandares` para la implementación.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `visual-design-foundations` del repositorio
**wshobson/agents** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/wshobson/agents/HEAD/plugins/ui-design/skills/visual-design-foundations/SKILL.md
