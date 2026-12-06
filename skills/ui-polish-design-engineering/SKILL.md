---
name: ui-polish-design-engineering
description: "Repasa y corrige los detalles de ingeniería de diseño que hacen que una interfaz se sienta pulida: radios concéntricos, alineación óptica de iconos, bordes frente a sombras, corte de línea y números tabulares, movimiento con duración y curva, alcance de las transiciones y áreas de toque de 40-44 px. Entrega el repaso como tabla antes/después con ruta de archivo y propiedad. Úsala con 'la interfaz se ve plana', 'revisa el pulido visual', 'por qué se siente tosca' o 'faltan estados de hover y foco'."
category: diseno
tags: ["interfaz", "pulido", "css", "tipografia", "movimiento", "accesibilidad", "detalle", "revision"]
---

# Pulido de interfaz a nivel de ingeniería

Son detalles pequeños que se acumulan: por separado no se notan, juntos cambian
la sensación de acabado. Esta skill los revisa uno a uno con el cambio concreto.

## Cuándo usar

- Alguien dice que la interfaz se ve rara, plana, genérica, apretada, saltarina o
  inacabada.
- Estás construyendo controles, tarjetas, listas, paneles, navegación, formularios
  o barras de herramientas.
- Un componente necesita estados hover, active, focus, entrada, salida, carga y
  vacío.
- Toca una revisión de frontend con recomendaciones antes/después concretas.
- Frases que la activan: "pulemos esto", "se ve tosco", "revisa el detalle fino",
  "por qué no se siente premium".

Si el problema es de jerarquía y dirección visual, pasa a `diseno-ui` o
`visual-design-foundations`; si es de tokens y componentes, a
`sistemas-de-diseno`; si es de contraste y lectores de pantalla, a
`accesibilidad-a11y`.

## Radio concéntrico y alineación óptica

- Superficies redondeadas anidadas y próximas: `radio exterior = radio interior +
  padding`. Si el padding es grande, trátalas como superficies separadas en vez de
  forzar la aritmética. El objetivo es coherencia óptica, no la fórmula.
- El centrado geométrico no siempre es centrado visual. Botones con icono,
  triángulos de reproducción, flechas, estrellas e iconos asimétricos suelen
  pedir un desplazamiento pequeño.
- Arregla el SVG cuando se pueda; si no, ajusta con margen o padding a nivel de
  píxel y deja el motivo anotado.

## Bordes, sombras y contornos de imagen

- Borde para separar y para el anillo de foco; sombra en capas para dar
  profundidad a tarjetas, botones, desplegables y popovers.
- Las sombras deben ser transparentes y lo bastante sutiles para funcionar sobre
  cualquier fondo.
- Las imágenes necesitan un contorno interior tenue para que su borde no se
  funda con la superficie:

```css
img {
  outline: 1px solid rgba(0, 0, 0, 0.1);
  outline-offset: -1px;
}

@media (prefers-color-scheme: dark) {
  img {
    outline-color: rgba(255, 255, 255, 0.1);
  }
}
```

Usa negro o blanco con alfa. No tintes el contorno con la paleta de marca.

## Texto: corte de línea y números

- `text-wrap: balance` en titulares y títulos cortos.
- `text-wrap: pretty` en cuerpo corto y medio, pies, descripciones y elementos de
  lista.
- Ninguno de los dos en prosa larga, código ni contenido preformateado.
- `font-variant-numeric: tabular-nums` en contadores, cronómetros, precios, tablas
  y cualquier número que cambie en sitio.
- En macOS, si el proyecto no lo hace ya, suavizado antialiased en la raíz:

```css
html {
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
```

## Movimiento medido

- Transiciones CSS para cambios de estado: se reorientan si la intención del
  usuario cambia a mitad de animación. Los keyframes quedan para entradas
  escalonadas de una sola vez y secuencias de carga.
- Valores por defecto que funcionan: entrada combinando opacidad, un
  `translateY` pequeño y, si acaso, desenfoque; salida más corta y silenciosa
  (150 ms); pulsación con `scale(0.96)` en botones táctiles y forma de desactivar
  el movimiento si distrae; cambio de icono con fundido cruzado de opacidad,
  escala y desenfoque en vez de alternar visibilidad.
- Nunca `transition: all`. Declara las propiedades que cambian:

```css
.button {
  transition-property: transform, background-color, box-shadow;
  transition-duration: 150ms;
  transition-timing-function: ease-out;
}
```

- `will-change` solo para el tirón del primer fotograma en propiedades que el
  compositor maneja bien (`transform`, `opacity`, `filter`). Nunca
  `will-change: all`.

## Áreas de toque

- Mínimo 40x40 px por control interactivo; 44x44 px cuando el diseño lo permita.
- Si el icono visible es menor, amplía con un pseudo-elemento, pero evita que dos
  áreas ampliadas se solapen.
- El área ampliada no debe tapar contenido vecino ni cambiar el flujo.

## Cómo reportar el repaso

Tabla de antes/después, una fila por cambio real. Omite lo que revisaste y no
cambiaste.

| Principio | Antes | Después |
|---|---|---|
| Radio concéntrico | Mismo radio en padre e hijo | El padre descuenta el padding |
| Números tabulares | El contador se desplaza al cambiar de dígito | Contador con `tabular-nums` |
| Alcance de transición | `transition: all` | Propiedades declaradas una a una |

Añade ruta de archivo y propiedad cuando no se deduzcan del fragmento. Un repaso
sin rutas no es accionable.

## Errores típicos

- Aplicar el radio concéntrico con padding enorme y crear un borde doble feo.
- Centrar iconos con `margin: auto` y dejarlos dos píxeles desplazados.
- Usar sombra para separar elementos que necesitan borde, o al revés.
- Tintar el contorno de las imágenes con el color de marca.
- Poner `text-wrap: balance` en párrafos largos y romper la lectura.
- Animar con keyframes estados que necesitan reorientarse a mitad.
- Dejar `transition: all` porque "funciona igual".
- `will-change: all` en toda la hoja de estilos.
- Encoger el icono y condenar el área de toque a 20x20 px.
- Reportar "queda más limpio" sin tabla ni ruta de archivo.

## Checklist antes de entregar

1. ¿Los elementos anidados con radio quedan ópticamente coherentes?
2. ¿Los iconos están centrados a la vista y no solo por caja?
3. ¿Cada borde y cada sombra tiene un motivo declarado?
4. ¿Titulares y textos cortos evitan cortes de línea feos?
5. ¿Los números que cambian usan cifras tabulares?
6. ¿Las imágenes llevan contorno neutro cuando el fondo lo pide?
7. ¿Entrada y salida están separadas, son sutiles e interrumpibles?
8. ¿El estado pulsado se siente táctil sin exagerar el desplazamiento?
9. ¿No queda ningún `transition: all` ni `will-change: all`?
10. ¿Los controles pequeños conservan área de toque utilizable?
11. ¿El informe trae tabla antes/después con rutas y propiedades?

## Continuar el trabajo

- `sistemas-de-diseno` para convertir los valores en tokens reutilizables.
- `diseno-ui` cuando el problema es jerarquía y no acabado.
- `css-estandares` para dudas de especificación y compatibilidad.
- `accesibilidad-a11y` si el foco, el contraste o el tamaño no cumplen.
- `desarrollo-frontend` para llevar los cambios al componente real.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `ui-polish-design-engineering-3` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/make-interfaces-feel-better/SKILL.md