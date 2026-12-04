---
name: lottie-pro
description: "Crea, valida y optimiza animaciones Lottie (JSON) para web, movil y escritorio: exportacion desde After Effects con Bodymovin, estructura del JSON, theming por color, control de reproduccion con lottie-web y rendimiento. Usala al necesitar una animacion vectorial ligera o al depurar un Lottie que no se ve o pesa demasiado."
category: diseno
tags: ["lottie", "bodymovin", "after effects", "animacion", "json", "web"]
---

# Lottie profesional

## Cuando usar
- Hay que crear una animacion vectorial ligera (icono animado, loader, onboarding, hero).
- Un `.json` de Lottie no se reproduce, se ve mal o pesa demasiado.
- Hay que recolorear o tematizar una animacion existente.
- Hay que integrarla en web, Android, iOS o Flutter.

## Que es y que no es
- Lottie = JSON con capas, formas, keyframes y expresiones precalculadas. No es video.
- **Soporta** formas vectoriales, mascaras simples, trim paths, mattes, gradientes.
- **No soporta** (o degrada): efectos de AE complejos, capas 3D, expresiones no
  exportables, blurs pesados, trackers, plugins de terceros.

## Flujo de produccion
1. **Disena en AE con formas** (shape layers), no con imagenes raster. Un Lottie con PNG
   dentro pierde el sentido.
2. **Composicion pequena**: 500x500 o 1000x1000 como maximo; 24-30 fps.
3. **Exporta con Bodymovin** (`bodymovin.json`), activando `Glyphs` solo si hay texto.
4. **Valida** en https://lottiefiles.com/preview y en lottie-web local.
5. **Optimiza** con `lottie_optimizer` o el propio exportador: elimina capas ocultas y
   keyframes redundantes.

## Estructura del JSON (lo que hay que saber leer)
```
v       version del formato
fr      fps
ip/op   frame inicial y final
w/h     tamano de la composicion
layers  capas: shape (4), solid (1), image (2), precomp (0), null (3)
assets  imagenes embebidas (base64) o precomps
```
- Si `assets` trae PNG en base64, el peso se dispara: convierte a formas.
- `ip`/`op` mal puestos son la causa habitual de "se ve un frame y desaparece".

## Integracion web
```html
<div id="anim" style="width:240px;height:240px"></div>
<script src="https://unpkg.com/lottie-web@5/build/player/lottie.min.js"></script>
<script>
  const anim = lottie.loadAnimation({
    container: document.getElementById('anim'),
    renderer: 'svg',
    loop: true,
    autoplay: true,
    path: 'animacion.json'
  });
  anim.setSpeed(1);
</script>
```
- `renderer: 'svg'` para calidad; `'canvas'` si hay muchas instancias.
- Carga diferida: `intersectionObserver` + `anim.play()` solo cuando entra en pantalla.
- Respeta `prefers-reduced-motion` pausando en el primer frame.
- Android: `LottieAnimationView`; Flutter: paquete `lottie`.

## Tematizacion
- Mejor: exporta con colores por capa con nombre (`Fill 1`) y recolorea en runtime.
- `lottie.setColor` no existe; se recorre el JSON y se sustituyen los `c` (color) o se
  usan *color filters* (`LottieColorFilter` en movil).
- Alternativa robusta: genera dos JSON (claro/oscuro) y cambia la fuente.

## Rendimiento
- Objetivo: < 100 KB por animacion, < 60 capas.
- Evita mattes anidados y `trim path` sobre muchos paths a la vez.
- No animes propiedades no soportadas por el renderer: rompe en movil.
- Un Lottie parado sigue consumiendo si `autoplay` con `loop`; pausa al salir de vista.

## Errores tipicos
- Exportar una composicion de 4096 px "para que se vea nitido": pesa y no escala mejor.
- Texto sin convertir a formas: cambia la tipografia en el cliente final.
- Expresiones con `Math.random()`: el export las congela.
- Usar Lottie para algo que un SVG animado con CSS resuelve en 2 KB.

## Referencias
- Lottie spec: https://lottie.github.io/
- lottie-web: https://github.com/airbnb/lottie-web
- Preview y assets: https://lottiefiles.com/