---
name: voz-clonada
description: "Clona tu voz a partir de audios reales y úsala para narrar, doblar o poner voz a tus proyectos: crea el perfil de voz, comprueba que suena natural, habla con esa voz y narra una historia de cómic, manga o webtoon con varios personajes y duraciones reales. Úsala cuando pidan 'clona mi voz', 'quiero que suene como yo', 'usa mi voz para narrar', 'pon voz a mi cómic con mi timbre', 'voz en off con mi voz', 'voice cloning', 'text to speech con mi propia voz' o 'que la narración suene a mí'. No la uses para texto a voz sin clonar —eso es voz-narrada-local—, ni para montar el vídeo —webtoon-a-video-narrado—, ni para música y efectos —media-use—."
category: ia
tags: ["voz", "clonacion-de-voz", "tts", "narracion", "doblaje", "xtts", "elevenlabs", "comic", "manga", "audio"]
whenToUse: "Clonar una voz desde muestras de audio, guardarla como perfil reutilizable, generar locución con ese timbre y producir la narración multivolumen de un cómic, manga o webtoon. Elígela cuando importe que la voz sea la del usuario; para TTS corriente sin clonar, usa voz-narrada-local."
---

# Voz clonada: que suene a ti

Esta skill convierte **una muestra de tu voz** en un perfil reutilizable y produce
audio con ese timbre. El trabajo real lo hace el servidor MCP voice-forge, que se
encarga de los motores (XTTS local, ElevenLabs en la nube, voces de Edge,
sherpa-onnx y las de Windows) y de medir las duraciones reales de cada bloque.

## Cuándo usar

- Piden **clonar una voz**: «clona mi voz», «quiero que suene como yo», «usa mi
  voz para narrar», «voice cloning», «TTS con mi propia voz».
- Hay que **doblar o narrar** un cómic, manga, webtoon o relato con una voz
  concreta, propia o autorizada.
- Ya hay un perfil de voz y hay que **producir una tanda**: varias viñetas, uno o
  varios personajes, con tiempos que sirvan para montar y subtitular.
- El audio tiene que ser **natural** y hay que decidir qué motor lo consigue en
  este equipo, con su coste en tiempo y en dinero.

Y cuándo **no**:

| Si el problema es… | Ve a |
|---|---|
| Texto a voz sin clonar, sin coste y sin salir del equipo | voz-narrada-local |
| Montar el vídeo, subtítulos quemados, render | webtoon-a-video-narrado |
| Música, efectos, ambiente, tratamiento de imagen | media-use |
| Escribir lo que se va a leer | historias-creativas |

**Regla de oro**: nunca clones una voz que no sea tuya o sobre la que no tengas
permiso escrito. La clonación de voz es dato biométrico en varias
jurisdicciones y el resultado puede ser indistinguible de la persona real.

## Qué motor elegir

| Motor | Clona | Necesita | Naturalidad | Cuándo |
|---|---|---|---|---|
| elevenlabs | sí | clave y plan de pago, internet | máxima | Cuando la naturalidad es lo primero y el presupuesto lo permite |
| xtts | sí | ~2,5 GB instalados, CPU basta | alta | Cuando la voz **no puede salir del equipo** |
| edge | no | internet, sin clave | alta | Narración con muchas variantes de español, gratis |
| piper | no | una voz ONNX (~64 MB), sin red | media | Texto largo, offline, rápido en CPU; el local que funciona en Windows |
| sherpa | no | una voz ONNX, sin red | media | Solo voces con léxico propio: en Windows no fonemiza las de Piper |
| sapi | no | Windows, nada más | baja | Respaldo sin internet ni instalación |

Empieza siempre por `voice_engines`: dice qué está listo **en este equipo** y qué
falta en cada caso. Un motor sin dependencias no rompe nada: aparece como no
disponible con la instrucción exacta para activarlo.

Detalle de licencias, latencias medidas y comparativa de naturalidad:
[references/01-motores-y-naturalidad.md](references/01-motores-y-naturalidad.md).

## El flujo

```text
1. voice_engines                     → ¿qué motor puedo usar aquí?
2. voice_clone(nombre, muestras)     → perfil de voz clonada
3. voice_preview(perfil)             → ¿suena natural? escúchala antes de producir
4. voice_speak / voice_story         → el audio de verdad
5. duraciones reales + subtítulos    → montaje y sincronía
```

0. **Comprueba los derechos** de la voz antes de clonarla. Si no es tuya y no
   hay permiso, para y dilo.
1. **Prepara la muestra** (ver la sección siguiente). Sin una muestra limpia, el
   clon sale inestable y ninguna herramienta lo arregla después.
2. **Crea el perfil**:
   ```text
   voice_clone(nombre="mi-voz", muestras=["C:/audio/voz1.wav", "C:/audio/voz2.wav"])
   ```
   Devuelve el perfil con su motor, su idioma y los segundos de referencia.
3. **Escucha una muestra corta** antes de gastar tiempo o dinero:
   ```text
   voice_preview(perfil="mi-voz", texto="Hay algo bajo el agua que no debería estar ahí.")
   ```
4. **Produce**. Dos caminos:
   - Texto suelto: `voice_speak(texto="…", perfil="mi-voz", formato="wav")`.
   - Historia por viñetas: `voice_story(guion=[…], out="…", perfiles={…})`.
5. **Monta con las duraciones medidas**, nunca con estimaciones: el JSON de
   salida trae la duración real de cada bloque y los subtítulos ya calculados.

### Línea de comandos, cuando no haya MCP

```bash
python scripts/voz.py motores
python scripts/voz.py clonar --nombre mi-voz --muestra C:/audio/voz1.wav --muestra C:/audio/voz2.wav
python scripts/voz.py hablar --perfil mi-voz --texto "Hola, soy yo." --out salida/voz.wav
python scripts/voz.py historia --guion guion.json --out salida/voz --perfil narrador=mi-voz
```

El script localiza el paquete voice-forge por `VOICE_FORGE_ROOT`; si no lo
encuentra, lo dice y explica cómo instalarlo (mira el README del MCP).

## Muestras de voz: cómo grabarlas

| Regla | Valor |
|---|---|
| Duración total | 6-30 s (menos de 5 s, timbre inestable; más de 60 s, no mejora) |
| Personas | una sola, sin segunda voz ni coros |
| Fondo | silencio real: sin música, televisión, ventilador ni reverberación de baño |
| Formato | WAV o MP3; el motor lo convierte a mono 24 kHz |
| Frases | completas y con la entonación que quieres reproducir |
| Volumen | pico entre -12 y -3 dBFS; ni saturado ni susurrado |

- Graba **dos o tres tomas** de frases distintas en vez de una larga: el perfil
  las concatena y el clon gana estabilidad.
- No uses fragmentos de vídeos con música de fondo ni llamadas de teléfono:
  XTTS clona también el ruido y la banda estrecha.
- Si la única muestra disponible tiene zumbido, dilo: es mejor grabar otra cosa
  que entregar un clon que suena a lata.

## Voz natural: lo que de verdad cambia el resultado

1. **El texto está escrito para el oído, no para el ojo.** Frases de 8-16
   palabras, números escritos como se dicen, sin paréntesis ni siglas sueltas.
2. **El ritmo se ajusta por bloque, no global.** 150 palabras por minuto ±10 %.
   `velocidad` por encima de 1,15 o por debajo de 0,85 suena raro: si no cabe,
   recorta texto, no aceleres la síntesis.
3. **Los silencios son parte de la interpretación.** 0,3-0,5 s entre viñetas,
   0,6-1,0 s tras una frase dura, 1-2 s al principio y al final.
4. **Nada de normalización agresiva a 0 dBFS.** -16 LUFS para web, -14 para
   redes, pico máximo -1 dBFS.
5. **Una voz por personaje y la misma durante todo el proyecto.** Cambiar de voz
   a mitad se oye como un doblaje distinto.
6. **La muestra manda.** Un clon de 5 segundos con ruido sonará peor que una voz
   integrada limpia: elige la muestra antes que el motor.

## Historias de cómic, manga y webtoon

El guion de entrada es una lista de viñetas; cada una puede llevar su voz:

```json
[
  {"panel": "p001_v01", "texto": "La ciudad amanece gris.", "hablante": "narrador", "pausa": 0.5},
  {"panel": "p001_v02", "texto": "¿Otra vez tú?", "hablante": "chico", "pausa": 0.4},
  {"panel": "p001_v03", "texto": "", "duracion": 1.2, "nota": "atmósfera, sin voz"}
]
```

```text
voice_story(
  guion=guion,
  out="proyecto/voz",
  perfiles={"narrador": "mi-voz", "chico": "voz-joven"},
  pausa=0.35, normalizar_lufs=-16,
)
```

Salida, idéntica a la que ya consumen los flujos de cómic y webtoon:
un WAV por viñeta, la unión final, `lista.txt` para el concat de ffmpeg,
`narracion_con_duraciones.json` con la **duración medida** de cada bloque y
`narracion.srt` generado del mismo texto y los mismos tiempos.

Guion multi-personaje, mapa de voces y cómo encadenarlo con el montaje:
[references/02-guion-multipersonaje.md](references/02-guion-multipersonaje.md).

## Errores típicos

| Síntoma | Causa | Arreglo |
|---|---|---|
| El clon suena metálico o cambia de timbre entre frases | Muestra corta, con ruido o con varias personas | Regraba 10-20 s limpios de una sola voz y rehaz el perfil |
| «falta torch», «falta edge-tts» | Dependencias del motor sin instalar | `voice_setup(motor="xtts", instalar=true)` o el comando que imprime `voice_engines` |
| La voz habla en otro acento | `idioma` o variante equivocada | Fija `idioma` en el perfil y elige voz de la variante del público |
| El audio se corta o se atropella | Texto demasiado largo en un bloque | Parte la viñeta; bloques de 1,5-8 s |
| Los subtítulos no cuadran con la voz | Se transcribió el audio en vez de usar el guion | Genera los subtítulos del mismo JSON de duraciones |
| Suena saturado en el móvil | Normalizado a 0 dBFS | Normaliza a -16 LUFS (web) o -14 (redes), pico -1 dBFS |
| Tarda muchísimo | XTTS en CPU: 2-6 veces el tiempo real | Baja a 2-4 bloques por tanda o usa elevenlabs/edge |
| El perfil no aparece en `voice_list` | Se creó en otra carpeta de datos | Revisa `VOICE_FORGE_HOME`; el perfil vive en `voices/<id>` |

Diagnóstico de fallos concretos, cómo comparar motores con el oído y qué hacer
si el audio sale mal: [references/03-problemas-y-verificacion.md](references/03-problemas-y-verificacion.md).

## Checklist antes de entregar

1. ¿La voz clonada es tuya o tienes permiso explícito por escrito?
2. ¿La muestra tenía 6-30 s, una sola persona, sin música ni ruido?
3. ¿Has **escuchado** una muestra corta antes de producir toda la tanda?
4. ¿Todos los bloques están entre 1,5 y 8 s, a 150 palabras por minuto ±10 %?
5. ¿Las duraciones del JSON son las **medidas** del audio real?
6. ¿Hay silencios entre viñetas y 1-2 s al final de la pieza?
7. ¿El audio está a -16 o -14 LUFS con pico ≤ -1 dBFS?
8. ¿Los subtítulos salen del mismo guion y los mismos tiempos que la voz?
9. ¿Está anotado qué motor, qué perfil y qué versión se usaron?
10. ¿La pieza entera se ha escuchado de principio a fin?

## Continuar el trabajo

- Comic o webtoon narrado de principio a fin: webtoon-a-video-narrado.
- Voz sin clonar, local y gratis: voz-narrada-local.
- Montaje, cortes y compresión: creacion-de-video.
- Música, ambiente y tratamiento de imagen: media-use.
- Escribir lo que se va a leer: historias-creativas.
- Inventar la historia y las viñetas: comic-manga-creacion.

## Recursos

- [references/01-motores-y-naturalidad.md](references/01-motores-y-naturalidad.md) —
  motores, licencias, latencias medidas en un equipo sin GPU y comparativa de
  naturalidad. Léelo al elegir motor o al justificar un coste.
- [references/02-guion-multipersonaje.md](references/02-guion-multipersonaje.md) —
  formato del guion, mapa de voces, pausas y encadenado con subtítulos y
  montaje. Léelo antes de producir una historia con varios personajes.
- [references/03-problemas-y-verificacion.md](references/03-problemas-y-verificacion.md) —
  diagnóstico por síntoma, comparación de motores y verificación de la
  entrega. Léelo cuando el audio salga mal o haya que demostrar que está bien.
- [scripts/voz.py](scripts/voz.py) — la misma funcionalidad por línea de
  comandos, para cuando el MCP no esté conectado.

## Origen

Skill original escrita para este repositorio, sobre el servidor MCP
voice-forge (creado para el mismo fin) y los motores libres XTTS v2
(coqui-tts), sherpa-onnx y las voces de Microsoft Edge. Se apoya en la
experiencia de voz-narrada-local para el troceado, la medida de duraciones y la
entrega de subtítulos, y añade lo que faltaba: la voz del propio usuario.
