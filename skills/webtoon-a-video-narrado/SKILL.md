---
name: webtoon-a-video-narrado
description: "Convierte un PDF de webtoon, manga, manhwa o comic en un video narrado: extrae las paginas, segmenta las vinietas, las ordena segun el sentido de lectura, escribe la narracion, mueve cada imagen con un zoom o paneo ligero (efecto Ken Burns) y monta voz, subtitulos, musica y render. Usala cuando den un PDF de manga, webtoon, manhwa o comic y pidan 'recrea las escenas', 'convierte esto en video', 'haz un video narrado', 'quiero el comic con voz', 'anima las vinietas' o 'un resumen en video de este manga'."
category: video
tags: ["webtoon", "manga", "manhwa", "comic", "pdf", "video", "narracion", "voz", "ken burns", "subtitulos"]
---

# Webtoon o manga en PDF a video narrado

## Cuando usar

- Llega un **PDF de webtoon, manga, manhwa o comic** y hay que devolver un **video** con las escenas recreadas.
- Hace falta **voz narrada** y, si se pide, subtitulos, musica y ambiente.
- Las imagenes **no cambian**: se mueven ligeramente (zoom, paneo, parallax) para que el video no sea una presentacion de diapositivas.
- Se quiere un **resumen** de un capitulo, un **trailer**, un **video para redes** (9:16) o una **lectura narrada** (16:9).

Para producir la pieza se usa **usar-hyperframes** (motor de render HTML a video). Si el encargo es solo guion, basta **guiones-video** o **guiones-reels**. Si lo que falta es la historia, **historias-creativas**.

## Antes de tocar el PDF

### Derechos, primero

El material de terceros tiene dueno. Antes de producir:

1. Pregunta si el PDF es **propio**, de **dominio publico**, con **licencia** o si es una **scanlation** sin permiso.
2. Si no hay derechos, ofrece una de estas salidas: (a) un video **sin las imagenes originales**, solo con la narracion y material propio; (b) una **demo interna** que no se publica; (c) una **recreacion** con tus propias ilustraciones.
3. No publiques un video con paginas escaneadas de una obra con derechos sin autorizacion. Dejalo dicho una vez, sin sermon, y sigue con lo que si se puede hacer.

### El brief minimo

| Dato | Ejemplo | Si falta |
|---|---|---|
| Extension del PDF | 1 capitulo, 40 paginas, 3 tomos | Cuenta las paginas y propone un capitulo |
| Que se quiere | resumen, lectura completa, trailer | Asume resumen narrado del primer capitulo |
| Idioma de la narracion | espanol latino, espanol de Espana | Espanol neutro |
| Voz | femenina, masculina, narrador neutro | Una voz calida de narrador |
| Duracion objetivo | 90 s, 4 min, sin limite | Aproximadamente 8-12 s por pagina |
| Formato | 16:9 horizontal, 9:16 vertical | 16:9 a 1080p |
| Fidelidad | dialogo literal, narracion en prosa | Narracion en prosa con dialogos clave |
| Subtitulos | si, no | Si (casi nadie escucha con sonido al principio) |
| Musica y ambiente | epico, tenso, lo-fi, sin musica | Ambiente suave instrumental |
| Orden de lectura | derecha a izquierda, izquierda a derecha, arriba abajo | Deducido del idioma y del trazo |

## El flujo, en orden

1. **Extraer** las paginas del PDF a PNG.
2. **Segmentar** las vinietas y ordenarlas segun el sentido de lectura.
3. **Leer** el texto de las vinietas (dialogo, rotulos, onomatopeyas) para no inventar la trama.
4. **Escribir** la narracion: que se cuenta, con que palabras y cuanto dura.
5. **Cerrar la escaleta**: una vinieta (o un grupo) por plano, con duracion justificada.
6. **Animar ligeramente** cada plano: zoom, paneo o parallax suave.
7. **Generar la voz** narrada y los subtitulos desde el mismo texto.
8. **Montar** musica, ambiente y transiciones; dejar respirar los silencios.
9. **Renderizar** con `usar-hyperframes` y validar antes de entregar.

### Fase 1: del PDF a imagenes

```bash
# Sin dependencias externas: PyMuPDF renderiza a la resolucion que pidas.
python -m pip install pymupdf pillow numpy
python skills/webtoon-a-video-narrado/scripts/paneles.py --pdf capitulo.pdf --out trabajo --dpi 170
```

- **DPI**: 150-170 para video 1080p; 220 si se va a hacer zoom fuerte sobre una vinieta pequena.
- Una pagina de webtoon suele ser **muy alta** (relacion 1:8 o mas): no la partas en trozos al azar, deja que la segmentacion encuentre las vinietas.
- Guarda siempre una copia de las paginas completas (`trabajo/paginas/`): sirven para comprobar recortes raros.
- Si el PDF trae texto seleccionable, extraelo antes de renderizar (es mas fiable que el OCR).

### Fase 2: segmentar vinietas

```bash
# modo: auto (por defecto), webtoon, manga, comic
python skills/webtoon-a-video-narrado/scripts/paneles.py --pdf capitulo.pdf --out trabajo --dpi 170 --modo manga
```

El script recorta por las **calles blancas** entre vinietas y escribe `trabajo/paneles/manifest.json`:

```json
{
  "origen": "capitulo.pdf",
  "modo": "manga",
  "paginas": 41,
  "paneles": [
    { "id": "p001_v01", "pagina": 1, "orden": 1, "archivo": "paneles/p001_v01.png",
      "x": 120, "y": 80, "ancho": 640, "alto": 900, "area_rel": 0.094 }
  ]
}
```

Reglas de lectura que el script aplica y tu debes verificar:

| Origen | Orden |
|---|---|
| Manga japones | derecha a izquierda, de arriba abajo, por bandas |
| Manhwa / webtoon coreano | arriba abajo en una sola columna (scroll continuo) |
| Comic occidental | izquierda a derecha, de arriba abajo |
| Vinieta a sangre (sin calle) | Se recorta a mano en la escaleta; el script avisa con `"sangrado": true` |

- **Revisa el manifest**: la segmentacion automatica falla en vinietas inclinadas, a sangre y en paginas de doble hoja. Corregir a mano 5 vinietas cuesta menos que un video roto.
- Descarta lo que no es escena (portadillas, creditos, paginas de anuncios, el «continua en el proximo capitulo»).
- Las paginas de doble hoja del manga se parten por el centro antes de segmentar.

### Fase 3: leer la obra

- Si hay texto extraible: `pdftotext` o PyMuPDF (`page.get_text()`), y guarda el bruto en `trabajo/texto/`.
- Si no: OCR por vinieta (Tesseract con `-l jpn` o `-l spa`; el japones necesita el paquete de idioma). Como ultimo recurso, lee tu mismo las imagenes.
- Separa lo que es **dialogo** de lo que es **rotulo de narrador** y de lo que es **onomatopeya**. La onomatopeya no se narra: se convierte en efecto de sonido o en texto en pantalla.
- Anota **quien habla** en cada bocadillo. Si no se puede saber, narra en tercera persona y no pongas voz a nadie.

### Fase 4: escribir la narracion

Regla de oro: **el video no es el comic leido en voz alta**. La narracion hace tres cosas:

1. **Situa**: quien es quien y donde estamos, sin repetir lo que ya se ve.
2. **Conecta**: explica el salto entre vinietas que en papel se entiende por vecindad y en video no.
3. **Da voz**: dice en palabras lo que la vinieta muestra en gesto, cuando el gesto es ambiguo.

- No describas lo evidente («y entonces saca la espada»). Nombra lo que no se ve: intencion, consecuencia, tiempo.
- Frases de 8-16 palabras. Se leen en voz alta.
- Una idea por plano. Si el plano necesita dos ideas, son dos planos o se alarga.
- Dialogo: en estilo indirecto por defecto («le dijo que se marchara»); en estilo directo solo las dos o tres frases que definen la escena.
- Presupuesto de palabras: **150 palabras por minuto** (unas 2,5 palabras por segundo). Un video de 90 s son unas 220 palabras: escríbelas y luego cuadra los planos, no al reves.

### Fase 5: escaleta y duraciones

```bash
python skills/webtoon-a-video-narrado/scripts/narracion_a_srt.py --narracion trabajo/narracion.json --out trabajo
```

Genera `trabajo/narracion.srt` y `trabajo/timeline.json` con `inicio` y `duracion` por plano.

`narracion.json` los escribe el agente a partir del manifest:

```json
[
  { "panel": "p001_v01", "texto": "La ciudad amanece gris sobre el muelle.", "pausa": 0.5 },
  { "panel": "p001_v02", "texto": "El chico lleva tres noches sin dormir bajo techo.", "pausa": 0.3 },
  { "panel": "p002_v01", "texto": "", "duracion": 1.2, "nota": "plano de atmosfera, sin voz" }
]
```

| Regla | Valor |
|---|---|
| Duracion minima por plano | 1,2 s (por debajo no se lee nada) |
| Duracion maxima con voz | 8 s (mas aburre y el zoom se nota) |
| Duracion de un plano mudo | 0,8-2,5 s |
| Pausa despues de una frase dura | 0,6-1,0 s |
| Cambio de plano | en el cambio de idea, nunca a mitad de palabra |
| Silencio | Deja 1-2 s sin voz por minuto; el silencio tambien narra |

- Si la suma de planos da menos que el audio, alarga los planos mudos. Si da mas, **corta texto**, no aceleres la voz.
- Un plano clave (la revelacion, el golpe) merece 0,4 s mas de lo normal.

### Fase 6: movimiento ligero (Ken Burns)

No se animan los personajes: se mueve la **camara imaginaria**. Tres movimientos bastan:

| Movimiento | Cuando | Recorrido |
|---|---|---|
| Zoom lento de entrada | plano de atmosfera, apertura | 100 % → 108 % |
| Zoom lento de salida | cierre, derrota, respiro | 108 % → 100 % |
| Paneo horizontal o vertical | panoramica, personaje caminando | 3-6 % del ancho/alto |
| Parallax de 2 capas | vinieta con primer plano claro | fondo 2 %, figura 5 % |

- Velocidad siempre **distinta** entre planos consecutivos: si dos planos se mueven igual, el corte se siente congelado.
- Nunca al mismo tiempo zoom y paneo fuerte: cansa y delata el truco.
- Alterna direccion: derecha, izquierda, arriba. La repeticion mecanica se nota.
- El movimiento debe terminar **justo antes** del corte; dejarlo a medias parece un error.

Con HyperFrames, cada vinieta es un `.clip` con su tiempo y su animacion:

```html
<div class="clip" data-start="0" data-duration="4.2" id="root">
  <img class="vineta" src="assets/paneles/p001_v01.png" alt="">
  <p class="narracion">La ciudad amanece gris sobre el muelle.</p>
</div>

<script>
  const tl = gsap.timeline();
  tl.fromTo('.vineta', { scale: 1.0 }, { scale: 1.08, duration: 4.2, ease: 'none' }, 0);
  tl.fromTo('.narracion', { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, duration: 0.4 }, 0.1);
  window.__timelines['root'] = tl;
</script>
```

- `data-start` y `data-duration` en segundos, `class="clip"` obligatorio; el estado final se alcanza justo antes del corte (ver el contrato en **usar-hyperframes**).
- Anima `scale`, `x` o `y` con GSAP, nunca `left`, `top`, `width` ni el `transform` de CSS a la vez.
- Encaja el encuadre de la vinieta con `object-fit: cover` y un `transform-origin` distinto por plano: el zoom debe apuntar a lo que importa (una cara, una mano), no al centro geometrico.
- Para vinietas muy altas (webtoon), un paneo vertical lento es mejor que un zoom.

Alternativa con FFmpeg, cuando no haya HyperFrames y se quiera un MP4 directo:

```bat
:: Ken Burns con zoompan: 6 s a 30 fps sobre una vinieta, salida 1080p
ffmpeg -loop 1 -i paneles\p001_v01.png -vf "scale=2400:-2,zoompan=z='min(zoom+0.0008,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=180:s=1920x1080:fps=30" -t 6 -c:v libx264 -crf 18 -pix_fmt yuv420p plano01.mp4

:: unir planos y anadir la voz
ffmpeg -f concat -safe 0 -i planos.txt -i voz.wav -c:v copy -c:a aac -b:a 192k -shortest capitulo.mp4
```

- `zoompan` sobre una imagen muy grande y luego `scale` da mejor resultado que al reves.
- A 30 fps, `d` es la duracion en frames (`6 s × 30 = 180`).
- `concat` exige que todos los planos compartan resolucion, fps y codec.

### Fase 7: voz narrada y subtitulos

- Usa la skill **media-use** para la voz en off: elige una voz del idioma pedido, con ritmo medio y sin exagerar la emocion.
- Trocea por parrafo, no por frase: la sintesis por frase suena cortada y pierde la entonacion.
- Marca las pronunciaciones dificiles (nombres propios, japonesismos, siglas) antes de generar; se corrigen en el texto, no en el audio.
- Objetivo: **150 palabras por minuto** ±10 %. Si la voz sale mas rapida, baja el texto; no la aceleres con procesado.
- Normaliza a **-16 LUFS** para web o **-14 LUFS** para redes; pico maximo a **-1 dBFS**.
- Deja 0,3-0,5 s al principio y al final de cada bloque para que no se pise el corte.
- Los subtitulos salen de **la misma narracion** con `narracion_a_srt.py`: maximo 42 caracteres por linea, 2 lineas, y tiempos que respiren (nada que aparezca y desaparezca en 0,4 s).
- Si hay dialogo literal en pantalla, el subtitulo va abajo y el rotulo de la vinieta se deja visible: no los superpongas.

### Fase 8: musica, ambiente y transiciones

- Musica **instrumental** y sin picos en la zona de la voz; si compite, baja 6-10 dB la musica durante la narracion (ducking).
- Ambiente por escena (lluvia, pasos, viento, murmullo): es lo que convierte las imagenes fijas en un lugar.
- Un cambio de musica por acto, no por plano.
- Transiciones: corte directo para el 90 % de los planos; fundido a negro solo entre actos o cuando pasa el tiempo. **Nada de barridos, estrellas ni cubos.**
- Deja que la ultima imagen aguante 1,5-2 s con la musica, sin voz: es el cierre.

### Fase 9: render y control de calidad

1. `npx hyperframes check --json`: cero errores.
2. `npx hyperframes snapshot --review` y mira los fotogramas de cada plano clave.
3. Comprueba: la voz entra en su plano y no en el siguiente; el zoom no corta caras; no hay textos fuera de la zona segura; no hay planos con la imagen deformada (respeta la relacion de la vinieta o recorta, nunca estires).
4. Render solo con la aprobacion de la persona, salvo que el encargo lo pida ya.
5. Entrega MP4 (H.264, `-crf 18-21`, AAC 192 kbps, `yuv420p`) mas el `.srt` suelto.

## Errores tipicos

- **Leer el comic en voz alta**: narracion que repite lo que ya se ve. Cansa y alarga el video.
- **Presentacion de diapositivas**: cero movimiento o el mismo zoom en los 40 planos.
- **Vinietas mal ordenadas**: el video cuenta otra historia. Revisa el manifest siempre.
- **OCR sin revisar**: nombres propios y negritas destrozadas; lee y corrige antes de narrar.
- **Voz que corre**: se acelera la sintesis para caber en la duracion en lugar de recortar texto.
- **Subtitulos de 9 palabras por linea**: ilegibles en movil.
- **Musica por encima de la voz**: no se entiende nada; el ducking no es opcional.
- **Zoom que se come el encuadre**: personaje decapitado por un `transform-origin` centrado.
- **Movimiento perpetuo**: sin planos quietos, el movimiento deja de comunicar.
- **Deformar la vinieta** para llenar el 9:16: se recorta o se compone con fondo, nunca se estira.
- **Ignorar los derechos**: publicar scanlations. Pregunta antes.

## Checklist antes de entregar

1. ¿Hay permiso o licencia sobre el material, o el video no publica las imagenes originales?
2. ¿El manifest esta revisado y el orden de lectura es correcto?
3. ¿La narracion aporta algo que la vinieta no dice por si sola?
4. ¿La duracion de cada plano esta justificada por su texto o por su funcion?
5. ¿Cada plano tiene un movimiento distinto del anterior y con sentido?
6. ¿La voz suena a 150 palabras por minuto y sin prisa?
7. ¿Habia subtitulos y coinciden con la voz?
8. ¿La musica deja sitio a la narracion?
9. ¿El video cierra con un plano que respira, sin voz encima?
10. ¿Se ha visto el render completo antes de entregarlo?

## Continuar el trabajo

- Escribir o arreglar la historia antes de narrarla: **historias-creativas**.
- Guion tecnico y estructura del video: **guiones-video** y **guiones-reels**.
- Voz, musica, efectos y tratamiento de imagen: **media-use**.
- Motor de render, contrato y diagnostico: **usar-hyperframes**.
- Recetas de montaje, cortes y subtitulos con FFmpeg: **creacion-de-video**.
