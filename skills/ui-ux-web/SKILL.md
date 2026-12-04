---
name: ui-ux-web
description: "Disena y audita interfaces web con sistema de diseno, tokens, escala tipografica, accesibilidad AA y responsive real. Usala para crear o rediseñar una landing, dashboard o app web, para criticar una UI existente, y para pasar de un diseno de Figma a componentes con Tailwind o shadcn."
category: diseno
tags: ["ui", "ux", "design system", "tailwind", "shadcn", "figma", "accesibilidad"]
---

# Diseno web UI/UX

## Cuando usar
- Crear o redisenar una interfaz web (landing, dashboard, app, formularios).
- Auditar una UI existente: jerarquia, contraste, densidad, consistencia.
- Convertir un diseno de Figma en componentes reales.
- Definir un sistema de diseno reutilizable.

## Proceso
1. **Objetivo y usuario primero**: que tarea tiene que completar y en cuantos pasos.
   Sin esto, cualquier paleta es decoracion.
2. **Arquitectura de informacion**: que se ve en el primer scroll, que se pliega en
   acordeon, que se va a otra pagina.
3. **Tokens antes que pantallas**: color, espaciado, radio, sombra, tipografia.
   Una sola fuente de verdad; los componentes solo consumen tokens.
4. **Componentes** de lo pequeno a lo grande: boton, input, badge, card, tabla, modal.
5. **Estados**: vacio, cargando (skeleton), error, sin permisos, exito. La mayoria de las
   UIs fallan justo aqui.
6. **Responsive real**: 360, 768, 1280, 1536. Prueba con texto al 200 %.

## Tokens minimos
```
--space: 4px (escala 1,2,3,4,6,8,12,16)
--radius: 6 / 10 / 16
--font-body: 16px/1.5   --font-h1: clamp(28px, 4vw, 44px)
--color-bg / --color-surface / --color-text / --color-muted / --color-accent
--color-danger / --color-warning / --color-success
```
- Nombra por funcion (`--color-danger`), no por valor (`--red-500`) en el uso; guarda la
  paleta cruda aparte.
- Modo oscuro = otro mapa de tokens, no otra hoja de estilos.

## Reglas visuales
- **60/30/10** de color: fondo dominante, superficie secundaria, acento escaso.
- **Linea de lectura**: maximo ~75 caracteres (`max-width: 65ch`).
- **Contraste**: 4.5:1 texto, 3:1 iconos y bordes de control. Verifica, no estimes.
- **Foco visible**: `:focus-visible` con anillo de 2 px y offset. Nunca `outline: none`
  sin sustituto.
- **Movimiento con proposito**: 150-250 ms, `ease-out`, y respeta
  `prefers-reduced-motion`.
- **Densidad**: en dashboards, filas de 36-44 px; en marketing, bloques de 80-120 px.

## Accesibilidad (minimo verificable)
- HTML semantico: `button` es boton, `a` es enlace, un solo `h1` y jerarquia sin saltos.
- Todo control tiene etiqueta (`label` asociado o `aria-label`).
- Imagenes decorativas con `alt=""`; informativas con texto util.
- Navegacion completa con teclado y orden de tab logico.
- Formularios con error junto al campo y resumen al principio.

## De Figma a codigo
- Exporta variables de Figma como tokens (JSON) y mapealas 1:1 a CSS.
- Con Tailwind: define los tokens en `theme.extend`, no valores sueltos en clases.
- Con shadcn/ui: instala el componente y adaptalo por tokens; no lo reescribas entero.
- Verifica pixel a pixel solo en los puntos de ruptura acordados.

## Errores tipicos
- Gradientes y sombras como sustituto de jerarquia.
- Texto gris claro sobre blanco "porque queda limpio".
- Iconos sin etiqueta en acciones criticas.
- Modales que no atrapan el foco ni se cierran con Esc.
- Tablas que se desbordan en movil sin alternativa de tarjetas.

## Referencias
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Tailwind: https://tailwindcss.com/docs
- shadcn/ui: https://ui.shadcn.com/docs