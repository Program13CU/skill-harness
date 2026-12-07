# Problemas y verificación

## Diagnóstico por síntoma

| Síntoma | Comprobación | Causa habitual | Arreglo |
|---|---|---|---|
| «No hay ningún motor disponible» | `voice_engines` y mira `detalle` de cada uno | Falta la dependencia o la clave | `voice_setup(motor="…", instalar=true)` o instala lo que dice el detalle |
| «falta torch» al clonar en local | `voice_engines` | XTTS sin instalar | `python -m pip install torch --index-url https://download.pytorch.org/whl/cpu` y `coqui-tts` |
| El clon cambia de timbre entre bloques | Escucha `e001.wav` y `e005.wav` seguidos | Muestra corta o con varias personas | Rehaz el perfil con 15-20 s limpios de una sola voz |
| Voz metálica, con siseo | Escucha con auriculares | Reducción de ruido o muestra comprimida | Regraba; quita el denoise agresivo |
| El audio dura más que la viñeta | Compara `duracion` con la del plano | Texto demasiado largo | Recorta texto o reparte en dos viñetas |
| Subtítulos desincronizados | Compara `narracion.srt` con `narracion_con_duraciones.json` | Se transcribió el audio en vez de usar el guion | Regenera los subtítulos del mismo JSON |
| `wave.Error: file does not start with RIFF id` | El archivo se llama `.wav` pero no lo es | Un MP3 renombrado | Convierte con ffmpeg de verdad (`pip install imageio-ffmpeg`) |
| Acentos convertidos en `Ã¡` o `?` | Imprime la respuesta del servidor | Codificación de la tubería en Windows | El servidor escribe UTF-8 en bytes; actualiza a la versión con el arreglo |
| Todo tarda muchísimo | `comparativa.json` del comparador | XTTS en CPU, o 40 bloques de una tirada | Baja a tandas de 4-8 bloques; usa edge para el borrador |
| Con sherpa la síntesis devuelve 0 muestras | El log dice «phoneme_codepoints is empty … no frontend available» | La rueda de sherpa-onnx para Windows no trae espeak-ng | Usa el motor `piper`, que trae su propio fonemizador y los mismos `.onnx` |

## Comprobar el estado del sistema

```bash
python scripts/probar_motor.py --todos      # audio de cada motor + factores de tiempo
python scripts/voz.py motores               # JSON con disponibilidad y qué falta
python scripts/voz.py listar                # perfiles guardados, con motor e idioma
```

Salida esperada del comparador (equipo de referencia, sin GPU):

```text
- edge: 8.83 s de audio en 5.3 s (0.60x tiempo real)
- sapi: 9.00 s de audio en 2.9 s (0.33x tiempo real)
```

Si `sapi` falla, casi siempre es que no hay voces instaladas en Windows: se
comprueba con `voice_list(motor="sapi")`.

## Cuando el audio sale mal

1. **Aísla el bloque.** Regenera **una** viñeta, no la historia entera.
2. **Cambia una cosa a la vez**: motor, luego velocidad, luego texto. Si cambias
   tres, no sabrás qué lo arregló.
3. **Prueba la misma frase con otro motor.** Si con edge suena bien y con xtts
   no, el problema es la muestra o el perfil, no el texto.
4. **Acorta.** La mayoría de los audios que suenan mal son demasiado largos para
   su viñeta.
5. **Sospecha del texto antes que del motor**: siglas, números y nombres propios
   son el 80 % de las pronunciaciones malas. Escríbelos como se dicen.

## Verificación de una entrega

```bash
# 1) ¿Los WAV son WAV de verdad, mono y 24 kHz?
ffmpeg -hide_banner -i narracion.wav

# 2) ¿La suma de duraciones cuadra con el archivo final?
python -c "import json,wave;d=json.load(open('voz/narracion_con_duraciones.json',encoding='utf-8'));print(round(sum(b['duracion'] for b in d),2),'s según el guion');w=wave.open('voz/narracion.wav');print(round(w.getnframes()/w.getframerate(),2),'s de audio')"

# 3) ¿Sonoridad dentro de objetivo?
ffmpeg -hide_banner -i narracion.wav -af loudnorm=print_format=summary -f null -
```

Los números 2 y 3 deben coincidir con lo declarado (dentro de ±0,1 s y ±1 LUFS).
Si no coinciden, no es un detalle: es que el montaje va a desincronizarse.

## Qué dejar anotado en el proyecto

- Motor y versión (por ejemplo `edge 7.4.2`, `xtts`), y si hubo clave o coste.
- Perfil usado y sus segundos de referencia.
- Qué viñetas se generaron con una voz distinta y por qué.
- Si el audio es definitivo o un borrador para medir duraciones (`sapi` y el
  motor mudo sirven para lo segundo).

## Reproducibilidad

Mismo texto + mismo motor + mismo perfil + misma versión = mismo audio, salvo
dos excepciones reales: los motores neuronales en la nube pueden cambiar de
versión sin avisar, y XTTS tiene un punto de aleatoriedad en la voz. Si un
proyecto debe sonar idéntico dentro de seis meses, **guarda el audio** y anota
las versiones: no confíes en regenerarlo.
