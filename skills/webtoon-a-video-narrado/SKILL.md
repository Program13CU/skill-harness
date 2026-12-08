---
name: webtoon-a-video-narrado
description: "Convierte un PDF de webtoon, manga, manhwa o comic en un video narrado: extrae las páginas, segmenta las viñetas, las ordena según el sentido de lectura, escribe la narración, mueve cada imagen con un zoom o paneo ligero (efecto Ken Burns) y monta voz, subtítulos, música y render. Úsala cuando den un PDF de manga, webtoon, manhwa o comic y pidan 'recrea las escenas', 'convierte esto en video', 'haz un video narrado', 'quiero el comic con voz', 'anima las viñetas' o 'un resumen en video de este manga'."
category: video
tags: ["webtoon", "manga", "manhwa", "comic", "pdf", "video", "narracion", "voz", "ken burns", "subtitulos"]
---

# Webtoon o manga en PDF a video narrado

## Cuando usar

- Llega un **PDF de webtoon, manga, manhwa o comic** y hay que devolver un **video** con las escenas recreadas.
- Hace falta **voz narrada** y, si se pide, subtítulos, música y ambiente.
- Las imágenes **no cambian**: se mueven ligeramente (zoom, paneo, parallax) para que el video no sea una presentación de diapositivas.
- Se quiere un **resumen** de un capítulo, un **trailer**, un **video para redes** (9:16) o una **lectura narrada** (16:9).

Para producir la pieza se usa **usar-hyperframes** (motor de render HTML a video). Si el encargo es solo guión, basta **guiones-video** o **guiones-reels**. Si lo que falta es la historia, **historias-creativas**.

## Antes de tocar el PDF

### Derechos, primero

El material de terceros tiene dueño. Antes de producir:

1. Pregunta si el PDF es **propio**, de **dominio público**, con **licencia** o si es una **scanlation** sin permiso.
2. Si no hay derechos, ofrece una de estas salidas: (a) un video **sin las imágenes originales**, solo con la narración y material propio; (b) una **demo interna** que no se publica; (c) una **recreación** con tus propias ilustraciones.
3. No publiques un video con páginas escaneadas de una obra con derechos sin autorización. Déjalo dicho una vez, sin sermón, y sigue con lo que sí se puede hacer.

### Idioma de salida, obligatorio antes de nada

El material de origen (manga, manhwa, webtoon, comic) **casi nunca está en el idioma del público**. Fija siempre estos cuatro puntos y escríbelos en el brief **antes de extraer una sola página**:

| Punto | Qué se decide | Ejemplo |
|---|---|---|
| Idioma del material | En qué idioma está el PDF original | japonés, chino simplificado, coreano, inglés |
| Idioma de salida | En qué idioma se entregan narración, subtítulos y rótulos | español latino, español de España, inglés |
| Variante y registro | Qué variante regional y qué trato (tú/usted) | neutro latino, tú, coloquial |
| Qué se traduce | Narración, diálogos, rótulos, onomatopeyas, créditos | todo salvo las onomatopeyas, que se recrean |

- **Si el idioma de salida es distinto del material, traducir es parte del trabajo** y no se improvisa: pasa por **traduccion-profesional** (japonés, chino, ruso, inglés, alemán y francés) antes de escribir la narración.
- La traducción **respeta la trama**: nombres propios, topónimos y términos del mundo se fijan una vez en un glosario y se mantienen en toda la obra; honoríficos y juegos de palabras se adaptan buscando el mismo efecto, no la literalidad; lo que el lector original entiende por contexto cultural (comida, escuela, jerarquía, familia) se explica o se adapta sin romper la escena.
- **Nada de traducción automática sin revisión.** Una palabra mal elegida cambia el sentido de una escena entera, y el error se propaga a la voz y a los subtítulos.
- **Si el idioma de salida coincide con el del material**, dilo explícitamente en el brief y no traduzcas nada: se transcribe y se adapta a voz.

### El brief mínimo

| Dato | Ejemplo | Si falta |
|---|---|---|
| Idioma del material | japonés, chino, coreano, inglés | Se deduce del texto de las viñetas; si no se puede, se pregunta |
| Idioma y variante de salida | español latino, español de España | Español neutro, declarado como suposición |
| Extensión del PDF | 1 capítulo, 40 páginas, 3 tomos | Cuenta las páginas y propone un capítulo |
| Qué se quiere | resumen, lectura completa, trailer | Asume resumen narrado del primer capítulo |
| Voz | femenina, masculina, narrador neutro | Una voz cálida de narrador |
| Duración objetivo | 90 s, 4 min, sin límite | Aproximadamente 8-12 s por página |
| Formato | 16:9 horizontal, 9:16 vertical | 16:9 a 1080p |
| Fidelidad | diálogo literal, narración en prosa | Narración en prosa con diálogos clave |
| Subtítulos | sí, no | Sí (casi nadie escucha con sonido al principio) |
| Música y ambiente | épico, tenso, lo-fi, sin música | Ambiente suave instrumental |
| Orden de lectura | derecha a izquierda, izquierda a derecha, arriba abajo | Deducido del idioma y del trazo |

## El flujo, en orden

1. **Extraer** las páginas del PDF a PNG.
2. **Segmentar** las viñetas y ordenarlas según el sentido de lectura.
3. **Fijar el idioma de salida** y, si el material está en otro idioma, **traducirlo** respetando la trama con `traduccion-profesional` (glosario de nombres y términos antes de empezar).
4. **Leer** el texto de las viñetas (diálogo, rótulos, onomatopeyas) para no inventar la trama.
5. **Escribir** la narración: qué se cuenta, con qué palabras y cuánto dura.
6. **Cerrar la escaleta**: una viñeta (o un grupo) por plano, con duración justificada.
7. **Animar ligeramente** cada plano: zoom, paneo o parallax suave.
8. **Generar la voz** narrada y los subtítulos desde el mismo texto, en el idioma de salida fijado.
9. **Montar** música, ambiente y transiciones; dejar respirar los silencios.
10. **Renderizar** con `usar-hyperframes` y validar antes de entregar.

### Fase 1: del PDF a imágenes

```bash
# Sin instalar nada: el lector de PDF que ya trae Windows.
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/pdf-a-imagenes.ps1 -Pdf capitulo.pdf -Salida paginas -Escala 2

# Alternativa en Python con PyMuPDF (pip install pymupdf) y control de DPI:
python skills/webtoon-a-video-narrado/scripts/paneles.py --pdf capitulo.pdf --out trabajo --dpi 170
```

- **Resolución**: 150-170 dpi para vídeo 1080p; 220 si se va a hacer zoom fuerte sobre una viñeta pequeña. Con el script de Windows, `-Escala 2` dobla el tamaño de página.
- Una página de webtoon suele ser **muy alta** (relación 1:8 o más): no la partas en trozos al azar, deja que la segmentación encuentre las viñetas.
- Guarda siempre una copia de las páginas completas (`trabajo/paginas/`): sirven para comprobar recortes raros.
- Si el PDF trae texto seleccionable, extráelo antes de renderizar: es más fiable que el OCR.

### Fase 2: segmentar viñetas

```bash
# modo: auto (por defecto), webtoon, manga, comic
python skills/webtoon-a-video-narrado/scripts/paneles.py --pdf capitulo.pdf --out trabajo --dpi 170 --modo manga
```

El script recorta por las **calles blancas** entre viñetas y escribe `trabajo/paneles/manifest.json`:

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

Reglas de lectura que el script aplica y tú debes verificar:

| Origen | Orden |
|---|---|
| Manga japonés | derecha a izquierda, de arriba abajo, por bandas |
| Manhwa / webtoon coreano | arriba abajo en una sola columna (scroll continuo) |
| Comic occidental | izquierda a derecha, de arriba abajo |
| Viñeta a sangre (sin calle) | Se recorta a mano en la escaleta; el script avisa con `"sangrado": true` |

- **Revisa el manifest**: la segmentación automática falla en viñetas inclinadas, a sangre y en páginas de doble hoja. Corregir a mano 5 viñetas cuesta menos que un video roto.
- Descarta lo que no es escena (portadillas, créditos, páginas de anuncios, el «continúa en el próximo capítulo»).
- Las páginas de doble hoja del manga se parten por el centro antes de segmentar.

### Fase 3: leer la obra

**Primero, el texto por página. Nunca narres a ciegas.** El orden de búsqueda, de mejor a peor:

1. **Ficheros de traducción de la obra**: muchas obras libres publican el texto de cada viñeta por idioma en su repositorio (por ejemplo `lang/<idioma>/ep<NN>_<idioma>_transcript.md`), con el diálogo, los rótulos y hasta los números de una página concreta. Es la fuente exacta y la única que permite decir **qué se lee en cada página**.
2. **Texto del PDF**: si el PDF trae texto seleccionable, `pdftotext` o PyMuPDF (`page.get_text()`). Aunque el dibujo sea una imagen, conviene comprobarlo: muchos PDF llevan capa de texto y eso es exacto.
3. **OCR por viñeta**: el **OCR que ya trae Windows** (`scripts/ocr-windows.ps1`) es la vía ligera: no instala nada, no descarga modelos y no necesita conexión.

#### OCR sin instalar nada (Windows)

```powershell
# Qué idiomas reconoce este Windows
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/ocr-windows.ps1 -ListarIdiomas

# Una página
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/ocr-windows.ps1 -Imagen pagina.jpg -Idioma es-ES

# Todas las páginas: deja un JSON por página con el texto en orden de lectura
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/ocr-windows.ps1 -Carpeta paginas -Patron '*.png' -Idioma es-ES -Salida texto
```

Tres cosas antes de fiarse: **hay que lanzarlo con Windows PowerShell 5.1** (no con PowerShell 7, que no trae el puente WinRT); **el mapa de bits debe ir en BGRA8**, porque con el formato nativo del fichero el motor detecta una fracción del texto sin avisar (una página con ocho bocadillos devolvió una sola línea) y el script ya lo convierte; y **la precisión, medida** sobre una página de letra limpia con texto oficial conocido, deja leer todo el diálogo pero **falla en los signos de exclamación** (`¡` sale como `i` o `j`), en las tildes y en las **palabras inventadas o decoradas**. Sirve para saber **qué se dice**, no para citar sin revisar. Para **japonés o chino** hace falta el paquete de idioma instalado (si no, Tesseract con `-l jpn`), y para **letra manuscrita o muy decorada** ninguno sirve: pide el texto o usa un modelo con visión para ese paso.

Y una advertencia que cuesta un vídeo entero: **el guion técnico no es el texto de la obra**. Sirve para entender la acción, no para copiar el diálogo ni para ordenar la narración; la traducción final cambia nombres, hechizos y remates. Si no tienes el texto por página y no puedes leer las imágenes, **dilo antes de producir** en lugar de repartir la narración por el orden del guion: saldrá desincronizada y con textos que no coinciden con la voz.

- Separa lo que es **diálogo** de lo que es **rótulo de narrador** y de lo que es **onomatopeya**. La onomatopeya no se narra: se convierte en efecto de sonido o en texto en pantalla.
- Anota **quién habla** en cada bocadillo. Si no se puede saber, narra en tercera persona y no pongas voz a nadie.
- Antes de montar, **cuadra la narración contra las páginas una por una**: cada bloque, con su página, y una comprobación de que lo que se narra se ve o se lee en esa página. Una página de créditos no lleva narración de la historia.

### Fase 4: escribir la narración

Regla de oro: **el video no es el comic leído en voz alta**. La narración hace tres cosas:

1. **Sitúa**: quién es quién y dónde estamos, sin repetir lo que ya se ve.
2. **Conecta**: explica el salto entre viñetas que en papel se entiende por vecindad y en video no.
3. **Da voz**: dice en palabras lo que la viñeta muestra en gesto, cuando el gesto es ambiguo.

- No describas lo evidente («y entonces saca la espada»). Nombra lo que no se ve: intención, consecuencia, tiempo.
- Frases de 8-16 palabras. Se leen en voz alta.
- Una idea por plano. Si el plano necesita dos ideas, son dos planos o se alarga.
- Diálogo: en estilo indirecto por defecto («le dijo que se marchara»); en estilo directo solo las dos o tres frases que definen la escena.
- Presupuesto de palabras: **150 palabras por minuto** (unas 2,5 palabras por segundo). Un video de 90 s son unas 220 palabras: escríbelas y luego cuadra los planos, no al revés.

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
| Duración mínima por plano | 1,2 s (por debajo no se lee nada) |
| Duración máxima con voz | 8 s (más aburre y el zoom se nota) |
| Duración de un plano mudo | 0,8-2,5 s |
| Pausa después de una frase dura | 0,6-1,0 s |
| Cambio de plano | en el cambio de idea, nunca a mitad de palabra |
| Silencio | Deja 1-2 s sin voz por minuto; el silencio también narra |

- Si la suma de planos da menos que el audio, alarga los planos mudos. Si da más, **corta texto**, no aceleres la voz.
- Un plano clave (la revelación, el golpe) merece 0,4 s más de lo normal.

### Fase 6: movimiento ligero (Ken Burns)

No se animan los personajes: se mueve la **cámara imaginaria**. Tres movimientos bastan:

| Movimiento | Cuando | Recorrido |
|---|---|---|
| Zoom lento de entrada | plano de atmósfera, apertura | 100 % → 108 % |
| Zoom lento de salida | cierre, derrota, respiro | 108 % → 100 % |
| Paneo horizontal o vertical | panorámica, personaje caminando | 3-6 % del ancho/alto |
| Parallax de 2 capas | viñeta con primer plano claro | fondo 2 %, figura 5 % |

- Velocidad siempre **distinta** entre planos consecutivos: si dos planos se mueven igual, el corte se siente congelado.
- Nunca al mismo tiempo zoom y paneo fuerte: cansa y delata el truco.
- Alterna dirección: derecha, izquierda, arriba. La repetición mecánica se nota.
- El movimiento debe terminar **justo antes** del corte; dejarlo a medias parece un error.

Con HyperFrames, cada viñeta es un `.clip` con su tiempo y su animación:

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
- Encaja el encuadre de la viñeta con `object-fit: cover` y un `transform-origin` distinto por plano: el zoom debe apuntar a lo que importa (una cara, una mano), no al centro geométrico.
- Para viñetas muy altas (webtoon), un paneo vertical lento es mejor que un zoom.

Alternativa con FFmpeg, cuando no haya HyperFrames y se quiera un MP4 directo:

```bat
:: Ken Burns con zoompan: 6 s a 30 fps sobre una viñeta, salida 1080p
ffmpeg -loop 1 -i paneles\p001_v01.png -vf "scale=2400:-2,zoompan=z='min(zoom+0.0008,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=180:s=1920x1080:fps=30" -t 6 -c:v libx264 -crf 18 -pix_fmt yuv420p plano01.mp4

:: unir planos y anadir la voz
ffmpeg -f concat -safe 0 -i planos.txt -i voz.wav -c:v copy -c:a aac -b:a 192k -shortest capitulo.mp4
```

- `zoompan` sobre una imagen muy grande y luego `scale` da mejor resultado que al revés.
- A 30 fps, `d` es la duración en frames (`6 s × 30 = 180`).
- `concat` exige que todos los planos compartan resolución, fps y codec.

### Fase 7: voz narrada y subtítulos

- Usa la skill **media-use** para la voz en off: elige una voz del idioma pedido, con ritmo medio y sin exagerar la emoción.
- Si la voz tiene que ser **la del propio autor** o una voz concreta autorizada, clona el timbre con **voz-clonada** antes de esta fase: deja el perfil listo, escucha una muestra y produce los bloques con `voice_story`, que devuelve las duraciones reales y los subtítulos del mismo texto.
- Trocea por párrafo, no por frase: la síntesis por frase suena cortada y pierde la entonación.
- Marca las pronunciaciones difíciles (nombres propios, japonesismos, siglas) antes de generar; se corrigen en el texto, no en el audio.
- Objetivo: **150 palabras por minuto** ±10 %. Si la voz sale más rápida, baja el texto; no la aceleres con procesado.
- Normaliza a **-16 LUFS** para web o **-14 LUFS** para redes; pico máximo a **-1 dBFS**.
- Deja 0,3-0,5 s al principio y al final de cada bloque para que no se pise el corte.
- Los subtítulos salen de **la misma narración** con `narracion_a_srt.py`: máximo 42 caracteres por línea, 2 líneas, y tiempos que respiren (nada que aparezca y desaparezca en 0,4 s).
- Si hay diálogo literal en pantalla, el subtítulo va abajo y el rótulo de la viñeta se deja visible: no los superpongas.

#### El tamaño de los subtítulos quemados: la trampa de libass

Al quemar un `.srt` con el filtro `subtitles`, **el `Fontsize` no son píxeles**: libass trabaja sobre un lienzo interno de 288 unidades de alto y luego escala al vídeo. Un `Fontsize=30` en un vídeo de 1920 px de alto se dibuja a **más de 1.100 px de alto (el 60 % de la pantalla)**, y un `MarginV=110` lo deja a **736 px del borde inferior**, o sea flotando por el centro. `original_size` no lo corrige: hay que calibrar a mano.

Valores medidos y probados, que funcionan igual en horizontal y en vertical porque el valor es relativo al alto:

| Formato | `Fontsize` | `MarginV` | Resultado medido |
|---|---|---|---|
| 1080×1920 (vertical) | 7 | 18 | texto 85 px (4,4 %), a 121 px del borde inferior |
| 1920×1080 (horizontal) | 7 | 14 | texto 48 px (4,4 %), a 53 px del borde inferior |

```bash
# Subtítulo quemado, abajo y discreto
ffmpeg -i mudo.mp4 -i voz.wav \
  -vf "subtitles=narracion.srt:force_style='FontName=Arial,Fontsize=7,MarginV=18,Outline=2,BorderStyle=1'" \
  -af apad -c:v libx264 -crf 20 -c:a aac -shortest final.mp4
```

**Comprueba el resultado midiéndolo, no mirándolo de reojo**: quema el `.srt` sobre un vídeo negro del mismo tamaño, extrae un fotograma y mide la banda de texto. Si ocupa más del 6 % del alto o su borde inferior pasa de 150 px, sigue mal.

```bash
# Mide el tamaño y la posición reales; con --probar busca la mejor combinación
python scripts/medir-subtitulos.py --srt narracion.srt --ancho 1080 --alto 1920 --fontsize 6 --marginv 16
python scripts/medir-subtitulos.py --srt narracion.srt --ancho 1080 --alto 1920 --probar
```

El montaje completo (láminas, movimiento, unión, voz y subtítulos quemados) lo hace `montar-video.py`, que ya lleva los valores calibrados y el relleno de audio:

```bash
python scripts/montar-video.py --paginas paginas --audio voz/dialogo.wav \
  --duraciones voz/reparto_con_duraciones.json --srt narracion.srt \
  --ancho 1080 --alto 1920 --titulo "EL CUADERNO" --subtitulo "DE ITO" \
  --creditos "linea uno|linea dos" --out historia.mp4
```

Dos detalles que ese script ya resuelve y que cuestan un vídeo entero: el filtro `subtitles` **no acepta rutas absolutas de Windows** (los dos puntos de la unidad se comen el separador de opciones del filtro: hay que ejecutar ffmpeg desde la carpeta del `.srt` y pasar el nombre), y el audio se rellena con `apad` para que un `-shortest` no corte los créditos.

### Fase 8: música, ambiente y transiciones

- Música **instrumental** y sin picos en la zona de la voz; si compite, baja 6-10 dB la música durante la narración (ducking).
- Ambiente por escena (lluvia, pasos, viento, murmullo): es lo que convierte las imágenes fijas en un lugar.
- Un cambio de música por acto, no por plano.
- Transiciones: corte directo para el 90 % de los planos; fundido a negro solo entre actos o cuando pasa el tiempo. **Nada de barridos, estrellas ni cubos.**
- Deja que la última imagen aguante 1,5-2 s con la música, sin voz: es el cierre.

### Fase 9: render y control de calidad

1. `npx hyperframes check --json`: cero errores.
2. `npx hyperframes snapshot --review` y mira los fotogramas de cada plano clave.
3. Comprueba: la voz entra en su plano y no en el siguiente; el zoom no corta caras; no hay textos fuera de la zona segura; no hay planos con la imagen deformada (respeta la relación de la viñeta o recorta, nunca estires).
4. Render solo con la aprobación de la persona, salvo que el encargo lo pida ya.
5. Entrega MP4 (H.264, `-crf 18-21`, AAC 192 kbps, `yuv420p`) más el `.srt` suelto.

## Errores típicos

- **Leer el comic en voz alta**: narración que repite lo que ya se ve. Cansa y alarga el video.
- **Presentación de diapositivas**: cero movimiento o el mismo zoom en los 40 planos.
- **Viñetas mal ordenadas**: el video cuenta otra historia. Revisa el manifest siempre.
- **OCR sin revisar**: nombres propios y negritas destrozadas; lee y corrige antes de narrar.
- **Voz que corre**: se acelera la síntesis para caber en la duración en lugar de recortar texto.
- **Subtítulos de 9 palabras por línea**: ilegibles en móvil.
- **Música por encima de la voz**: no se entiende nada; el ducking no es opcional.
- **Zoom que se come el encuadre**: personaje decapitado por un `transform-origin` centrado.
- **Movimiento perpetuo**: sin planos quietos, el movimiento deja de comunicar.
- **Deformar la viñeta** para llenar el 9:16: se recorta o se compone con fondo, nunca se estira.
- **Igualar la música y la voz a ojo**: sin medidor, la voz queda por debajo del ambiente.
- **`-shortest` con audio más corto que el vídeo**: corta la tarjeta de créditos final y el vídeo acaba antes de tiempo. Si la voz dura menos que el montaje, rellena con `-af apad` para que el audio llegue al final; si no, el cierre desaparece.
- **Narrar desde el guion técnico**: reparte la narración por lo que dice el guion de producción y sale desincronizada y con textos que no coinciden con las viñetas. El texto por página, siempre.
- **Ignorar los derechos**: publicar scanlations. Pregunta antes.

## Checklist antes de entregar

1. ¿Hay permiso o licencia sobre el material, o el video no publica las imágenes originales?
2. ¿El manifest está revisado y el orden de lectura es correcto?
3. ¿La narración aporta algo que la viñeta no dice por sí sola?
4. ¿La duración de cada plano está justificada por su texto o por su función?
5. ¿Cada plano tiene un movimiento distinto del anterior y con sentido?
6. ¿La voz suena a 150 palabras por minuto y sin prisa?
7. ¿Había subtítulos y coinciden con la voz?
8. ¿La música deja sitio a la narración?
9. ¿El video cierra con un plano que respira, sin voz encima?
10. ¿Se ha visto el render completo antes de entregarlo?

## Continuar el trabajo

- Escribir o arreglar la historia antes de narrarla: **historias-creativas**.
- Guión técnico y estructura del video: **guiones-video** y **guiones-reels**.
- Voz, música, efectos y tratamiento de imagen: **media-use**.
- Clonar la voz del autor y narrar con ella, con varios personajes: **voz-clonada**.
- Motor de render, contrato y diagnóstico: **usar-hyperframes**.
- Recetas de montaje, cortes y subtítulos con FFmpeg: **creacion-de-video**.
