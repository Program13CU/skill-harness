---
name: recruiting-pipeline-management
description: "Ordena el pipeline de selección desde el primer contacto hasta la oferta aceptada: etapas de sourcing, criba, entrevistas, debrief, oferta y aceptación, acciones clave de cada una y métricas como velocidad por etapa, conversión entre etapas, eficacia de la fuente, tasa de aceptación y tiempo de cobertura. Úsala cuando pidan 'actualiza el pipeline de selección', 'cuántos candidatos hay', 'estado de la contratación' o 'métricas de reclutamiento'."
category: negocios
tags: ["reclutamiento", "seleccion", "pipeline", "metricas", "candidatos", "ats"]
---

# Gestión del pipeline de selección

Un proceso de selección se gestiona como un embudo con etapas explícitas. Sin esa estructura, el estado real de una vacante se convierte en una conversación de pasillo y las decisiones se toman con la sensación del momento en lugar de con datos.

## Cuándo usar

- Piden un parte del estado de una o varias vacantes.
- Hay que saber cuántos candidatos hay en cada fase.
- Se va a lanzar sourcing, programar cribas o preparar entrevistas.
- Toca extender una oferta o seguir una negociación.
- Se quieren revisar las métricas del proceso y detectar dónde se atasca.

Si el encargo es la descripción del puesto o el plan de compensación, esto no es la herramienta: usa `negocio-servicios-profesionales` para el encuadre del servicio o `proposal-generation` para la propuesta formal. Para automatizar la recogida de datos del ATS, `automatizacion-procesos`.

## Etapas del pipeline

| Etapa | Qué significa | Acciones clave |
|---|---|---|
| Sourced | Identificado y contactado | Contacto personalizado, no plantilla |
| Screen | Criba telefónica o por vídeo | Evaluar encaje básico |
| Interview | Entrevistas en persona o en panel | Evaluación estructurada |
| Debrief | Decisión del equipo | Calibrar las valoraciones |
| Offer | Oferta extendida | Paquete y negociación |
| Accepted | Oferta aceptada | Pasar a incorporación |

Cada candidato está en una y solo una etapa. Si el tablero permite dos, el recuento deja de servir para nada.

## Acciones por etapa

- **Sourced:** mensaje específico sobre el puesto y sobre por qué esa persona encaja. Registra la fuente de origen: sin ese dato no hay análisis de canales posible.
- **Screen:** guion común para todos los candidatos de la misma vacante y criterios de descarte escritos antes de empezar.
- **Interview:** evaluación estructurada, mismas preguntas y misma rúbrica para cada persona que compite por el mismo puesto.
- **Debrief:** reunión con las valoraciones ya entregadas por escrito. Calibrar significa contrastar criterios, no promediar simpatías.
- **Offer:** paquete completo (componente fijo, variable, fecha de inicio) y margen de negociación definido antes de la llamada.
- **Accepted:** traspaso ordenado a incorporación, con fechas y responsable.

## Métricas a seguir

- **Velocidad del pipeline:** días que pasa cada candidato en cada etapa.
- **Tasas de conversión:** cuántos pasan de una etapa a la siguiente y cuántos se pierden.
- **Eficacia de la fuente:** qué canales producen contrataciones, no solo candidaturas.
- **Tasa de aceptación de ofertas:** ofertas extendidas frente a aceptadas.
- **Tiempo de cobertura:** días desde la apertura de la vacante hasta la aceptación.

## Lectura de las métricas

| Señal | Suele indicar |
|---|---|
| Muchos candidatos en criba y pocos en entrevista | Criba poco selectiva o criterios sin definir |
| Conversión baja en debrief | Criterios de evaluación distintos entre entrevistadores |
| Velocidad alta en criba y muy baja en entrevista | Cuello de botella de agenda, no de calidad |
| Tasa de aceptación baja con buenos candidatos | Oferta o proceso fuera de mercado |
| Fuente que aporta volumen y ninguna contratación | Canal mal segmentado; revisar el mensaje |
| Tiempo de cobertura creciente entre vacantes | Fuga en una etapa concreta, hay que localizarla |

Las métricas se leen por etapa: una media global de proceso esconde justo el tramo que hay que arreglar.

## Con el ATS conectado

Si hay un sistema de seguimiento de candidatos accesible, la información se extrae de él: datos de candidatos, estados actualizados y métricas del pipeline en tiempo real. No dupliques el tablero en una hoja de cálculo paralela: dos fuentes de verdad producen dos estados distintos de la misma vacante.

Cuando no haya conexión, pide al usuario los datos que ya tenga y deja claro qué parte del informe queda pendiente y por qué.

## Errores típicos

- Mezclar varias vacantes en un único embudo y promediar cosas distintas.
- Dejar candidatos en dos etapas a la vez.
- Mover a alguien de etapa sin la acción clave de esa etapa hecha.
- Medir candidaturas por canal en lugar de contrataciones por canal.
- Promediar la conversión global sin mirar etapa por etapa.
- Entrevistar sin rúbrica común y decidir en el debrief por impresión.
- Calcular el tiempo de cobertura desde la primera candidatura en vez de desde la apertura.
- Negociar la oferta sin margen definido de antemano.
- Mantener el pipeline en una hoja de cálculo en paralelo al ATS.
- No registrar la fuente del candidato y quedarse sin análisis de canales.
- Reportar métricas sin decir de qué periodo salen.

## Checklist antes de entregar

1. ¿Cada vacante tiene su propio pipeline y sus etapas declaradas?
2. ¿Todos los candidatos están en una sola etapa?
3. ¿Las acciones clave de cada etapa están hechas o marcadas como pendientes?
4. ¿La fuente de cada candidato está registrada?
5. ¿Las métricas cubren velocidad, conversión, fuente, aceptación y tiempo de cobertura?
6. ¿El tiempo de cobertura se cuenta desde la apertura de la vacante?
7. ¿Se revisaron las conversiones etapa a etapa y no solo el total?
8. ¿Los datos salen del ATS cuando existe conexión?
9. ¿El periodo de cada cifra está indicado?
10. ¿Se identificó la etapa concreta donde se atasca el proceso?
11. ¿Queda anotado qué información falta si no hubo acceso al sistema?

## Continuar el trabajo

- `automatizacion-procesos` para conectar el ATS y automatizar la actualización de estados.
- `crm-client-lifecycle` para aplicar la misma disciplina de etapas al ciclo de cliente.
- `client-onboarding` para el traspaso de la persona contratada a la incorporación.
- `negocio-servicios-profesionales` para el encuadre del servicio y del puesto.
- `data-quality` para revisar la consistencia de los datos del pipeline antes de reportar.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `recruiting-pipeline-management` del repositorio
**anthropics/knowledge-work-plugins** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/HEAD/human-resources/skills/recruiting-pipeline/SKILL.md