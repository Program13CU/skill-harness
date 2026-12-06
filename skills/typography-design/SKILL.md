---
name: typography-design
description: "Diseña la tipografía de una interfaz: escala por tamaño óptico, interletrado, medida de línea, cifras tabulares, funciones OpenType y emparejamiento de fuentes. Úsala cuando pidan 'elige las tipografías', 'construye una escala tipográfica', 'el texto se ve raro', 'los números no se alinean' o 'ajusta el interletrado'. Incluye valores de partida por escala, reglas de medida de línea y criterios de selección de familia."
category: diseno
tags: ["tipografia", "escala", "interletrado", "opentype", "fuentes", "legibilidad", "interfaz"]
---

# Tipografía para interfaces

La tipografía no es una lista de fuentes: es el diseño de la lectura. Se decide por escala, medida de línea y detalle tipográfico, no por gusto personal.

## Cuándo usar
- Hay que elegir fuentes para un producto o una marca.
- Hay que construir una escala tipográfica con jerarquía de titulares y cuerpo.
- El texto «se ve raro»: interletrado comprimido, líneas demasiado largas, cifras desalineadas.
- Hay que revisar la legibilidad de etiquetas, tablas o paneles con muchos números.

Si el problema es el sistema visual completo (color, espaciado, componentes), usa `sistemas-de-diseno`. Para composición y jerarquía en pantalla, `diseno-ui`. Para el marco de accesibilidad, `accesibilidad-a11y`. Para llevar la escala al código, `css-estandares` o `desarrollo-frontend`.

## Tamaño óptico: la escala
El mismo interletrado no sirve a todas las medidas. A escala de display la letra soporta tracking negativo y mucho peso; a tamaño de cuerpo ese mismo tracking comprime el texto y lo vuelve ilegible; a tamaño de etiqueta hace falta abrir el tracking con decisión, porque el texto pequeño apretado es texto invisible.

**Principio**: aprieta según crece el tamaño, abre según decrece. Ajusta por tipo de letra: una grotesca condensada se aprieta antes que una humanista.

| Escala | Rango | Interletrado | Peso | Interlínea |
|---|---|---|---|---|
| Display | 48 px o más | Apretado (negativo) | Pesado | Comprimida |
| Titular | 24-40 px | Ligeramente apretado | Medio-pesado | Ajustada |
| Subtítulo | 18-22 px | Neutro | Medio | Estándar |
| Cuerpo | 14-16 px | Neutro a abierto | Regular | Holgada |
| Etiqueta | 11-13 px | Abierto (positivo) | Regular | Estándar |

Los valores concretos dependen de la tipografía. La dirección de la columna de interletrado es lo invariante; los números son el punto de partida, no la meta. Ajusta, mira el resultado y corrige.

## Medida de línea
- Las líneas largas obligan a barrer con la vista; las muy cortas rompen el ritmo con saltos constantes.
- Medida óptima de cuerpo: **50-75 caracteres** (aproximadamente 45ch-70ch).
- Por encima de 80ch la comprensión cae: no es una sugerencia blanda.
- Regla práctica: limita los contenedores de prosa con un ancho máximo en caracteres; nunca dejes el cuerpo al 100 % en un diseño a todo lo ancho.

```css
.prose {
  max-width: 65ch;
}
```

## Cifras tabulares
En tablas, listas de precios, clasificaciones y cualquier interfaz donde los números se lean en vertical, activa cifras tabulares. Las cifras proporcionales tienen anchos distintos por dígito (el 1 es más estrecho que el 8) y las columnas no alinean.

```css
.data-numeric {
  font-variant-numeric: tabular-nums;
  font-feature-settings: "tnum";
}
```

La propiedad font-feature-settings queda como respaldo para navegadores o fuentes que no entiendan la primera.

## Funciones OpenType
Muchas fuentes traen funciones desactivadas por defecto:

| Función | Código | Cuándo usarla |
|---|---|---|
| Ligaduras | "liga", "calt" | Siempre: mejoran combinaciones de letras |
| Versalitas | "smcp" | Etiquetas legales, siglas, subtítulos integrados |
| Cifras de estilo antiguo | "onum" | Cuerpo de texto con prosa: molestan menos que las cifras de caja |
| Cifras tabulares | "tnum" | Cualquier columna numérica: precio, estadística, métrica |
| Fracciones | "frac" | Recetas, especificaciones, medidas |
| Ligaduras discrecionales | "dlig" | Solo en display: demasiado decorativas para el cuerpo |

## Lógica de emparejamiento
Emparejar es contraste más armonía: las dos fuentes deben diferenciarse lo suficiente para señalar su papel y parecerse lo suficiente para no pelearse.

- **Display + cuerpo sans**: display con carácter (Fraunces, Playfair, Canela) sobre una humanista neutra (Geist, Satoshi). El contraste es personalidad contra utilidad.
- **Serif editorial + humanista sans**: serif editorial (Freight, Libre Baskerville) para titulares y humanista sans para el cuerpo; funciona bien en formato largo.
- **Una sola familia con contraste de peso**: una variable font con rango amplio (100-900). La jerarquía sale del peso y del tamaño, y exige soporte completo de pesos.
- **Prohibido**: dos fuentes decorativas compitiendo; dos geométricas sans de pesos parecidos; una serif para interfaces densas en datos.

## Familias y criterios de elección
La tipografía de un producto existente se respeta salvo que se reabra la dirección visual de forma explícita. Elige por encaje de personalidad, no por miedo al uso común:

| Familia | Personalidad | Para qué |
|---|---|---|
| Geist | Precisa, técnica, algo fría | Herramientas de desarrollo, API, productos de datos |
| Satoshi | Geométrica amable, redondeada | Apps de consumo, alta, marketing |
| Cabinet Grotesk | Expresiva, algo idiosincrásica | Herramientas creativas, editorial, marcas con carácter |
| Outfit | Limpia, neutra, flexible | Paneles, SaaS, interfaz mínima |
| Fraunces | Óptica, variable, pensada para display | Cabeceras editoriales, héroes de marketing, marcas culturales |
| JetBrains Mono | Diseñada para código en tamaños pequeños | Bloques de código, terminal, datos monoespaciados |

- Prohibido quedarse en system-ui como única elección de una interfaz cuidada.
- Inter no es un error, pero está muy vista: elígela por criterio, no por inercia.

## Errores típicos
- Usar el mismo interletrado en display y en etiquetas de 11 px.
- Dejar el cuerpo al 100 % de ancho en una pantalla grande.
- Pasar de 80 caracteres por línea en prosa y llamarlo «aprovechar el espacio».
- Olvidar las cifras tabulares en tablas de precios o métricas.
- Activar ligaduras discrecionales en el cuerpo del texto.
- Emparejar dos sans geométricas de pesos parecidos y perder la jerarquía.
- Elegir una serif para una interfaz densa en datos.
- Cambiar la tipografía de un producto existente sin que nadie lo haya pedido.
- Fijar la escala por estética y no por el rango de tamaños real de uso.
- Ajustar el tracking a ojo sin volver a mirar el texto después del cambio.

## Checklist antes de entregar
1. ¿La escala cubre display, titular, subtítulo, cuerpo y etiqueta con rangos concretos?
2. ¿El interletrado se abre al bajar de tamaño y se aprieta al subir?
3. ¿La interlínea de cada nivel acompaña al tamaño?
4. ¿Los contenedores de prosa tienen ancho máximo en caracteres?
5. ¿La medida de línea queda dentro de 50-75 caracteres?
6. ¿Las columnas numéricas usan cifras tabulares con su respaldo?
7. ¿Las funciones OpenType activadas tienen un motivo claro?
8. ¿El emparejamiento diferencia papeles sin pelearse?
9. ¿Los pesos disponibles en la fuente cubren la jerarquía propuesta?
10. ¿Se respetó la tipografía existente del producto, o se avisó del cambio?
11. ¿Se revisó el resultado real en pantalla después de ajustar, y no solo los valores?

## Continuar el trabajo
- `sistemas-de-diseno` para convertir la escala en tokens y documentación.
- `diseno-ui` para aplicar la jerarquía tipográfica a componentes y pantallas.
- `css-estandares` para implementar escala, interletrado y cifras en CSS.
- `accesibilidad-a11y` para revisar tamaño mínimo de texto y contraste.
- `iconos-e-imagenes` cuando el sistema visual necesita coherencia entre texto e icono.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `typography-design` del repositorio
**hugolopes45/design-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/hugolopes45/design-skills/HEAD/skills/typography/SKILL.md
