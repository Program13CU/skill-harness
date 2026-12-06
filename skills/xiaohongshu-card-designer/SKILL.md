---
name: xiaohongshu-card-designer
description: "Diseña carruseles de tarjetas de conocimiento con el formato vertical nativo de Xiaohongshu (1080x1440, proporción 3:4): portada con gancho, una idea por tarjeta, cierre con llamada a la acción, paleta suave y tipografía grande pensada para leerse en el móvil. Actívala cuando pidas 'hazme tarjetas para redes', 'carrusel de 9 imágenes', 'convierte esto en tarjetas' o 'formato Xiaohongshu'."
category: diseno
tags: ["xiaohongshu", "tarjetas", "carrusel", "redes-sociales", "diseno-grafico", "contenido", "vertical"]
---

# Tarjetas de conocimiento estilo Xiaohongshu

Serie de tarjetas verticales que se deslizan una tras otra. Cada tarjeta sostiene una sola idea y el conjunto se lee de corrido; también se puede recortar tarjeta a tarjeta.

## Cuándo usar
- Hay que convertir un texto (guía, hilo, informe, lista de consejos) en piezas gráficas.
- Se busca un carrusel publicable en Xiaohongshu, Momentos o redes con formato vertical.
- Necesitas material que la gente guarde y comparta, no una imagen suelta.
- Quieres una plantilla repetible para una serie de publicaciones.

Si el objetivo es una tarjeta horizontal para X o una pieza de web, esto no encaja: usa una plantilla de tarjeta 16:9 o una skill de interfaz.

## Formato y medidas
| Parámetro | Valor |
|---|---|
| Lienzo por tarjeta | `w-[1080px] h-[1440px]` (1080x1440, proporción 3:4) |
| Disposición | Columna con flex, tarjetas apiladas en vertical |
| Ventaja de apilarlas | Una sola captura para el conjunto y recortes por tarjeta |
| Superficie de destino | Prototipo web de escritorio con entrada `index.html` |
| Relación de aspecto sugerida | 3:4 |

Apilar las tarjetas en una columna permite capturar todo el carrusel de una vez y, con recortes, cada tarjeta por separado.

## Cuántas tarjetas
- La cantidad la decide la información: contenido corto empieza en 3-6 tarjetas; contenido largo pide más.
- Xiaohongshu admite hasta 18 imágenes por publicación; lo habitual y más eficaz es no pasar de 9.
- Una tarjeta, una idea central. Si una tarjeta necesita dos ideas, son dos tarjetas.
- Si al llegar a la última tarjeta queda una idea sin sitio, la serie estaba mal dimensionada: reajusta antes de maquetar.

## Estructura del carrusel
1. **Portada**: título enorme, una línea de subtítulo y una etiqueta que invite a entrar. Etiquetas típicas del género: aviso de contenido útil o recomendación de guardar.
2. **Cuerpo**: una idea por tarjeta, con emoji, frase corta y uno o dos ejemplos. El emoji no decora: separa visualmente y da pista del tema.
3. **Cierre**: resumen en dos o tres líneas y llamada a la acción (seguir, guardar, comentar).

Regla de proporción práctica: portada y cierre ocupan una tarjeta cada una; el resto se reparte entre las ideas del cuerpo.

## Estilo visual y color
- Paleta suave: tonos Morandi o gama rosa. Nada de saturaciones fuertes ni degradados estridentes.
- Elementos redondeados: esquinas y bloques con radio generoso.
- Mucho espacio en blanco; el aire es parte del diseño, no espacio perdido.
- Contraste alto entre texto y fondo, para que se lea incluso con brillo bajo.
- Coherencia total entre tarjetas: misma paleta, mismos radios, misma rejilla. La serie debe parecer una sola pieza.
- Marca de agua discreta en la esquina inferior derecha de cada tarjeta, con autor y fecha.

## Tipografía y legibilidad en móvil
- Xiaohongshu se consume en el teléfono: el texto pequeño simplemente no se lee.
- Tamaño de fuente grande, interlineado ancho y jerarquía marcada.
- En la portada, el título manda: que ocupe una porción dominante del lienzo.
- Frases cortas; evita párrafos de más de tres líneas.
- Comprueba el resultado sobre una miniatura del tamaño de un móvil antes de dar por buena la pieza.

## Contenido real, cero relleno
- Usa el contenido y los datos reales del usuario.
- Prohibido el texto de relleno tipo lorem ipsum y las imágenes de marcador de posición.
- Conserva la firma visual de la plantilla; no la rediseñes en cada serie.
- Si falta un dato, pídelo en vez de inventarlo.

## Flujo de trabajo
1. Trocea el material en ideas atómicas y ordénalas.
2. Decide el número de tarjetas con la regla de arriba.
3. Escribe los textos de cada tarjeta antes de maquetar: título, frase corta y ejemplo.
4. Fija paleta, radios y rejilla una sola vez.
5. Maqueta portada, cuerpo y cierre con la misma plantilla.
6. Añade la marca de agua en todas.
7. Revisa la serie en miniatura y recorta tarjeta a tarjeta para verificar que ninguna se corta.

## Errores típicos
- Portada con título pequeño: nadie entra en el carrusel.
- Meter dos ideas en una tarjeta y diluir ambas.
- Paleta saturada o muchos colores distintos: parece improvisado.
- Texto de 12 px que en el móvil es ilegible.
- Pasar de 9 tarjetas sin necesidad y perder al lector por el camino.
- Olvidar el cierre con llamada a la acción.
- Marca de agua enorme que tapa contenido.
- Mezclar estilos entre tarjetas y romper la sensación de serie.
- Usar imágenes de relleno en lugar de material real.
- Recortar mal una tarjeta y dejar texto cortado en el borde.

## Checklist antes de entregar
1. ¿Cada tarjeta tiene una sola idea central?
2. ¿La portada lleva título grande, subtítulo y etiqueta de gancho?
3. ¿El cierre resume y pide una acción concreta?
4. ¿Todas las tarjetas miden 1080x1440 y forman columna?
5. ¿La paleta es suave y coherente en toda la serie?
6. ¿Las esquinas y bloques son redondeados y hay aire suficiente?
7. ¿El texto se lee en una miniatura de móvil?
8. ¿Hay marca de agua con autor y fecha en cada tarjeta?
9. ¿El contenido es real, sin relleno ni marcadores?
10. ¿El número de tarjetas está entre 3 y 9 salvo justificación?
11. ¿Se revisó el carrusel completo y los recortes individuales?
12. ¿Se respetó la firma visual de la plantilla?

## Continuar el trabajo
- `redes-sociales`: para el calendario, el copy y la publicación de la serie.
- `guiones-reels`: si la misma idea se va a contar además en vídeo corto.
- `diseno-ui`: para la pieza interactiva que envuelva las tarjetas.
- `iconos-e-imagenes`: cuando falten recursos gráficos reales que acompañen.
- `diseno-ux`: si las tarjetas forman parte de un producto y no solo de una campaña.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `xiaohongshu-card-designer` del repositorio
**nexu-io/open-design** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/nexu-io/open-design/HEAD/skills/card-xiaohongshu/SKILL.md
