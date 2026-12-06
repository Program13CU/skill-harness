---
name: prototype-interaction-manager
description: "Documenta las interacciones de un prototipo antes de programarlas: mapea cada clic o toque a una pantalla destino, define hotspots y transiciones con duración y curva, y produce la matriz de interacciones y la especificación para el handoff. Actívala con 'define las interacciones del prototipo', 'documenta las transiciones' o 'prepara el handoff a desarrollo'."
category: diseno
tags: ["prototipo", "interacciones", "transiciones", "hotspots", "figma", "handoff"]
---

# Prototipo interactivo: interacciones y transiciones

Convierte una colección de pantallas en un prototipo navegable documentado:
qué elemento dispara qué acción, hacia dónde lleva y cómo se anima el cambio.
El resultado es la especificación que consume quien implementa.

## Cuándo usar

- Hay pantallas estáticas y falta definir cómo se pasa de una a otra.
- El prototipo ya existe en Figma, InVision o ProtoPie y hay que dejar por
  escrito sus interacciones para desarrollo o para revisión con el cliente.
- Se pide una **matriz de interacciones** (pantalla origen → destino) o una
  guía de tiempos y curvas de animación.
- Hay que detectar callejones sin salida, bucles o transiciones sin retorno
  antes de invertir tiempo en código.

Si el encargo es validar la usabilidad con personas, deriva a `diseno-ux`; si es
construir el componente real, a `desarrollo-frontend` o `ui-ux-web`.

## Flujo de definición

1. **Inventariar pantallas**: identificador estable, nombre legible y ruta de la
   imagen de cada una. Sin identificador estable no hay matriz fiable.
2. **Listar interacciones**: por cada pantalla origen, los elementos que
   responden, el disparador y la pantalla destino.
3. **Marcar hotspots**: rectángulo `x`, `y`, `width`, `height` sobre la imagen de
   la pantalla origen.
4. **Definir transiciones**: tipo, duración en milisegundos y curva de easing.
5. **Generar matriz y guía**: pantalla a pantalla, más la tabla de tiempos.
6. **Revisar huecos**: toda pantalla debe alcanzarse y poder abandonarse.
7. **Exportar** en el formato que pida el handoff: `json`, `figma`, `invision` o
   `markdown`.

## Disparadores admitidos

| Disparador | Uso típico |
|---|---|
| `tap` | Toque en móvil o tableta. |
| `click` | Clic de ratón en escritorio. |
| `hover` | Revelar información o previsualizar sin navegar. |
| `drag` | Arrastrar un elemento o un panel. |
| `swipe` | Gesto horizontal o vertical entre vistas. |

El disparador es un dato del contrato, no una preferencia: si el prototipo se
prueba en móvil, `click` no sirve como sustituto de `tap`.

## Modelo de entrada

```json
{
  "screens": [{ "id": "home", "name": "Home Screen", "imagePath": "./screens/home.png" }],
  "interactions": [
    {
      "sourceScreen": "home",
      "hotspot": { "x": 100, "y": 200, "width": 150, "height": 50 },
      "trigger": "tap",
      "targetScreen": "detail",
      "transition": { "type": "slide-left", "duration": 300, "easing": "ease-out" }
    }
  ],
  "outputFormat": "markdown"
}
```

- `screens` e `interactions` son obligatorios.
- `outputFormat` admite `json` (por defecto), `figma`, `invision` y `markdown`.
- Las coordenadas del hotspot se expresan en píxeles sobre la imagen de la
  pantalla origen, no sobre el lienzo completo.
- `type` y `easing` son cadenas libres: cada herramienta destino entiende las
  suyas. `slide-left` con `300` ms y `ease-out` es el ejemplo de referencia.

## Salidas que produce

| Salida | Contenido |
|---|---|
| `interactionSpec` | Especificación completa de interacciones. |
| `interactionMatrix` | Matriz pantalla a pantalla. |
| `transitionGuide` | Guía de tiempos y curvas de animación. |
| `hotspotOverlays` | Datos de superposición visual de los hotspots. |
| `exportPath` | Ruta del documento exportado. |

## Integraciones y handoff

- **Figma Prototype API**: enlazar hotspots y transiciones con el prototipo real.
- **InVision API**: exportar la especificación al proyecto del cliente.
- **ProtoPie**: pasar tipos de transición y duraciones al modelo de la herramienta.

Estos puntos se usan en los procesos de prototipado de alta fidelidad y de
wireframing interactivo. La especificación exportada es el entregable: no basta
con que el prototipo funcione en la herramienta de diseño.

## Errores típicos

- Identificadores de pantalla duplicados o cambiados a mitad del trabajo.
- Hotspots superpuestos: el disparador acaba siendo el que se declara primero.
- Definir transiciones sin duración ni curva, y dejar la decisión al desarrollo.
- Usar `hover` como único camino a información esencial: en táctil no existe.
- Olvidar los retornos: hay navegación de ida pero no de vuelta.
- Mezclar coordenadas de imagen con coordenadas de lienzo.
- Exportar `json` cuando el equipo espera `markdown` para revisar.
- Documentar pantallas inalcanzables desde el inicio del flujo.

## Checklist antes de entregar

1. ¿Cada pantalla tiene identificador único y ruta de imagen válida?
2. ¿Todas las pantallas son alcanzables desde la pantalla inicial?
3. ¿Todas las pantallas tienen al menos una salida?
4. ¿Cada hotspot está dentro de los límites de su imagen origen?
5. ¿Los disparadores son coherentes con el dispositivo de prueba?
6. ¿Todas las transiciones declaran tipo, duración y easing?
7. ¿Las duraciones son consistentes entre interacciones equivalentes?
8. ¿La matriz de interacciones cubre el 100 % de las interacciones declaradas?
9. ¿El formato de exportación es el que espera quien recibe el handoff?
10. ¿Se revisó el documento exportado, no solo los datos de entrada?

## Continuar el trabajo

- `figma-integracion` para llevar la especificación al fichero de diseño.
- `diseno-ux` si toca validar el flujo con usuarios antes de fijarlo.
- `sistemas-de-diseno` para que transiciones y duraciones usen los tokens del sistema.
- `desarrollo-frontend` para implementar las interacciones documentadas.
- `ui-ux-web` para criterios de interfaz en la pantalla final.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `prototype-interaction-manager` del repositorio
**a5c-ai/babysitter** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/a5c-ai/babysitter/HEAD/library/specializations/ux-ui-design/skills/prototype-interaction/SKILL.md
