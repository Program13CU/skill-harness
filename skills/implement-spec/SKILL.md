---
name: implement-spec
description: "Ejecuta una especificación completa por medio de su grafo de tickets: rama de integración única, worktree y rama por ticket, subagentes implementadores en paralelo, subagente explorador y subagente fusionador, con comunicación por punteros de contexto en vez de resúmenes duplicados. Úsala con 'implementa esta spec', 'resuelve todos los tickets', 'trabaja el grafo de tareas' o 'abre el PR de integración cuando termines'."
category: ia
tags: ["subagentes", "especificacion", "tickets", "worktree", "git", "paralelismo", "revision", "pr"]
---

# Implementar una especificación completa

Toma la especificación y sus tickets y llévalos a código sobre **una sola rama de integración**, con cada ticket cerrado como lo cierra el gestor de issues.

## Cuándo usar
- Hay una especificación con tickets asociados y hay que implementarla entera.
- El trabajo se reparte en tickets con dependencias y se quiere máxima concurrencia.
- Se busca cerrar cada ticket del modo en que el gestor de issues cierra trabajo (PR, merge, cambio de estado).
- Interesa delegar todo el trabajo de manos, incluida la depuración, a subagentes con contexto limpio.

No la uses para una edición suelta ni para explorar un repositorio sin spec. Si el encargo es revisar código ya escrito, es otra skill.

## Requisitos previos
- La especificación y sus tickets deben estar disponibles.
- El gestor de issues debe estar configurado. Si no lo está, pide al usuario que ejecute `/setup-matt-pocock-skills` antes de empezar.
- Cada ticket debe decir cómo se cierra: por PR, por merge o por cambio de estado.

## El grafo de tareas
Los tickets **no** son una lista de pasos: son un grafo con relaciones de bloqueo.

- Un ticket solo se puede tomar cuando todos sus bloqueantes están resueltos.
- En cada momento existe una **frontera**: el conjunto de tickets listos para tomar.
- Al cerrar un ticket, la frontera puede crecer; conviene lanzar entonces más implementadores.
- El objetivo no es recorrer el grafo en orden, sino mantener la frontera trabajando en paralelo.

## Ramas y worktrees
- Todo el trabajo aterriza en una única rama de integración.
- Cada ticket se trabaja en su propio worktree y su propia rama.
- Antes de empezar, cada implementador confirma que su worktree parte de la rama de integración; si no, se reposiciona sobre ella.
- Antes de declararse terminado, cada implementador fusiona la punta de la rama de integración en su rama.
- Si el gestor cierra por PR, o el usuario lo pide, abre un PR en borrador después de la primera fusión: una rama sin commits por delante de la principal todavía no puede abrirlo. El PR debe referenciar el cierre de la spec y de los tickets.
- Al final, limpia todos los worktrees de los implementadores.

## Subagentes
| Papel | Cuándo se usa | Qué hace |
|---|---|---|
| Explorador | Opcional, cuando los tickets exigen reconocer código o documentación externa | Guarda notas en markdown **fuera del repositorio**, accesibles a los futuros subagentes |
| Implementador | Uno nuevo por ticket | Construye el ticket en su worktree, invoca `tdd` y fusiona la integración antes de reportar |
| Fusionador | Al terminar cada implementador | Lleva el trabajo a la rama de integración |
| Revisor de código | Al cerrar todos los tickets | Invoca `code-review` sobre la rama de integración y lista los problemas |

- Cada subagente arranca con una ventana de contexto nueva.
- Los implementadores se lanzan en segundo plano siempre que sea posible, para maximizar la concurrencia.
- Un único implementador nuevo corrige **todos** los hallazgos de la revisión de código.

## Comunicación por punteros
La conversación con los subagentes debe ser escasa.

- Comunica sobre todo con **punteros de contexto**: la spec, los tickets, las notas de investigación y los commits previos.
- No repitas información que ya está disponible por puntero.
- Las notas del explorador van fuera del repositorio para que todos los implementadores las alcancen y ellos se centren en implementar.

## Pasos
1. Lee la spec y los tickets para entender el grafo de tareas.
2. Si hace falta, lanza un subagente explorador que reconozca archivos y documentación y guarde sus notas en markdown fuera del repositorio.
3. Crea la rama de integración.
4. Por cada ticket de la frontera, lanza un implementador nuevo en su worktree y su rama. Cada uno: confirma la base, invoca la skill `tdd` para construir el ticket y fusiona la punta de integración antes de reportar.
5. Cuando un implementador termina, un subagente fusionador lleva su trabajo a la rama de integración.
6. Si la frontera cambió, lanza más implementadores para los tickets nuevos.
7. Con todos los tickets cerrados, invoca `code-review` sobre la rama de integración y corrige los hallazgos en un único implementador nuevo.
8. Si hay PR en borrador, reescribe su cuerpo conservando las referencias de cierre, comenta allí los informes de la revisión y márcalo listo. Si no, cierra cada ticket como lo haga el gestor e informa de la rama de integración.
9. Limpia los worktrees de los implementadores.

## Errores típicos
- Tratar los tickets como una lista ordenada y perder el paralelismo de la frontera.
- Lanzar un implementador para un ticket cuyos bloqueantes siguen abiertos.
- Trabajar directamente en la rama de integración en vez de en un worktree por ticket.
- Olvidar fusionar la punta de integración en la rama del ticket antes de reportar terminado.
- Arrancar el implementador sin confirmar que su worktree parte de la integración.
- Duplicar en el prompt información que ya vive en la spec o en los tickets.
- Dejar las notas del explorador dentro del repositorio y ensuciar el diff.
- Abrir el PR en borrador antes de tener commits por delante de la principal.
- Crear un implementador por hallazgo de revisión en vez de uno solo para todos.
- Cerrar tickets a mano sin seguir el modo de cierre del gestor de issues.
- Dejar worktrees vivos al terminar el trabajo.
- Implementar sin pasar por `tdd` y descubrir el fallo al integrar.

## Checklist antes de entregar
1. ¿Todos los tickets del grafo están cerrados, no solo los de la primera frontera?
2. ¿Todo el trabajo está en una única rama de integración?
3. ¿Cada ticket se construyó en su propio worktree y su propia rama?
4. ¿Cada implementador partió de la integración y la fusionó antes de reportar?
5. ¿Las fusiones a la integración las hizo un subagente fusionador?
6. ¿Se lanzaron implementadores nuevos cada vez que la frontera creció?
7. ¿Corrió `code-review` sobre la rama de integración y se corrigieron todos sus hallazgos?
8. ¿Las notas de exploración quedaron fuera del repositorio?
9. ¿El PR, si existe, referencia el cierre de la spec y de los tickets?
10. ¿Cada ticket se cerró como lo cierra el gestor de issues?
11. ¿Se limpiaron todos los worktrees de los implementadores?

## Continuar el trabajo
- **git-workflow-best-practices**
- **e2e-testing-patterns**
- **auditoria-de-codigo**
- **python-testing-specialist**
- **automatizacion-procesos**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `implement-spec` del repositorio
**mattpocock/skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mattpocock/skills/HEAD/skills/engineering/implement-spec/SKILL.md