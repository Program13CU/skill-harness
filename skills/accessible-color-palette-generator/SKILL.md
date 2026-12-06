---
name: accessible-color-palette-generator
description: "Genera paletas de color accesibles a partir de colores base: construye escalas, añade esquemas complementarios, análogos o tríadas, verifica el contraste WCAG 2.1 AA o AAA y exporta tokens en CSS, SCSS, JSON o formato de diccionario. Actívala con 'genera una paleta accesible', 'necesito contraste AA', 'crea la escala de este color' o 'exporta los tokens de color'."
category: diseno
tags: ["color", "paletas", "contraste", "wcag", "tokens", "accesibilidad", "escalas"]
---

# Generador de paletas de color accesibles

Parte de uno o varios colores de marca y devuelve una paleta utilizable: escalas
completas, variantes de esquema, matriz de contraste entre pares, variante para
modo oscuro y tokens listos para importar.

## Cuándo usar

- Hay un color de marca y falta la escala completa para el sistema de diseño.
- Se exige cumplimiento WCAG 2.1 AA o AAA y hay que demostrarlo con números.
- Hace falta la variante de modo oscuro de una paleta ya existente.
- Se van a exportar tokens de color a CSS, SCSS, JSON o Style Dictionary.
- Un par texto/fondo no pasa el contraste y hay que proponer alternativas.

Si el problema es la estructura del sistema (componentes, tokens semánticos),
deriva a `sistemas-de-diseno`; si es proporción, tipografía o jerarquía visual,
a `diseno-ui` o `ui-ux-web`.

## Flujo de generación

1. **Fijar los colores base** en hexadecimal. Uno basta para escalas; dos o tres
   si se quiere construir un esquema.
2. **Elegir el tipo de esquema** o solo la escala si no se pide esquema.
3. **Declarar el nivel de contraste** exigido: `AA` (por defecto) o `AAA`.
4. **Decidir si hace falta modo oscuro** (`includeDarkMode`, por defecto sí).
5. **Generar la paleta** y revisar la matriz de contraste par a par.
6. **Corregir los pares que fallen**: la herramienta propone alternativas
   accesibles de cada color conflictivo.
7. **Exportar** en el formato que consuma el proyecto.

## Esquemas de color

| Esquema | Relación con el color base |
|---|---|
| `monochromatic` | Variaciones de luminosidad y saturación del mismo tono. |
| `analogous` | Tonalidades contiguas en el círculo cromático. |
| `complementary` | El opuesto en el círculo cromático. |
| `split-complementary` | Los dos vecinos del opuesto; menos tensión que el complementario. |
| `triadic` | Tres tonos equidistantes; contraste alto y reparto equilibrado. |

Para una interfaz, `monochromatic` y `analogous` dan fondos y estados; el
complementario se reserva para acento y llamada a la acción. Un esquema tríada
completo casi siempre necesita reducir protagonismo a dos de los tres tonos.

## Entradas

```json
{
  "baseColors": ["#1a73e8", "#34a853", "#ea4335"],
  "schemeType": "complementary",
  "contrastLevel": "AA",
  "includeDarkMode": true,
  "outputFormat": "tokens"
}
```

- `baseColors` es obligatorio y va en hexadecimal.
- `schemeType`: `complementary`, `analogous`, `triadic`, `split-complementary`
  o `monochromatic`.
- `contrastLevel`: `AA` por defecto, `AAA` para el nivel estricto.
- `includeDarkMode`: activado por defecto.
- `outputFormat`: `css`, `scss`, `json` o `tokens`; por defecto `tokens`.

## Salidas

| Salida | Contenido |
|---|---|
| `palette` | Paleta generada con sus escalas. |
| `contrastMatrix` | Ratios de contraste entre pares de colores. |
| `darkModePalette` | Variantes para modo oscuro. |
| `tokenOutput` | Tokens exportados en el formato pedido. |
| `accessibilityReport` | Informe de cumplimiento WCAG. |

## Contraste y modo oscuro

- El contraste se decide **entre pares concretos**, no por color aislado: el
  mismo azul puede ser correcto como texto sobre blanco e inservible como fondo
  de un botón con texto blanco.
- Comprueba siempre los pares que de verdad se van a usar (texto sobre fondo,
  texto sobre superficie elevada, icono sobre acento, borde sobre fondo).
- Elige AA o AAA antes de generar: cambiar de nivel después obliga a rehacer la
  escala de luminosidad completa.
- En modo oscuro no se invierte la paleta: se recalcula con fondos oscuros y
  acentos con luminosidad ajustada, y se vuelve a pasar la matriz de contraste.
- Si un par falla, ajusta la luminosidad del color de texto antes que cambiar el
  color de marca.

## Tokens e integración

- **chroma.js** para manipular color: escalas, aclarado, oscurecido, mezcla.
- **color-contrast-checker** para validar los pares contra WCAG.
- **Style Dictionary** para exportar el diccionario de tokens a cada plataforma.
- Los procesos que consumen esta skill son el diseño de sistema, el diseño del
  sistema de color de la librería de componentes y la auditoría de accesibilidad.

```javascript
const result = await skill.execute({
  baseColors: ['#1a73e8', '#34a853', '#ea4335'],
  schemeType: 'complementary',
  contrastLevel: 'AA',
  includeDarkMode: true,
  outputFormat: 'tokens'
});
```

## Errores típicos

- Aprobar la paleta mirándola en vez de leer la matriz de contraste.
- Elegir AAA para todo y quedarse sin margen para jerarquía visual.
- Reutilizar el mismo valor hexadecimal en modo oscuro sin recalcular.
- Inventar colores fuera de los base y de sus escalas generadas.
- Exportar tokens con nombres por apariencia (`-azul-claro`) en vez de por rol.
- Olvidar los pares de estado: deshabilitado, error, foco y visitado.
- Usar un complementario saturado como fondo de grandes superficies.
- Cambiar el color de marca para salvar un contraste que se arreglaba en el texto.

## Checklist antes de entregar

1. ¿Los colores base están en hexadecimal y son los de la marca?
2. ¿El nivel de contraste declarado coincide con el que exige el proyecto?
3. ¿Están verificados todos los pares que se usan de verdad, no solo algunos?
4. ¿El esquema elegido tiene un uso asignado para cada color?
5. ¿La variante de modo oscuro se revisó con su propia matriz de contraste?
6. ¿Las escalas tienen pasos suficientes para fondos, bordes y estados?
7. ¿Los nombres de los tokens describen el rol y no el aspecto?
8. ¿El formato de exportación es el que espera el proyecto?
9. ¿Queda registrado el informe de accesibilidad junto a la paleta?
10. ¿Se citaron las alternativas propuestas para los pares que fallaban?

## Continuar el trabajo

- `accesibilidad-a11y` para auditar la interfaz completa, no solo el color.
- `sistemas-de-diseno` para integrar la paleta como tokens del sistema.
- `diseno-ui` para aplicar la paleta a componentes y jerarquía visual.
- `tailwindcss-estandares` si los tokens deben convertirse en tema de Tailwind.
- `css-estandares` para las variables CSS y sus valores de reserva.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `accessible-color-palette-generator-3` del repositorio
**a5c-ai/babysitter** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/a5c-ai/babysitter/HEAD/library/specializations/ux-ui-design/skills/color-palette-generator/SKILL.md
