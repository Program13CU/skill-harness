# Motores y naturalidad

## Cómo se mide la naturalidad

No se mide con folletos: se mide escuchando el **mismo texto** con cada motor y
comparando. El script del MCP lo hace por ti y deja los WAV numerados:

```bash
python scripts/probar_motor.py --todos --texto "Buenos días. Esta es una prueba de voz."
```

Deja `prueba_<motor>.wav` y un `comparativa.json` con la duración del audio, el
tiempo empleado y el **factor de tiempo real** (cuánto tarda por cada segundo de
audio). Escucha en ese orden y decide con el oído.

## Latencias medidas de verdad

Equipo de referencia: 8 hilos de CPU, gráfica integrada sin CUDA, 7,4 GB de RAM,
Python 3.13, Windows. Texto de prueba: un párrafo real de 40 palabras
(13-14 s de audio), que es lo que mide de verdad, no una frase de dos segundos.

| Motor | Audio | Tiempo | Factor | Peso instalado | Verificado |
|---|---|---|---|---|---|
| edge | 14,23 s | 4,5 s | 0,31x | ~3 MB (paquete pip) | sí, medido |
| piper | 13,75 s | 5,9 s | 0,43x | 64 MB por voz | sí, medido |
| sapi | 13,18 s | 2,4 s | 0,18x | 0 MB | sí, medido |
| sherpa | 0,00 s | 5,4 s | — | 64 MB por voz | **no sirve en Windows**: sin espeak-ng devuelve 0 muestras |
| xtts | — | — | 2-6x esperado en CPU | ~2,5 GB | **no medido**: requiere torch y el modelo |
| elevenlabs | — | — | depende de la red | 0 MB | **no medido**: requiere clave |

Lo que esto significa en la práctica:

- Los tres motores ligeros van **más rápido que el tiempo real**: una viñeta de
  4 s se produce en 1-2 s. 30 viñetas, en un par de minutos.
- **En edge, cada llamada paga 3-5 s fijos de conexión** con el servicio: por eso
  el mismo texto corto da 0,63x y 0,83x en dos mediciones, y un párrafo largo da
  0,31x. En una historia de 15 viñetas cortas, cuenta 1-2 minutos en total.
- **edge es el mejor por MB**: ~3 MB de paquete, la voz más natural de los tres
  y decenas de variantes de español. Su límite es que necesita conexión.
- **piper** es el mejor sin conexión: 64 MB por voz y 0,43x. Suena a locutor de
  informativo, correcto pero sin interpretación.
- **sapi** es el respaldo: 0 MB, rapidísimo y plano. Sirve para medir ritmos y
  duraciones antes de tener la voz definitiva.
- Con xtts en CPU, una viñeta de 6 s puede tardar entre 12 y 36 s: 30 viñetas
  son entre 6 y 18 minutos de cálculo, más la carga inicial del modelo.
- Con elevenlabs la latencia es de red y suele ser menor que xtts, pero hay
  coste por carácter.

### El caso de sherpa en Windows

`sherpa-onnx` instalado desde PyPI en Windows se compila **sin espeak-ng**. Las
voces Piper traen su fonemizador en `espeak-ng-data`, así que la síntesis
devuelve cero muestras con el aviso «phoneme_codepoints is empty, no lexicon,
and no frontend available». No es un fallo de configuración ni del modelo: es la
rueda que no trae el fonemizador. Para el mismo trabajo, `piper-tts` trae el
suyo y usa los mismos `.onnx`.

## Licencias, que es lo que decide en producción

| Motor | Licencia | Uso comercial |
|---|---|---|
| xtts (modelo XTTS v2) | Coqui Public Model License | **no** sin licencia aparte |
| elevenlabs | servicio comercial | sí, según plan |
| edge | servicio de voces de Microsoft Edge | sujeto a los términos de Microsoft |
| sherpa | motor Apache-2.0; cada voz, la suya | según la voz (Piper suele ser libre) |
| piper | paquete MIT; cada voz, la suya | según la voz (Piper suele ser libre) |
| sapi | voces instaladas en Windows | sujeto a los términos de Microsoft |

Antes de publicar con `xtts`, comprueba la licencia del modelo: es la trampa más
común de la clonación local gratuita.

## Qué motor elegir según el caso

| Caso | Elección |
|---|---|
| Protagonista con voz propia, sin pagar y sin subir la voz a nadie | xtts |
| Voz protagonista y la naturalidad es lo único que importa | elevenlabs |
| Narración larga con voces de catálogo, español neutro o regional | edge |
| Sin internet, texto largo, equipo justo de recursos | piper |
| Prueba rápida de duraciones o equipo recién formateado | sapi |

`voice_engines` da el estado real del equipo y la recomendación ya calculada; no
hace falta adivinar.

## Coste real de xtts en local

- Instalación: torch CPU + coqui-tts + modelo ≈ 2,5 GB. Con una conexión de
  150 kB/s (medida en el equipo de referencia) eso es más de cuatro horas de
  descarga; con fibra, minutos.
- La primera síntesis descarga además el modelo en `VOICE_FORGE_HOME/models`.
- RAM: torch en CPU con 7,4 GB totales va justo. Cierra navegadores pesados.
- Sin GPU NVIDIA no hay atajo: no es un problema de configuración, es que no hay
  núcleos dedicados para las matrices.

## Cómo subir la naturalidad sin cambiar de motor

1. **Mejor muestra**, no mejor motor. 15 s limpios ganan a 5 s con ruido.
2. **Trocear por frase**, no por carácter: el motor mantiene la entonación.
3. **Velocidad 0,9-1,1**; fuera de ahí, casi todo suena a robot acelerado.
4. **Un bloque, una idea**: si la viñeta tiene dos frases independientes, mejor
   dos bloques con su pausa.
5. **Postproceso mínimo**: un `loudnorm` suave y nada más. La reducción de ruido
   agresiva se come las consonantes y delata la síntesis.
6. **Escucha en el dispositivo final** (móvil incluido): los altavoces pequeños
   perdonan menos la saturación.
