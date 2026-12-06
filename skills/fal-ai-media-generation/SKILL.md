---
name: fal-ai-media-generation
description: "Genera imagen, vídeo y audio con los modelos de fal.ai desde el agente: texto a imagen y edición con Nano Banana, texto o imagen a vídeo con Seedance, Kling y Veo 3, voz con CSM-1B y audio a partir de vídeo con ThinkSound, además de estimación de coste y búsqueda de modelos. Úsala con 'genera una imagen', 'crea un vídeo de este texto', 'pásalo a voz', 'hazme una miniatura' o 'cuánto cuesta esta generación'."
category: video
tags: ["video", "imagen", "audio", "generacion", "fal-ai", "mcp", "modelos", "voz"]
---

# Generación de medios con fal.ai

Imagen, vídeo y audio desde el agente a través del servidor MCP de fal.ai. Los
identificadores de modelo, precios y parámetros cambian a menudo: **verifica el
modelo actual antes de prometer un resultado, un formato o un coste.**

## Cuándo usar

- Generar imágenes a partir de una descripción o editar una existente.
- Crear vídeo desde texto o desde una imagen de partida.
- Producir voz, música o efectos de sonido, incluida una miniatura.
- Frases que la activan: "genera una imagen", "crea un vídeo", "texto a voz",
  "hazme una miniatura", "cuánto cuesta generar esto".

Si la pieza ya existe y hay que montarla, pasa a `creacion-de-video`; si lo que
falta es la narración local, a `voz-narrada-local`; si es el guion, a
`guiones-video`.

## Requisito MCP y herramientas

El servidor de fal.ai tiene que estar configurado en `~/.claude.json`:

```json
"fal-ai": {
  "command": "npx",
  "args": ["-y", "fal-ai-mcp-server"],
  "env": { "FAL_KEY": "YOUR_FAL_KEY_HERE" }
}
```

La clave se obtiene en fal.ai; sin `FAL_KEY` no hay generación.

Expone `search` para buscar modelos, `find` para ver sus parámetros, `generate`
para ejecutar, `result` y `status` para seguir el trabajo asíncrono, `cancel` para
abortarlo, `estimate_cost` para estimar el gasto, `models` para listar populares y
`upload` para subir ficheros de entrada.

## Imagen

- **Nano Banana 2**: iteración rápida, borradores, texto a imagen y edición.
- **Nano Banana Pro**: imagen de producción, realismo, tipografía y descripciones
  detalladas.

```
generate(
  app_id: "fal-ai/nano-banana-2",
  input_data: {
    "prompt": "a futuristic cityscape at sunset, cyberpunk style",
    "image_size": "landscape_16_9", "num_images": 1, "seed": 42
  }
)
```

| Parámetro | Tipo | Opciones | Notas |
|---|---|---|---|
| `prompt` | string | obligatorio | Qué se quiere generar |
| `image_size` | string | `square`, `portrait_4_3`, `landscape_16_9`, `portrait_16_9`, `landscape_4_3` | Proporción |
| `num_images` | number | 1-4 | Cuántas imágenes |
| `seed` | number | entero | Reproducibilidad |
| `guidance_scale` | number | 1-20 | Cuánto se ciñe a la descripción |

Para editar, sube primero la imagen y pásala como `image_url` en la misma llamada
de generación: sirve para retoque, extensión y transferencia de estilo.

## Vídeo

| Modelo | `app_id` | Fuerte en |
|---|---|---|
| Seedance 1.0 Pro | `fal-ai/seedance-1-0-pro` | Texto a vídeo e imagen a vídeo con buen movimiento |
| Kling Video v3 Pro | `fal-ai/kling-video/v3/pro` | Texto o imagen a vídeo con audio nativo |
| Veo 3 | `fal-ai/veo-3` | Vídeo con sonido generado y alta calidad visual |

```
generate(
  app_id: "fal-ai/seedance-1-0-pro",
  input_data: {
    "prompt": "camera slowly zooms out, gentle wind moves the trees",
    "image_url": "<uploaded_image_url>", "duration": "5s"
  }
)
```

Parámetros de vídeo: `prompt` obligatorio; `duration` en `"5s"` o `"10s"`;
`aspect_ratio` en `"16:9"`, `"9:16"` o `"1:1"`; `seed` para reproducibilidad y
`image_url` como imagen de partida. La ruta imagen a vídeo da resultados más
controlados que el texto puro.

## Audio

- **CSM-1B** para voz conversacional:

```
generate(
  app_id: "fal-ai/csm-1b",
  input_data: { "text": "Hello, welcome to the demo.", "speaker_id": 0 }
)
```

- **ThinkSound** genera audio desde el vídeo: se le pasa `video_url` y la
  descripción del sonido deseado.
- **ElevenLabs** no va por MCP; se llama por API para voz de estudio:

```python
import os
import requests

resp = requests.post(
    "https://api.elevenlabs.io/v1/text-to-speech/<voice_id>",
    headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"},
    json={
        "text": "Your text here",
        "model_id": "eleven_turbo_v2_5",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
    }
)
with open("output.mp3", "wb") as f:
    f.write(resp.content)
```

## Coste y descubrimiento

```
estimate_cost(estimate_type: "unit_price",
  endpoints: { "fal-ai/nano-banana-pro": { "unit_quantity": 1 } })
search(query: "text to video")
find(endpoint_ids: ["fal-ai/seedance-1-0-pro"])
```

- Usa `seed` cuando estés iterando sobre una descripción y quieras comparar.
- Itera con el modelo barato y reserva el Pro para las versiones finales.
- En vídeo, descripciones descriptivas pero cortas, centradas en movimiento y
  escena.
- Estima el coste antes de lanzar cualquier generación de vídeo.

## Errores típicos

- Dar por fijo un `app_id` o un precio sin comprobar el modelo actual.
- Lanzar vídeo sin `estimate_cost` y descubrir el gasto después.
- Iterar descripciones en el modelo caro en vez de en el rápido.
- Olvidar `seed` y no poder reproducir la toma que gustó.
- Pasar una imagen local sin subirla antes con `upload`.
- Pedir movimiento complejo y escena a la vez en un prompt de cinco segundos.
- Usar texto a vídeo cuando había una imagen de partida disponible.
- Confundir duraciones o proporciones no soportadas por el modelo elegido.
- Prometer una voz concreta con ElevenLabs sin tener su `voice_id`.

## Checklist antes de entregar

1. ¿El servidor MCP está configurado y `FAL_KEY` disponible?
2. ¿Se verificó que el `app_id` y sus parámetros siguen vigentes?
3. ¿Se estimó el coste antes de lanzar?
4. ¿El modelo elegido es el más barato que da la calidad pedida?
5. ¿La proporción y la duración son las que pide el destino?
6. ¿Está fijado el `seed` en lo que haya que reproducir?
7. ¿Las imágenes de partida se subieron antes de usarlas?
8. ¿El prompt de vídeo describe movimiento y escena sin ambigüedad?
9. ¿Los trabajos asíncronos se siguieron hasta `result` y no se dieron por hechos?
10. ¿La licencia y el uso del material generado son aceptables para el destino?

## Continuar el trabajo

- `creacion-de-video` para montar, subtitular y exportar el material generado.
- `voz-narrada-local` cuando la narración debe generarse en local.
- `guiones-video` para el texto y la escaleta antes de generar.
- `iconos-e-imagenes` si lo que falta son recursos gráficos del proyecto.
- `webtoon-a-video-narrado` para el flujo completo de pieza narrada.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `fal-ai-media-generation-1783634834342` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/fal-ai-media/SKILL.md