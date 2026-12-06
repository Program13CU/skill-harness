---
name: prompt-optimizer
description: "Analiza un prompt en borrador, detecta la intención y el contexto que falta, lo cruza con los comandos, skills y agentes disponibles y devuelve un prompt optimizado listo para pegar, con diagnóstico y justificación de cada cambio. Es solo asesoría: nunca ejecuta la tarea. Úsala cuando pidan 'optimizar este prompt', 'mejorar mi prompt', 'reescribir este prompt' o 'cómo le pido esto al agente'."
category: ia
tags: ["prompts", "llm", "optimizacion", "contexto", "analisis", "flujo-de-trabajo", "agentes"]
---

# Optimizador de prompts

Convierte un borrador en un prompt ejecutable: mide el alcance, detecta la intención, señala el contexto que falta y empareja el encargo con los componentes adecuados del ecosistema.

## Cuándo usar
- «Optimiza este prompt», «mejora mi prompt», «reescribe este prompt», «ayúdame a pedirlo mejor».
- El usuario pega un borrador y pide opinión o mejora.
- «No sé cómo pedir esto» o «cómo uso el ecosistema para...».
- Invocación explícita de `/prompt-optimize`.
- Disparadores en chino equivalentes: «优化prompt», «改进prompt», «怎么写prompt», «帮我优化这个指令».

No la uses cuando el usuario quiere la tarea hecha, ni cuando dice «optimiza el código» u «optimiza el rendimiento»: eso es refactorización, no redacción de prompts. Si pide «hazlo ya» o «直接做», indícale que esta skill solo produce prompts y que haga una petición normal.

## Regla de oro: solo asesoría

- No escribas código, no crees ficheros, no ejecutes comandos: la única salida es el análisis más el prompt optimizado.
- Si insisten en ejecutar dentro de esta skill, no cambies a modo implementación: explica la limitación y continúa como asesor.
- Responde en el mismo idioma en que llegó la petición.

## Fase 0: detección del proyecto

| Fichero | Pila tecnológica |
|---|---|
| `package.json` | Node.js, TypeScript, React o Next.js |
| `go.mod` | Go |
| `pyproject.toml` o `requirements.txt` | Python |
| `Cargo.toml` | Rust |
| `build.gradle` o `pom.xml` | Java o Kotlin; mira si el build menciona `quarkus` o `spring-boot` |
| `Package.swift` | Swift |
| `Gemfile` o `composer.json` | Ruby o PHP |
| `*.csproj` o `*.sln` | .NET |
| `Makefile` o `CMakeLists.txt` | C o C++ |
| `cpanfile` o `Makefile.PL` | Perl |

Lee también un `CLAUDE.md` si existe en el directorio de trabajo: guarda las convenciones del proyecto. Si no hay ficheros de proyecto, omite la detección y marca «pila desconocida» en la fase 4.

## Fase 1: intención

| Categoría | Señales | Ejemplo |
|---|---|---|
| Funcionalidad nueva | build, create, add, implement, 创建, 实现 | «Monta una pantalla de login» |
| Corrección de fallo | fix, broken, not working, error, 修复 | «Arregla el flujo de autenticación» |
| Refactorización | refactor, clean up, restructure, 重构 | «Reorganiza la capa de API» |
| Investigación | how to, what is, explore, 怎么, 如何 | «Cómo añadir SSO» |
| Pruebas | test, coverage, verify, 测试 | «Añade pruebas al carrito» |
| Revisión | review, audit, check, 审查 | «Revisa mi PR» |
| Documentación | document, update docs, 文档 | «Actualiza la documentación de la API» |
| Infraestructura | deploy, CI, docker, database, 部署 | «Configura el pipeline de CI/CD» |
| Diseño | design, architecture, plan, 设计, 架构 | «Diseña el modelo de datos» |

Una petición puede caer en varias categorías; anótalas todas.

## Fase 2: alcance

| Alcance | Señal | Orquestación |
|---|---|---|
| Trivial | Un fichero, menos de 50 líneas | Ejecución directa |
| Bajo | Un componente o módulo | Un comando o skill |
| Medio | Varios componentes del mismo dominio | Cadena de comandos más verificación |
| Alto | Varios dominios, 5 ficheros o más | Planificación previa y ejecución por fases |
| Épico | Varias sesiones o PR, cambio arquitectónico | Skill de planificación multisesión |

Si la fase 0 detectó el proyecto, usa el tamaño real del código como señal; si no, estima a partir del prompt y marca la estimación como insegura.

## Fase 3: componentes del ecosistema

| Intención | Comandos | Skills | Agentes |
|---|---|---|---|
| Funcionalidad nueva | /plan, /tdd, /code-review, /verify | tdd-workflow, verification-loop | planner, tdd-guide, code-reviewer |
| Corrección de fallo | /tdd, /build-fix, /verify | tdd-workflow | tdd-guide, build-error-resolver |
| Refactorización | /refactor-clean, /code-review, /verify | verification-loop | refactor-cleaner, code-reviewer |
| Investigación | /plan | search-first, iterative-retrieval | — |
| Pruebas | /tdd, /e2e, /test-coverage | tdd-workflow, e2e-testing | tdd-guide, e2e-runner |
| Revisión | /code-review | security-review | code-reviewer, security-reviewer |
| Documentación | /update-docs, /update-codemaps | — | doc-updater |
| Infraestructura | /plan, /verify | docker-patterns, deployment-patterns, database-migrations | architect |
| Diseño (medio-alto) | /plan | — | planner, architect |
| Diseño (épico) | — | blueprint, invocada como skill | planner, architect |

Por pila, añade: en Python o Django, django-patterns, django-tdd, django-security, django-verification, python-patterns y python-testing, con python-reviewer; en Go, golang-patterns y golang-testing, con go-reviewer y go-build-resolver; en Spring Boot o Quarkus, sus variantes de patterns, tdd, security y verification más java-coding-standards y jpa-patterns, con java-reviewer; en TypeScript o React, frontend-patterns, backend-patterns y coding-standards, con code-reviewer; en Swift o iOS, swiftui-patterns, swift-concurrency-6-2, swift-actor-persistence y swift-protocol-di-testing; en PostgreSQL, postgres-patterns y database-migrations, con database-reviewer. Si la pila no está en la lista, usa coding-standards como referencia universal.

## Fase 4: contexto que falta

- Pila tecnológica: ¿la detectó la fase 0 o la debe indicar el usuario?
- Alcance concreto: ¿se nombran ficheros, directorios o módulos?
- Criterios de aceptación: ¿cómo se sabe que terminó?
- Manejo de errores: ¿se cubren casos límite y modos de fallo?
- Requisitos de seguridad: ¿autenticación, validación de entrada, secretos?
- Expectativas de pruebas: ¿unitarias, de integración, end-to-end?
- Restricciones de rendimiento: ¿carga, latencia, límites de recursos?
- Requisitos de interfaz: ¿especificación de diseño, adaptabilidad, accesibilidad?
- Cambios de base de datos: ¿esquema, migraciones, índices?
- Patrones existentes: ¿ficheros de referencia o convenciones a seguir?
- Límites del encargo: ¿qué NO hay que hacer?

Si faltan tres o más puntos críticos, pregunta hasta tres aclaraciones antes de generar el prompt y luego incorpora las respuestas.

## Fase 5: flujo y modelo

El ciclo de referencia es: investigación, plan, implementación con pruebas, revisión, verificación y commit. En alcance medio o superior, empieza siempre por /plan; en épico, usa la skill de planificación.

| Alcance | Modelo recomendado | Motivo |
|---|---|---|
| Trivial o bajo | Sonnet 5 | Rápido y barato para tareas simples |
| Medio | Sonnet 5 | Buen equilibrio para trabajo estándar |
| Alto | Sonnet 5 para ejecutar y Opus 5 para planificar | Opus para arquitectura, Sonnet para implementar |
| Épico | Opus 5 para el plan y Sonnet 5 para ejecutar | Razonamiento profundo en planes de varias sesiones |

Para alcance alto o épico, divide en prompts secuenciales: uno de investigación y plan; uno por fase de implementación, cada uno cerrado con verificación; y un prompt final de pruebas de integración y revisión sobre todas las fases. Guarda y recupera sesión entre prompts en lugar de arrastrar todo el contexto.

## Formato de salida

Responde con estas cinco secciones:

1. **Diagnóstico del prompt.** Fortalezas; tabla de problemas con impacto y arreglo sugerido; aclaraciones necesarias (si la fase 0 ya respondió una, indícalo en lugar de preguntar).
2. **Componentes recomendados.** Tabla con tipo, componente y para qué: comando, skill, agente y modelo.
3. **Prompt optimizado, versión completa.** En un único bloque de código y listo para copiar: tarea con contexto, pila, invocaciones en el momento correcto del flujo, criterios de aceptación, pasos de verificación y límites. Si se menciona la planificación épica, escribe «usa la skill de planificación para...» y no un comando inexistente.
4. **Prompt optimizado, versión rápida.** Patrón compacto para quien ya conoce el ecosistema.
5. **Justificación de las mejoras.** Tabla de qué se añadió y por qué importa.

Cierra con una nota breve: si no es lo que se buscaba, que digan qué ajustar, o que hagan una petición normal si prefieren ejecución.

## Patrones rápidos

| Intención | Patrón |
|---|---|
| Funcionalidad nueva | /plan de la función. /tdd para implementar. /code-review. /verify. |
| Corrección de fallo | /tdd, prueba que falle primero; arreglar hasta verde; /verify. |
| Refactorización | /refactor-clean del alcance. /code-review. /verify. |
| Investigación | skill search-first sobre el tema; /plan con lo encontrado. |
| Pruebas | /tdd del módulo; /e2e en los flujos críticos; /test-coverage. |
| Revisión | /code-review y después el agente security-reviewer. |
| Documentación | /update-docs. /update-codemaps. |
| Épico | Skill de planificación sobre el objetivo y ejecución por fases con /verify entre ellas. |

## Errores típicos
- Ejecutar la tarea en lugar de devolver el prompt optimizado.
- Optimizar código o rendimiento cuando lo pedido era el prompt.
- Saltarse la detección del proyecto y proponer una pila inventada.
- Generar el prompt sin marcar el contexto que falta o sin preguntar lo crítico.
- Recomendar componentes sin cruzarlos con la intención y el alcance.
- Devolver un prompt que no se puede copiar y pegar tal cual.
- Mezclar varias fases en un solo prompt cuando el alcance es épico.
- Escribir un comando donde el ecosistema solo tiene una skill.
- Cambiar de idioma respecto a la petición original.
- Rellenar con componentes que no existen en el catálogo instalado.

## Checklist antes de entregar
1. ¿Se detectó la pila o se marcó explícitamente como desconocida?
2. ¿La intención está clasificada, con todas las categorías que aplican?
3. ¿El alcance está medido y se indica la orquestación correspondiente?
4. ¿Se listó el contexto faltante y se preguntaron como máximo tres aclaraciones?
5. ¿Los componentes recomendados están cruzados con intención, alcance y pila?
6. ¿El prompt completo incluye contexto, criterios de aceptación, verificación y límites?
7. ¿El prompt está en un único bloque, listo para pegar?
8. ¿Se incluyó la versión rápida y la justificación de cada mejora?
9. ¿La respuesta está en el idioma de la petición?
10. ¿Queda claro que la skill no ejecuta la tarea?

## Continuar el trabajo
- `descubrir-herramientas`: para saber qué hay instalado antes de recomendar componentes.
- `redaccion-tecnica`: si el prompt se convierte en documentación del encargo.
- `automatizacion-procesos`: cuando el encargo es orquestar varios pasos.
- `agent-skill-creator`: si el resultado debe fijarse como skill reutilizable.
- `auditoria-de-codigo`: para los encargos de revisión que salgan del análisis.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `prompt-optimizer-1787987586910` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/prompt-optimizer/SKILL.md
