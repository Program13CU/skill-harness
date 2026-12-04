---
name: iconos-e-imagenes
description: "Crea y prepara iconos, logos e imagenes para producto: SVG limpio con rejilla y trazo consistentes, sets multi-resolucion (SVG/PNG/ICO/WebP), y generacion o retoque de imagenes. Usala al necesitar un icono nuevo, un favicon, un set coherente, o al convertir y optimizar imagenes para web y escritorio."
category: diseno
tags: ["iconos", "svg", "logo", "favicon", "imagenes", "optimizacion"]
---

# Iconos e imagenes

## Cuando usar
- Hace falta un icono nuevo o un set coherente para una app.
- Hay que generar favicon, icono de escritorio (.ico) o imagenes de marca.
- Hay que optimizar imagenes (peso, formato, tamano) para web o app.
- Hay que generar o retocar una imagen con IA y dejarla usable.

## Iconos: reglas de construccion
- **Rejilla de 24x24** (o 20/16 para UI densa) con margen interior de 2 px.
- **Trazo de 2 px** constante, `stroke-linecap="round"`, `stroke-linejoin="round"`,
  `fill="none"` salvo detalle intencional.
- **`viewBox="0 0 24 24"`**, sin `width`/`height` fijos: el tamano lo pone el CSS.
- **`currentColor`** en `stroke`/`fill` para que herede el color del texto.
- Geometria simple: circulos, rectas y arcos; evita curvas a mano alzada.
- Un icono debe leerse a 16 px. Si a 16 no se entiende, se simplifica.

## Set minimo para una app
`home, search, plus, close, check, chevron, settings, user, bell, trash, edit, download,
upload, info, warning, error, success, external-link, copy, refresh`
- Nombres en kebab-case y un solo estilo (outline **o** relleno, no mezclados).
- Guarda cada icono como fichero suelto y genera un sprite o componentes.

## Formatos y exportacion
| Uso | Formato |
|---|---|
| UI web/app | SVG optimizado |
| Favicon | `.ico` multi-tamano (16/32/48) + `favicon.svg` |
| Icono de escritorio Windows | `.ico` con 16/24/32/48/64/128/256 |
| Android | adaptive icon (foreground + background) |
| Foto / imagen de contenido | WebP (o AVIF) con fallback JPEG |
| Captura con transparencia | PNG |

## Optimizacion
```
npx svgo icono.svg --multipass
magick icono-1024.png -define icon:auto-resize=256,128,64,48,32,16 app.ico
magick foto.jpg -resize 1600x -quality 82 foto.webp
```
- Elimina `metadata`, `id` sin uso y grupos vacios del SVG.
- Peso objetivo: SVG < 2 KB, icono de app < 20 KB, hero < 200 KB.
- Nombra los ficheros por lo que son (`icon-trash-24.svg`), no `icono1.svg`.

## Imagenes generadas con IA
- Pide composicion y encuadre explicitos; especifica proporcion (`16:9`, `1:1`, `3:4`).
- Genera a la resolucion final o superior; **nunca** escales hacia arriba una imagen de IA.
- Revisa manos, texto y simetrias: es donde se rompe.
- Para producto, deja margen para recortar y para superponer texto.
- Declara el origen y la licencia de cada imagen que se publique.

## Logos
- Version principal, monocroma, e icono compacto (para avatar y favicon).
- Legible a 24 px de alto; si no, el icono compacto es la marca.
- Espacio de respeto = altura de la letra inicial en los cuatro lados.
- Entrega SVG con texto convertido a trazado.

## Errores tipicos
- Mezclar iconos de tres librerias distintas: se nota en seguida.
- SVG exportado de Figma con capas, filtros y `style` inline innecesario.
- Favicon solo `.png` de 512 px (Windows y navegadores antiguos lo piden `.ico`).
- Iconos con fondo blanco incrustado: no funcionan en modo oscuro.

## Referencias
- SVGO: https://github.com/svg/svgo
- Imagemagick: https://imagemagick.org/Usage/
- Iconify (sets libres): https://iconify.design/