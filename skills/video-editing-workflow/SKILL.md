---
name: video-editing-workflow
description: "Pipeline de edición asistida sobre metraje real, no generación desde cero: organiza y estructura el material con transcripción, corta de forma determinista con FFmpeg, compone superposiciones con Remotion y añade solo los activos que faltan. Úsala con 'edita este vídeo', 'corta este metraje', 'haz un vlog de esta grabación', 'sácame clips para redes' o 'vídeo workflow'. Cubre reencuadre por plataforma, detección de escenas y silencios, y puntos de control."
category: video
tags: ["edicion-de-video", "ffmpeg", "remotion", "vlog", "cortes", "reencuadre", "audio", "pipeline"]
---

# Edición de vídeo asistida

La edición asistida sirve cuando dejas de pedirle que cree el vídeo entero y la usas para comprimir, estructurar y ampliar metraje real. El valor no está en la generación, está en la compresión.

## Cuándo usar

- Editar, cortar o estructurar metraje existente.
- Convertir una grabación larga en piezas cortas.
- Montar un vlog, un tutorial o un vídeo de producto desde captura en bruto.
- Añadir superposiciones, subtítulos, música o voz en off a vídeo ya rodado.
- Reencuadrar para YouTube, TikTok, Instagram o X.

Si el encargo es generar vídeo desde cero, ve a `creacion-de-video`; si es animación programática por componentes, a `usar-hyperframes`; si es composición tradicional, a `after-effects`; si es la voz, a `voz-narrada-local`; si es la escaleta, a `guiones-video`.

## Las seis capas

Cadena de trabajo: captura de pantalla o metraje bruto -> agente (transcripción y estructura) -> FFmpeg (cortes deterministas) -> Remotion (composición programable) -> ElevenLabs o fal.ai (activos que faltan) -> Descript o CapCut (acabado humano).

Cada capa tiene un trabajo concreto: no se salta ninguna ni se le pide a una herramienta el trabajo de otra.

## Capas 1 y 2: captura y estructura

Captura: grabación de pantalla pulida para demos y sesiones de código, metraje de cámara para vlogs y entrevistas, y captura de escritorio con contexto cuando el servicio de vídeo lo soporte.

Con el agente, antes de cortar:

- Transcribir y etiquetar temas.
- Decidir qué se queda, qué se corta y en qué orden.
- Detectar secciones muertas: pausas, digresiones y tomas repetidas.
- Generar la lista de decisiones de edición con marcas de tiempo.
- Preparar el esqueleto de comandos FFmpeg y composiciones Remotion.

## Capa 3: cortes deterministas con FFmpeg

```bash
# Extraer un segmento
ffmpeg -i raw.mp4 -ss 00:12:30 -to 00:15:45 -c copy segment_01.mp4
# Corte por lotes desde una lista start,end,label
while IFS=, read -r start end label; do
  ffmpeg -i raw.mp4 -ss "$start" -to "$end" -c copy "segments/${label}.mp4"
done < cuts.txt
# Concatenar
for f in segments/*.mp4; do echo "file '$f'"; done > concat.txt
ffmpeg -f concat -safe 0 -i concat.txt -c copy assembled.mp4
# Normalizar niveles (-16 LUFS, pico -1.5 dB)
ffmpeg -i segment.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy normalized.mp4
```

Para el trabajo pesado, genera primero un proxy (`scale=960:-2` con `libx264 -preset ultrafast -crf 28`) y extrae el audio a PCM de 16 kHz para transcribir. Trabaja sobre copias y verifica la duración: un `-c copy` mal alineado empieza con el fotograma equivocado.

## Capa 4: composición con Remotion

Remotion resuelve lo que un editor tradicional hace con dolor: superposiciones de texto, imágenes y marca; visualización de datos; transiciones y animaciones; escenas reutilizables; demos anotadas.

```tsx
export const VlogComposition: React.FC = () => (
  <AbsoluteFill>
    <Sequence from={0} durationInFrames={300}>
      <Video src="/segments/intro.mp4" />
    </Sequence>
  </AbsoluteFill>
);
```

```bash
npx remotion render src/index.ts VlogComposition output.mp4
```

Si repites la misma superposición en más de un vídeo, conviértela en componente.

## Capa 5: activos generados

Genera solo lo que no existe; nunca el vídeo completo.

```python
resp = requests.post(
    f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
    headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
    json={"text": "Texto de la narracion", "model_id": "eleven_turbo_v2_5"})
open("voiceover.mp3", "wb").write(resp.content)
```

- Música y efectos: fal.ai, con modelo de vídeo a audio para los efectos.
- Visuales de inserción, miniaturas o relleno: generación de imagen de fal.ai.
- Con el servicio de vídeo configurado también hay voz, música y efectos por API.

## Capa 6: acabado humano

Ritmo de los cortes, subtítulos generados y limpiados a mano, etalonaje, mezcla final de voz, música y efectos, y exportación por plataforma. Aquí vive el gusto: la automatización despeja lo repetitivo y las decisiones finales son tuyas.

## Reencuadre por plataforma

| Plataforma | Relación | Resolución |
|---|---|---|
| YouTube | 16:9 | 1920x1080 |
| TikTok / Reels | 9:16 | 1080x1920 |
| Feed de Instagram | 1:1 | 1080x1080 |
| X / Twitter | 16:9 o 1:1 | 1280x720 o 720x720 |

```bash
# 16:9 a 9:16 (recorte centrado)
ffmpeg -i input.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" vertical.mp4
```

Con el servicio configurado, el reencuadre inteligente sigue al sujeto en lugar de recortar por el centro.

## Escenas y silencios

```bash
# Cambios de escena (0.3 = sensibilidad moderada)
ffmpeg -i input.mp4 -vf "select='gt(scene,0.3)',showinfo" -vsync vfr -f null - 2>&1 | grep showinfo
# Silencios para cortar aire muerto
ffmpeg -i input.mp4 -af silencedetect=noise=-30dB:d=2 -f null - 2>&1 | grep silence
```

Se combinan con la transcripción para extraer los clips aprovechables antes de abrir el editor.

## Fuerte y débil de cada herramienta

| Herramienta | Fuerte | Débil |
|---|---|---|
| Agente | Organizar, planificar, generar código | No aporta gusto creativo |
| FFmpeg | Cortes deterministas, lotes, conversión | Sin interfaz visual |
| Remotion | Superposiciones y escenas reutilizables | Curva para no programadores |
| ElevenLabs | Voz, narración, música, efectos | No es el centro del flujo |
| Descript / CapCut | Ritmo final, subtítulos, pulido | Manual, no automatizable |

## Puntos de control y verificación

- Antes de tocar un editor en vivo o un DAW, guarda un punto de control versionado y comprueba que el archivo existe; guarda y verifica otro después de los cambios.
- Mantén separados el media renderizado, los proyectos editables y la aprobación creativa.
- Con audio dirigido por MIDI, comprueba las alturas contra el mapeo del rack y escucha: un clip creado puede sonar en silencio.
- En proyectos reconstruidos, valida cargando y guardando de forma nativa y audita el audio exportado: analizar el XML no prueba que el DAW aceptara los clips.
- Comprueba el handshake de capacidades antes de invocar comandos nuevos y no actives telemetría de subida ni de entrenamiento.

## Errores típicos

- Pedir al agente que genere el vídeo completo en vez de editar el metraje.
- Saltarse la transcripción y cortar a ojo cuatro horas de grabación.
- Aplicar `-c copy` sin verificar que el corte empieza donde debe.
- Reencodificar todo el metraje en lugar de trabajar con proxys.
- Generar voz, música y efectos para todo el vídeo en vez de para los huecos.
- Confundir un punto de control guardado con el estado en memoria del editor.
- Dar por bueno un audio exportado sin escucharlo en busca de silencios.
- Dejar que una tarea creativa active telemetría de subida o entrenamiento.

## Checklist antes de entregar

1. ¿He partido de metraje real y no de una generación desde cero?
2. ¿Existe transcripción y una lista de decisiones de edición?
3. ¿La estructura está cerrada antes de tocar superposiciones?
4. ¿Los cortes se han verificado uno a uno?
5. ¿He usado proxys para el trabajo pesado?
6. ¿Los activos generados cubren solo lo que faltaba?
7. ¿El audio está normalizado a un objetivo declarado?
8. ¿Los subtítulos están limpiados a mano?
9. ¿La relación de aspecto corresponde a la plataforma de destino?
10. ¿Hay punto de control antes y después de tocar el editor?

## Continuar el trabajo

- `creacion-de-video` cuando el vídeo se genera en lugar de editarse.
- `usar-hyperframes` para composición programática en HTML y render a vídeo.
- `after-effects` para postproducción y composición tradicional.
- `voz-narrada-local` para narración sin servicios externos.
- `guiones-video` para la escaleta y el guion de la pieza.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `video-editing-workflow-1783627927386` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/video-editing/SKILL.md