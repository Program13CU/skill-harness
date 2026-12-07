# Guion multi-personaje

## Formato del guion

Una lista de viñetas; el orden de la lista es el orden del audio.

| Campo | Obligatorio | Qué es |
|---|---|---|
| `panel` | no | Identificador de la viñeta, p. ej. `p001_v03`. Sirve para casar audio e imagen |
| `texto` | sí | Lo que se dice. Vacío = silencio |
| `hablante` | no | Clave que se resuelve contra el mapa `perfiles` |
| `voz` | no | Voz integrada del motor para esta viñeta (tiene prioridad sobre `hablante`) |
| `pausa` | no | Silencio añadido al final, en segundos (por defecto 0,35) |
| `duracion` | solo si no hay texto | Segundos de silencio cuando la viñeta es atmósfera |
| `velocidad` | no | Ajuste fino por viñeta (0,85-1,15) |
| `nota` | no | Comentario para el montaje; viaja al JSON de salida |

```json
[
  {"panel": "p001_v01", "texto": "La ciudad amanece gris.", "hablante": "narrador", "pausa": 0.5},
  {"panel": "p001_v02", "texto": "¿Otra vez tú?", "hablante": "chico", "pausa": 0.4},
  {"panel": "p002_v01", "texto": "", "duracion": 1.4, "nota": "atmósfera"}
]
```

## Mapa de voces

```text
perfiles = {"narrador": "mi-voz", "chico": "voz-joven", "viejo": "voz-grave"}
```

- Un hablante sin perfil ni `voz` cae en la voz por defecto del motor y deja un
  aviso en la respuesta: no se rompe, pero se nota el cambio de timbre.
- Si un personaje solo aparece una vez, no merece un clon: usa una voz integrada
  del motor con el campo `voz` de esa viñeta.
- Regla de reparto: **el narrador puede ser tu voz clonada**; los personajes,
  voces de catálogo. Clonar cinco personajes distintos multiplica el trabajo y
  casi nunca mejora el resultado.

## Cómo se decide dónde va cada viñeta

1. El audio de cada viñeta empieza después del bloque anterior **más su pausa**.
2. La viñeta sin voz ocupa exactamente su `duracion`: es respiración, no hueco.
3. Una frase dura (revelación, muerte de un personaje) pide pausa de 0,6-1,0 s.
4. Nunca se acelera la síntesis para encajar en una duración objetivo: se recorta
   el texto. Una voz atropellada se nota más que una frase menos.

## Salida y encadenado

```text
voz/
  e000_intro.wav                    silencio inicial
  e001.wav … e00N.wav               una por viñeta, con su pausa ya incluida
  e00N_outro.wav                    silencio final
  narracion.wav                     unión de todo
  lista.txt                         lista para `ffmpeg -f concat`
  narracion_con_duraciones.json     guion + duración medida de cada bloque
  narracion.srt                     subtítulos del mismo texto y tiempos
```

El JSON conserva los campos que ya espera el flujo de webtoon:
`panel`, `texto`, `duracion`, `audio`, `audio_hablado`, `nota`. Añade
`hablante` y `motor` para poder auditar después con qué voz se hizo cada bloque.

Encadenado típico:

```bash
# 1) voz + duraciones
python scripts/voz.py historia --guion guion.json --out proyecto/voz --perfil narrador=mi-voz

# 2) subtítulos desde el mismo JSON (skill webtoon-a-video-narrado)
python skills/webtoon-a-video-narrado/scripts/narracion_a_srt.py \
  --narracion proyecto/voz/narracion_con_duraciones.json --out proyecto

# 3) unión final (si no se usó ya narracion.wav)
ffmpeg -f concat -safe 0 -i proyecto/voz/lista.txt -c copy proyecto/voz/narracion.wav
```

## Música y ambiente

- La música va **por debajo** con ducking de 6-10 dB mientras se habla, no al
  lado compitiendo.
- El silencio entre viñetas es el sitio natural para que suba el ambiente.
- No mezcles la música antes de tener la voz definitiva: si cambia una duración,
  el montaje musical se cae entero.

## Verificación antes de montar

1. ¿Cada personaje tiene **una** voz y siempre la misma?
2. ¿Las pausas están donde el relato las pide, no donde cayeron?
3. ¿El JSON de duraciones cuadra con la suma real de `narracion.wav`?
4. ¿Los subtítulos no se solapan ni bajan de 0,8 s por pantalla?
5. ¿Se ha escuchado la unión completa, seguida, sin cortes?
