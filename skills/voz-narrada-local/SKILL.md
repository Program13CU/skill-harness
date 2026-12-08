---
name: voz-narrada-local
description: "Genera la voz en off de un video en tu propia máquina, sin nube y sin coste por carácter: elige motor y voz, trocea el guión para que la síntesis no corte la entonación, mide la duración real de cada bloque y la devuelve lista para montar, subtitular y normalizar. Úsala cuando haya que poner voz a un video, un relato, un webtoon o un curso; cuando pidan 'voz en off', 'narración', 'locución', 'leer esto en voz alta', 'texto a voz', 'TTS', 'mis subtítulos no cuadran con la voz' o 'que suene natural'; y cuando el audio tenga que salir sin depender de una API de pago."
category: video
tags: ["voz", "narracion", "tts", "locucion", "offline", "sherpa-onnx", "piper", "subtitulos", "audio"]
---

# Voz narrada local

## Cuando usar

- Hay que poner **voz en off** a un video: explicativo, relato, capítulo de webtoon, curso, anuncio.
- Se quiere que la voz salga **en la propia máquina**: sin claves de API, sin coste por carácter, sin subir el guión a terceros.
- El texto ya existe y hay que convertirlo en audio **con tiempos reales** para montar y subtitular.
- La voz generada suena cortada, atropellada o con pausas donde no toca.

Para montar la pieza: **creacion-de-video** y **usar-hyperframes**. Para el caso completo de un comic narrado: **webtoon-a-video-narrado**. Para música, efectos y tratamiento de audio: **media-use**. Para el texto que se va a leer: **guiones-video**, **guiones-reels** o **historias-creativas**.

## Qué motor elegir

| Motor | Cómo va | Cuándo conviene |
|---|---|---|
| **sherpa-onnx** | Paquete de Python, modelos VITS/Piper en ONNX, todo local | Opción por defecto: rápido en CPU, muchos idiomas, sin dependencias raras |
| **Piper** | Ejecutable suelto que lee texto por la entrada estándar | Cuando no se quiere instalar Python o se llama desde un script de montaje |
| **Un servicio en la nube** | API con clave | Solo si hace falta una voz concreta de actor; asume coste, latencia y que el guión sale de casa |

Regla: si el guión es largo o se va a iterar mucho, motor local. Sale gratis, no tiene límite de ritmo y se puede repetir una frase cincuenta veces sin pensarlo.

Los modelos de voz son **uno por idioma y variante** (no es lo mismo español de España que de México o Argentina). Elige la variante del público: una voz neutra no es neutra para nadie.

## Idioma de la voz, obligatorio antes de sintetizar

| Punto | Qué se decide | Ejemplo |
|---|---|---|
| Idioma del texto | En qué idioma está el guión o el material de origen | japonés, chino, coreano, inglés |
| Idioma y variante de salida | En qué idioma se locuta y se subtitula | español latino, español de España, inglés |
| Modelo de voz | Qué voz existe para ese idioma y variante | los modelos son por idioma: no se puede locutar lo que el modelo no tiene |
| Qué se traduce | Narración, diálogos, rótulos, onomatopeyas | todo salvo las onomatopeyas, que se recrean como efecto |

- **Si el material de origen está en otro idioma, traduce antes de sintetizar**: la voz no arregla una traducción mala, la amplifica. Pasa el texto por **traduccion-profesional** (japonés, chino, ruso, inglés, alemán y francés) y **respeta la trama**: glosario cerrado de nombres y términos, honoríficos y juegos de palabras adaptados buscando el mismo efecto, y referencias culturales explicadas o adaptadas sin romper la escena.
- La traducción se hace **sobre el texto escrito**, nunca sobre el audio ya generado: voz y subtítulos salen del mismo guión traducido, o se desincronizan.
- El **modelo manda**: si no hay una voz decente para el idioma o la variante pedida, dilo antes de empezar y ofrece alternativas (otra variante, otro motor o subtítulos sin voz).
- Adapta el texto al **oído** del idioma de salida: el español necesita más palabras que el inglés o el japonés para decir lo mismo, y eso cambia la duración. Cuenta palabras por minuto en el idioma de destino, no en el de origen.
- Si el idioma de salida coincide con el del material, dilo y no traduzcas nada: revisa solo la puntuación y las pausas.

## Cuando el motor local no arranca

Las tres averías que aparecen de verdad, con su síntoma y su salida:

| Síntoma | Causa | Salida |
|---|---|---|
| WAV de 0 bytes y el error `phoneme_codepoints is empty, no lexicon, and no frontend available` | El paquete de `sherpa-onnx` no se compiló con espeak-ng, y las voces Piper de español lo necesitan para pasar el texto a fonemas | Cambia de motor |
| `piper.exe` termina con el código `-1073740791` (`0xC0000409`) | El binario de Windows de 2023 crashea con algunos modelos y con el `onnxruntime` que trae | Cambia de motor |
| La voz existe pero suena a otro país | Se eligió la variante equivocada | Elige otra voz del mismo idioma |

**Salida práctica: `edge-tts`.** Es gratis, no pide clave y trae voces de muchos países y variantes, incluidas `es-CU`, `es-MX`, `es-AR`, `es-CO` y `es-ES`:

```bash
python -m pip install edge-tts soundfile numpy
python -m edge_tts --list-voices        # busca las que empiezan por tu idioma
python -m edge_tts --voice es-CU-ManuelNeural --text "Hola" --write-media salida.mp3
```

- Entrega **MP3**: para el resto del flujo (medir duraciones, unir bloques, montar) conviértelo a WAV con `soundfile`, que trae la biblioteca necesaria en el propio paquete.
- Necesita red. Si el encargo es sin conexión, `espeak-ng` siempre funciona pero suena robótico: úsalo solo para una maqueta de tiempos.
- En Windows, `System.Speech` (SAPI) es el último recurso: solo hay voces instaladas si el idioma está en el sistema.

Lo que no hay que hacer: seguir peleándose con el motor cuando el error dice que le falta un frontend. Se cambia de motor y se sigue.

## Varios personajes: reparto de voces

Cuando la historia tiene diálogo, no se usa una sola voz en off: se reparte **una voz por personaje** y se mezclan.

| Caso | Qué usar |
|---|---|
| Narración en tercera persona | Una voz de narrador, la misma en toda la pieza |
| Diálogo entre personajes | Una voz distinta por personaje, con `reparto.py` |
| Secundario que dice dos frases | Voz distinta del narrador, aunque comparta la de otro secundario |
| Dos personajes que hablan entre sí | **Nunca la misma voz**: es lo que hace imposible seguir el diálogo |

Reglas de reparto:

- **Contraste antes que realismo**: lo que importa es que se distingan. Alterna género y país dentro del mismo idioma antes de tocar el tono.
- **Un mundo, un acento**: si la historia ocurre en un sitio, todos los personajes comparten variante; el acento distinto se reserva para el forastero.
- Los ajustes finos (`rate`, `pitch`, `volumen`) separan voces parecidas, pero **no sustituyen** a una voz distinta.
- El **narrador es un personaje más**: dale su propia voz y no la reutilices.
- Deja el reparto por escrito (`reparto_usado.json`) para poder regenerar una línea suelta sin cambiar el resto.

```bash
# 1) Mira qué voces hay por idioma, género y país.
python -m edge_tts --list-voices

# 2) Escribe el reparto: una entrada por personaje.
#    {
#      "Narrador": { "voz": "es-ES-AlvaroNeural" },
#      "Pimienta": { "voz": "es-CU-BelkysNeural", "rate": "+4%" },
#      "Rey":      { "voz": "es-CU-ManuelNeural", "rate": "-4%" },
#      "Orco":     { "voz": "es-MX-JorgeNeural", "pitch": "-20Hz" }
#    }
# 3) Escribe el guion línea a línea, con su panel para el montaje.
# 4) Locución con una voz por personaje:
python skills/voz-narrada-local/scripts/reparto.py --guion guion.json --reparto reparto.json --out trabajo/voz
```

`reparto.py` deja **un WAV por línea** con su pausa, `dialogo.wav` con todo unido y `reparto_con_duraciones.json` con las duraciones **medidas** y el personaje y la voz de cada línea. Ese archivo lo lee tal cual `narracion_a_srt.py`, así que subtítulos y montaje siguen saliendo del mismo texto.

Para elegir las voces antes de escribir el reparto, sácate el catálogo completo del motor (por idioma, género y país) y trabaja sobre él:

```bash
python skills/voz-narrada-local/scripts/catalogo-voces.py --idiomas es,en,ja --out VOCES.md
python skills/voz-narrada-local/scripts/catalogo-voces.py --idiomas es --genero Femenina
```

## Instalación

```bash
# Motor local (Python 3.9+). El paquete trae las bibliotecas nativas.
python -m pip install --upgrade sherpa-onnx

# Alternativa: Piper, binario suelto por plataforma (piper.exe en Windows).
# Descarga la release de rhasspy/piper y anade su carpeta al PATH.
piper --help
```

Los modelos preentrenados se publican en Hugging Face (los repositorios de voces suelen agrupar una voz por carpeta: archivo `.onnx`, `tokens.txt` y, si aplica, `lexicon.txt` y `espeak-ng-data`).

- Busca la voz por idioma y variante, por ejemplo `vits-piper-es_ES-*` o los paquetes `vits-*` del proyecto.
- **Verifica el nombre exacto antes de descargar**: las voces se renombran y se reemplazan. Abre la ficha del modelo y confirma los archivos que trae.
- Una voz de calidad media pesa entre 20 y 80 MB. Guarda todas las voces en una sola carpeta (`voces/<idioma>/<voz>/`) y anota en el proyecto cuál se usó: si mañana cambias de voz, la mitad del audio suena distinta.

## El flujo

1. **Prepara el texto para el oído**, no para el ojo: frases de 8-16 palabras, números escritos como se dicen, siglas resueltas, sin paréntesis ni guiones largos.
2. **Marca las pronunciaciones difíciles** (nombres propios, japonesismos, siglas, unidades) en un glosario y corrige el texto antes de sintetizar. Corregir después, a mano, sobre el audio es el triple de trabajo.
3. **Trocea por párrafo**, no por frase. La síntesis por frase suelta pierde la entonación y suena a robot leyendo una lista.
4. **Genera un archivo por bloque** (`voz/e001.wav`, `voz/e002.wav`, ...) y **mide la duración real** de cada uno. Ese número, no una estimación, es lo que manda en el montaje y en los subtítulos.
5. **Añade silencios** de 0,3-0,5 s al final de cada bloque y 1-2 s al principio y al final de la pieza.
6. **Normaliza** el resultado: objetivo **-16 LUFS** para web, **-14 LUFS** para redes, pico máximo **-1 dBFS**.
7. **Escucha completa** antes de montar. La voz que suena mal en el minuto 4 no se arregla en el montaje.

```bash
# 1) Sintetiza un archivo por bloque y mide duraciones reales.
python skills/voz-narrada-local/scripts/narrar.py --narracion narracion.json --out trabajo/voz --voz voces/es/voz-es --motor sherpa

# 2) Con las duraciones reales, saca subtitulos y linea de tiempos.
python skills/webtoon-a-video-narrado/scripts/narracion_a_srt.py --narracion trabajo/voz/narracion_con_duraciones.json --out trabajo

# 3) Une la voz con la pieza (o deja que la linea de tiempos la coloque).
ffmpeg -f concat -safe 0 -i voz/lista.txt -c copy trabajo/voz/narracion.wav
```

- `narrar.py` escribe `narracion_con_duraciones.json`: el mismo guión con la **duración medida** de cada bloque ya rellena. Cualquier montaje que lea ese archivo queda sincronizado con el audio de verdad.
- El motor `prueba` genera **pistas mudas** con la duración estimada: sirve para montar y revisar el ritmo antes de tener la voz definitiva.

## Ritmo y naturalidad

| Regla | Valor |
|---|---|
| Velocidad de lectura | 150 palabras por minuto ±10 % |
| Duración de un bloque con voz | 1,5-8 s; por encima, se parte el texto |
| Silencio entre bloques | 0,3-0,5 s |
| Silencio tras una frase dura | 0,6-1,0 s |
| Silencio total por minuto | 1-2 s sin voz: el silencio también narra |
| Pausa antes del golpe | 0,2-0,4 s: hace que la frase siguiente entre más fuerte |

- **No aceleres la síntesis para que quepa**: recorta texto. Una voz atropellada se nota más que una frase menos.
- Alterna frases cortas y largas en el texto; si todas miden lo mismo, la voz se vuelve monótona.
- La misma voz acelera en una lista y se frena en una despedida. Ajusta la velocidad **por bloque**, no global.
- Si la voz sale demasiado plana, quita palabras antes de tocar la entonación: `speed` por encima de 1,15 y por debajo de 0,85 empieza a sonar raro.

## Ruido, respiración y pegotes

- Deja **0,15-0,25 s de aire** al principio y al final de cada bloque generado: cortar a hueso produce chasquidos.
- Une bloques con una **microfundido** de 20-40 ms, no con un corte seco.
- Cuidado con los fades largos: sobre una voz, un fundido de 300 ms se oye como un bostezo.
- Si el motor deja un chasquido al cerrar el archivo, recorta 5 ms del final con `ffmpeg -af "atrim=start=0.02"`.
- **No metas reducción de ruido agresiva**: sobre una voz limpia, come consonantes y suena a lata. Solo se usa si hay zumbido real.
- Quita el DC offset si la onda no está centrada (`highpass=f=60`).
- La música va **por debajo** de la voz con ducking (baja 6-10 dB mientras se habla), no al lado compitiendo.

## Subtítulos y voz: mismo origen

Los subtítulos se generan del **mismo texto y las mismas duraciones** que la voz. Si se transcribe el audio después, aparecen dos verdades distintas y el video se desincroniza.

- Tras sintetizar, los tiempos salen de los archivos reales, no de una estimación por palabras.
- Máximo 42 caracteres por línea y 2 líneas por pantalla.
- Nada que aparezca y desaparezca en menos de 0,8 s.
- Revisa nombres propios y cifras: es donde el oído y la máquina fallan.
- Si hay subtítulos y además rótulos de la propia imagen, no los superpongas.

## Organización de la carpeta de trabajo

```
trabajo/voz/
  e001.wav                 audio del bloque 1
  e002.wav
  narracion.wav            union final
  narracion_con_duraciones.json   guion con duraciones reales
  lista.txt                lista para el concat de ffmpeg
  glosario.md              pronunciaciones corregidas
```

- Un archivo por bloque permite **regenerar solo lo que cambió**: si se corrige una frase, repetir ese bloque es instantáneo.
- Nunca sobrescribas la voz anterior a ciegas: al regenerar, mueve la versión previa a `voz/_previo/`.

## Errores típicos

- **Sintetizar el guión tal cual se escribió**: paréntesis, siglas y números sueltos salen deletreados.
- **Trocear por frase**: entonación rota y pausas donde no toca.
- **Montar con duraciones estimadas** y descubrir en el render que la voz se sale del plano.
- **Acelerar la voz** en lugar de recortar el texto.
- **Voz equivocada de variante**: un público mexicano escuchando una voz de España (o al revés) lo nota en la primera frase.
- **Cambiar de voz a mitad de proyecto**: se oye como un doblaje distinto.
- **Normalizar a 0 dBFS**: satura en cuanto se sube el volumen en el móvil.
- **Música sin ducking**: no se entiende la narración.
- **Subtítulos transcritos del audio** en vez de generados del guión: dos verdades y deriva de tiempos.
- **No escuchar completo antes de montar**: el fallo estaba en el minuto 4.

## Checklist antes de entregar

1. ¿Hay un archivo por bloque y se puede regenerar uno solo?
2. ¿Las duraciones son las **medidas** del audio, no una estimación?
3. ¿Todo el texto está dentro de 150 palabras por minuto ±10 %?
4. ¿Hay silencios entre bloques y 1-2 s al final de la pieza?
5. ¿La voz está normalizada a -16 o -14 LUFS con pico <= -1 dBFS?
6. ¿La música baja mientras se habla?
7. ¿Los subtítulos salen del mismo texto y los mismos tiempos que la voz?
8. ¿Se ha anotado qué voz y qué versión del modelo se usaron?
9. ¿Se ha escuchado la pieza entera, de principio a fin?
10. ¿Queda claro si el audio es definitivo o una prueba muda?

## Continuar el trabajo

- Comic o webtoon narrado de principio a fin: **webtoon-a-video-narrado**.
- Música, efectos, ambiente y tratamiento de imagen: **media-use**.
- Montaje, cortes, subtítulos quemados y compresión: **creacion-de-video**.
- Render con HyperFrames y su diagnóstico: **usar-hyperframes**.
- Escribir lo que se va a leer: **guiones-video** y **guiones-reels**.

## Inspiración

Skill original, escrita para este repositorio. La idea viene de la entrada **Sherpa ONNX Local Text-to-Speech** del top de habilidades de mcpmarket.com (una de las mejor clasificadas de la plataforma), y del motor libre **k2-fsa/sherpa-onnx** (Apache-2.0), que es el que se propone como opción por defecto. El texto no es una copia de ninguno de los dos.
