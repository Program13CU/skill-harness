---
name: diagram-maker-visualizer
description: "Crea diagramas como artefacto entregable, no como prosa: SVG dentro de un HTML autónomo para conceptos, procesos y arquitectura, o un fichero Excalidraw editable para pizarras y flujos. Úsala cuando pidan 'hazme un diagrama', 'dibuja la arquitectura', 'un esquema del flujo' o 'una pizarra editable', en lugar de describirlo con palabras."
category: web
tags: ["diagramas", "svg", "html", "excalidraw", "arquitectura", "visualizacion"]
---

# Generación de diagramas

Los diagramas se entregan como fichero, no como descripción textual. Primero se fija el modo de salida y después se dibuja.

## Cuándo usar
- Hay que explicar un concepto, un proceso o un ciclo de vida con una imagen.
- Se documenta una arquitectura de software, nube o infraestructura.
- Se quiere una pizarra editable que otra persona pueda retocar.
- Se necesita un esquema de flujo, secuencia o mapa de relaciones.

Si el resultado es una página web navegable y no una imagen, usa `desarrollo-frontend`. Si es una animación, `manim-technical-animation`. Para el sistema visual de la interfaz, `sistemas-de-diseno`.

## Modos de salida
| Modo | Para qué sirve | Formato |
| --- | --- | --- |
| `clean-svg` | Conceptos educativos, sistemas físicos, procesos, ciclos de vida, flujo de datos simple | Un `.html` autónomo con SVG en línea |
| `architecture-svg` | Topología de software, nube o infraestructura: servicios, bases de datos, colas, zonas de confianza | Un `.html` autónomo con SVG en línea |
| `excalidraw` | Pizarra editable, diagrama de flujo, secuencia, boceto de arquitectura | Un `.excalidraw` en JSON |

## Cómo elegir el modo
- Quieren editarlo o trabajarlo en equipo: Excalidraw.
- Quieren una pieza pulida que se abra en el navegador sin dependencias: SVG dentro de HTML.
- Es arquitectura de software con componentes de infraestructura: SVG de arquitectura.
- Es ciencia, producto, proceso, mapa conceptual u objeto físico: SVG limpio.
- Si hay duda razonable, se pregunta en una sola frase solo cuando el formato importa de verdad; si no, se elige SVG limpio.

## Flujo de trabajo
1. Extrae los nodos, los grupos, las etiquetas y las relaciones dirigidas.
2. Elige la disposición antes de dibujar: izquierda a derecha, arriba abajo, concentrador y radios, carriles, pila por capas o secuencia.
3. Etiquetas cortas. Mejor entre 5 y 9 elementos principales que un diagrama denso e ilegible.
4. Genera el fichero en la ruta pedida; si no la hay, `./diagram.html` o `./diagram.excalidraw`.
5. Verifica la sintaxis abriendo o parseando el fichero cuando sea posible.

## Reglas de SVG y HTML
- Un único fichero `.html` autónomo, con CSS en línea y el SVG incrustado.
- Sin fuentes externas, JavaScript, imágenes, degradados, brillos, manchas decorativas ni recursos remotos.
- Colores semánticos, no arcoíris: neutral, entrada, proceso, almacenamiento, externo y riesgo. Un tono por papel y el mismo papel con el mismo tono en todo el diagrama.
- Dibuja primero los conectores y después los nodos, para que las flechas queden por detrás de las cajas.
- Todo conector lleva `fill="none"` y, si es dirigido, un marcador de flecha.
- Deja 24 px de relleno interior en las cajas: el texto no debe tocar el borde.
- Añade leyenda solo cuando los símbolos o los colores no sean evidentes.

```html
<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Diagrama</title>
<style>
  body { margin: 0; font: 16px system-ui, sans-serif; background: #ffffff; }
  .role-neutral { fill: #e8eaed; stroke: #5f6368; }
  .role-input   { fill: #e6f4ea; stroke: #137333; }
  .role-process { fill: #e8f0fe; stroke: #1a73e8; }
  .role-storage { fill: #fef7e0; stroke: #b06000; }
  .role-external{ fill: #f1e9fd; stroke: #6a1b9a; }
  .role-risk    { fill: #fce8e6; stroke: #c5221f; }
  text { fill: #202124; }
</style>
</head>
<body>
<svg viewBox="0 0 720 320" width="720" height="320" role="img" aria-label="Flujo de ejemplo">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#5f6368"></path>
    </marker>
  </defs>
  <!-- conectores primero -->
  <path d="M200,80 L300,80" fill="none" stroke="#5f6368" marker-end="url(#arrow)"></path>
  <path d="M480,80 L580,80" fill="none" stroke="#5f6368" marker-end="url(#arrow)"></path>
  <!-- nodos despues, con 24px de relleno -->
  <rect class="role-input"  x="40"  y="40" width="160" height="80" rx="8"></rect>
  <text x="64" y="88">Entrada</text>
  <rect class="role-process" x="300" y="40" width="180" height="80" rx="8"></rect>
  <text x="324" y="88">Proceso</text>
  <rect class="role-storage" x="580" y="40" width="120" height="80" rx="8"></rect>
  <text x="604" y="88">Almacen</text>
</svg>
</body>
</html>
```

Los seis valores hexadecimales anteriores son un punto de partida; lo que no se negocia es que cada papel tenga un tono propio y estable.

## Reglas de Excalidraw
- El JSON lleva obligatoriamente `type`, `version`, `source`, `elements` y `appState`.
- Las etiquetas de las formas van como texto vinculado; no uses una propiedad `label` no estándar.
- El texto vinculado se coloca inmediatamente después de su contenedor en el array `elements`.
- Forma con etiqueta: mínimo 120x60. Texto de cuerpo: mínimo 16 px.
- Trazo con rugosidad `1`, `fontFamily: 1` y rellenos simples.
- Es un fichero editable: evita trucos que impidan mover o redimensionar los elementos.

## Errores típicos
- Entregar el diagrama descrito en texto en lugar del fichero.
- Mezclar colores decorativos y perder la semántica de cada papel.
- Dibujar los nodos antes que los conectores y tapar las flechas.
- Dejar el texto pegado al borde de la caja.
- Incluir fuentes, iconos o imágenes remotas en el HTML.
- Amontonar quince elementos donde bastaban siete.
- Usar `label` en Excalidraw en lugar de texto vinculado.
- Poner el texto vinculado lejos de su forma en el array.
- Formas por debajo del tamaño mínimo y etiquetas ilegibles al abrir el fichero.
- No verificar que el HTML o el JSON parsean antes de darlo por entregado.

## Checklist antes de entregar
1. ¿Se eligió el modo de salida adecuado al uso previsto?
2. ¿La disposición se decidió antes de dibujar?
3. ¿Quedan entre 5 y 9 elementos principales?
4. ¿El HTML es autónomo y sin recursos externos?
5. ¿Cada papel semántico usa su tono y solo ese?
6. ¿Los conectores van antes que los nodos y llevan marcador si son dirigidos?
7. ¿Todo conector tiene `fill="none"`?
8. ¿Hay 24 px de relleno en las cajas?
9. En Excalidraw: ¿están las cinco claves obligatorias y el texto vinculado en su sitio?
10. ¿El fichero se abre o parsea sin errores?
11. ¿La leyenda aparece solo si hacía falta?
12. ¿La ruta de salida es la pedida o la convenida por defecto?

## Continuar el trabajo
- `html-estandares`: si el diagrama va a integrarse en una página existente.
- `sistemas-de-diseno`: para alinear colores y tipografía con el sistema de la organización.
- `iconos-e-imagenes`: cuando el diagrama necesita iconografía coherente.
- `manim-technical-animation`: si el diagrama debe animarse en un vídeo explicativo.
- `creacion-de-video`: si el diagrama acaba siendo una pieza de vídeo.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `diagram-maker-visualizer` del repositorio
**openclaw/openclaw** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/openclaw/openclaw/HEAD/skills/diagram-maker/SKILL.md
