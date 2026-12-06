---
name: power-grid-interconnection-analysis
description: "Manual de screening y mitigación del impacto en red de un generador, almacenamiento o gran carga nueva: fija el punto de interconexión y los escenarios, corre pantallas de estado estacionario y N-1, evalúa red débil con la relación de cortocircuito, verifica capacidad reactiva y reduce todo a la restricción vinculante con su conjunto de mitigación. Actívala con 'estudio de interconexión', 'system impact study', 'POI', '¿podemos conectar X MW en la barra Y?' o 'red débil'."
category: energia
tags: ["red-electrica", "interconexion", "flujo-de-potencia", "cortocircuito", "renovables", "almacenamiento", "estabilidad"]
---

# Análisis de interconexión y mitigación de impactos

Responde a una pregunta concreta: si se inyectan X MW en un punto de interconexión (POI), ¿aguanta la red y qué refuerzos hacen falta? El trabajo empieza siempre con una inyección definida y termina con una restricción vinculante identificada con números.

## Cuándo usar
- Un promotor pregunta si su planta, batería o gran carga puede conectarse en una barra concreta.
- Hay que preparar o revisar un estudio de interconexión o de impacto en el sistema.
- Se sospecha una red débil por relación de cortocircuito baja.
- Hay que dimensionar refuerzos, reactivos o un acuerdo de vertido.
- Cambió el tamaño de la planta, el POI o los supuestos de cola y toca recalcular.

Si el problema ya está localizado en una sobrecarga térmica, una violación de tensión o un exceso de corriente de cortocircuito, salta directo al manual de mitigación correspondiente (thermal-overload-mitigation, voltage-violation-mitigation, short-circuit-mitigation) en vez de repetir el screening completo.

## Datos de partida y escenarios
Antes de tocar un flujo de potencia necesitas:

| Dato | Detalle |
|---|---|
| Inyección | MW y capacidad en MVAr |
| Punto de interconexión | Barra o nudo exacto de conexión |
| Escenarios | Punta y valle, despacho con alta renovable |
| Cola | Proyectos ya en cola que deben modelarse en servicio |
| Tecnología | Máquina síncrona o recurso basado en inversores |

Sin ese conjunto cerrado, cualquier resultado es provisional. Los estudios de interconexión no se transfieren entre escenarios.

## Orden de actuación
1. **Fijar el conjunto de escenarios**: punta y valle, despacho con mucha renovable y los proyectos previos de la cola modelados como en servicio.
2. **Pantallas de estado estacionario** con la adición: flujo de potencia en caso base y N-1, y pantallas de carga térmica y tensión alrededor del POI. Las violaciones se derivan a los manuales de mitigación térmica y de tensión.
3. **Riesgo de red débil** para recursos basados en inversores: relación de cortocircuito (SCR) en el POI. Un SCR bajo (aproximadamente por debajo de 3, crítico por debajo de 2) señala riesgo de interacción de controles y de estabilidad; valora control grid-forming, compensadores síncronos o reubicar el POI.
4. **Capacidad reactiva y control de tensión**: rango de factor de potencia y capacidad de soportar huecos de tensión en el POI frente a los requisitos de interconexión aplicables.
5. **Restricción vinculante y conjunto de mitigación**: refuerzos de red, acuerdo de limitación de salida o vertido, dispositivos reactivos o interconexión por fases, dimensionados al conjunto más pequeño que despeje la pantalla que ata.

## Pantallas en estado estacionario
- Caso base y N-1 alrededor del POI: carga térmica de elementos y tensiones en barras próximas.
- Usa primero herramientas lineales (PTDF sobre la inyección) y confirma la lista corta en alterna. Correr N-1 completo para todo es caro y no hace falta.
- La aportación de falta de la planta nueva cambia el deber de corte de los interruptores cercanos: pantállala y deriva el exceso al manual de cortocircuito.
- Documenta qué pantalla pasa y con qué margen; «pasa» sin número no vale.

## Red débil y recursos basados en inversores
| Indicador | Umbral orientativo | Lectura |
|---|---|---|
| SCR en el POI | por debajo de 3 | Riesgo de interacción de controles |
| SCR en el POI | por debajo de 2 | Crítico, exige medidas específicas |

Medidas típicas: control grid-forming, compensador síncrono o reubicación del POI. La relación de cortocircuito no es un adorno: con SCR bajo la planta puede comportarse de forma imprevisible en falta y en recuperación.

## Capacidad reactiva y control de tensión
- Compara el rango de factor de potencia y la capacidad de soportar huecos de tensión con los requisitos de interconexión aplicables.
- Si la planta no cumple por sí sola, la respuesta suele ser reactivos adicionales en el POI o en barras cercanas.
- El control de tensión se verifica en el mismo escenario que las pantallas: no vale medirlo en caso base si el problema aparece en valle con alta renovable.

## Restricción vinculante y conjunto de mitigación
El entregable central es una frase con números: qué elemento, con qué carga o tensión, bajo qué contingencia, ata el proyecto.

Encima de eso, monta el conjunto de mitigación más pequeño que despeje esa pantalla:

1. Refuerzos de red (repotenciación, nuevo elemento, reconfiguración).
2. Acuerdo de limitación de salida o de vertido, dimensionado al hueco real.
3. Dispositivos reactivos o compensación.
4. Interconexión por fases, conectando antes con menos potencia.

Y separa siempre dos cosas que se confunden: lo necesario para conectar con seguridad y lo necesario para entregar la potencia completa. Los refuerzos de fiabilidad y los de entregabilidad tienen urgencia y reparto de costes distintos.

## Reglas de trabajo
- Restudia tras cualquier cambio material de tamaño de planta, POI o supuestos de cola.
- No reutilices resultados entre escenarios ni entre proyectos.
- Los manuales de mitigación son la caja de herramientas; este análisis identifica qué pantalla hay que despejar y con qué margen.
- Si el proyecto se mueve de fase, vuelve a fijar escenarios antes de tocar números.

## Errores típicos
- Empezar a correr N-1 completo sin tener fijados los escenarios.
- Ignorar los proyectos en cola y modelar la red sin ellos.
- Dar por bueno un SCR sin calcularlo en el POI real.
- Verificar reactivos solo en caso base y no en valle con alta renovable.
- Confundir refuerzos de fiabilidad con refuerzos de entregabilidad.
- Entregar «hay violaciones» sin elemento, magnitud ni contingencia.
- Dimensionar mitigaciones a ojo en vez del conjunto mínimo que despeja.
- No revisar el deber de corte de interruptores tras la aportación de falta.
- Trasladar conclusiones de otro estudio porque «la planta es parecida».
- Olvidar qué hay que recalcular si cambian los supuestos.

## Checklist antes de entregar
1. ¿Están definidos inyección en MW y MVAr, POI y escenarios?
2. ¿Se modelaron los proyectos de cola como en servicio?
3. ¿Se corrieron caso base y N-1 en el entorno del POI?
4. ¿Se cribó con PTDF antes de lanzar N-1 completos?
5. ¿Se calculó la relación de cortocircuito en el POI?
6. ¿Se evaluó el riesgo de control con SCR bajo y sus alternativas?
7. ¿Se verificó factor de potencia y soporte de huecos contra los requisitos?
8. ¿La restricción vinculante está descrita con elemento, valor y contingencia?
9. ¿El conjunto de mitigación es el mínimo que despeja la pantalla?
10. ¿Está separado lo necesario para conectar de lo necesario para entregar?
11. ¿Se indicó qué hay que restudiar si cambian tamaño, POI o cola?
12. ¿Se revisó el deber de corte por la aportación de falta de la planta?

## Continuar el trabajo
- `energia-solar-fotovoltaica`: cuando la planta del estudio es fotovoltaica y hay que dimensionarla.
- `baterias-y-bms`: si la interconexión incluye almacenamiento y su control.
- `electricidad-instalaciones`: para el lado de instalación y protecciones del POI.
- `estudios-factibilidad-inversiones`: para valorar económicamente los refuerzos y el vertido.
- `statistics-fundamentals`: si hay que tratar series de demanda y renovable para los escenarios.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `power-grid-interconnection-analysis` del repositorio
**power-agent/powerskills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/power-agent/powerskills/HEAD/powerskills-engineering/skills/interconnection-impact-mitigation/SKILL.md
