---
name: meme-maker
description: "Genera memes a partir de un registro curado de plantillas: busca por tema, sugiere el formato que mejor encaja con el chiste, renderiza SVG o PNG en local y publica en Imgflip. Actívala con 'hazme un meme', 'busca una plantilla de meme', 'sugiere un formato para este chiste' o 'renderiza este meme'. No incluye imágenes de plantillas: se descargan en el render y se cachean."
category: creatividad
tags: ["memes", "plantillas", "imagenes", "svg", "imgflip", "contenido", "redes"]
---

# Generador de memes con plantillas curadas

Crea borradores de memes con un registro de 20 plantillas. La skill no incluye
las imágenes: cada render descarga la plantilla de su origen y la cachea, así que
no se redistribuye material con copyright.

## Cuándo usar

- El usuario describe un chiste o una situación y quiere un meme, pero no sabe
  qué formato usar.
- Hay que buscar una plantilla concreta por nombre, alias, etiqueta o caso de uso.
- Se pide una imagen final (SVG o PNG) o una URL alojada en Imgflip.
- Se quiere investigar qué plantillas están de moda en Imgflip ahora mismo.

Si el encargo es una pieza de vídeo, un cartel o una tarjeta de redes con
tipografía cuidada, esto no es la herramienta: deriva a `creacion-de-video`,
`iconos-e-imagenes` o `redes-sociales`.

## Flujo de trabajo

1. **Entender el chiste** antes de tocar plantillas: qué se compara con qué, y
   cuál es el giro. Un meme falla cuando el texto explica lo que la imagen ya dice.
2. **Sugerir formato** con `suggest`. Es el paso previo obligatorio cuando el
   usuario describe una situación pero no nombra una plantilla.
3. **Confirmar la plantilla** con el usuario si hay dos candidatas parecidas.
4. **Renderizar** con `render`, pasando un `--text` por cada campo de texto de la
   plantilla, en orden.
5. **Revisar el resultado**: que el texto quepa en las cajas de colocación y que
   las mayúsculas/minúsculas encajen con el formato.

## Comandos

La ruta `{baseDir}` es el directorio de la skill.

```bash
{baseDir}/scripts/meme.mjs list [--json]
{baseDir}/scripts/meme.mjs search "bad choice" [--json]
{baseDir}/scripts/meme.mjs suggest "slow python image scripts" [--limit N] [--json]
{baseDir}/scripts/meme.mjs render drake --text "before" --text "after" --out /tmp/meme.svg
{baseDir}/scripts/meme.mjs refresh [--limit N] [--json]
```

| Comando | Qué hace |
|---|---|
| `list` | Lista las plantillas curadas del registro integrado. |
| `search <query>` | Busca en nombres, alias, etiquetas y casos de uso. |
| `suggest <topic>` | Ordena las plantillas por encaje con el tema. |
| `render <template>` | Genera el meme; acepta varios `--text`, `--out` y `--service`. |
| `refresh` | Trae las plantillas más usadas de Imgflip para investigar. |

`refresh` es solo para investigación: **no sobrescribe** el registro curado de
forma automática.

## Modos de render

- `local` (por defecto): descarga la imagen de la plantilla desde su URL de
  origen con un user agent de navegador, la cachea en el directorio de caché del
  usuario, la incrusta en un SVG y escribe SVG.
- Si `--out` termina en `.png`, el SVG se renderiza con un navegador headless
  aislado mediante el soporte de Playwright. El PNG requiere Chromium de
  Playwright o un Google Chrome instalado; el SVG no necesita navegador.
- `imgflip`: llama a `caption_image` de Imgflip y devuelve la URL alojada.
  Necesita `IMGFLIP_USER` e `IMGFLIP_PASS`, o bien `--username` y `--password`.

```bash
# PNG local (requiere navegador)
{baseDir}/scripts/meme.mjs render drake --text "Maybe API" --text "Local render" --out /tmp/meme.png
# Alojado en Imgflip
{baseDir}/scripts/meme.mjs render drake --service imgflip --text "before" --text "after"
```

## Registro de plantillas

`{baseDir}/references/templates.json` contiene las 20 plantillas curadas. Cada
entrada trae:

- metadatos de Imgflip (identificador y campos de texto),
- enlace a Know Your Meme,
- alias y etiquetas,
- campos de texto y las cajas locales de colocación de cada texto.

Cuando el usuario describe un chiste sin nombrar formato, empieza por `suggest`
y no por `search`: `search` exige saber qué palabra buscar.

## Higiene y credenciales

- No empaquetar ficheros de imagen de plantillas dentro de la skill.
- No usar credenciales de Imgflip compartidas ni escritas en el código.
- Mantener las consultas a Know Your Meme fuera de la ruta crítica del render:
  sus enlaces sirven para explicar el origen, no para generar.
- Si el PNG falla porque no hay navegador, repetir con `--out meme.svg` (o
  cualquier otra ruta `.svg`). No instalar paquetes npm dentro del directorio de
  la skill ni del árbol de OpenClaw para habilitar el PNG.

## Errores típicos

- Buscar por nombre cuando el usuario solo describió una situación: usa `suggest`.
- Pasar menos textos que campos tiene la plantilla y dejar huecos sin querer.
- Escribir párrafos largos: cada campo admite una frase corta, casi telegráfica.
- Confundir el orden de los `--text`; cambia el chiste por completo.
- Prometer PNG sin comprobar que hay Chromium o Chrome disponible.
- Dejar que `refresh` pise el registro curado.
- Publicar en Imgflip con credenciales del usuario sin pedirlas explícitamente.
- Versionar las imágenes descargadas de las plantillas dentro del repositorio.

## Checklist antes de entregar

1. ¿La plantilla elegida encaja con la estructura del chiste (comparación, expectativa, reacción)?
2. ¿Se usó `suggest` cuando el usuario no nombró un formato?
3. ¿El número de `--text` coincide con los campos de la plantilla?
4. ¿Cada texto cabe en su caja de colocación sin recortarse?
5. ¿Se revisó el fichero generado, no solo el comando?
6. Si es PNG, ¿se confirmó que el navegador estaba disponible?
7. Si es Imgflip, ¿las credenciales vinieron del usuario o del entorno?
8. ¿Se evitó empaquetar o versionar imágenes de plantillas?
9. ¿La salida está en una ruta que el usuario puede abrir?
10. ¿Se explicó, si hace falta, de dónde sale la plantilla (enlace a Know Your Meme)?

## Continuar el trabajo

- `redes-sociales` para adaptar la pieza al formato y al tono de cada plataforma.
- `iconos-e-imagenes` cuando hace falta un recurso gráfico original y no una plantilla.
- `creacion-de-video` si el resultado debe ser vídeo en lugar de una imagen fija.
- `guiones-reels` para escribir el texto que acompaña a la pieza.
- `historias-creativas` cuando el chiste necesita un desarrollo narrativo previo.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `meme-maker-1` del repositorio
**openclaw/openclaw** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/openclaw/openclaw/HEAD/skills/meme-maker/SKILL.md
