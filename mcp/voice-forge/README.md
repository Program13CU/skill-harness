# voice-forge

Voz y **clonación de voz** para DeepSeek Harness: un servidor MCP con ocho
herramientas para narrar texto, clonar una voz desde audios reales y producir la
locución completa de un cómic, manga o webtoon viñeta a viñeta, con varios
personajes y con las **duraciones reales** medidas del audio (no estimadas).

Nace para emparejarse con las skills `comic-manga-creacion`,
`webtoon-a-video-narrado` y `voz-narrada-local` del repositorio
[skill-harness](https://github.com/Program13CU/skill-harness), y su JSON de
salida es el mismo que ya consumen esos flujos, así que se puede sustituir el
motor de voz sin tocar el montaje ni los subtítulos.

## Lo más ligero que funciona

Si solo necesitas narrar (no clonar tu voz), **no instales nada pesado**:

| Opción | Peso | Red | Factor medido |
|---|---|---|---|
| `edge` | ~3 MB (paquete pip) | sí | 0,31x |
| `piper` | 64 MB por voz | no | 0,43x |
| `sapi` | 0 MB | no | 0,18x |

`edge` es la opción por defecto: gratis, sin clave, sin cuenta y con unas 40
variantes de español (España, México, Argentina, Colombia, Chile, Perú…).
`piper` es la misma idea sin conexión. La clonación de tu voz es **opcional**:
solo cuando el timbre es el requisito.

## Qué resuelve

| Problema | Herramienta |
|---|---|
| «Pon voz a este texto» | `voice_speak` |
| «Clona mi voz con estas grabaciones» | `voice_clone` |
| «Narra este cómic viñeta a viñeta, con dos personajes» | `voice_story` |
| «¿Esta voz suena natural?» | `voice_preview` |
| «¿Qué motor puedo usar en este equipo?» | `voice_engines` |
| «Falta torch / falta edge-tts» | `voice_setup` |

## Motores

| Motor | Clona | Red | Naturalidad | Notas |
|---|---|---|---|---|
| `xtts` — XTTS v2 (coqui-tts) | **sí** | no | alta | Clona en local con 6-30 s de voz. ~2,5 GB, en CPU tarda varias veces el tiempo real. |
| `elevenlabs` | **sí** | sí | máxima | La voz más natural y la clonación más rápida. Requiere clave y plan de pago. |
| `edge` — voces de Microsoft Edge | no | sí | alta | Gratis, sin clave, ~40 variantes de español. El mejor defecto para narrar. |
| `piper` — voces ONNX locales | no | no | media | Offline y rápido en CPU. **El motor local que funciona en Windows.** |
| `sherpa` — VITS/Piper ONNX | no | no | media | Rápido en CPU, pero las ruedas de Windows no traen espeak-ng: no fonemiza voces Piper. |
| `sapi` — voces de Windows | no | no | baja | Cero instalación, funciona sin internet. Respaldo. |

El motor se elige solo (`motor: "auto"`): para narrar prefiere `edge`; para
clonar, `elevenlabs` y luego `xtts`. Un motor sin sus dependencias no rompe
nada: queda como no disponible y se explica qué falta.

## Realidad del equipo

Medido en la máquina donde se desarrolló (AMD Ryzen de 8 hilos, Radeon Vega 8
integrada, 7,4 GB de RAM, sin CUDA, Python 3.13):

- `edge`, `sapi` y `piper` funcionan ya, sin GPU, y los tres van **más rápido que
  el tiempo real** (0,31x, 0,18x y 0,43x medidos con un párrafo de 14 s de audio).
  `sherpa-onnx` instalado desde PyPI en Windows **no puede usar voces Piper**
  (sus ruedas se compilan sin espeak-ng y la síntesis devuelve 0 muestras); para
  lo mismo, usa `piper`.
- **La clonación local funciona, pero es lenta**: XTTS v2 en CPU genera a un
  ritmo de 2-6 veces el tiempo real. Una frase de 8 s puede tardar 20-50 s.
  Para 15-20 viñetas es asumible; para un audiolibro, no.
- No hay CUDA: `chatterbox-tts` y `f5-tts` (los otros buenos clonadores
  zero-shot) quedan descartados por lentitud extrema en CPU, no por licencia.
- Con 7,4 GB de RAM, torch en CPU va justo: cierra otras aplicaciones pesadas
  antes de una tanda larga de clonación.

Si la naturalidad manda y el presupuesto lo permite, `elevenlabs` gana a todo lo
local. Si la voz no puede salir del equipo, `xtts`.

## Instalación

```powershell
# Motores ligeros (edge-tts, sherpa-onnx, ffmpeg): unos 60 MB
powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1

# Con clonación local (~2,5 GB, opcional)
powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 -ConClonacion
```

El servidor MCP **no necesita ninguna dependencia obligatoria**: solo biblioteca
estándar. Arranca siempre y va diciendo qué motor falta.

## Registro en el harness

```powershell
# Añade el servidor a la configuración de MCP Center y de Panel Central
python scripts\registrar_mcp.py
```

El script hace copia de seguridad de los archivos que toca, es idempotente y con
`--quitar` deshace el cambio. Para revisar sin escribir nada:

```powershell
python scripts\registrar_mcp.py --mostrar
```

Cuando el servidor está conectado, las herramientas aparecen como
`mcp__voice-forge__voice_speak`, `mcp__voice-forge__voice_clone`, etc.

## Ejemplos

```python
# 1. ¿Qué hay disponible?
voice_engines()

# 2. Clonar mi voz (6-30 s limpios, una sola persona)
voice_clone(nombre="mi-voz", muestras=["C:/audio/mi-voz-1.wav", "C:/audio/mi-voz-2.wav"])

# 3. Muestra corta para juzgar la naturalidad
voice_preview(perfil="mi-voz", texto="Hay algo bajo el agua que no debería estar ahí.")

# 4. La historia completa, con narrador y personaje
voice_story(
  out="C:/proyecto/voz",
  perfiles={"narrador": "mi-voz", "chico": "voz-joven"},
  guion=[
    {"panel": "p001_v01", "texto": "La ciudad amanece gris.", "hablante": "narrador", "pausa": 0.4},
    {"panel": "p001_v02", "texto": "¿Otra vez tú?", "hablante": "chico"},
    {"panel": "p001_v03", "texto": "", "duracion": 1.2, "nota": "atmósfera"},
  ],
)
```

`voice_story` deja en la carpeta: `e001.wav`… (un archivo por viñeta),
`narracion.wav`, `lista.txt`, `narracion_con_duraciones.json` y `narracion.srt`.

## Dónde guarda las cosas

```
%DSH_HOME%/data/voice-forge/
  voices/<perfil>/perfil.json    metadatos del clon (motor, idioma, muestras)
  voices/<perfil>/muestras/      los audios originales, sin tocar
  voices/<perfil>/ref.wav        referencia preparada: mono, 24 kHz
  out/                           salidas sueltas
  models/                        modelos descargados (XTTS vive aquí: TTS_HOME)
```

Se cambia con `VOICE_FORGE_HOME`. La clave de ElevenLabs se lee de
`ELEVENLABS_API_KEY`; nunca se escribe en el perfil.

## Requisitos de una buena muestra

- 6-30 s de voz continua, una sola persona, sin música ni segunda voz.
- WAV o MP3; el motor lo convierte a mono 24 kHz.
- Sin ruido de fondo apreciable: XTTS clona también el ruido.
- Habla normal, no susurro ni grito; si lees, que sea con la entonación que
  quieres reproducir.
- Varias muestras se concatenan en orden, así que graba frases completas y no
  palabras sueltas.

## Licencias

- Código: MIT.
- `xtts` usa el modelo **XTTS v2**, con licencia Coqui Public Model License
  (uso no comercial). Para uso comercial, `elevenlabs` o una voz propia.
- `sherpa` es Apache-2.0; cada modelo VITS/Piper tiene la suya.
- `edge` usa el servicio de voces de Microsoft Edge: gratis, pero sujeto a sus
  términos.
