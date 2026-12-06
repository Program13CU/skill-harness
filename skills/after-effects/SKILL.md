---
name: after-effects
description: "Automatiza Adobe After Effects y eleva la calidad de motion graphics: composiciones bien estructuradas, expressions utiles, render por linea de comandos con aerender y scripts .jsx de tareas repetitivas. Usala al montar plantillas, al necesitar renders automatizados o al revisar un diseno de movimiento."
category: diseno
tags: ["after effects", "motion graphics", "extendscript", "aerender", "expressions", "plantillas"]
---

# After Effects y motion graphics

## Cuando usar
- Hay que producir o automatizar piezas de motion graphics.
- Hace falta renderizar sin abrir la interfaz (lotes, plantillas por datos).
- Hay que revisar ritmo, jerarquia y timing de una animacion.
- Se quiere convertir una composicion en plantilla reutilizable.

## Estructura de una composicion sana
- **Un proyecto, una convencion de nombres**: `CMP_`, `PRC_`, `FX_`, `TXT_`, `AUD_`.
- **Precomps por funcion**, no por capricho: intro, loop, outro.
- **Nulls para control** (camara, escalado global) y expressions apuntando a ellos.
- **Marcadores de tiempo** en los puntos clave: el editor de audio y el disenador se
  entienden con marcadores, no con mensajes.
- **Duracion y fps cerrados antes de animar** (1080x1920 30 fps, 1920x1080 25/30/60).
  Cambiarlos despues destroza los keyframes.

## Timing y diseno de movimiento
- **Anticipacion → accion → asentamiento**. Sin asentamiento, todo parece cortado.
- Curvas: `Easy Ease` por defecto; `Ease Out` para entradas, `Ease In` para salidas.
  Rebotes con `overshoot` de 5-10 %.
- Duraciones de referencia: micro 150-250 ms, transicion 300-500 ms, enfasis 600-900 ms.
- **Nunca animes todo a la vez**: escalona 60-120 ms entre elementos.
- Tipografia en movimiento: entra por linea completa, no letra a letra, salvo que sea el
  concepto de la pieza.
- Deja **aire** (margen seguro del 10 %) para recortes en redes.

## Expressions utiles
```javascript
// loop de keyframes
loopOut("cycle");

// contador 0..100 controlado por un slider de un null
Math.round(effect("Slider Control")("Slider"));

// wiggle suave de camara
wiggle(1.5, 8);

// seguir el nombre de una capa (texto dinamico)
thisComp.layer("CTRL").effect("TXT")("Text");

// pulso infinito
100 + Math.sin(time * 3) * 4;
```
- Renombra el slider/checkbox con un nombre legible: las expressions con `effect(1)` son
  imposibles de mantener.
- Activa `Expressions Engine: JavaScript` para sintaxis moderna.

## Render por linea de comandos
```
"<ruta-de-After-Effects>\Support Files\aerender.exe" ^
  -project "<carpeta-de-trabajo>\pieza.aep" -comp "CMP_Final" ^
  -output "<carpeta-de-salida>\pieza_[####].png" -RSto 0 -RE 120
```
- Localiza `aerender.exe` antes de usarlo: suele estar en
  `...\Adobe\Adobe After Effects <año>\Support Files\`, pero la carpeta cambia con la version y
  con el idioma del sistema. Si no aparece, **pregunta al usuario** donde tiene After Effects.
- `-RSto/-RE` acota el rango de frames; `-s` y `-e` para un solo frame.
- Para video directo: `-output "pieza.mov" -OMsettings` o exporta PNG y compón con ffmpeg.
- `-continueOnMissingFootage` evita que un asset perdido detenga el lote.
- Automatiza varios comps con un `.bat` que recorra nombres.

## Scripts .jsx
```javascript
app.beginUndoGroup("Preparar plantillas");
for (var i = 1; i <= app.project.numItems; i++) {
  var it = app.project.item(i);
  if (it instanceof CompItem && it.name.indexOf("CMP_") === 0) {
    it.motionBlur = true;
    it.workAreaDuration = it.duration;
  }
}
app.endUndoGroup();
```
- Ejecuta con `File > Scripts > Run Script File` o `-r script.jsx` en aerender.
- Cambiar el texto de una capa: `comp.layer("TXT_Titulo").property("Source Text").setValue("Hola")`.

## Plantillas para datos (CSV/JSON)
1. Nombra las capas de texto con el nombre exacto del campo.
2. Script que lea CSV → asigna `Source Text` → renderiza → siguiente fila.
3. Guarda el `.aep` sin footage pesado; enlaza por rutas relativas.

## Errores tipicos
- Keyframes con interpolacion espacial cuando solo se quiere temporal (trayectorias raras).
- Comps a 60 fps para una pieza que se publica a 30: el doble de render para nada.
- Expresiones que dependen de un layer renombrado: se rompen en silencio.
- Renderizar con la GUI abierta y `aerender` a la vez: bloqueos de cache.
- Entregar ProRes a redes sociales: se recomprime mal; usa H.264 de alta calidad.

## Referencias
- aerender: https://helpx.adobe.com/after-effects/using/command-line.html
- Expressions: https://helpx.adobe.com/after-effects/using/expression-basics.html
- Curvas y principios: https://helpx.adobe.com/after-effects/using/keyboard-shortcuts-reference.html