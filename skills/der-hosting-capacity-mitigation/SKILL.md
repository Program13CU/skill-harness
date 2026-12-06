---
name: der-hosting-capacity-mitigation
description: "Guía de ingeniería para los límites de integración de recursos distribuidos en distribución: detecta qué restricción manda en un alimentador (subida de tensión, flujo inverso, térmica o pérdida de alcance de protecciones) y aplica mitigaciones en orden de coste, del ajuste del inversor al refuerzo de red. Actívala con 'hosting capacity', 'cuánta fotovoltaica aguanta este alimentador', 'subida de tensión por solar', 'flujo inverso' o 'interconexión de DER en distribución'."
category: energia
tags: ["der", "hosting-capacity", "distribucion", "opendss", "pandapower", "fotovoltaica", "protecciones"]
---

# Mitigación de capacidad de acogida de DER

## Cuándo usar

- Fotovoltaica en cubierta o a escala utility, almacenamiento u otro DER empujan un alimentador a subida de tensión, flujo inverso, límite térmico o desensibilización de protecciones.
- La pregunta es cuánto DER más admite un alimentador concreto.
- Frases típicas: «hosting capacity», «cuánta fotovoltaica aguanta este alimentador», «subida de tensión por solar», «flujo inverso», «interconexión de DER en distribución».
- Se estudia con OpenDSS o pandapower y hace falta decidir qué mitigación aplicar y en qué orden.
- Si el problema ya no es específico de DER sino tensión o carga persistentes, deriva a las skills de mitigación correspondientes.

## La restricción que manda

La capacidad de acogida la fija la primera de estas tres que se rompa en ese alimentador, no la que se suponga de antemano.

| Restricción | Qué se mide | Dónde aparece |
|---|---|---|
| Tensión | Subida a lo largo del alimentador | Extremo del ramal con más generación |
| Térmica | Carga de elementos y flujo inverso en la subestación | Transformador, conductores, cabecera |
| Protecciones | Alcance de relé, disparo simpático, coordinación fusible-reconectador | Zonas aguas arriba del punto de conexión |

En alimentadores débiles, tensión y protecciones suelen atar antes que la térmica: no cierres el estudio con una comprobación de carga.

## Orden de actuación

1. **Confirmar la restricción limitante** con instantáneas del alimentador en mínima carga y máxima generación (OpenDSS, pandapower): subida de tensión a lo largo del alimentador, flujo inverso en la subestación, carga de elementos y comportamiento de reguladores.
2. **Explotar la capacidad del inversor primero**: curvas Volt-VAR y Volt-Watt, ajustes de factor de potencia fijo o límites de exportación. Son baratos, rápidos y normalmente recuperan un margen significativo.
3. **Ajustar después los controles del alimentador**: consignas de regulador y LTC, incluido el comportamiento en modo de potencia inversa, y coordinación de la conmutación de condensadores con los nuevos patrones de flujo.
4. **Revisar la protección**: reducción del alcance del relé por el aporte del DER, disparo simpático, coordinación fusible-reconectador y comportamiento anti-isla con alta producción.
5. **Reforzar al final**: recableado, regulador adicional, reequilibrio de fases o trasvase de carga y DER. Cuantifica la ganancia de capacidad por cada mejora para que gane la solución suficiente más barata.

## Reglas de trabajo

- Estudia siempre la instantánea de mínima carga y máxima generación; los estudios en punta de carga se pierden sistemáticamente las restricciones de DER.
- Valida cada arreglo a lo largo del perfil diario, o con una simulación de series temporales, y no con una sola instantánea: un Volt-VAR que arregla el mediodía puede comportarse mal al atardecer.
- Los reguladores antiguos pueden operar mal con flujo inverso; comprueba su modo explícitamente antes de confiar en ellos.
- Los límites de exportación y las curvas del inversor se configuran una vez y sirven para muchos alimentadores; el refuerzo se paga por tramo.

## Cuándo derivar el caso

- Si tras agotar las palancas del DER el problema de tensión persiste, deriva a la mitigación de violaciones de tensión.
- Si lo que persiste es la carga de elementos, deriva a la mitigación de sobrecarga térmica.
- El objetivo de esta skill es la parte específica de DER: decidir qué restricción manda y aplicar primero lo barato. Cuando eso está hecho, el caso cambia de dueño.

## Entregables

- La restricción limitante —tensión, térmica o protección— con sus números y la instantánea que la expuso.
- La secuencia de mitigación aplicada, desde los ajustes del inversor hasta el refuerzo.
- La capacidad de acogida resultante y la primera mejora que compra el siguiente incremento.

## Errores típicos

- Asumir la restricción limitante en lugar de identificarla con la instantánea adecuada.
- Estudiar solo la punta de carga: mide la térmica y se pierde la subida de tensión y la protección.
- Dar por bueno un único instante y no validar el arreglo a lo largo del día.
- Empezar por el refuerzo de red, que es la opción más cara, antes de tocar el inversor.
- Ignorar el modo de potencia inversa de reguladores y LTC heredados.
- No coordinar la conmutación de condensadores con los nuevos patrones de flujo.
- Revisar el alcance del relé solo en el punto de conexión y no aguas arriba.
- Olvidar el disparo simpático y la coordinación fusible-reconectador.
- Descartar el anti-isla cuando la producción de DER es alta.
- Elegir la mejora sin cuantificar la capacidad ganada por euro invertido.
- Seguir ajustando el DER cuando el problema ya es de tensión o carga persistentes.

## Checklist antes de entregar

1. ¿Está identificada la restricción limitante con números, no por intuición?
2. ¿La instantánea usada es de mínima carga y máxima generación?
3. ¿Se midió la subida de tensión a lo largo de todo el alimentador?
4. ¿Se comprobó el flujo inverso en la subestación?
5. ¿Se revisó la carga de transformador y conductores?
6. ¿Se comprobó el comportamiento del regulador y del LTC en modo inverso?
7. ¿Se probaron primero Volt-VAR, Volt-Watt, factor de potencia fijo y límite de exportación?
8. ¿El arreglo se validó contra el perfil diario completo?
9. ¿Se reevaluaron alcance de relé, disparo simpático, fusible-reconectador y anti-isla?
10. ¿Cada refuerzo lleva su ganancia de capacidad cuantificada?
11. ¿Se documentó la primera mejora que compra el siguiente incremento?
12. ¿El caso persistente quedó derivado a la skill de tensión o de sobrecarga térmica?

## Continuar el trabajo

- **power-grid-interconnection-analysis** para el estudio de interconexión completo.
- **energia-solar-fotovoltaica** para el dimensionado del recurso y su perfil de producción.
- **energy-auditor** si el análisis deriva en eficiencia y consumos del lado de la demanda.
- **baterias-y-bms** cuando el almacenamiento es la palanca de mitigación.
- **electricidad-instalaciones** para la parte de red interior y protecciones del cliente.
- **power-grid-cybersecurity-assessment** si la conexión incorpora control y comunicaciones.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `der-hosting-capacity-mitigation` del repositorio
**power-agent/powerskills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/power-agent/powerskills/HEAD/powerskills-engineering/skills/der-hosting-capacity-mitigation/SKILL.md