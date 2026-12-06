---
name: manim-technical-animation
description: "Produce explicativos técnicos con Manim: tesis visual en una frase, desglose en 3-6 escenas, guion antes de escribir código, render de prueba a baja calidad y pulido de tipografía, espaciado, color y ritmo hasta el MP4 16:9 con miniatura. Actívala con 'animar este concepto', 'explicativo técnico', 'animación de un diagrama de sistema', 'storyboard de escenas' o cuando el concepto sea un grafo, flujo o progresión de métricas y se quiera precisión en lugar de un vídeo genérico."
category: video
tags: ["manim", "animacion", "explicativo", "video", "storyboard", "render", "docencia"]
---

# Animación técnica con Manim

## Cuándo usar

- El encargo es un explicativo técnico donde importan el movimiento, la estructura y la claridad, no el fotorrealismo.
- El concepto es un grafo, un flujo de trabajo, una arquitectura, una progresión de métricas o un diagrama de sistema.
- Se quiere un explicativo corto de producto o de lanzamiento para redes o una landing.
- El resultado debe sentirse preciso, no cinematográfico de relleno.
- Si lo que hace falta es montaje de metraje real o guion hablado, usa **creacion-de-video** o **guiones-video**.

## Requisitos de herramienta

| Herramienta | Para qué |
|---|---|
| `manim` CLI | Renderizar escenas |
| `ffmpeg` | Posproceso cuando haga falta |
| Edición de vídeo | Ensamblaje final y pulido |

Solo se pasa al resto de la cadena de vídeo si aporta algo: una capa de interfaz compuesta, subtítulos o movimiento adicional. Manim no es un editor.

## Salida por defecto

- MP4 corto en 16:9.
- Una miniatura o fotograma de póster.
- Storyboard y plan de escenas por escrito.

## Flujo de trabajo

1. Definir la tesis visual central en una sola frase.
2. Partir el concepto en 3 a 6 escenas.
3. Decidir qué demuestra cada escena.
4. Escribir el guion de escenas antes de tocar código de Manim.
5. Renderizar primero la versión mínima que funciona.
6. Ajustar tipografía, espaciado, color y ritmo cuando el render ya funciona.
7. Derivar al resto de la cadena de vídeo solo si suma.

El orden no es negociable: si el guion no se sostiene en papel, el render solo lo hará más caro.

## Reglas de planificación de escenas

- Cada escena demuestra una sola cosa.
- Nada de diagramas sobrecargados: si no cabe sin amontonar, son dos escenas.
- Revelación progresiva antes que pantalla llena desde el primer segundo.
- El movimiento explica un cambio de estado; no está para que la pantalla no se quede quieta.
- Los rótulos son cortos y con carga de significado: un título de ocho palabras no es un título.

## Grafo de red: planteamiento por defecto

Para explicativos de grafo social y optimización de red:

- Enseñar el grafo actual antes que el optimizado.
- Distinguir el ruido de seguidores de baja señal de los puentes de alta señal.
- Resaltar los nodos de camino cálido y los clústeres objetivo.
- Si aporta, cerrar con una escena del linaje de autoaprendizaje que alimentó el método.

## Convenciones de render

- 16:9 horizontal por defecto; vertical solo si lo piden.
- Empezar con un render de humo a baja calidad:

```bash
manim -ql assets/network_graph_scene.py NetworkGraphExplainer
```

- Subir de calidad solo cuando composición y ritmo estén estables.
- Exportar un fotograma limpio que se lea a tamaño de red social.

## Entregables

Devuelve siempre:

- la tesis visual central;
- el storyboard;
- el plan de escenas;
- el plan de render;
- las recomendaciones de pulido posteriores.

## Errores típicos

- Escribir código de Manim antes de tener el guion de escenas.
- Meter cinco ideas en una escena y no demostrar ninguna.
- Renderizar en calidad final para descubrir que el ritmo no funciona.
- Usar animación decorativa que no explica ningún cambio de estado.
- Diagramas con más elementos que los que el espectador puede seguir.
- Rótulos largos que obligan a leer mientras la escena ya avanza.
- Mezclar Manim con capas de posproceso sin decidir antes qué aporta cada una.
- Entregar el MP4 sin miniatura ni storyboard.
- Cambiar tipografía y color a la vez que se depura la composición.
- Saltar al formato vertical sin ajustar el diseño de las escenas.

## Checklist antes de entregar

1. ¿Existe una tesis visual escrita en una frase?
2. ¿El concepto está partido en 3-6 escenas?
3. ¿Cada escena tiene escrito qué demuestra?
4. ¿El guion de escenas existía antes del código?
5. ¿El primer render fue un smoke test a baja calidad?
6. ¿Se revisó el ritmo antes de subir la calidad?
7. ¿La tipografía y el espaciado están ajustados y son legibles en móvil?
8. ¿El movimiento de cada escena explica un cambio de estado?
9. ¿Los rótulos son cortos y con significado?
10. ¿El formato es 16:9 salvo petición contraria?
11. ¿Se exportó una miniatura que lee a tamaño social?
12. ¿Se decidió de forma explícita si hace falta posproceso?

## Continuar el trabajo

- **creacion-de-video** para ensamblaje, subtítulos y entrega en varios formatos.
- **guiones-video** para el guion hablado que acompaña a las escenas.
- **after-effects** si el acabado pide composición y capas de movimiento.
- **lottie-pro** para piezas ligeras que deban ir en web o app.
- **voz-narrada-local** cuando el explicativo lleva narración.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `manim-technical-animation-3` del repositorio
**affaan-m/everything-claude-code** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/everything-claude-code/HEAD/skills/manim-video/SKILL.md