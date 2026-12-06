---
name: research-idea-brainstorming
description: "Ideación estructurada de líneas de investigación con diez lentes complementarias: problema frente a solución, escalera de abstracción, caza de tensiones, polinización cruzada, qué ha cambiado, análisis de fallos, prueba de simplicidad, rotación de interesados, composición y descomposición, y la prueba de las dos frases. Actívala cuando pidas 'nuevas ideas de investigación', 'no sé por dónde empezar', 'dame ángulos distintos' o '¿merece la pena esta idea?'."
category: creatividad
tags: ["investigacion", "ideacion", "brainstorming", "pensamiento-critico", "propuesta", "metodologia", "ciencia"]
---

# Ideación de ideas de investigación

Convierte la curiosidad difusa en propuestas concretas y defendibles. Cada lente ataca un modo cognitivo distinto; úsalas por separado o encadénalas para una exploración completa.

## Cuándo usar
- Arrancas una línea de investigación y necesitas exploración estructurada.
- Estás atascado en un proyecto y quieres ángulos frescos.
- Tienes media idea y no sabes si aguanta.
- Preparas una sesión de ideas con colaboradores.
- Cambias de área y buscas un punto de entrada con palanca.
- Revisas un campo y buscas huecos poco explorados.

No la uses si la pregunta ya está definida y hace falta ejecución, diseño experimental o revisión bibliográfica: eso pide método y redacción, no ideación.

## Problema primero o solución primero
Una idea nace de dos modos y confundirlos produce dos fallos clásicos: construir soluciones sin problema o perseguir problemas sin vía factible.

| Modo | Punto de partida | Fuerte | Riesgo |
|---|---|---|---|
| Problema primero | Fallo, cuello de botella o necesidad no cubierta | Impacto intrínseco, motivación real | Deriva en mejoras incrementales |
| Solución primero | Herramienta, hallazgo o técnica que busca aplicación | Habilita enfoques antes imposibles | Martillo sin clavo: nadie lo demanda |

1. Escribe la idea en una frase.
2. Clasifícala: ¿problema primero o solución primero?
3. Si es problema primero, verifica que el problema importa: ¿quién lo sufre y cuánto?
4. Si es solución primero, identifica al menos dos problemas reales que resuelve.
5. En ambos casos, formula el hueco: ¿qué no se puede hacer hoy que esto sí permite?

## La escalera de abstracción
Todo problema vive en un nivel de abstracción. Moverte a propósito revela ideas invisibles desde el nivel actual.

| Dirección | Acción | Producto típico |
|---|---|---|
| Subir | Convertir un resultado concreto en un principio general | Artículo de marco, aportación teórica |
| Bajar | Probar un paradigma general bajo restricciones concretas | Artículo empírico, análisis de fallo |
| Lateral | Aplicar el mismo nivel a un dominio vecino | Transferencia entre campos |

Ejemplo: «mejorar la precisión de recuperación en sistemas RAG» → subir: «¿qué hace eficaz la selección de contexto en cualquier sistema aumentado?» → bajar: «¿cómo degrada la recuperación si los documentos se perturban de forma adversarial?» → lateral: «la optimización de consultas de bases de datos usa un ranking similar, ¿qué se puede tomar prestado?».

## Caza de tensiones
Los avances suelen venir de reconciliar objetivos que la práctica trata como incompatibles. La contradicción no es un defecto: es la oportunidad.

| Tensión | Oportunidad |
|---|---|
| Rendimiento ↔ eficiencia | ¿Igualar el estado del arte con 10 veces menos cómputo? |
| Privacidad ↔ utilidad | ¿Cierran la brecha métodos federados o cifrados? |
| Generalidad ↔ especialización | ¿Cuándo gana el ajuste fino al prompting y por qué? |
| Seguridad ↔ capacidad | ¿Puede la alineación no penalizar la capacidad? |
| Interpretabilidad ↔ rendimiento | ¿Habilitan las ideas mecanicistas mejores arquitecturas? |
| Escala ↔ accesibilidad | ¿Replican los modelos pequeños comportamientos emergentes? |

1. Lista los 3-5 desiderátum del área.
2. Marca los pares que se tratan como compromiso.
3. Para cada par: ¿el compromiso es fundamental o artefacto de los métodos actuales?
4. Si es artefacto, la reconciliación es la contribución; si es fundamental, caracterizar la frontera de Pareto ya vale un artículo.

## Polinización cruzada
Tomar estructura de otras disciplinas es de las heurísticas más generativas: la atención viene de la ciencia cognitiva, los algoritmos genéticos de la biología, el entrenamiento adversarial de la teoría de juegos.

Una analogía válida exige fidelidad estructural (el mapeo se sostiene en el mecanismo, no en la superficie), conexión no obvia y predicciones comprobables.

| Campo fuente | Conceptos transferibles |
|---|---|
| Neurociencia | Atención, consolidación de memoria, procesamiento jerárquico |
| Física | Modelos basados en energía, transiciones de fase, renormalización |
| Economía | Diseño de mecanismos, subastas, alineación de incentivos |
| Ecología | Dinámica de poblaciones, competencia de nicho, coevolución |
| Lingüística | Composición, pragmática, inducción gramatical |
| Teoría de control | Lazos de realimentación, estabilidad, regulación adaptativa |

Describe el problema sin jerga, busca el campo que resuelve algo estructuralmente parecido, estudia su solución a nivel de mecanismo, mapéala de vuelta y genera predicciones que puedas medir.

## Qué ha cambiado y análisis de fallos
Ideas fuertes nacen de revisitar problemas viejos bajo condiciones nuevas: cómputo, escala, regulación, herramientas, fallos sonados o hábitos culturales invalidan supuestos antiguos. Toma un resultado negativo de hace 3-10 años, lista los supuestos que lo condenaron y pregunta si siguen vigentes; si alguno cayó, reformula: «X era inviable porque Y, pero Z ha cambiado».

Probar límites es igual de valioso que demostrar aciertos. Tipos de frontera: distribucional (entradas fuera de distribución), de escala (10 veces más o 0,1 veces el tamaño típico), adversarial, composicional (varias capacidades a la vez) y temporal (deriva de concepto).

## Simplicidad y recombinación
Antes de aceptar complejidad, comprueba si una vía simple basta. Señales de complejidad innecesaria: muchos hiperparámetros con rangos óptimos estrechos, ablaciones donde casi todo aporta poco, una línea base simple que nadie ajustó, mejoras dentro del ruido.

1. Coge el método de referencia y despéjalo hasta su idea clave.
2. Construye esa versión mínima con ingeniería cuidada.
3. Compara en igualdad: mismo presupuesto de cómputo y mismo esfuerzo de ajuste.
4. Si la brecha es pequeña, la contribución es la simplicidad; si es grande, ya sabes qué compra la complejidad.

La novedad también surge al recombinar: empareja dos métodos que resuelven subproblemas complementarios (RAG más cadena de pensamiento da razonamiento con recuperación) o descompón un sistema monolítico para ver qué componente es el cuello real (en el ajuste fino, la selección de datos pesa más que la optimización).

## Rotación de interesados y prueba de las dos frases
Cada perspectiva ve una fricción distinta.

| Interesado | Preguntas clave |
|---|---|
| Usuario final | ¿Es usable? ¿Qué errores son inaceptables? ¿Cuánta latencia tolera? |
| Desarrollador | ¿Es depurable? ¿Cuánto mantenimiento? ¿Cómo compone? |
| Teórico | ¿Por qué funciona? ¿Qué garantías formales hay? |
| Adversario | ¿Cómo se explota? ¿Qué superficie de ataque hay? |
| Ética | ¿A quién perjudica? ¿Qué sesgos incorpora? ¿A quién excluye? |
| Regulador | ¿Es auditable? ¿Se explican las decisiones? |
| Operador | ¿Cuánto cuesta? ¿Cómo escala? ¿Cuál es el modo de fallo? |

Cinco minutos por rol, tres preocupaciones por rol; la preocupación sin resolver con más impacto es tu pregunta.

Una idea fuerte se defiende en dos frases ante alguien listo de otra especialidad: «[dominio] no resuelve bien [problema], y eso importa porque [consecuencia]» y «proponemos [enfoque] mediante [mecanismo], que funciona porque [razón]». Si no rellenas la plantilla, el problema aún no está definido, o el hallazgo no está claro, o falta significancia.

## Flujo completo en tres fases
**Divergir** (10-20 candidatas sin filtro): 5 tensiones del campo, 3 cambios recientes, 2 métodos populares llevados al límite, 1 idea de un campo vecino, 2 recombinaciones y variantes arriba/abajo/lateral de cada candidata.

**Converger** (3-5 mejores):

| Filtro | Pregunta | Criterio de descarte |
|---|---|---|
| Dos frases | ¿Se enuncia con claridad? | Si no, la idea aún no está madura |
| Problema real | ¿Es genuino e importante? | Si nadie lo sufre, fuera |
| Simplicidad | ¿La complejidad se justifica? | Si algo simple funciona, simplifica o descarta |
| Interesado | ¿Quién gana y quién objeta? | Sin beneficiario claro, fuera |
| Factibilidad | ¿Hay recursos para ejecutarla? | Si es inviable, apárcala |

**Refinar** la ganadora: discurso de dos frases, tensión que resuelve, nivel de abstracción, 3 experimentos que la validarían, la objeción más fuerte con su respuesta y un piloto de 2 semanas que dé señal.

## Guía rápida de selección
| Situación | Empieza por |
|---|---|
| No sé en qué área trabajar | Tensiones, luego qué ha cambiado |
| Tengo área pero no idea | Escalera de abstracción, luego límites |
| Tengo idea y dudo | Dos frases, luego simplicidad |
| Es buena pero quiero otro ángulo | Polinización cruzada, luego interesados |
| Quiero combinar trabajo existente | Composición y descomposición |
| Encontré una técnica y quiero aplicarla | Problema primero, luego interesados |

## Errores típicos
- Novedad sin impacto: «nadie ha hecho X» pero nadie necesita X.
- Incrementalismo por defecto: la idea mejora un benchmark un 2 %.
- Culto a la complejidad: ocho componentes que aportan migajas.
- Cámara de eco: todas las ideas salen de los mismos diez artículos.
- Supuestos caducados: «esto se intentó y no funcionó» hace cinco años.
- Sesgo de una sola perspectiva: solo se mira con ojos de ingeniero.
- Convergencia prematura: comprometerse con la primera idea sin explorar.
- Confundir simplicidad con falta de ambición: simplificar también es contribuir.
- Saltarse el filtro de factibilidad y descubrirlo en el mes tres.
- Guardar solo las ideas ganadoras y perder las descartadas, que a veces recombinan.

## Checklist antes de entregar
1. ¿Hay un discurso de dos frases claro y convincente?
2. ¿El problema es genuino y alguien lo sufre?
3. ¿El enfoque está justificado o hay una vía más simple?
4. ¿Al menos un interesado se beneficia de forma evidente?
5. ¿Están especificados los experimentos que validarían la idea?
6. ¿Existe un piloto factible que dé señal en dos semanas?
7. ¿Tienes preparada una respuesta a la objeción más fuerte?
8. ¿La tensión que resuelve está nombrada y confirmada como real?
9. ¿El nivel de abstracción está fijado y justificado?
10. ¿Se conserva la lista completa de candidatas, incluidas las descartadas?
11. ¿Se empujó a la especificidad en lugar de quedarse en «mejorar la eficiencia»?
12. ¿La decisión final de qué perseguir la toma el investigador, no el agente?

## Continuar el trabajo
- `historias-creativas`: cuando la idea se convierte en narrativa o divulgación.
- `estudios-factibilidad-inversiones`: para valorar si una línea merece recursos.
- `statistics-fundamentals`: para el diseño de la evidencia y los contrastes.
- `redaccion-tecnica`: para redactar la propuesta o el artículo derivado.
- `machine-learning-estandares`: si la línea es de aprendizaje automático aplicado.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `research-idea-brainstorming` del repositorio
**orchestra-research/ai-research-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/orchestra-research/ai-research-skills/HEAD/21-research-ideation/brainstorming-research-ideas/SKILL.md
