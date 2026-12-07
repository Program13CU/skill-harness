---
name: voz-clonada
description: "Pone voz a tus proyectos con voces naturales ya establecidas —las neuronales de Edge, gratis y sin instalar nada— y clona la tuya solo si de verdad hace falta: elige motor y voz, comprueba cómo suena, produce la narración de un cómic, manga o webtoon viñeta a viñeta con varios personajes y devuelve las duraciones reales y los subtítulos. Úsala cuando pidan 'pon voz a mi cómic', 'voz en off', 'narración natural', 'lee esto en voz alta', 'text to speech', 'una voz que suene humana', 'clona mi voz' o 'que la narración suene a mí'. No la uses para montar el vídeo —eso es webtoon-a-video-narrado— ni para música y efectos —media-use—; para TTS local sin clonar, voz-narrada-local."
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

## Voces ya hechas (vía ligera) o clonar la tuya

**Lo primero: si no necesitas que suene a ti, no instales nada.** Las voces
neuronales de Edge son gratuitas, sin clave y con decenas de variantes de
español; suenan naturales y no pesan. Ese es el camino corto para casi todo.

| Vía | Motor | Peso | Red | Naturalidad | Medido |
|---|---|---|---|---|---|
| Voces ya hechas | edge | ~3 MB (paquete pip) | sí | alta | 14,2 s de audio en 4,5 s (0,31x) |
| Voces ya hechas | piper | 64 MB por voz | no | media | 13,8 s en 5,9 s (0,43x) |
| Voces ya hechas | sapi | 0 MB | no | baja | 13,2 s en 2,4 s (0,18x) |
| Tu propia voz | xtts | ~2,5 GB | no | alta | no medido aquí (CPU: 2-6x) |
| Tu propia voz | elevenlabs | 0 MB | sí | máxima | no medido (de pago) |

- **Empieza por `edge`**: es lo más natural por MB que hay en español y no
  requiere cuenta. Sirve para narración, para doblar y para probar ritmos.
- **`piper`** es la alternativa sin conexión: una voz de 64 MB y a correr.
  Suena a locutor de informativo, no a actor.
- **`sapi`** es el respaldo: cero instalación, voz plana.
- **Clonar tu voz** solo cuando el timbre sea el requisito (una marca personal,
  un audiolibro tuyo, un personaje que ya tiene voz). Ahí sí: `xtts` en local
  (2,5 GB, lento en CPU) o `elevenlabs` (de pago, inmediato).

Empieza siempre por `voice_engines`: dice qué está listo **en este equipo** y qué
falta en cada caso. Un motor sin dependencias no rompe nada: aparece como no
disponible con la instrucción exacta para activarlo.

Detalle de licencias, latencias medidas y comparativa de naturalidad:
[references/01-motores-y-naturalidad.md](references/01-motores-y-naturalidad.md).

## El flujo

**Voz ya hecha** (el caso normal, sin instalar nada):

```text
1. voice_engines                    → ¿qué motor está listo en este equipo?
2. voice_list(motor="edge")         → elige la voz: variante del público
3. voice_preview(motor, voz)        → escúchala antes de producir nada
4. voice_story(guion, voz)          → el audio de la historia
5. duraciones + subtítulos          → montaje y sincronía
```

**Con tu voz clonada** (solo si el timbre es el requisito):

```text
1. voice_engines                    → ¿hay motor de clonación listo?
2. voice_clone(nombre, muestras)    → perfil de voz reutilizable
3. voice_preview(perfil)            → ¿suena natural? insiste aquí
4. voice_story(guion, perfiles)     → el audio de la historia
5. duraciones + subtítulos          → montaje y sincronía
```

Pasos:

0. **Si vas a clonar, comprueba los derechos** de la voz. Si no es tuya y no hay
   permiso escrito, para y dilo.
1. **Elige la voz** con `voice_list(motor="edge")`: fija la variante del público
   (España, México, Argentina…) antes de grabar nada. Una voz neutra no es
   neutra para nadie.
2. **Si clonas, prepara la muestra** (ver la sección siguiente): sin una muestra
   limpia el clon sale inestable y ninguna herramienta lo arregla después.
   ```text
   voice_clone(nombre="mi-voz", muestras=["C:/audio/voz1.wav", "C:/audio/voz2.wav"])
   ```
3. **Escucha una muestra corta** antes de gastar tiempo o dinero:
   ```text
   voice_preview(perfil="mi-voz", texto="Hay algo bajo el agua que no debería estar ahí.")
   ```
4. **Produce**. Texto suelto con `voice_speak`; historia por viñetas con
   `voice_story`, que acepta una voz distinta por personaje.
5. **Monta con las duraciones medidas**, nunca con estimaciones: el JSON de
   salida trae la duración real de cada bloque y los subtítulos ya calculados.

### Línea de comandos, cuando no haya MCP

```bash
python scripts/voz.py motores
python scripts/voz.py hablar --motor edge --voz es-MX-DaliaNeural --texto "Hola." --out salida/voz.wav
python scripts/voz.py historia --guion guion.json --out salida/voz
python scripts/voz.py clonar --nombre mi-voz --muestra C:/audio/voz1.wav --muestra C:/audio/voz2.wav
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
