---
name: usar-hyperframes
description: "Facilita trabajar con el plugin HyperFrames: qué pedirle, cómo encargar un vídeo, qué datos darle al agente, el bucle de trabajo (story, SPEC, check, snapshot, render), las reglas del contrato explicadas y un diagnóstico de los fallos típicos. Úsala cuando se vaya a crear, editar o renderizar un vídeo con HyperFrames, cuando el agente tenga que preparar el encargo, o cuando un comando de HyperFrames falle y haya que interpretar el error. También cuando mencionen 'hyperframes', 'renderizar vídeo', 'composición', 'timeline', 'check --json', 'snapshot', 'Studio', 'Framey' o 'por qué no sale el vídeo'."
---

# Trabajar con el plugin HyperFrames

## Qué es y qué no

HyperFrames convierte HTML en vídeo **buscando (seek) un fotograma cada vez** sobre una línea de tiempo pausada: el resultado es reproducible y la persona puede editar los mismos archivos en la app de escritorio mientras el agente trabaja.

Esta skill **no reemplaza** a la skill oficial: es la guía de uso, encargo y diagnóstico. La fuente autoritativa del contrato y de las referencias por tipo de vídeo es la skill **hyperframes** del propio plugin (cárgala antes de construir: `skill hyperframes`).

## Antes de encargar: los datos que hacen falta

Sin estos datos el agente improvisa y el resultado se rehace:

| Dato | Ejemplo | Si falta |
|---|---|---|
| Objetivo del vídeo | lanzamiento, explicativo, demo, redes | Propone varios enfoques y se pierde tiempo |
| Duración | 20 s, 45 s, 90 s | Asume ~15-30 s y puede quedarse corto |
| Formato | 16:9 horizontal, 9:16 vertical | Usa 1920×1080 a 30 fps |
| Público | inversores, usuarios técnicos, clientes | Tono genérico |
| Marca | logo, colores, tipografía, tono | Usa lo que haya en el proyecto |
| Material real | capturas, vídeo, fotos, música | Dibuja lo que debería ser real |
| Voz y subtítulos | con voz en off, sin voz, subtítulos sí/no | No añade voz ni subtítulos salvo que el encargo lo pida |

Regla práctica: **si no lo pediste, no aparecerá**. Voz en off, subtítulos, música y cambios de proporción solo se añaden cuando el encargo o la fuente lo justifican.

## Cómo encargarlo (frases que funcionan)

- «Haz un vídeo de 30 s en 9:16 para redes sobre X, con subtítulos y sin voz en off. Material: estas tres capturas y este logo.»
- «Explicativo de 90 s en 16:9 para usuarios nuevos: qué problema resuelve, cómo se usa y una demo con datos reales.»
- «Tengo un proyecto HyperFrames en C:\...\video. Cambia solo el titular de la escena 2 y enséñame el fotograma antes de renderizar.»
- «Revisa este proyecto, pásale el check y dime qué falla antes de tocar nada.»

Pedir «un vídeo» sin más obtiene una propuesta, no una edición: es el comportamiento correcto.

## El bucle de trabajo

1. **Estado del plan**: al empezar, `npx hyperframes usage --json` indica el uso disponible (si no se sabe, se dice «desconocido»).
2. **Proyecto**: `npx hyperframes init <dir>` para uno nuevo; si el sujeto es una web, `npx hyperframes capture <url> --json`.
3. **Historia (películas de más de ~15 s)**: tres líneas argumentales distintas, en palabras; la persona elige una.
4. **SPEC**: los adjetivos convertidos en números y los planos por fotograma.
5. **Construcción**: `index.html` como composición raíz, una escena por subcomposición, medios y fuentes en `assets/`.
6. **Validación**: `npx hyperframes check --json`; cada error trae su línea `Fix:`. Se corrigen todos los errores y se valoran los avisos.
7. **Revisión visual**: `npx hyperframes snapshot --review` y el archivo `REVIEW.md`; en un cambio pequeño, `snapshot` con `--at`, `--range` o `--composition` sobre lo tocado.
8. **Render**: solo cuando la persona aprueba la vista previa, pide el archivo o pide que no haya paradas. Si no, se entrega la vista previa y se espera.

Antes de cambiar un proyecto existente: `npx hyperframes timeline --json` (qué se ve y cuándo) y `npx hyperframes history --since mine --who <tú>` (qué cambió la persona desde tu última intervención: eso es su trabajo, no una petición nueva).

## El contrato, explicado en corto

1. Todo elemento con tiempo lleva `class="clip"`, `data-start` y `data-duration` en segundos, y se ve en `[inicio, inicio+duración)`; el estado final se alcanza justo antes del final.
2. La duración del vídeo es el `data-duration` de la raíz: lo que sobra se corta y lo que falta repite el último fotograma.
3. Cada composición construye una línea de tiempo pausada y la registra en `window.__timelines["<id>"]` después de sus animaciones.
4. Nada de `Date.now()`, `Math.random()` sin semilla, peticiones de red, temporizadores ni bucles infinitos: lo visible es función del tiempo de la línea de tiempo.
5. No se animan `display`, `visibility` ni `autoAlpha` sobre un `.clip`: se anima un hijo.
6. No se pone `transform` de CSS sobre un elemento que GSAP transforma; se animan transformaciones, no `left`/`top`/`width`/`height`.
7. No se llama a `play()`/`pause()` ni se busca dentro de vídeos o pistas; el sonido de un `<video>` se declara con `data-has-audio="true"` (si no, va silenciado) y la música o la voz van en un `<audio>` aparte.
8. Todo `<audio>` necesita `id`; sin `crossorigin`; un vídeo se temporiza él o su envoltorio, nunca los dos.
9. Solo resuelven por nombre las fuentes incluidas; cualquier otra familia necesita `@font-face` con el archivo en `assets/fonts/`.
10. Las rutas de recursos son relativas (`assets/...`), también en subcomposiciones.
11. Los tratamientos de imagen sobre metraje (color, grano, desenfoque, viñeta) se hacen con `npx hyperframes media-treatment`, no con filtros CSS.
12. Una escena pone sus estilos, marcado y scripts dentro de `<template>` y estiliza su raíz como `#root`; el desbordamiento o solapamiento intencionados se declaran con `data-layout-allow-overflow` y `data-layout-allow-overlap`.

Contenido dentro del 90 % de seguridad de acción; rótulos y texto clave dentro del 80 % de título. La app de escritorio dibuja las guías: nunca las añadas al HTML.

## Diagnóstico rápido

| Síntoma | Causa probable | Arreglo |
|---|---|---|
| El elemento aparece todo el vídeo | Falta `data-start`/`data-duration` o clase `clip` | Añadirlos y comprobar el rango |
| El último fotograma se queda congelado | La duración de la raíz es mayor que la del contenido | Igualar `data-duration` de la raíz |
| `check` avisa de que la línea de tiempo no existe | No se registró en `window.__timelines` | Registrarla tras crear el `tl` |
| El render cambia entre ejecuciones | `Date.now()`, azar sin semilla o red | Hacerlo función del tiempo de la línea de tiempo |
| Un texto desaparece sin transición | Se animó `display`/`visibility`/`autoAlpha` en el `.clip` | Animar un hijo |
| Posiciones raras al animar | `transform` de CSS compitiendo con GSAP | Animar transformaciones con GSAP |
| No se oye la música | `<audio>` sin `id` | Añadir `id` |
| La fuente no carga | Familia no incluida | `@font-face` a `assets/fonts/...` |
| Imagen en blanco | Ruta absoluta (`/assets/...`) | Usar `assets/...` |
| El metraje pierde calidad o color | Filtros CSS sobre vídeo | `npx hyperframes media-treatment` |
| Un comando pide `catch-up` | La persona editó en la app | `npx hyperframes catch-up [dir]` antes de seguir |

## Reglas de convivencia con el plugin

- La skill oficial del plugin manda sobre cualquier resumen, incluido este.
- No se reconstruyen flujos retirados ni se instalan skills sueltas de HyperFrames por fuera del plugin: la gestión vive en el plugin.
- En un proyecto existente se conservan sus archivos y dependencias.
- La app de escritorio («HyperFrames desktop app») es la mejor forma de seguir editando; se ofrece como opción, no como obligación.
- Tras la entrega, se ofrece abrir el proyecto o dar el enlace si el render lo sugiere; si no, no se añade ruido.

## Checklist del encargo

1. ¿Están los ocho datos de la tabla anterior?
2. ¿El encargo dice claramente si hay voz, música y subtítulos?
3. ¿Se ha cargado la skill oficial antes de construir?
4. ¿Hay `check` limpio y `snapshot` revisado antes del render?
5. ¿Se ha pedido aprobación antes de renderizar la entrega?

## Continuar el trabajo
- Texto y estructura del guion: **guiones-video** (horizontal) o **guiones-reels** (vertical).
- Instalar o actualizar la skill oficial del motor: pestaña **Skills** del Panel Central.