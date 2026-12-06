---
name: social-graph-ranker
description: "Motor de ranking ponderado del grafo social para descubrir introducciones cálidas en X y LinkedIn: puntúa contactos por su valor de puente hacia una lista de objetivos, expande a segundo orden con factor de decaimiento, ajusta por capacidad de respuesta y separa los objetivos con ruta cálida de los que exigen contacto en frío. Úsala cuando pidas 'quién de mi red me puede presentar', 'ordena mis contactos por valor de introducción', 'mapea mi grafo contra este perfil ideal' o 'enséñame las matemáticas del puente'."
category: marketing
tags: ["redes-sociales", "grafo-social", "prospeccion", "introducciones", "linkedin", "x", "ranking", "outreach"]
---

# Ranking del grafo social

## Cuándo usar

- Ordenar contactos o mutuos existentes por valor de introducción.
- Trazar rutas cálidas hacia una lista de objetivos.
- Medir el valor de puente entre contactos de primer y segundo orden.
- Decidir qué objetivos merecen una introducción cálida y cuáles van a contacto directo.
- Entender las matemáticas del grafo al margen del resto del flujo comercial.
- Frases que la activan: "quién me puede presentar", "ordena mis contactos por valor", "mapea mi grafo contra este ICP", "muéstrame las matemáticas del puente".

Cuando lo que se pide es la generación de oportunidades y la secuencia de contacto completa, o la poda y el mantenimiento de la red, esto no es la skill: es solo la capa de ranking. Pasa a `redes-sociales` o a `crm-client-lifecycle` según el encargo.

## Entradas

Recoge o infiere:

- Objetivos: personas, empresas o la definición del perfil de cliente ideal.
- El grafo actual del usuario en X, en LinkedIn o en ambos.
- Prioridades de ponderación: rol, sector, geografía y capacidad de respuesta.
- Profundidad de recorrido y tolerancia al decaimiento.

## Modelo

```text
B(m)     = SUM_{t in T} w(t) * lambda^(d(m,t) - 1)
B_ext(m) = B(m) + alpha * SUM_{m' in N(m) \ M} SUM_{t in T} w(t) * lambda^(d(m',t))
R(m)     = B_ext(m) * (1 + beta * engagement(m))
```

- T es el conjunto ponderado de objetivos, M los contactos directos, d(m,t) la distancia en saltos y w(t) el peso del objetivo.
- lambda es el factor de decaimiento, normalmente 0.5: la ruta directa aporta el valor completo y cada salto extra reduce la contribución a la mitad.
- N(m) \ M son las personas que conoce tu contacto y tú no.
- alpha descuenta el alcance de segundo orden, normalmente 0.3.
- engagement(m) es la capacidad de respuesta o la fuerza de la relación, normalizada.
- beta es la bonificación por interacción, normalmente 0.2.

## Interpretación por tramos

| Tramo | Condición | Acción |
|---|---|---|
| 1 | R(m) alto y ruta de puente directa | pedir la introducción cálida |
| 2 | R(m) medio y ruta de un salto | pedirla de forma condicional |
| 3 | R(m) bajo o sin puente viable | contacto directo o cubrir el hueco del grafo |

## Señales de puntuación

Pondera los objetivos antes del recorrido con lo que importe en la prioridad actual:

- Alineación de rol o cargo.
- Encaje de empresa o sector.
- Actividad reciente.
- Relevancia geográfica.
- Influencia o alcance.
- Probabilidad de respuesta.

Pondera los contactos después del recorrido con:

- Número de rutas ponderadas hacia el conjunto de objetivos.
- Cuán directas son esas rutas.
- Capacidad de respuesta o historial de interacción previo.
- Encaje contextual para hacer la presentación.

## Flujo de trabajo

1. Construye el conjunto ponderado de objetivos.
2. Extrae el grafo del usuario desde X, LinkedIn o ambos.
3. Calcula las puntuaciones de puente directas.
4. Expande los candidatos de segundo orden para los contactos de mayor valor.
5. Ordena por R(m).
6. Devuelve las mejores peticiones de introducción, las rutas condicionales y los huecos donde no existe ruta cálida.

## Formato de salida

```text
SOCIAL GRAPH RANKING
====================

Priority Set:
Platforms:
Decay Model:

Top Bridges
- mutual / connection
  base_score:
  extended_score:
  best_targets:
  path_summary:
  recommended_action:

Conditional Paths
- mutual / connection
  reason:
  extra hop cost:

No Warm Path
- target
  recommendation: direct outreach / fill graph gap
```

## Errores típicos

- Puntuar objetivos sin ponderarlos antes: el ranking premia a quien más conexiones tiene, no a quien más sirve.
- Ignorar la capacidad de respuesta y proponer introducciones de contactos que nunca contestan.
- Aplicar el decaimiento a la ruta directa, que debe aportar el valor completo.
- Tratar los contactos de segundo orden sin descuento, inflando el alcance real.
- Confundir el tamaño del grafo con el valor del puente.
- Usar un solo grafo cuando el objetivo vive en la otra plataforma.
- Pedir la introducción sin haber resuelto el encaje contextual.
- Presentar el ranking sin decir qué objetivos se quedan sin ruta cálida.

## Checklist antes de entregar

1. ¿El conjunto de objetivos está definido y ponderado?
2. ¿Se declaró la plataforma o plataformas usadas y el modelo de decaimiento?
3. ¿Los contactos directos y los de segundo orden están separados?
4. ¿Se aplicaron los valores de lambda, alpha y beta usados, o se justificó otro?
5. ¿El engagement de cada contacto tiene una fuente, no una intuición?
6. ¿Cada puente recomendado trae su acción concreta?
7. ¿Las rutas condicionales indican el coste del salto extra?
8. ¿Los objetivos sin ruta cálida están listados con su alternativa?
9. ¿Se revisó que ninguna ruta propuesta dependa de un contacto inactivo?
10. ¿Se derivó a otra skill si el encargo era de outbound completo o de mantenimiento de red?

## Continuar el trabajo

- `redes-sociales` para la parte de presencia y contenido en cada plataforma.
- `crm-client-lifecycle` para llevar los contactos priorizados al CRM.
- `sales-practices` para preparar la conversación de la introducción.
- `proposal-generation` cuando la introducción deriva en propuesta.
- `redaccion-tecnica` para el mensaje de presentación.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `social-graph-ranker-1783627820342` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/social-graph-ranker/SKILL.md
