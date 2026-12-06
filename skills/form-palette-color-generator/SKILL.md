---
name: form-palette-color-generator
description: "Genera paletas de color completas para un tipo de producto, con tokens compatibles con shadcn en claro y oscuro y contraste WCAG verificado. Úsala cuando pidan 'una paleta para una fintech', 'colores de marca para una app SaaS', 'colores para una app de salud' o 'elige la paleta de este producto'. Incluye la búsqueda de convenciones del sector, el formato de salida de tokens, las reglas de contraste y la entrega del informe."
category: diseno
tags: ["color", "paletas", "wcag", "accesibilidad", "tokens", "shadcn", "diseno-visual"]
---

# Paleta de color por tipo de producto

Una paleta no se elige por gusto: se deriva del tipo de producto, de las convenciones que el usuario ya espera y del contraste mínimo que exige la accesibilidad. Primero se identifica el dominio, después se eligen los tonos.

## Cuándo usar
- El producto necesita una paleta y el sector o el tipo de producto se conoce o se deduce del contexto.
- Hay que definir colores de marca para una categoría concreta (fintech, salud, SaaS, educación, comercio).
- Se pide revisar una paleta existente porque falla el contraste o mezcla significados.
- Hay que producir un conjunto de tokens listo para pegar en un proyecto con shadcn o Tailwind.

Si el encargo es construir el sistema de diseño completo (escala tipográfica, espaciado, componentes), usa `sistemas-de-diseno`. Para jerarquía visual y composición, `diseno-ui`. Para validar la interfaz contra criterios de accesibilidad más amplios, `accesibilidad-a11y`.

## Flujo de trabajo
1. **Identifica el tipo de producto** a partir de la petición o del contexto del proyecto. Si hay dos candidatos, elige el más específico y dilo.
2. **Busca el razonamiento de producto** del dominio: qué promete ese tipo de producto y qué tono espera el usuario.
3. **Busca las convenciones de color** de ese dominio antes de inventar tonos nuevos.

```bash
python3 -m form_agent.uiux search --domain product --query "fintech" --limit 3
python3 -m form_agent.uiux search --domain color --query "fintech" --limit 3
```

Esos dos comandos pertenecen al kit form-palette y esperan el dominio en `--domain` y el tipo de producto en `--query`. Si el kit no está instalado, resuelve las mismas dos búsquedas (razonamiento de producto y convenciones de color) con las fuentes que tengas a mano; no te salte el paso.

4. **Entrega un conjunto completo de tokens** con la forma de abajo, con valor en claro y en oscuro para cada token.

## Juego de tokens
| Token | Claro | Oscuro | WCAG |
|---|---|---|---|
| Primary | #hex | #hex | AA |
| On Primary | #hex | #hex | AA |
| Secondary | #hex | #hex | AA |
| On Secondary | #hex | #hex | AA |
| Accent | #hex | #hex | AA |
| On Accent | #hex | #hex | AA |
| Background | #hex | #hex | — |
| Foreground | #hex | #hex | AA |
| Card | #hex | #hex | — |
| Card Foreground | #hex | #hex | AA |
| Muted | #hex | #hex | — |
| Muted Foreground | #hex | #hex | AA |
| Border | #hex | #hex | — |
| Destructive | #hex | #hex | AA |
| On Destructive | #hex | #hex | AA |
| Ring | #hex | #hex | — |

Convención de nombres para shadcn: cada token `On X` se escribe como variable `--x-foreground` (por ejemplo `On Primary` → `--primary-foreground`), y los demás mantienen su nombre en minúsculas (`--primary`, `--background`, `--muted`, `--border`, `--destructive`, `--ring`).

Los tokens sin comprobación WCAG (Background, Card, Muted, Border, Ring) son superficies y trazos: el contraste se exige sobre el texto que va encima, no sobre ellos.

## Contraste y accesibilidad
- Mínimo obligatorio: **4,5:1** para texto normal y **3:1** para texto grande (24 px, o 18,66 px en negrita).
- Comprueba cada pareja texto/fondo declarada: Foreground sobre Background, Card Foreground sobre Card, Muted Foreground sobre Muted, On Primary sobre Primary, On Destructive sobre Destructive.
- El anillo de foco (`Ring`) debe verse sobre las superficies donde aparecen controles; si desaparece sobre Card, cambia el tono.
- No basta con que la paleta «se vea bien»: si una pareja no llega al umbral, ajusta luminosidad y vuelve a medir.

## Convenciones por sector
- Rojo para destructive, verde para éxito: son convenciones asentadas y no se reinventan por estética.
- Cada dominio tiene su propio rango esperado (banca, salud, educativo, consumo). Consúltalo en el paso 3 antes de fijar el tono primario.
- Si el sector espera sobriedad y propones un primario saturado, avísalo como decisión consciente y no como descuido.
- La marca manda sobre la convención solo cuando el color de marca ya existe y está aprobado.

## Anti-patrones
- Violar el contraste AA: 4,5:1 en texto normal, 3:1 en texto grande.
- Ignorar las convenciones del sector (rojo para destructive, verde para éxito).
- Entregar tokens solo en claro o solo en oscuro.
- Reutilizar el mismo tono para Primary y Destructive.
- Dejar el anillo de foco invisible sobre las superficies de tarjeta.

## Entrega e informe
- La salida de consola tiene un presupuesto de 40 líneas: cabecera de caja, veredicto en una línea, los 3 hallazgos principales y la ruta del informe.
- Si el análisis no cabe en ese presupuesto, se vuelca en el informe HTML y la consola queda como recibo.
- No se vuelca el análisis completo a la consola.

## Errores típicos
- Elegir tonos antes de mirar las convenciones del dominio.
- Dar por bueno un contraste sin calcularlo con los hex finales.
- Copiar la paleta de otro producto sin adaptar el tipo de producto ni el tono.
- Mezclar Primary y Destructive en la misma familia de rojos.
- Publicar solo la variante clara y dejar la oscura «para después».
- Usar un gris de texto que pasa sobre blanco pero no sobre la tarjeta.
- Fijar el anillo de foco con el color de marca aunque desaparezca sobre el fondo.
- Entregar hex sueltos sin el conjunto de tokens ni la comprobación WCAG por pareja.

## Checklist antes de entregar
1. ¿Está identificado el tipo de producto en una línea?
2. ¿Se consultaron las convenciones de color del sector?
3. ¿Aparecen los 16 tokens con valor en claro y en oscuro?
4. ¿Cada pareja texto/fondo declarada cumple 4,5:1 o 3:1 según el tamaño?
5. ¿Primary y Destructive son familias distintas?
6. ¿El anillo de foco se ve sobre fondo, tarjeta y superficies con controles?
7. ¿Los nombres de token son coherentes con la convención de shadcn?
8. ¿La salida de consola respeta el presupuesto de 40 líneas?
9. ¿Queda registrada la ruta del informe completo?
10. ¿Se anotó cualquier desviación consciente de la convención del sector?

## Continuar el trabajo
- `sistemas-de-diseno` para convertir la paleta en tokens, componentes y documentación.
- `accesibilidad-a11y` para auditar la interfaz completa, no solo el color.
- `diseno-ui` para aplicar jerarquía, espaciado y contraste en pantallas reales.
- `diseno-ux` cuando la decisión de color depende del flujo de uso.
- `desarrollo-frontend` para llevar los tokens al código del proyecto.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `form-palette-color-generator-1` del repositorio
**jeremylongshore/claude-code-plugins-plus-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/jeremylongshore/claude-code-plugins-plus-skills/HEAD/plugins/ai-agency/tonone/skills/form-palette/SKILL.md
