---
name: novel-characters-design-sheets
description: "Extrae de una novela o un relato la ficha de cada personaje: retrato, prompt de imagen, prompt de voz y las instrucciones de maquetación de una hoja de diseño con medio busto a la izquierda y tres vistas de cuerpo entero a la derecha, más tira de detalles. Entrega JSON, Markdown y un informe HTML navegable, sin generar ninguna imagen. Actívala con 'saca los personajes de esta novela', 'ficha de personaje', 'personajes de mi libro', 'hoja de diseño de personaje' o 'character sheet from a novel'."
category: creatividad
tags: ["personajes", "novela", "fichas", "prompts", "retratos", "voz", "narrativa", "json"]
---

# Fichas de personaje a partir de una novela

Toma una novela o un relato y devuelve, por cada personaje, un retrato, un prompt de imagen, un prompt de voz y las instrucciones de maquetación de su hoja de diseño. **Esta skill no dibuja nada**: entrega prompts. Elegir modelo, estilo y proporción de imagen es de la etapa siguiente, y no se decide aquí.

Todo el trabajo lo hace `{baseDir}/scripts/novel-characters.mjs`, un script de Node sin dependencias (Node >= 18, solo biblioteca estándar). Se comporta igual en Claude Code y en codex: no toca ningún binario del sistema.

## Cuándo usar
- Hay que extraer el reparto de una novela o un cuento: quién aparece, con qué rasgos y con qué voz.
- Hacen falta prompts de retrato y de voz listos para pasar a un generador.
- Se quiere una hoja de diseño por personaje: medio busto, tres vistas de cuerpo entero y tira de detalles.
- Ya existe un `outline.json` de la fase de estructura y toca desarrollar los personajes que ese documento dejó fijados.
- Se busca un informe navegable en un idioma concreto, no una lista de texto plano.

Si el encargo es escribir, estructurar o revisar la novela, esto no encaja: aquí solo se extraen y describen personajes.

## Qué produce

| Salida | Contenido |
|---|---|
| `<libro>-cast.json` | Fichas completas, consumibles por otras etapas |
| `<libro>-cast.md` | El mismo contenido en Markdown |
| `report.html` | Informe navegable, se abre con doble clic |
| `images/<slug>-sheet.png` | **No lo escribe esta skill**; si la etapa de imagen deja aquí las hojas, `render` las incrusta |

Cada ficha reúne el retrato, `image.sheet` (la orden de maquetación de la hoja), el prompt de imagen y el prompt de voz.

## Paso 0: idioma del informe
El usuario puede pedirlo de cualquier forma: «en inglés», `--lang en`, «en japonés». **Si no dice nada, el idioma es chino (`zh`).** Ese código viaja por toda la tubería: decide el idioma de los campos legibles al generar las fichas y hay que repetirlo en `validate` y en `render`.

Los textos de interfaz se resuelven así:

- `zh`, `en` y `ja` vienen incorporados, no hay que hacer nada.
- **Cualquier otro idioma** exige traducir una plantilla: `node {baseDir}/scripts/novel-characters.mjs ui-template <lang>` imprime un esqueleto en inglés. Traduce cada valor al idioma pedido, mete el bloque completo en el campo `ui` de la raíz de `cast.json` y el render lo fusionará con la tabla incorporada. **Sin ese bloque, `validate` falla**: el objetivo es evitar informes a medias, con el contenido en un idioma y las etiquetas en otro.

## Paso 1: entrada y directorio de trabajo
- Con una ruta de archivo, se usa tal cual. Si el texto viene pegado en el chat, **guárdalo antes en un `.txt` temporal**: la validación de citas literales necesita el original contra el que comparar.
- Directorio de salida: el que indique el usuario o, por defecto, el mismo del libro.

Si existe un `outline.json` (salida de la fase de esquema), pásalo por `seed` en vez de empezar de cero: `node {baseDir}/scripts/novel-characters.mjs seed <outline.json> > <workdir>/seed.json`.

| Campo del outline | Qué pasa con él |
|---|---|
| `id` | Se conserva como código de personaje; las etapas de guion y storyboard lo usan para referenciarlo |
| `name` | El reparto es el del outline; **no se vuelve a decidir quién entra** |
| `tier` | Se traduce a `importance`: `lead` → `protagonist`, `support` → `supporting`, `functional` → `minor` |
| `arc` | Cae directo en `persona.arc` |
| `role` / `from` | Van a `seedNote`: el papel (protagonista, antagonista) y de quién del original se fusionó, para saber qué líneas hay que seguir al leer el texto |

Quedan vacíos `aliases` (solo se descubren leyendo el original), `oneLiner`, el resto de `persona`, `image` y `voice`. El seed es un esqueleto, no un producto: si se valida tal cual, faltarán campos, y eso es lo esperado.

Dos reglas de convivencia con el outline:

- **No se revierte el escalafón que fijó el outline.** Quién importa se decide al adaptar; esta capa solo profundiza en quien ya está decidido. Si el escalafón está mal, se corrige en el outline.
- **Dentro del grupo protagonista sí se puede matizar.** El `lead` del outline agrupa protagonistas y antagonista principal y equivale a dos niveles, `protagonist` y `major`; el seed los marca todos como `protagonist`. Usa `seedNote` para bajar a `major` los que no son protagonistas; eso no es revertir el escalafón.

Sin `outline.json` la skill funciona igual: se salta el seed y arma el reparto leyendo el original.

## Barrido por bloques y fusión

```bash
node {baseDir}/scripts/novel-characters.mjs chunk <libro.txt> <workdir>
```

Imprime `{"chunks": N, ...}`. Con **N == 1** se salta el barrido paralelo: lee el original en la sesión actual y escribe tú mismo `<workdir>/roster-00.json`. Con **N > 1**, un subagente por bloque, **todas las llamadas en el mismo mensaje** para que haya concurrencia real (Task en Claude Code, subagent en codex). Si el entorno no admite subagentes, se lee bloque a bloque en serie: el resultado es el mismo, solo cambia el tiempo. Cada subagente lee `{baseDir}/references/roster-pass.md`, procesa `<workdir>/chunk-NN.txt`, escribe `<workdir>/roster-NN.json` y responde solo «done NN». Si el comando marca `truncated: true`, avisa al usuario de que la cola del texto no se barrió.

```bash
node {baseDir}/scripts/novel-characters.mjs merge <workdir> | tee <workdir>/merged.json
```

La fusión converge por nombre y alias exactos, acumula notas, deduplica citas y ordena por número de bloques en que aparece cada personaje: cuanto más aparece, más peso tiene. `merged.json` no es un archivo de cortesía, porque `assemble` lo lee para ordenar a los personajes del mismo nivel.

La salida es `{ "characters": [...], "mergeCandidates": [...] }`. **`mergeCandidates` se revisa uno a uno**: la coincidencia exacta solo resuelve los casos en que dos bloques escribieron el mismo apelativo, y lo que queda es juicio semántico. Los candidatos salen de relaciones de inclusión entre nombres (un apodo contenido en el nombre completo): es una señal fuerte, no una sentencia; un padre y un hijo con el mismo apellido no se fusionan. También hay que unir los que detectes por tu cuenta y no entren en la lista.

Para aplicar fusiones, escribe un `merges.json` y relanza la fusión con él:

```bash
{ "merges": [{ "keep": "Marta Ruiz", "absorb": ["Marta", "Ruiz"] }] }   # merges.json
node {baseDir}/scripts/novel-characters.mjs merge <workdir> --apply merges.json | tee <workdir>/merged.json
```

`keep` y `absorb` aceptan el nombre o cualquier alias; si no encuentra a alguien, falla. La salida vuelve a traer `mergeCandidates`, así que confirma que los que quedan son personas distintas antes de seguir. Sin fusiones pendientes se avanza igual, pero `merged.json` se conserva.

## Segunda pasada: la ficha de cada personaje
Se toman los primeros N personajes, **30 por defecto** salvo que el usuario diga otra cosa. De los que sobran se informa al final («se identificaron X personajes más sin retrato»).

Una ficha por personaje, en paralelo si el entorno lo permite. Cada tarea recibe:

- `{baseDir}/references/profile-pass.md` y `{baseDir}/references/schema.md`, que hay que leer y seguir.
- El idioma `lang` del paso 0.
- El `name`, `aliases`, `notes` y `quotes` ya fusionados del personaje.
- **Los nombres de los demás personajes del lote**, para no repetir rasgos físicos ni timbres de voz.

Antes de entregar la ficha, `profile-pass.md` obliga a un autorrepaso de identidad y apariencia: retrato, prompt de imagen, traducción local y cuerpo de la hoja de diseño no pueden describir a personas distintas. El outline decide el reparto, pero la apariencia sale de lo observado en el original: no vale quedarse con el outline y saltarse el barrido del texto.

Cada ficha se escribe en `<workdir>/card-<slug>.json`. El proceso se puede reanudar: si una ficha ya existe, no se repite.

Además hay que escribir un resumen del relato en el idioma `lang`, de 3 a 5 frases, con el marco temporal y espacial, la situación central y el motivo por el que esos personajes coinciden. En un cuento se redacta desde el original; en una novela, desde las notas del barrido. Sin destripar el final y sin tono de recomendación editorial. Va a `<workdir>/summary.txt`, y si el idioma no es de los incorporados, el bloque `ui` traducido se guarda en `<workdir>/ui.json`.

Después se compone `cast.json`, **con `assemble` y nunca a mano** (a mano se pierden campos y se escriben mal las claves de la raíz):

```bash
node {baseDir}/scripts/novel-characters.mjs assemble <workdir> \
  --source <titulo> --lang <lang> \
  --out <salida>/<titulo>-cast.json
```

Las fichas rotas se listan una a una: se repite solo el personaje afectado. El orden dentro de cada nivel sale del `merged.json` de la fusión y es el que numera la columna «por peso en la historia» del informe; si aparece el aviso de que se va a ordenar por nombre de archivo, ese archivo se perdió y hay que regenerarlo.

## Validación y renderizado

```bash
node {baseDir}/scripts/novel-characters.mjs validate <cast.json> <libro.txt> --lang <lang>
```

No es opcional. Comprueba la estructura, el enumerado `importance`, que **las citas sean literales**, que **los prompts de imagen no contengan nombres propios**, el reparto de idiomas (los campos legibles siguen a `lang`; los prompts de imagen y de voz van **siempre en inglés**) y que un idioma no incorporado traiga su bloque `ui`. Se corrige lo que marque y se repite hasta pasar: son los cuatro fallos que estos modelos cometen de verdad.

```bash
cd <salida>
node {baseDir}/scripts/novel-characters.mjs render <cast.json> --md   > <titulo>-cast.md
node {baseDir}/scripts/novel-characters.mjs render <cast.json> --html > report.html
```

El idioma se toma de `cast.json`, y `--lang <code>` lo sobrescribe puntualmente. `render` busca las hojas en `images/<slug>-sheet.png`, junto al `cast.json`; si están en otro sitio, `--images <dir>` las localiza. Esta skill no crea esos archivos: cuando la etapa de imagen termine, basta repetir el render para incrustarlas. El estilo de `report.html` está descrito en `{baseDir}/references/report-style.md`; si hay que tocarlo, se lee primero.

## Límites y reglas
- Tope de 24 bloques por pasada (unos 930 000 caracteres netos). Al superarlo se informa `truncated`; nunca se recorta en silencio.
- Campos legibles en el idioma pedido; prompts de imagen y voz **siempre en inglés**, que es lo que mejor tragan esos motores.
- `image.sheet` es una orden para la etapa siguiente. Las partes que más se rompen al maquetar (dos caras distintas en la misma hoja, personaje aplastado para meter detalles) se sujetan con frases fijas en el prompt, descritas en `{baseDir}/references/sheet.md`.
- Una interfaz editable en vivo es otro producto, no esta skill.
- Autocomprobación del script, 329 aserciones que no llaman a ningún modelo: `node {baseDir}/scripts/selftest.mjs`. Cubre bloques, fusión, composición, idiomas, validación y render; se ejecuta tras tocar el script.
- La muestra incluida es un cuento corto de 4 personajes (un buhonero al que solo nombran por el apodo y un barquero al que todos llaman «viejo»), pensado justo para probar la fusión de alias. Su salida sirve de referencia de calidad y como fixture de la validación.

## Errores típicos
- Saltarse el paso del idioma y entregar el informe con etiquetas en otro idioma.
- Olvidar el bloque `ui` con un idioma no incorporado y chocar con `validate`.
- Pegar el texto en el chat sin guardarlo en un `.txt`: la validación de citas literales se queda sin original.
- Volver a decidir el reparto cuando ya existe un `outline.json` válido.
- Revertir el escalafón del outline en vez de corregirlo donde corresponde.
- Dar por buenas las `mergeCandidates` sin revisarlas y fusionar a un padre con su hijo.
- Escribir `cast.json` a mano en lugar de usar `assemble`, o fusionar sin conservar el `merged.json` que ordena el informe.
- Colar nombres propios en los prompts de imagen y no pasar la validación.
- Dejar los prompts de imagen o de voz en el idioma del informe en vez de en inglés.
- Reportar «imágenes generadas» cuando esta skill solo produce prompts.
- Continuar tras un `truncated` sin avisar de que falta la cola del libro.

## Checklist antes de entregar
1. ¿Está fijado el `lang` y viaja igual en `assemble`, `validate` y `render`?
2. ¿Hay bloque `ui` si el idioma no es `zh`, `en` ni `ja`?
3. ¿El texto original está en un archivo, con ruta, para comparar citas?
4. ¿Se usó `seed` cuando existía `outline.json`?
5. ¿Se respetó el escalafón del outline y solo se matizó dentro del grupo protagonista?
6. ¿Se revisaron una a una las `mergeCandidates`, se aplicaron las fusiones con `--apply` y se conserva `merged.json`?
7. ¿Cada ficha salió de `profile-pass.md` y `schema.md`, con idioma y nombres del lote?
8. ¿Se escribió `summary.txt` sin destripar el final?
9. ¿Pasó `validate` sin errores, incluidas citas literales y prompts sin nombres?
10. ¿Se generaron el Markdown y el `report.html` con `render`?
11. ¿El informe final dice cuántos personajes hay, dónde está y si el texto venía truncado?

## Continuar el trabajo
- `historias-creativas`: para el desarrollo narrativo que da origen a los personajes.
- `escritura-por-beats`: si el relato se estructura por escenas antes de volver a las fichas.
- `comic-manga-creacion`: cuando las hojas de diseño alimentan un cómic o un manga.
- `voz-narrada-local`: para llevar los prompts de voz a una narración real.
- `guiones-video`: si los personajes acaban en un guion audiovisual.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `novel-characters-design-sheets` del repositorio
**eternityspring/shuohao-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/eternityspring/shuohao-skills/HEAD/skills/novel-characters/SKILL.md
