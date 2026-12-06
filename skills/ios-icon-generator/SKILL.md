---
name: ios-icon-generator
description: "Genera iconos para apps iOS y macOS como imagesets PNG listos para el catálogo de assets de Xcode, desde SF Symbols nativos de Apple o desde la API de Iconify con más de 275.000 iconos de 200 colecciones. Úsala cuando haya que 'crear iconos para iOS', 'añadir un icono al asset catalog', 'buscar un icono de estilo concreto' o 'sustituir iconos de relleno' en un proyecto Xcode."
category: desarrollo-movil
tags: ["ios", "iconos", "xcode", "sf-symbols", "iconify", "assets", "interfaz"]
---

# Iconos para iOS dentro del catálogo de Xcode

Dos fuentes, un mismo resultado: un imageset con PNG de 1x, 2x y 3x y su `Contents.json`, que Xcode reconoce sin conversiones manuales.

## Cuándo usar
- Crear iconos para un proyecto Xcode de iOS o macOS.
- Buscar el icono adecuado entre colecciones de código abierto.
- Generar un imageset con sus tres densidades para el asset catalog.
- Sustituir iconos provisionales por assets de calidad.
- Igualar el estilo de los iconos que ya existen en el proyecto.

Si el encargo es la app completa, empieza por `ios-developer-pro`; si es la dirección visual del producto, por `diseno-ui`.

## Dos fuentes, un mismo formato

| Fuente | Iconos | Requiere | Conviene cuando |
|---|---|---|---|
| API de Iconify | Más de 275.000, de más de 200 colecciones | Internet | Hace falta variedad, un estilo concreto o iconos de código abierto |
| SF Symbols | Más de 5.000 símbolos de Apple | macOS | Se busca estilo nativo de Apple y uso sin conexión |

## Estructura de salida

```
<output-dir>/<asset-name>.imageset/
  Contents.json
  <asset-name>.png        # 1x (68 px por defecto)
  <asset-name>@2x.png     # 2x (136 px por defecto)
  <asset-name>@3x.png     # 3x (204 px por defecto)
```

## Flujo de trabajo

1. **Evaluar la necesidad.** Qué representa el icono, estilo preferido, color y tamaño. Si el proyecto ya tiene iconos, mide los existentes antes de generar nada:

```bash
sips -g pixelWidth -g pixelHeight path/to/existing@2x.png
```

2. **Buscar.** Con Iconify, busca primero y elige después:

```bash
# Buscar en todas las colecciones
$SKILL_DIR/scripts/iconify_gen.sh search "receipt"

# Buscar dentro de una coleccion concreta
$SKILL_DIR/scripts/iconify_gen.sh search "business card" --prefix mdi

# Listar colecciones disponibles
$SKILL_DIR/scripts/iconify_gen.sh collections
```

3. **Previsualizar** antes de generar:

```bash
$SKILL_DIR/scripts/iconify_gen.sh preview mdi:receipt-text-outline
```

4. **Generar.** Con Iconify:

```bash
# Generacion basica
$SKILL_DIR/scripts/iconify_gen.sh mdi:receipt-text-outline editTool_expenseReport

# Color y destino personalizados
$SKILL_DIR/scripts/iconify_gen.sh mdi:receipt-text-outline myIcon --color 007AFF --output ./Assets.xcassets/icons
```

Con SF Symbols:

```bash
swift $SKILL_DIR/scripts/generate_icons.swift doc.text.below.ecg editTool_expenseReport

swift $SKILL_DIR/scripts/generate_icons.swift person.crop.rectangle myIcon --color 007AFF --weight regular --output ./Assets.xcassets/icons
```

5. **Verificar e integrar.** Lee el PNG `@2x` generado para comprobarlo a ojo, copia el imageset si no se generó ya en su destino y compila el proyecto para confirmar que Xcode lo detecta:

```bash
cp -r /tmp/icons/<name>.imageset path/to/Assets.xcassets/<group>/
```

## Opciones de los scripts

| Opción | `iconify_gen.sh` | `generate_icons.swift` |
|---|---|---|
| `--size <pt>` | 68 por defecto | 68 por defecto |
| `--color <hex>` | 8E8E93 por defecto | 8E8E93 por defecto |
| `--weight <name>` | No aplica | thin por defecto |
| `--output <dir>` | /tmp/icons por defecto | /tmp/icons por defecto |

- `iconify_gen.sh` cubre búsqueda, listado de colecciones, previsualización y generación contra la API de Iconify.
- `generate_icons.swift` solo genera a partir de SF Symbols y necesita macOS.

## Símbolos SF frecuentes

| Uso | Nombre del símbolo |
|---|---|
| Documento | `doc.text`, `doc.fill` |
| Recibo | `doc.text.below.ecg`, `receipt` |
| Persona | `person.crop.rectangle`, `person.text.rectangle` |
| Cámara | `camera`, `camera.fill` |
| Escaneo | `doc.viewfinder`, `qrcode.viewfinder` |
| Ajustes | `gearshape`, `slider.horizontal.3` |

Explora el catálogo completo en la app SF Symbols antes de dar por bueno un nombre.

## Colecciones de Iconify más usadas

| Prefijo | Nombre | Volumen | Estilo |
|---|---|---|---|
| `mdi` | Material Design Icons | 7.400+ | Relleno y contorno |
| `ph` | Phosphor | 9.000+ | 6 grosores por icono |
| `solar` | Solar | 7.400+ | Bold, linear, outline |
| `tabler` | Tabler Icons | 6.000+ | Grosor de trazo uniforme |
| `lucide` | Lucide | 1.700+ | Limpio y minimalista |
| `ri` | Remix Icon | 3.100+ | Relleno y línea |
| `carbon` | Carbon | 2.400+ | Lenguaje de diseño de IBM |
| `heroicons` | HeroIcons | 1.200+ | Compañero de Tailwind CSS |

El catálogo navegable está en <https://icon-sets.iconify.design/>.

## Errores típicos
- Generar sin mirar antes el tamaño, el color y el grosor de los iconos existentes.
- Usar el color por defecto cuando el proyecto tiene una paleta definida.
- Producir iconos a un tamaño que no coincide con el resto del catálogo.
- Confirmar los assets generados sin abrir el PNG `@2x` para revisarlos.
- Elegir SF Symbols cuando se necesita un estilo que solo existe en Iconify, o al contrario.
- Copiar el imageset a mano cuando el script ya puede escribir en `./Assets.xcassets`.
- Olvidar compilar tras integrar y dar por hecho que Xcode lo detectó.
- Buscar por nombre aproximado y conformarse con el primer resultado sin previsualizar.

## Checklist antes de entregar
1. ¿El icono representa la acción o el concepto correcto?
2. ¿Se midieron los iconos existentes y coinciden tamaño, color y grosor?
3. ¿Se previsualizó antes de generar la versión definitiva?
4. ¿El imageset incluye 1x, 2x y 3x con su `Contents.json`?
5. ¿El color sale de la paleta del proyecto y no del valor por defecto?
6. ¿El imageset está dentro de `Assets.xcassets` en el grupo correcto?
7. ¿Se verificó visualmente el `@2x`?
8. ¿El proyecto compila y el asset aparece disponible en Xcode?
9. ¿Se documentó de qué colección y con qué nombre se obtuvo cada icono?
10. ¿Los iconos temporales que sustituían a estos se retiraron?

## Continuar el trabajo
- `ios-developer-pro`: para el resto del desarrollo nativo y la entrega en App Store.
- `iconos-e-imagenes`: cuando además hay que preparar el icono de app y otras imágenes.
- `brand-guidelines-identity`: para que los iconos respeten la identidad de marca.
- `figma-integracion`: si el diseño de origen vive en Figma.
- `accesibilidad-a11y`: para que los iconos funcionen con VoiceOver y Dynamic Type.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `ios-icon-generator-2` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/ios-icon-gen/SKILL.md
