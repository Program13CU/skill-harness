---
name: sistemas-de-diseno
description: "Guía completa para crear y mantener sistemas de diseño (tokens, componentes, Storybook, accesibilidad y gobernanza); actívala al montar una librería de componentes, definir design tokens, implementar theming o establecer gobernanza de UI."
category: diseno
tags: ["sistema-de-diseno", "design-tokens", "componentes", "storybook", "gobernanza"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---
# Sistemas de diseño

Directrices para crear y mantener sistemas de diseño que garanticen consistencia visual, cumplimiento de accesibilidad y una arquitectura de componentes escalable en los productos digitales.

## Cuándo usar

- Al crear design tokens o cambiar la escala de color, tipografía o espaciado.
- Al montar o ampliar una librería de componentes reutilizables.
- Al implementar theming (modo claro/oscuro) y personalización.
- Al establecer procesos de gobernanza, contribución y versionado de UI.
- Al auditar la consistencia visual de un producto existente.

## Flujo de trabajo: montar un sistema de diseño

1. **Auditar la UI existente** — Inventaría componentes, colores, tipografía y espaciado de todo el producto para detectar inconsistencias y patrones reutilizables.
2. **Definir los design tokens** — Establece tokens primitivos (colores, espaciado, tipografía, sombras) como propiedades personalizadas de CSS o en un formato de tokens (por ejemplo, Style Dictionary) que actúe como única fuente de verdad.
3. **Construir los componentes base** — Crea componentes atómicos (Button, Input, Text, Icon) que consuman los design tokens y expongan una API de props clara con tipos de TypeScript.
4. **Componer patrones y layouts** — Ensambla los componentes atómicos en patrones de orden superior (formularios, tarjetas, navegación) con guías de uso documentadas.
5. **Configurar documentación y Storybook** — Configura Storybook con historias para cada variante, estado y anotación de accesibilidad. Publícalo como guía de estilo viva.
6. **Integrar pruebas y gobernanza** — Añade pruebas de regresión visual (por ejemplo, Chromatic), linting de accesibilidad (por ejemplo, axe-core) y un proceso de contribución y revisión para componentes nuevos.
7. **Publicar e iterar** — Publica la librería como paquete versionado, recoge feedback de los consumidores y realiza auditorías periódicas de accesibilidad y rendimiento.

## Elementos fundacionales
### Sistema de color
- Define colores primarios, secundarios y de acento; incluye colores semánticos para éxito, advertencia, error e información; asegura que todas las combinaciones cumplan el contraste WCAG; documenta las guías de uso y sus contextos; ofrece variantes para modo claro y oscuro.
### Tipografía
- Establece una escala tipográfica con ratios consistentes; define las familias para encabezados y cuerpo; fija estándares de altura de línea y espaciado entre letras; documenta los pesos de fuente y su uso; asegura la legibilidad en todos los tamaños de pantalla.
### Sistema de espaciado
- Define una escala consistente (4px, 8px, 16px, 24px, etc.); crea primitivas de layout para los patrones comunes; documenta las convenciones de márgenes y rellenos; asegura un comportamiento responsive; usa propiedades personalizadas de CSS para el mantenimiento.
### Iconos e imágenes
- Mantén un estilo y un tamaño de icono consistentes; define la rejilla del icono y los grosores de trazo; documenta las convenciones de nombres; optimiza los recursos para el rendimiento web; ofrece varios formatos cuando sea necesario (SVG, PNG).

## Arquitectura de componentes
### Estructura
- Crea componentes atómicos y reutilizables; define APIs claras (props/atributos); documenta variantes y estados; asegura que sean accesibles por defecto; ofrece convenciones de nombres claras.
### Estados y variantes
- Estados: por defecto, hover, focus (teclado), activo/pulsado, deshabilitado, de carga y de error.
- Variantes: de tamaño (pequeño, mediano, grande), de color/tema, de layout y contextuales.

## Requisitos de accesibilidad

- Sigue las pautas WCAG 2.1 AA como mínimo.
- Usa elementos HTML semánticos.
- Ofrece etiquetas ARIA cuando hagan falta.
- Garantiza la navegación por teclado.
- Prueba con lectores de pantalla.
- Mantén los ratios de contraste de color.
- Respeta las preferencias de movimiento reducido.

## Estándares de documentación

- **Componentes**: propósito y casos de uso, referencia de props/API, ejemplos de código, qué hacer y qué no, notas de accesibilidad y componentes relacionados.
- **Patrones**: cuándo usarlo, desglose de la anatomía, especificaciones de comportamiento, consideraciones responsive y casos límite.

## Directrices de implementación

- **Arquitectura CSS**: usa propiedades personalizadas para los tokens, clases de utilidad para los patrones comunes, BEM o convención similar, especificidad manejable y soporte de theming.
- **Librerías de componentes**: agnósticas de framework cuando sea posible, exportaciones tree-shakeable, soporte de TypeScript, cobertura de pruebas completa e integración con Storybook.

## Gobernanza

- **Contribución**: cómo proponer componentes nuevos, proceso de revisión y aprobación, estrategia de versionado, política de cambios disruptivos y proceso de deprecación.
- **Mantenimiento**: auditorías de accesibilidad periódicas, monitorización del rendimiento, pruebas entre navegadores, actualización de la documentación e incorporación del feedback de la comunidad.

## Design tokens

Categorías: colores, tipografía (tamaños, pesos, alturas de línea), espaciado, radio de borde, sombras, breakpoints, duraciones de animación y valores de z-index.

```css
:root {
  --color-primary-500: #0066cc;   /* colores */
  --color-neutral-100: #f5f5f5;
  --space-1: 4px; --space-2: 8px; --space-4: 16px;   /* espaciado */
  --font-size-sm: 0.875rem; --font-size-base: 1rem; --font-size-lg: 1.125rem;
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);   /* sombras */
  --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
}
```
### Ejemplo: botón de React que consume los tokens

```tsx
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary" | "danger";
  size?: "sm" | "md" | "lg";
  loading?: boolean;
}
const sizeStyles = {
  sm: { padding: "var(--space-1) var(--space-2)", fontSize: "var(--font-size-sm)" },
  md: { padding: "var(--space-2) var(--space-4)", fontSize: "var(--font-size-base)" },
  lg: { padding: "var(--space-3) var(--space-6)", fontSize: "var(--font-size-lg)" },
};
export const Button: React.FC<ButtonProps> = ({ variant = "primary", size = "md",
  loading = false, disabled, children, ...props }) => (
  <button
    style={{ ...sizeStyles[size], backgroundColor: `var(--color-${variant}-500)`,
      color: "var(--color-neutral-100)", borderRadius: "var(--radius-md)",
      boxShadow: "var(--shadow-sm)", cursor: disabled || loading ? "not-allowed" : "pointer",
      opacity: disabled ? 0.5 : 1 }}
    disabled={disabled || loading} aria-busy={loading} {...props}>
    {loading ? "Loading…" : children}
  </button>
);
```
### Ejemplo: configuración de Storybook

```ts
// .storybook/preview.ts
import "../src/tokens.css"; // importa los design tokens globalmente
export default {
  parameters: {
    a11y: { element: "#storybook-root" },
    backgrounds: { default: "light",
      values: [{ name: "light", value: "#ffffff" }, { name: "dark", value: "#1a1a1a" }] },
  },
};
```

## Aseguramiento de calidad

- Pruebas de regresión visual, pruebas automatizadas de accesibilidad y pruebas entre navegadores.
- Medición comparativa del rendimiento, pruebas unitarias de componentes y pruebas de integración.

Al hacer evolucionar el sistema de diseño, valida los cambios contra WCAG 2.1 AA, ejecuta las pruebas de regresión visual y asegúrate de que las actualizaciones de tokens se propagan a todas las aplicaciones consumidoras.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/design-systems/SKILL.md
- Licencia: Apache-2.0. Autor original: Mindrally. Traducción al español: Program13CU.
