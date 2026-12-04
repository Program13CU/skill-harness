---
name: creacion-de-video
description: "Produce video de principio a fin con herramientas programables: guion y escaleta, edicion y render con FFmpeg, subtitulos, formatos por plataforma y control de calidad. Usala cuando haya que montar un video, automatizar cortes o lotes, o convertir y comprimir piezas para redes."
category: diseno
tags: ["video", "ffmpeg", "subtitulos", "render", "redes", "comprimir"]
---

# Creacion de video

## Cuando usar
- Montar una pieza (explicativo, demo, reel, tutorial) desde cero.
- Automatizar cortes, overlays o lotes de clips.
- Convertir formatos, comprimir o extraer audio.
- Publicar la misma pieza en varias plataformas con sus especificaciones.

## Antes de editar: guion y escaleta
1. **Objetivo** en una frase: que debe entender o hacer quien lo vea.
2. **Escaleta** en bloques de 5-15 s: gancho (0-3 s) → desarrollo → cierre con accion.
3. **Voz en off** escrita para leerse en voz alta; frases de menos de 20 palabras.
4. **Lista de planos** con duracion objetivo; si un plano no aporta, se corta.

## Especificaciones por plataforma
| Destino | Resolucion | Proporcion | Duracion |
|---|---|---|---|
| YouTube | 1920x1080 | 16:9 | sin limite practico |
| YouTube Shorts | 1080x1920 | 9:16 | <= 60 s |
| Reels / TikTok | 1080x1920 | 9:16 | 15-90 s |
| Feed cuadrado | 1080x1080 | 1:1 | 15-60 s |
| Web (hero) | 1920x1080 | 16:9 | <= 30 s, sin audio |

- H.264 (`libx264`), `-crf 18-23`, `-preset slow`, audio AAC 128-192 kbps, 48 kHz.
- Ajusta `-pix_fmt yuv420p` para compatibilidad total.
- Deja **zona segura** del 10 % arriba y abajo en vertical (interfaz de la app tapa).

## FFmpeg: recetas que se usan de verdad
```bat
:: cortar un clip exacto y recodificar
ffmpeg -ss 00:00:12.5 -to 00:00:28 -i entrada.mp4 -c:v libx264 -crf 20 -preset slow -c:a aac -b:a 160k salida.mp4

:: convertir horizontal a vertical con fondo desenfocado
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:-2,boxblur=20:5[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy vertical.mp4

:: quemar subtitulos
ffmpeg -i in.mp4 -vf "subtitles=subs.srt:force_style='FontName=Arial,Fontsize=22,Outline=2'" out.mp4

:: extraer audio y transcribir luego
ffmpeg -i in.mp4 -vn -ac 1 -ar 16000 audio.wav

:: contact sheet para revisar planos
ffmpeg -i in.mp4 -vf "fps=1/5,scale=320:-1,tile=4x4" sheet.jpg
```
- `-ss` antes de `-i` es rapido pero impreciso; despues de `-i` es exacto.
- Para muchos cortes, mejor un `filter_complex` que 20 comandos encadenados.

## Subtitulos
- Genera `.srt` con tiempos correctos y maximo 42 caracteres por linea, 2 lineas.
- Estilo legible: fuente sans, tamano 22-28, contorno 2 px o caja semitransparente.
- Revisa nombres propios y numeros: es donde falla la transcripcion automatica.
- En vertical, subtitulo centrado a 25-30 % de la altura para no chocar con la UI.

## Control de calidad antes de entregar
- Reproduce el archivo final completo, no solo el proyecto.
- Comprueba que el primer frame no es negro y que el audio no satura (picos > -1 dBFS).
- Verifica duracion, resolucion y peso con `ffprobe`.
- Mira la pieza en un movil real: ahi se ve si el texto es legible.

## Errores tipicos
- Exportar a 4K una pieza que se vera en movil: solo pesa mas.
- Cambiar de fps al exportar y arrastrar microsaltos.
- Audio mono a 96 kbps en una pieza con musica: suena a lata.
- Subtitulos con tiempos desincronizados 2 s: se abandonan.

## Referencias
- FFmpeg filtros: https://ffmpeg.org/ffmpeg-filters.html
- FFmpeg codecs: https://ffmpeg.org/ffmpeg-codecs.html
- Especificaciones de YouTube: https://support.google.com/youtube/answer/6375112