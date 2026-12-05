---
name: voz-narrada-local
description: "Genera la voz en off de un video en tu propia maquina, sin nube y sin coste por caracter: elige motor y voz, trocea el guion para que la sintesis no corte la entonacion, mide la duracion real de cada bloque y la devuelve lista para montar, subtitular y normalizar. Usala cuando haya que poner voz a un video, un relato, un webtoon o un curso; cuando pidan 'voz en off', 'narracion', 'locucion', 'leer esto en voz alta', 'texto a voz', 'TTS', 'mis subtitulos no cuadran con la voz' o 'que suene natural'; y cuando el audio tenga que salir sin depender de una API de pago."
category: video
tags: ["voz", "narracion", "tts", "locucion", "offline", "sherpa-onnx", "piper", "subtitulos", "audio"]
---

# Voz narrada local

## Cuando usar

- Hay que poner **voz en off** a un video: explicativo, relato, capitulo de webtoon, curso, anuncio.
- Se quiere que la voz salga **en la propia maquina**: sin claves de API, sin coste por caracter, sin subir el guion a terceros.
- El texto ya existe y hay que convertirlo en audio **con tiempos reales** para montar y subtitular.
- La voz generada suena cortada, atropellada o con pausas donde no toca.

Para montar la pieza: **creacion-de-video** y **usar-hyperframes**. Para el caso completo de un comic narrado: **webtoon-a-video-narrado**. Para musica, efectos y tratamiento de audio: **media-use**. Para el texto que se va a leer: **guiones-video**, **guiones-reels** o **historias-creativas**.

## Que motor elegir

| Motor | Como va | Cuando conviene |
|---|---|---|
| **sherpa-onnx** | Paquete de Python, modelos VITS/Piper en ONNX, todo local | Opcion por defecto: rapido en CPU, muchos idiomas, sin dependencias raras |
| **Piper** | Ejecutable suelto que lee texto por la entrada estandar | Cuando no se quiere instalar Python o se llama desde un script de montaje |
| **Un servicio en la nube** | API con clave | Solo si hace falta una voz concreta de actor; asume coste, latencia y que el guion sale de casa |

Regla: si el guion es largo o se va a iterar mucho, motor local. Sale gratis, no tiene limite de ritmo y se puede repetir una frase cincuenta veces sin pensarlo.

Los modelos de voz son **uno por idioma y variante** (no es lo mismo espanol de Espana que de Mexico o Argentina). Elige la variante del publico: una voz neutra no es neutra para nadie.

## Instalacion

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
- Una voz de calidad media pesa entre 20 y 80 MB. Guarda todas las voces en una sola carpeta (`voces/<idioma>/<voz>/`) y anota en el proyecto cual se uso: si manana cambias de voz, la mitad del audio suena distinta.

## El flujo

1. **Prepara el texto para el oido**, no para el ojo: frases de 8-16 palabras, numeros escritos como se dicen, siglas resueltas, sin parentesis ni guiones largos.
2. **Marca las pronunciaciones dificiles** (nombres propios, japonesismos, siglas, unidades) en un glosario y corrige el texto antes de sintetizar. Corregir despues, a mano, sobre el audio es el triple de trabajo.
3. **Trocea por parrafo**, no por frase. La sintesis por frase suelta pierde la entonacion y suena a robot leyendo una lista.
4. **Genera un archivo por bloque** (`voz/e001.wav`, `voz/e002.wav`, ...) y **mide la duracion real** de cada uno. Ese numero, no una estimacion, es lo que manda en el montaje y en los subtitulos.
5. **Anade silencios** de 0,3-0,5 s al final de cada bloque y 1-2 s al principio y al final de la pieza.
6. **Normaliza** el resultado: objetivo **-16 LUFS** para web, **-14 LUFS** para redes, pico maximo **-1 dBFS**.
7. **Escucha completa** antes de montar. La voz que suena mal en el minuto 4 no se arregla en el montaje.

```bash
# 1) Sintetiza un archivo por bloque y mide duraciones reales.
python skills/voz-narrada-local/scripts/narrar.py --narracion narracion.json --out trabajo/voz --voz voces/es/voz-es --motor sherpa

# 2) Con las duraciones reales, saca subtitulos y linea de tiempos.
python skills/webtoon-a-video-narrado/scripts/narracion_a_srt.py --narracion trabajo/voz/narracion_con_duraciones.json --out trabajo

# 3) Une la voz con la pieza (o deja que la linea de tiempos la coloque).
ffmpeg -f concat -safe 0 -i voz/lista.txt -c copy trabajo/voz/narracion.wav
```

- `narrar.py` escribe `narracion_con_duraciones.json`: el mismo guion con la **duracion medida** de cada bloque ya rellena. Cualquier montaje que lea ese archivo queda sincronizado con el audio de verdad.
- El motor `prueba` genera **pistas mudas** con la duracion estimada: sirve para montar y revisar el ritmo antes de tener la voz definitiva.

## Ritmo y naturalidad

| Regla | Valor |
|---|---|
| Velocidad de lectura | 150 palabras por minuto ±10 % |
| Duracion de un bloque con voz | 1,5-8 s; por encima, se parte el texto |
| Silencio entre bloques | 0,3-0,5 s |
| Silencio tras una frase dura | 0,6-1,0 s |
| Silencio total por minuto | 1-2 s sin voz: el silencio tambien narra |
| Pausa antes del golpe | 0,2-0,4 s: hace que la frase siguiente entre mas fuerte |

- **No aceleres la sintesis para que quepa**: recorta texto. Una voz atropellada se nota mas que una frase menos.
- Alterna frases cortas y largas en el texto; si todas miden lo mismo, la voz se vuelve monotona.
- La misma voz acelera en una lista y se frena en una despedida. Ajusta la velocidad **por bloque**, no global.
- Si la voz sale demasiado plana, quita palabras antes de tocar la entonacion: `speed` por encima de 1,15 y por debajo de 0,85 empieza a sonar raro.

## Ruido, respiracion y pegotes

- Deja **0,15-0,25 s de aire** al principio y al final de cada bloque generado: cortar a hueso produce chasquidos.
- Une bloques con una **microfundido** de 20-40 ms, no con un corte seco.
- Cuidado con los fades largos: sobre una voz, un fundido de 300 ms se oye como un bostezo.
- Si el motor deja un chasquido al cerrar el archivo, recorta 5 ms del final con `ffmpeg -af "atrim=start=0.02"`.
- **No metas reduccion de ruido agresiva**: sobre una voz limpia, come consonantes y suena a lata. Solo se usa si hay zumbido real.
- Quita el DC offset si la onda no esta centrada (`highpass=f=60`).
- La musica va **por debajo** de la voz con ducking (baja 6-10 dB mientras se habla), no al lado compitiendo.

## Subtitulos y voz: mismo origen

Los subtitulos se generan del **mismo texto y las mismas duraciones** que la voz. Si se transcribe el audio despues, aparecen dos verdades distintas y el video se desincroniza.

- Tras sintetizar, los tiempos salen de los archivos reales, no de una estimacion por palabras.
- Maximo 42 caracteres por linea y 2 lineas por pantalla.
- Nada que aparezca y desaparezca en menos de 0,8 s.
- Revisa nombres propios y cifras: es donde el oido y la maquina fallan.
- Si hay subtitulos y ademas rotulos de la propia imagen, no los superpongas.

## Organizacion de la carpeta de trabajo

```
trabajo/voz/
  e001.wav                 audio del bloque 1
  e002.wav
  narracion.wav            union final
  narracion_con_duraciones.json   guion con duraciones reales
  lista.txt                lista para el concat de ffmpeg
  glosario.md              pronunciaciones corregidas
```

- Un archivo por bloque permite **regenerar solo lo que cambio**: si se corrige una frase, repetir ese bloque es instantaneo.
- Nunca sobrescribas la voz anterior a ciegas: al regenerar, mueve la version previa a `voz/_previo/`.

## Errores tipicos

- **Sintetizar el guion tal cual se escribio**: parentesis, siglas y numeros sueltos salen deletreados.
- **Trocear por frase**: entonacion rota y pausas donde no toca.
- **Montar con duraciones estimadas** y descubrir en el render que la voz se sale del plano.
- **Acelerar la voz** en lugar de recortar el texto.
- **Voz equivocada de variante**: un publico mexicano escuchando una voz de Espana (o al reves) lo nota en la primera frase.
- **Cambiar de voz a mitad de proyecto**: se oye como un doblaje distinto.
- **Normalizar a 0 dBFS**: satura en cuanto se sube el volumen en el movil.
- **Musica sin ducking**: no se entiende la narracion.
- **Subtitulos transcritos del audio** en vez de generados del guion: dos verdades y deriva de tiempos.
- **No escuchar completo antes de montar**: el fallo estaba en el minuto 4.

## Checklist antes de entregar

1. ¿Hay un archivo por bloque y se puede regenerar uno solo?
2. ¿Las duraciones son las **medidas** del audio, no una estimacion?
3. ¿Todo el texto esta dentro de 150 palabras por minuto ±10 %?
4. ¿Hay silencios entre bloques y 1-2 s al final de la pieza?
5. ¿La voz esta normalizada a -16 o -14 LUFS con pico <= -1 dBFS?
6. ¿La musica baja mientras se habla?
7. ¿Los subtitulos salen del mismo texto y los mismos tiempos que la voz?
8. ¿Se ha anotado que voz y que version del modelo se usaron?
9. ¿Se ha escuchado la pieza entera, de principio a fin?
10. ¿Queda claro si el audio es definitivo o una prueba muda?

## Continuar el trabajo

- Comic o webtoon narrado de principio a fin: **webtoon-a-video-narrado**.
- Musica, efectos, ambiente y tratamiento de imagen: **media-use**.
- Montaje, cortes, subtitulos quemados y compresion: **creacion-de-video**.
- Render con HyperFrames y su diagnostico: **usar-hyperframes**.
- Escribir lo que se va a leer: **guiones-video** y **guiones-reels**.

## Inspiracion

Skill original, escrita para este repositorio. La idea viene de la entrada **Sherpa ONNX Local Text-to-Speech** del top de habilidades de mcpmarket.com (una de las mejor clasificadas de la plataforma), y del motor libre **k2-fsa/sherpa-onnx** (Apache-2.0), que es el que se propone como opcion por defecto. El texto no es una copia de ninguno de los dos.
