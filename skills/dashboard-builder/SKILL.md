---
name: dashboard-builder
description: "Diseña dashboards operativos para Grafana, SigNoz y plataformas similares partiendo de las preguntas del operador y no del maquetado: salud, latencia, caudal, saturación y riesgo propio del servicio. Úsala cuando pidan 'monta un dashboard de Kafka', 'crea un panel de Elasticsearch', 'hazme un dashboard para este servicio' o 'convierte esta lista de métricas en algo desde lo que se pueda operar'."
category: datos
tags: ["dashboards", "grafana", "signoz", "observabilidad", "metricas", "paneles", "operacion"]
---

# Construcción de dashboards operativos

Un dashboard operativo se juzga por lo que permite decidir, no por lo que permite mirar. Si el tablero no contesta «¿está sano?», «¿dónde está el cuello de botella?», «¿qué cambió?» o «¿qué hago ahora?», todavía no está terminado.

## Cuándo usar

- Piden montar un dashboard de monitorización para Kafka, Elasticsearch, un API gateway o un servicio concreto.
- Hay una lista de métricas exportadas y nadie sabe cómo convertirlas en un tablero que se use en guardia.
- El tablero actual existe pero nadie lo abre: demasiados paneles, ninguna jerarquía, cero umbrales.
- Hay que adaptar el mismo conjunto de paneles a Grafana y a SigNoz.
- Si el encargo real es instrumentar la aplicación (exponer métricas, trazas o logs), eso es trabajo de `vps-ubuntu` o `kubernetes-operacion`, no de esta skill. Si el problema es que los datos de origen no son fiables, empieza por `data-quality`.

## La pregunta antes que el panel

El objetivo no es «mostrar todas las métricas». El objetivo es responder:

1. ¿Está sano el sistema?
2. ¿Dónde está el cuello de botella?
3. ¿Qué cambió respecto a la última vez que iba bien?
4. ¿Qué acción debería tomar alguien con esto delante?

Cada panel que no ayude a contestar una de esas cuatro preguntas es un panel de vanidad y se elimina.

## Guardarraíles

- No empieces por el maquetado: empieza por las preguntas del operador.
- No metas una métrica solo porque exista y sea fácil de consultar.
- No mezcles salud, caudal y recursos en la misma banda sin estructura visual.
- No publiques paneles sin título, sin unidad y sin umbrales razonables.
- No dejes el rango de tiempo y el refresco en los valores por defecto sin revisarlos.

## Flujo de trabajo

### 1. Definir las preguntas operativas

Agrupa el contenido en cinco bloques y asigna cada métrica a uno:

| Bloque | Pregunta que responde | Ejemplos de señal |
|---|---|---|
| Salud y disponibilidad | ¿está vivo y sirviendo? | estado del clúster, réplicas en pie, errores de conexión |
| Latencia y rendimiento | ¿va lento? | p50, p95, p99, tiempo de consulta |
| Caudal y volumen | ¿cuánto trabajo entra y sale? | peticiones/s, mensajes/s, indexación/s |
| Saturación y recursos | ¿qué se va a quedar sin aire? | heap, GC, CPU, disco, red |
| Riesgo propio del servicio | ¿qué falla solo en este sistema? | particiones subreplicadas, lag de consumidores, shards sin asignar |

### 2. Estudiar el esquema de la plataforma de destino

Antes de escribir nada, abre dos o tres dashboards que ya funcionen en esa plataforma e inspecciona:

- estructura del JSON del dashboard (y qué partes son obligatorias);
- lenguaje de consulta y cómo se parametriza;
- variables y filtros disponibles;
- estilo de umbrales y colores de estado;
- cómo se agrupan las secciones y qué tamaño tienen los paneles.

Copiar el esquema del sitio evita pelearse con el importador al final.

### 3. Construir el tablero mínimo útil

Empieza por el tablero más pequeño que conteste a las preguntas anteriores y amplía solo cuando falte una respuesta.

### 4. Podar paneles de vanidad

Recorre panel por panel y pregúntate qué decisión cambia si ese panel se pone en rojo. Si la respuesta es «ninguna», se borra. Un tablero de ocho paneles que se usa vale más que uno de cuarenta que se ignora.

## Estructura de secciones

Orden recomendado, de arriba abajo:

```
1. overview        estado global, pocos indicadores, semaforo
2. performance     latencia y errores por operacion
3. resources       saturacion de los recursos compartidos
4. service         seccion propia del sistema (lag, shards, colas)
```

Si el tablero supera lo que cabe en una pantalla sin desplazarse para el caso normal, sobra detalle: mueve el diagnóstico fino a un segundo tablero.

## Conjuntos de paneles de referencia

### Elasticsearch

- salud del clúster;
- asignación de shards;
- latencia de búsqueda;
- tasa de indexación;
- heap de JVM y GC.

### Kafka

- número de brokers;
- particiones subreplicadas;
- mensajes de entrada y de salida;
- lag de consumidores;
- presión de disco y de red.

### API gateway / ingress

- tasa de peticiones;
- latencia p50 / p95 / p99;
- tasa de error;
- salud del upstream;
- conexiones activas.

## Errores típicos

- Empezar por el layout y buscar métricas que lo rellenen.
- Copiar un dashboard ajeno de 40 paneles sin adaptar umbrales ni unidades.
- Mezclar salud, caudal y recursos en la misma fila, sin jerarquía.
- Publicar paneles sin unidad: un «12» no dice si son milisegundos o miles de peticiones.
- Umbrales inventados que pintan rojo un sistema sano y verde uno degradado.
- Dejar el rango por defecto en 6 horas cuando el turno se lee a 24 horas.
- No poner variables de filtro y obligar a duplicar el tablero por entorno.
- Confundir un panel de capacidad con un panel de salud: miden cosas distintas.
- Exportar el JSON a mano y romper el importador por un campo obligatorio.
- Entregar el dashboard sin decir qué panel se mira primero en una incidencia.

## Checklist antes de entregar

1. ¿El JSON del dashboard importa sin errores en la plataforma de destino?
2. ¿Cada panel tiene título, unidad y un umbral con significado?
3. ¿Las secciones están agrupadas por pregunta operativa y no por tipo de métrica?
4. ¿Existen variables para los filtros habituales (entorno, servicio, instancia)?
5. ¿El rango de tiempo y el refresco por defecto tienen sentido para quien lo usa?
6. ¿Has borrado todos los paneles que no cambian ninguna decisión?
7. ¿Los colores de estado coinciden con lo que el equipo entiende por sano y por degradado?
8. ¿La primera pantalla responde a «¿está sano?» sin hacer scroll?
9. ¿El tablero se entiende sin que su autor esté delante?
10. ¿Has anotado qué panel se mira primero y qué se hace cuando se pone en rojo?

## Continuar el trabajo

- `data-quality`: si los números del panel no cuadran con la realidad, el problema está antes.
- `kubernetes-operacion`: para el despliegue y la exposición de las métricas del clúster.
- `vps-ubuntu`: cuando el agente de métricas o el propio panel viven en un servidor propio.
- `integracion-apis`: si hay que leer métricas de una API externa para pintarlas.
- `bases-de-datos`: para las consultas que alimentan los paneles de negocio.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `dashboard-builder-8` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/dashboard-builder/SKILL.md