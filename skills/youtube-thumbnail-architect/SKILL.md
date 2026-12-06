---
name: youtube-thumbnail-architect
description: "Convierte el título de un vídeo en un brief de miniatura y en un prompt de imagen listo para generar: composición con rostro, frase gancho de tres a cinco palabras, dos colores dominantes, un elemento focal y rejilla de 1280 por 720. Úsala cuando digan 'hazme la miniatura', 'miniatura de YouTube', 'necesito la portada del vídeo' o quieran decidir la portada antes de escribir el guion."
category: video
tags: ["youtube", "miniaturas", "ctr", "video", "prompts", "marca", "diseno"]
---

# Arquitectura de miniaturas de YouTube

La miniatura vende el vídeo antes de que nadie oiga el guion: es la pieza que decide si hay clic. Esta skill produce dos entregables, el brief de composición y el prompt de imagen; no genera la imagen.

Advertencia de alcance: los prompts de esta skill quedan **listos para generar**, no son activos generados ni revisados. Que no haya servicio de imagen disponible no impide escribir el prompt, pero la revisión visual queda pendiente.

## Cuándo usar

- Hay que crear la miniatura de un vídeo a partir de su título.
- El usuario quiere fijar la portada antes de grabar o de escribir el guion.
- Piden una portada coherente con una serie de vídeos ya publicada.
- Hay que decidir la frase gancho y la composición antes de generar la imagen.

Si el encargo es el vídeo completo, esto no basta: para el guion usa `guiones-video`; para la edición, `video-editing-workflow`; para la producción, `creacion-de-video`. Si la pieza es un carrusel de tarjetas y no una miniatura de YouTube, `twitter-share-card-designer` o `xiaohongshu-card-designer`.

## Entradas necesarias

Busca en el proyecto, por este orden:

1. `thumbnail-config.md` en la raíz.
2. `brand-kit.md`: ruta de la imagen de referencia y colores de marca.
3. `about-me.md`: nombre y posicionamiento del creador.

Si hay una foto de referencia guardada, reutilízala. Si no, pídela: una foto clara, con iluminación y expresión distintivas, pensada para repetirse vídeo a vídeo. Después necesitas dos decisiones:

| Pregunta | Opciones |
|---|---|
| Título del vídeo | Lo escribe el usuario, o se proponen tres títulos con gancho |
| Tono emocional | Sorpresa, curiosidad, seguridad o desacuerdo fuerte |

Traduce el tono a expresión facial: sorpresa es ojos muy abiertos y boca abierta; curiosidad es media sonrisa y ceja levantada con mirada fuera de cámara; seguridad es contacto visual y gesto calmado; desacuerdo es mirada intensa con gesto de mano.

Contrasta el título y la promesa con el contenido real del vídeo. No inventes un resultado, no sugieras que existe una demostración que no se ha hecho y no uses una cara o una marca que no te hayan dado. Sin foto de referencia, la generación basada en foto queda pendiente aunque el brief se pueda escribir igual.

## Reglas de composición

- **La cara ocupa entre el 30 y el 50 % del encuadre.** Tiene que leerse en tamaño pequeño.
- **De 3 a 5 palabras grandes como máximo.** Seis solo si es imprescindible.
- **Dos colores dominan:** el primario de marca y un acento de alto contraste (amarillo, rojo y cian funcionan bien).
- **Un único elemento focal** además de la cara: logotipo de herramienta, número grande, flecha o un objeto.
- **Alto contraste** entre cara, texto y fondo. Compruébalo entornando los ojos.
- **El texto no es una frase, es un gancho.** Ejemplos del original: "I fired my team", "Claude can now...", "Don't do this".
- **Nada de texto pequeño ni logotipos en la esquina inferior derecha:** ahí va el icono de tiempo de reproducción.
- 1280 x 720 píxeles (16:9), el tamaño nativo de YouTube.

## Brief de miniatura

Entrega el brief para que lo revise antes de generar nada:

```
THUMBNAIL BRIEF: [titulo del video]

Composition: [posicion de la cara, % del encuadre, direccion de la mirada]
Text: "[frase gancho de 3 a 5 palabras]"
Text placement: [izquierda, derecha, arriba, rodeando la cara]
Colour palette: [hex primario], [hex de acento], [hex de fondo]
Supporting element: [logotipo, objeto, flecha, numero]
Emotional tone: [tono elegido]
```

Pide confirmación antes de seguir: quien decide el brief decide la miniatura.

## Prompt de imagen

Con el brief aprobado, entrega el prompt en un bloque de código:

```
Using the attached reference photo of me, generate a YouTube thumbnail at 1280 x 720 pixels (16:9).

Composition:
- Place me [left / right / centre] filling [30-50]% of the frame
- My expression: [detalle del tono, p. ej. shocked with wide eyes and open mouth]
- My gaze: [direccion, p. ej. looking directly at camera]

Text:
- Display "[frase gancho]" in large bold sans-serif typography
- Text colour: [hex]
- Text outline: [color y grosor para legibilidad]
- Text placement: [zona concreta]

Colour palette:
- Primary: [hex]
- Accent: [hex]
- Background: [hex] - [tratamiento: plano, degradado, escena desenfocada]

Supporting element: [descripcion concreta]

Constraints:
- Face must be clear and sharp
- Text must be readable at 320px wide (YouTube mobile size)
- No watermarks, no YouTube UI elements, no bottom-right corner text
- High contrast between face, text, and background
```

Indicaciones de uso que van con el prompt:

- Se pega en un chat nuevo de Gemini, se adjunta la foto de referencia, se activa la creación de imagen y se elige Nano Banana. Se genera a 1280x720.
- **Nunca metas la ruta de la foto dentro del prompt**: la foto se adjunta aparte.
- La frase gancho se escribe en el idioma del canal; el resto del prompt es plantilla de generación y se mantiene tal cual.
- Si el proyecto tiene `brand-kit.md`, usa sus colores exactos en el brief y en el prompt.

## Revisión de la exportación

Cuando la imagen exista, ábrela y mírala a tamaño completo y a tamaño de consumo real: unos 360 píxeles de ancho, y 320 para miniatura. Comprueba texto exacto, dimensiones, recortes, legibilidad, colores de marca, aspecto de la tipografía, logotipos y parecido con la persona de referencia. Si algo falla, corrígelo y vuelve a inspeccionar. Una exportación que no se pudo revisar queda registrada como pendiente.

Un prompt o un ráster exportado no es un fichero de diseño editable: si hay que retocar, se retoca el prompt, no la imagen.

## Errores típicos

- Pasar de 6 palabras de texto y perder legibilidad en móvil.
- Ocultar la cara o dejarla en segundo plano.
- Usar más de dos colores dominantes y romper el contraste.
- Poner texto o logotipos en la esquina inferior derecha.
- Inventar una promesa que el vídeo no cumple.
- Usar una foto o una marca que el usuario no ha proporcionado.
- Incluir la ruta de la foto de referencia dentro del prompt.
- Cambiar de estilo en cada vídeo y perder el reconocimiento del canal.
- Generar sin brief aprobado y rehacer todo después.
- Dar por revisada una imagen que nunca se abrió.

## Checklist antes de entregar

1. ¿El título coincide con el contenido real del vídeo?
2. ¿Hay foto de referencia y es la acordada?
3. ¿La cara ocupa entre el 30 y el 50 % del encuadre?
4. ¿La frase gancho tiene entre 3 y 5 palabras?
5. ¿Dominan dos colores y son los de marca?
6. ¿Hay un único elemento focal además de la cara?
7. ¿El texto se lee a 320 píxeles de ancho?
8. ¿La esquina inferior derecha está libre?
9. ¿El brief se aprobó antes de generar?
10. ¿El prompt no contiene la ruta del fichero de referencia?
11. ¿La imagen exportada se inspeccionó a tamaño completo y a tamaño de consumo?
12. ¿Queda anotada cualquier exportación o revisión pendiente?

## Continuar el trabajo

- `guiones-video` para el guion que desarrolla la promesa de la miniatura.
- `guiones-reels` para la versión corta y vertical del mismo contenido.
- `creacion-de-video` para producir el vídeo completo.
- `video-editing-workflow` para el montaje del material grabado.
- `twitter-share-card-designer` si además hace falta una tarjeta para difundir el vídeo.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `youtube-thumbnail-architect-1` del repositorio
**charlie947/social-media-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/charlie947/social-media-skills/HEAD/skills/youtube-thumbnail/SKILL.md