---
name: videodb-intelligence-perception
description: "Ingiere, indexa, busca, edita y vigila vídeo y audio con el SDK de Python de VideoDB: sube archivos, URLs o directos RTSP, construye índices de voz y de escena con búsqueda por marca de tiempo y clips reproducibles, transcribe y subtitula, transcodifica y reencuadra, compone línea de tiempo y lanza alertas en directo o en captura de escritorio. Actívala con 'busca el momento del vídeo donde', 'subtitula este vídeo', 'recorta este clip', 'pásalo a vertical' o 'analiza este directo'."
category: video
tags: ["videodb", "video", "busqueda-semantica", "subtitulos", "transcodificacion", "python", "streaming", "indexacion"]
---

# Percepción, memoria y acciones sobre vídeo

VideoDB trabaja en servidor: sube el material, lo indexa por voz y por escena, y devuelve marcas de tiempo jugables en lugar de un archivo que hay que procesar en local. Todo lo que sigue se ejecuta desde Python, no desde la línea de comandos de FFmpeg.

## Cuándo usar
- Buscar dentro de un vídeo por lo que se dice o por lo que se ve, y obtener el momento exacto.
- Subir un archivo o una URL y devolver un enlace reproducible en web.
- Generar, traducir o incrustar subtítulos.
- Recortar, combinar, superponer o reencuadrar sin herramientas locales.
- Conectar un directo RTSP y emitir eventos cuando ocurre algo.
- Capturar pantalla, micrófono y audio del sistema y resumir la sesión (solo macOS).

Si el encargo es montar una pieza con cortes finos y efectos locales, esto no lo cubre: VideoDB no hace transiciones, cambios de velocidad, recorte con zoom, etalonaje ni mezcla de volúmenes.

## Puesta en marcha

```bash
pip install "videodb[capture]" python-dotenv
```

Si el extra `capture` falla en Linux, instala sin él: `pip install videodb python-dotenv`.

La clave `VIDEO_DB_API_KEY` la pone el usuario, por cualquiera de estas dos vías: exportándola en el terminal o dejándola en el `.env` del proyecto. **Nunca la leas, la escribas ni la manipules tú.** Se obtiene gratis en console.videodb.io (50 subidas sin tarjeta).

```python
from dotenv import load_dotenv
load_dotenv(".env")

import videodb
conn = videodb.connect()
```

`connect()` lee la clave del entorno y del `.env` del directorio actual; si falta, lanza `AuthenticationError`. No escribas un archivo de script cuando basta un comando corto: con `python -c "..."` separa las sentencias con punto y coma, y a partir de unas tres sentencias usa un heredoc (`python << 'EOF' ... EOF`).

## Referencia rápida

```python
video = coll.upload(url="https://example.com/video.mp4")
video = coll.upload(url="https://www.youtube.com/watch?v=VIDEO_ID")
video = coll.upload(file_path="/path/to/video.mp4")

# Transcripcion y subtitulos: force=True evita el error si ya estaba indexado
video.index_spoken_words(force=True)
text = video.get_transcript_text()
stream_url = video.add_subtitle()
```

Búsqueda por voz y por escena:

```python
from videodb.exceptions import InvalidRequestError

# search() lanza InvalidRequestError cuando no hay resultados: tratalo como lista vacia
try:
    results = video.search("product demo")
    shots, stream_url = results.get_shots(), results.compile()
except InvalidRequestError as e:
    if "No results found" not in str(e):
        raise
    shots = []
```

Para escenas, `index_scenes()` no admite `force`: si el índice ya existe, lanza error y el identificador se extrae del mensaje. Filtra el ruido con `score_threshold=0.3` o más.

```python
import re
from videodb import SearchType, IndexType, SceneExtractionType

try:
    scene_index_id = video.index_scenes(
        extraction_type=SceneExtractionType.shot_based,
        prompt="Describe the visual content in this scene.",
    )
except Exception as e:
    match = re.search(r"id\s+([a-f0-9]+)", str(e))
    if not match:
        raise
    scene_index_id = match.group(1)

results = video.search(query="person writing on a whiteboard",
                       search_type=SearchType.semantic, index_type=IndexType.scene,
                       scene_index_id=scene_index_id, score_threshold=0.3)
```

## Línea de tiempo

Valida siempre los tiempos antes de montar: `start >= 0` (los negativos se aceptan en silencio y producen un flujo roto), `start < end` y `end <= video.length`.

```python
from videodb.timeline import Timeline
from videodb.asset import VideoAsset, TextAsset, TextStyle

timeline = Timeline(conn)
timeline.add_inline(VideoAsset(asset_id=video.id, start=10, end=30))
timeline.add_overlay(0, TextAsset(text="The End", duration=3, style=TextStyle(fontsize=36)))
stream_url = timeline.generate_stream()
```

## Transcodificar y reencuadrar

```python
from videodb import TranscodeMode, VideoConfig, AudioConfig, ReframeMode

job_id = conn.transcode(
    source="https://example.com/video.mp4",
    callback_url="https://example.com/webhook",
    mode=TranscodeMode.economy,
    video_config=VideoConfig(resolution=720, quality=23, aspect_ratio="16:9"),
    audio_config=AudioConfig(mute=False),
)

# Reframe es lento: acota el tramo y deja el resto para webhook
reframed = video.reframe(start=0, end=60, target="vertical", mode=ReframeMode.smart)
video.reframe(target="vertical", callback_url="https://example.com/webhook")
```

Reencuadrar un vídeo largo bloquea varios minutos y puede agotar el tiempo de espera. Preajustes: `vertical` (9:16), `square` (1:1), `landscape` (16:9); para medidas propias, `target={"width": 1280, "height": 720}`.

## Captura de escritorio

Solo macOS. El capturador escribe eventos en `$VIDEODB_EVENTS_DIR/videodb_events.jsonl`; el demonio `scripts/ws_listener.py` de la skill recoge los eventos WebSocket. Arranca siempre con `--clear` para no arrastrar transcripciones ni eventos visuales de la sesión anterior, y lee el identificador de `videodb_ws_id`. La ruta `scripts/` es la de la skill instalada, no la del proyecto.

## Errores frecuentes

| Situación | Mensaje | Solución |
|---|---|---|
| Índice de voz ya creado | `Spoken word index for video already exists` | `video.index_spoken_words(force=True)` |
| Índice de escena ya creado | `Scene index with id XXXX already exists` | Extraer el id del mensaje y reutilizarlo |
| Búsqueda sin coincidencias | `InvalidRequestError: No results found` | Capturar y tratar como lista vacía |
| Reencuadre que no termina | Bloqueo indefinido en vídeos largos | Acotar con `start`/`end` o pasar `callback_url` |
| Tiempos negativos | Flujo roto sin aviso | Validar `start >= 0` antes de crear el `VideoAsset` |
| Función no disponible | `Operation not allowed` o límite de plan | Es una capacidad sujeta al plan: avisa al usuario |

## No uses FFmpeg para lo que ya hace el servidor
Recortar, combinar clips, superponer audio o música, añadir subtítulos, superponer texto o imagen, transcodificar, cambiar resolución, convertir proporción, transcribir y generar medios son operaciones del servidor. Solo baja a herramientas locales para lo que la referencia del editor deja fuera: transiciones, cambios de velocidad, recorte con zoom, etalonaje y mezcla de volúmenes.

## Errores típicos
- Manejar la clave API en el código o en el chat en vez de dejar que la ponga el usuario.
- Escribir un archivo `.py` para tres líneas que caben en línea.
- Indexar sin `force=True` y romper con un vídeo ya indexado.
- Dar por hecho que `search()` devuelve lista vacía cuando no encuentra nada.
- Reencuadrar un vídeo de una hora sin acotar el tramo ni usar webhook.
- Construir una `Timeline` con tiempos negativos o con `end` mayor que la duración.
- Buscar por escena sin umbral y llenar el resultado de ruido, o reutilizar el índice de otro vídeo.
- Arrancar la captura sin `--clear` y contaminar la sesión.
- Renderizar en local con FFmpeg una operación que el servidor ya resuelve.

## Checklist antes de entregar
1. ¿Está `VIDEO_DB_API_KEY` en el entorno o en `.env`, sin haberla tocado?
2. ¿El material se subió desde archivo, URL o RTSP y devuelve enlace reproducible?
3. ¿Se indexó la voz antes de buscar por lo dicho?
4. ¿Se gestiona `InvalidRequestError` como resultado vacío y se reutiliza el índice de escena si ya existía?
5. ¿La búsqueda semántica lleva `score_threshold` razonable?
6. ¿Los tiempos de la línea de tiempo están validados contra la duración?
7. ¿El reencuadre se acotó o se dejó asíncrono, y la transcodificación fija resolución, calidad y proporción?
8. ¿Se evitó FFmpeg local para lo que el servidor ya hace?
9. ¿Los errores de autenticación y de límite de plan se informan con claridad?
10. ¿La captura de escritorio es macOS y se arrancó limpia?

## Continuar el trabajo
- `creacion-de-video`: cuando la pieza necesita cortes finos, efectos y render local.
- `voz-narrada-local`: si hay que generar o clonar la voz en local.
- `guiones-video`: para el guion y la escaleta antes de buscar material.
- `usar-hyperframes`: si el resultado se compone como vídeo HTML y se renderiza.
- `integracion-apis`: para montar el webhook y el resto de la integración.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `videodb-intelligence-perception-1` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/videodb/SKILL.md