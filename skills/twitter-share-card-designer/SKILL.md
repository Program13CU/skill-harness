---
name: twitter-share-card-designer
description: "Diseña la tarjeta 16:9 (1600x900) que acompaña a una publicación en Twitter/X: una cita o un dato como protagonista centrado, etiqueta de tipo arriba a la izquierda, firma con avatar y usuario debajo, marca de agua abajo a la derecha y una textura sutil de fondo. Se captura y se publica tal cual con el tuit. Actívala con 'tarjeta para Twitter', 'tarjeta de cita', 'tarjeta de datos para un tuit' o 'imagen para acompañar el post'."
category: diseno
tags: ["twitter", "tarjetas", "tipografia", "redes-sociales", "diseno-grafico", "contenido"]
---

# Tarjeta de cita para Twitter/X

Pieza horizontal de una sola pantalla, pensada para capturarse y publicarse junto a un tuit. No es una infografía ni un carrusel: es una tarjeta con una idea, legible en el muro sin ampliar.

## Cuándo usar
- Hay una cita, un dato o una conclusión que merece imagen propia.
- Se quiere una pieza 16:9 que funcione como captura dentro de la publicación.
- Hace falta una plantilla repetible para una serie de publicaciones.
- El contenido ya está escrito y solo falta la pieza gráfica.

Si lo que hace falta es un carrusel vertical o una tarjeta de varias páginas, esto no encaja: esta plantilla es una sola imagen horizontal.

## Lienzo y proporción

| Parámetro | Valor |
|---|---|
| Contenedor | `w-[1600px] h-[900px]` |
| Proporción | 1600x900 (16:9) |
| Superficie de destino | Prototipo web de escritorio con entrada `index.html` |
| Recarga en previsualización | `debounce-100` |
| Uso final | Captura de pantalla publicada junto al tuit |

El contenedor es de medida fija, no fluido: si se adapta al ancho de la ventana, la captura sale con otro tamaño y la pieza deja de ser reutilizable. El color de fondo se elige según el ánimo del contenido, en versión oscura o clara, y se mantiene en toda la serie.

## Anatomía de la tarjeta

| Zona | Contenido |
|---|---|
| Centro | La cita protagonista, en `text-6xl` y `font-semibold`, de 2 a 3 líneas como máximo |
| Bajo la cita | Firma del autor, hueco de avatar y usuario (`handle`) |
| Arriba a la izquierda | Etiqueta pequeña con el tipo: `Insight`, `Data` o `Quote` |
| Abajo a la derecha | Marca de agua de la marca |
| Fondo | Textura sutil, nunca protagonista |

El centro manda. Etiqueta, firma y marca de agua son apoyos: si compiten en peso visual con la cita, la tarjeta se ha desequilibrado.

## Jerarquía tipográfica
- La cita es lo único en `text-6xl`; nada más se acerca a ese tamaño.
- Límite duro de 2 a 3 líneas. Si el texto pide más, se recorta la cita; no se encoge la fuente.
- El corte de línea lo decides tú, no el navegador: evita que una palabra sola quede huérfana en la última línea.
- Firma y usuario van en cuerpo pequeño, alineados entre sí; el usuario no es un titular.
- La etiqueta de tipo es un rótulo, no un subtítulo: cuerpo pequeño y discreto.

## Tipos de tarjeta
- **Insight**: una conclusión corta. Funciona con frases que se sostienen sin contexto.
- **Data**: un número o una cifra como pieza central, con su unidad y su referencia visibles. Sin el qué y el cuándo, el dato no dice nada.
- **Quote**: una cita atribuida, con la firma completa y sin retorcer el texto original.

Un tipo por tarjeta. Mezclar dos convierte la pieza en un cartel y diluye el mensaje.

## Textura, color y firma visual
- Fondo con textura sutil: rejilla, ruido o patrón de puntos. Sutil significa que se percibe, no que se lee.
- Contraste alto entre texto y fondo, en versión oscura y en clara.
- Paleta corta y repetida entre piezas de la misma serie; la marca de agua usa el mismo tratamiento siempre.
- Conserva la firma visual de la plantilla. Si cada pieza se rediseña, deja de ser una serie reconocible.
- Antes de dar por buena la tarjeta, mírala reducida: es así como se verá en el muro.

## Contenido real, cero relleno
- Usa el contenido y los datos reales del usuario.
- Prohibido el texto de relleno tipo lorem ipsum y las imágenes de marcador de posición.
- La firma y el usuario son datos reales; el hueco de avatar se rellena con iniciales o con una foto real, no con un recurso genérico.
- Si falta un dato para la tarjeta, pídelo en vez de inventarlo.

## Flujo de trabajo
1. Decide el tipo (insight, data o quote) y elige la frase o el dato que va al centro.
2. Recorta esa frase a 2 o 3 líneas y fija dónde corta cada línea.
3. Monta el contenedor a 1600x900 con su textura y su versión de color.
4. Coloca la cita, la firma, la etiqueta de tipo y la marca de agua en sus cuatro zonas.
5. Revisa el conjunto en miniatura y ajusta pesos si algo compite con la cita.
6. Captura la pieza y publícala junto al tuit.

## Errores típicos
- Dejar que la cita ocupe cinco líneas y encoger la fuente para que quepa.
- Poner dos ideas en la misma tarjeta.
- Texto de relleno o imágenes de marcador en lugar de contenido real.
- Etiqueta de tipo, firma y marca de agua con el mismo peso visual que la cita.
- Textura tan marcada que tapa la lectura.
- Cambiar la paleta y la textura en cada pieza de la serie.
- Usar un dato sin unidad, sin contexto ni referencia temporal.
- Cita atribuida a la persona equivocada o retocada respecto al original.
- Contenedor fluido que cambia de tamaño al capturar.
- Marca de agua que pisa la firma o se sale del borde.
- Cortar una palabra por la mitad al partir la línea.

## Checklist antes de entregar
1. ¿El contenedor mide 1600x900 y es de tamaño fijo?
2. ¿La cita está en `text-6xl` y ocupa como máximo 3 líneas?
3. ¿El tipo de tarjeta es uno solo y la etiqueta lo refleja?
4. ¿Están la firma, el avatar y el usuario reales bajo la cita?
5. ¿La marca de agua está abajo a la derecha y no estorba?
6. ¿El fondo lleva textura sutil y no compite con el texto?
7. ¿El contraste se sostiene en la versión clara y en la oscura?
8. ¿El contenido es real, sin lorem ipsum ni marcadores?
9. ¿La tarjeta se lee bien reducida a tamaño de miniatura?
10. ¿Se respetó la firma visual de la plantilla?
11. ¿Los cortes de línea son intencionados y sin palabras huérfanas?
12. ¿La captura final conserva la proporción 16:9?

## Continuar el trabajo
- `redes-sociales`: para el texto de la publicación y su calendario.
- `iconos-e-imagenes`: si faltan recursos gráficos reales para la pieza.
- `diseno-ui`: para la página o el panel donde se monta la tarjeta.
- `sistemas-de-diseno`: cuando la tarjeta debe usar los tokens de una marca existente.
- `xiaohongshu-card-designer`: si la misma idea necesita además una versión vertical en carrusel.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `twitter-share-card-designer-1` del repositorio
**nexu-io/open-design** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/nexu-io/open-design/HEAD/plugins/_official/examples/card-twitter/SKILL.md
