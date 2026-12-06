---
name: waitlist-landing-page-generator
description: "Construye una landing de preventa de una sola página con captura de correo, logotipo de marca y una única llamada a la acción, partiendo de una plantilla endurecida y de los colores, tipografías y reglas de DESIGN.md. Actívala con 'haz una waitlist', 'landing de preventa', 'página de próximamente' o 'página para captar correos'."
category: marketing
tags: ["landing", "waitlist", "preventa", "captura-correo", "marca", "conversion"]
---

# Landing de preventa con captura de correo

Una página de preventa es la primera impresión de un producto que aún no existe.
Esta skill monta una entrada honesta y enfocada: identidad de marca, qué se está
construyendo y un único camino para apuntarse a la lista. Sin cuenta atrás, sin
prueba social inventada y sin tácticas de presión.

## Cuándo usar

- Lanzamiento de producto, beta cerrada o acceso anticipado que necesita lista de espera.
- Página "próximamente" para validar interés antes de construir.
- Proyecto independiente que quiere captar correos con una sola acción.
- Hay que rehacer una landing existente que acumula botones, enlaces y ruido.

Si el objetivo es una página de producto con precios y varias secciones, esto no
es la herramienta: deriva a `desarrollo-frontend` o `diseno-ui`. Para el
posicionamiento y el texto, a `gestion-seo` y `redes-sociales`.

## Base obligatoria: DESIGN.md y plantilla

1. **Lee `DESIGN.md`** y extrae el sistema de color, el emparejamiento
   tipográfico y las reglas de espaciado. Si no existe, pídelo al usuario antes
   de continuar: la página vive o muere por su coherencia con la marca.
2. **Copia `assets/template.html` a `index.html`** y trabaja sobre esa copia. La
   plantilla ya trae la maquetación, la estructura del formulario, la
   decoración, los estilos de foco y el andamiaje de accesibilidad.
3. **No escribas HTML desde cero ni te salgas de esa estructura.** Sustituir
   plantilla por maquetación propia descalifica el resultado.

## Reemplazo de tokens

Cada marcador `{{TOKEN}}` de la plantilla se sustituye por un valor validado.

| Token | Variable CSS | Contenido |
|---|---|---|
| `{{BG_EXPRESSION}}` | `--bg` | Fondo de la página. |
| `{{FG_EXPRESSION}}` | `--fg` | Texto y formas principales. |
| `{{ACCENT_EXPRESSION}}` | `--accent` | Insignia de marca y botón. |
| `{{DECO_EXPRESSION}}` | `--deco` | Decoración primaria. |
| `{{STRIPE_EXPRESSION}}` | `--deco-stripe` | Franja de acento. |
| `{{BORDER_EXPRESSION}}` | `--input-border` | Bordes del campo de correo. |
| `{{SUCCESS_EXPRESSION}}` | `--success` | Mensaje de confirmación. |
| `{{BTN_LABEL_EXPRESSION}}` | `--btn-label` | Texto del botón, con contraste AA. |
| `{{TICKER_BG_EXPRESSION}}` | `--ticker-bg` | Fondo del carrusel animado. |
| `{{TICKER_FG_EXPRESSION}}` | `--ticker-fg` | Texto del carrusel. |
| `{{DECO_STROKE_EXPRESSION}}` | `--deco-stroke` | Trazos SVG, opacidad 12-15 %. |
| `{{LOGO_SHADOW_EXPRESSION}}` | `--logo-shadow` | Sombra del contenedor del logo. |
| `{{LOGO_FG_EXPRESSION}}` | `--logo-fg` | Iniciales del logo sobre el acento. |

- `--success` sale de `DESIGN.md`; el único valor de reserva admitido es `#2D6A4F`.
- Los tokens de color solo aceptan `#hex`, `rgb`/`rgba`, `hsl`/`hsla`, `oklch` o
  `color-mix()` con variables locales. Se rechaza de plano cualquier valor con
  `;`, `{}`, `<`, `>`, comentarios, `@`, `url(` o referencias externas.
- No envuelvas los colores en comillas ni añadas almohadillas que no estén.
- Los nombres de fuente (`{{DISPLAY_FONT_CSS}}`, `{{BODY_FONT_CSS}}`) se
  insertan tal cual en `--font-display` y `--font-body`, ya entrecomillados si
  llevan espacios. No añadas comillas extra.
- En las URL de Google Fonts, los espacios van como `+` (`DM+Sans`,
  `IBM+Plex+Serif`) y la URL debe estar bien formada antes de insertarla.

## Escapado y sanitización

- **Texto** (`{{PRODUCT_NAME}}`, `{{TAGLINE}}`): escapa `<`, `>`, `&`, `"` y `'`
  antes de escribir en nodos de texto o en valores de atributo.
- **Marca** (`{{LOGO_MARK}}`): por defecto, iniciales escapadas. Un SVG en línea
  solo entra tras sanearlo con lista blanca estricta: fuera `<script>`,
  manejadores `on*`, `<foreignObject>` y referencias externas (`href`,
  `xlink:href`, `url(`). Si no se puede sanear con seguridad, vuelve a las
  iniciales escapadas. Nunca emitas HTML arbitrario sin sanear.
- El SVG debe escalar sin deformarse dentro de su contenedor.
- Sin `lorem ipsum` ni texto de relleno: el titular y el cuerpo salen de
  `product_name` y `tagline`.

## Layout responsive

| Ancho | Comportamiento |
|---|---|
| 375 px | Formulario en una columna, logo a 40 px, decoración comprimida, sin scroll horizontal. |
| 768 px | Dos columnas con aire suficiente. |
| 1440 px o más | Contenido centrado con espacio generoso. |

Comprueba a 375×667 y 390×844 que el campo de correo y el botón se ven completos,
sin recortes. El desbordamiento vertical se desplaza; nunca se oculta.

## Puertas P0 (obligatorias)

Antes de emitir, verifica en `references/checklist.md`:

- **Una sola llamada a la acción**: el formulario de correo es el único elemento
  interactivo. Sin navegación, sin botones secundarios, sin enlaces sociales.
- **Sin anti-patrones**: ni cuenta atrás, ni prueba social falsa, ni emojis, ni relleno.
- **Sin scroll horizontal a 375 px**.
- **Formulario**: dos campos (nombre opcional, correo obligatorio), el correo con
  `type="email"` y `required`, sin `novalidate` y con guarda `checkValidity()`.
- **Mensaje de éxito** con `role="status"` o `aria-live="polite"`.
- **Color**: todo sale de `DESIGN.md`; la única excepción es `#2D6A4F`.
- **Token seguro**: texto escapado, colores con la gramática estricta, fuentes
  con la URL codificada y marca saneada.
- **Si falla una puerta P0, no se emite.** Corrige y vuelve a validar.

## Puertas P1 (calidad)

- El héroe se distingue visualmente y queda por encima del pliegue.
- El botón de envío tiene estados hover y activo.
- La validación del formulario da retroalimentación clara.
- La página se desplaza sin recortes en todos los anchos móviles y la llamada a
  la acción se ve sin hacer scroll.
- La animación del carrusel respeta `prefers-reduced-motion: reduce`.
- Todos los elementos interactivos tienen foco visible con `outline`.
- El teclado llega a cada campo con Tab y envía con Enter.
- Contraste WCAG AA de 4.5:1 o más en texto de cuerpo y etiqueta del botón.
- El logo tiene `alt` o `aria-label`; el carrusel lleva `aria-hidden="true"`.
- `<html lang="">` está relleno con el idioma correcto.

## Decoración y contenido

- La zona inferior decora sin distraer: opacidad baja, trazos suaves, animación discreta.
- Ningún degradado puede ocupar más del 20 % de la altura de la ventana.
- Espiral, franja, rejilla y carrusel usan solo colores de `DESIGN.md`.
- Dos fuentes como máximo: una de titular y una de cuerpo, con tamaños coherentes.

## Errores típicos

- Escribir el HTML desde cero en lugar de partir de la plantilla.
- Añadir una segunda llamada a la acción "por si acaso".
- Colar un hexadecimal que no está en `DESIGN.md`.
- Meter el nombre del producto sin escapar en el HTML.
- Insertar un SVG de logo sin sanear porque venía del usuario.
- Dejar el carrusel animándose con movimiento reducido activado.
- Ocultar el desbordamiento vertical y cortar el formulario en móvil.
- Usar emojis como iconos o inventar cifras de usuarios apuntados.
- Generar con un `lang` en inglés una página en español.

## Checklist antes de entregar

1. ¿Se leyó `DESIGN.md` y todos los colores salen de ahí?
2. ¿El HTML parte de `assets/template.html` copiado a `index.html`?
3. ¿Se sustituyeron solo los marcadores, sin tocar la estructura?
4. ¿Hay una sola llamada a la acción y ningún enlace secundario?
5. ¿El correo es `required`, sin `novalidate` y con guarda `checkValidity()`?
6. ¿El mensaje de éxito tiene `role="status"`?
7. ¿Se probó a 375×667 y 390×844 sin scroll horizontal ni recortes?
8. ¿Se verificó el contraste AA del texto de cuerpo y del botón?
9. ¿El carrusel se detiene con `prefers-reduced-motion` y lleva `aria-hidden`?
10. ¿Todo el texto del usuario está escapado y la marca saneada?
11. ¿Se pasaron todas las puertas P0 antes de emitir el artefacto?
12. Si hubo cambios posteriores, ¿se volvió a validar el P0 antes de reemitir?

## Continuar el trabajo

- `desarrollo-frontend` para integrar la página en la aplicación real.
- `diseno-ui` para revisar jerarquía visual y sistema de componentes.
- `html-estandares` para el marcado y la semántica del documento.
- `gestion-seo` para los metadatos y la indexación de la página.
- `diseno-responsivo` para los puntos de ruptura y el comportamiento en móvil.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `waitlist-landing-page-generator` del repositorio
**nexu-io/open-design** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/nexu-io/open-design/HEAD/plugins/_official/examples/waitlist-page/SKILL.md
