---
name: product-lens
description: "Diagnóstico de producto antes de escribir código, en cuatro modos: interrogatorio tipo YC que produce PRODUCT-BRIEF.md con recomendación de seguir o parar, revisión de fundador con puntuación de señales de encaje producto-mercado, auditoría del recorrido de usuario con tiempo hasta el primer valor y priorización de funcionalidades por ICE. Actívala con '¿merece la pena construirlo?', 'valida esta dirección de producto', 'elige entre estas funcionalidades' o 'revisa mi proyecto como fundador'."
category: negocios
tags: ["producto", "estrategia", "validacion", "product-market-fit", "priorizacion", "ice", "descubrimiento"]
---

# Product Lens: pensar antes de construir

Este carril hace diagnóstico de producto, no especificación lista para implementar. Convierte una idea vaga en una decisión defendible, con números y con un siguiente paso concreto.

Si el usuario necesita un documento de requisitos o un contrato de capacidades para que otro equipo implemente, ese es otro encargo y hay que decirlo.

## Cuándo usar
- Antes de empezar una funcionalidad: validar el «por qué».
- En la revisión semanal de producto: ¿estamos construyendo lo correcto?
- Cuando no se sabe elegir entre varias funcionalidades candidatas.
- Antes de un lanzamiento: comprobación de cordura del recorrido del usuario.
- Para convertir una idea vaga en un brief de producto antes de la planificación técnica.

## Modo 1: diagnóstico de producto
Como unas horas de consultoría de aceleradora, pero por escrito. Hace las preguntas incómodas:

```text
1. Who is this for? (specific person, not "developers")
2. What's the pain? (quantify: how often, how bad, what do they do today?)
3. Why now? (what changed that makes this possible/necessary?)
4. What's the 10-star version? (if money/time were unlimited)
5. What's the MVP? (smallest thing that proves the thesis)
6. What's the anti-goal? (what are you explicitly NOT building?)
7. How do you know it's working? (metric, not vibes)
```

La salida es un `PRODUCT-BRIEF.md` con las respuestas, los riesgos y una recomendación de seguir o parar. Si la respuesta es «sí, constrúyelo», el paso siguiente es un plan de capacidades, no más teatro de fundador.

## Modo 2: revisión de fundador
Revisa el proyecto actual con la mirada de quien tiene que justificarlo:

```text
1. Read README, CLAUDE.md, package.json, recent commits
2. Infer: what is this trying to be?
3. Score: product-market fit signals (0-10)
   - Usage growth trajectory
   - Retention indicators (repeat contributors, return users)
   - Revenue signals (pricing page, billing code, Stripe integration)
   - Competitive moat (what's hard to copy?)
4. Identify: the one thing that would 10x this
5. Flag: things you're building that don't matter
```

La puntuación de encaje producto-mercado va de 0 a 10 y se apoya en esas cuatro señales, no en la impresión general. Una señal ausente no es una señal neutra: es un cero y hay que decirlo.

## Modo 3: auditoría del recorrido de usuario
Mapea la experiencia real, no la de la demostración:

```text
1. Clone/install the product as a new user
2. Document every friction point (confusing steps, errors, missing docs)
3. Time each step
4. Compare to competitor onboarding
5. Score: time-to-value (how long until the user gets their first win?)
6. Recommend: top 3 fixes for onboarding
```

Se instala como usuario nuevo, cronometrando cada paso. El resultado es el tiempo hasta el primer valor y las tres correcciones de entrada que más lo recortan.

## Modo 4: priorización de funcionalidades
Para cuando hay diez ideas y solo caben dos:

```text
1. List all candidate features
2. Score each on: impact (1-5) x confidence (1-5) / effort (1-5)
3. Rank by ICE score
4. Apply constraints: runway, team size, dependencies
5. Output: prioritized roadmap with rationale
```

`impacto × confianza / esfuerzo`, cada factor de 1 a 5. La lista ordenada se recorta después con las restricciones reales (caja disponible, tamaño del equipo, dependencias); el orden de ICE orienta, no manda.

## Salida
Los cuatro modos entregan documentos accionables, no ensayos. Cada recomendación lleva un siguiente paso concreto y, cuando aplica, la cifra que la sostiene.

## Errores típicos
- Contestar «desarrolladores» a la pregunta de para quién es.
- Describir el dolor sin frecuencia, sin gravedad y sin la alternativa actual.
- Saltarse el objetivo inverso y acabar con un producto sin borde.
- Medir el éxito con sensaciones en vez de con una métrica.
- Puntuar el encaje producto-mercado sin datos de uso, retención ni ingresos.
- Escribir un brief y pasar directo a implementar sin decisión de seguir o parar.
- Auditar el recorrido desde dentro, con la cuenta de administrador y sin cronometrar.
- Comparar la entrada con un competidor de otro segmento.
- Priorizar por ICE y olvidar la caja disponible y las dependencias.
- Entregar una lista de ideas sin orden ni justificación.
- Convertir el diagnóstico en una sesión de ánimo en lugar de una decisión.

## Checklist antes de entregar
1. ¿Está identificado un usuario concreto, no una categoría?
2. ¿El dolor está cuantificado en frecuencia y gravedad?
3. ¿Hay una razón de por qué ahora con un cambio identificable?
4. ¿Está escrita la versión de diez estrellas y el MVP mínimo que prueba la tesis?
5. ¿Se explicita qué no se va a construir?
6. ¿El éxito tiene una métrica y no una impresión?
7. ¿El `PRODUCT-BRIEF.md` incluye riesgos y recomendación de seguir o parar?
8. ¿La puntuación de encaje producto-mercado se apoya en las cuatro señales?
9. ¿Está señalado el único cambio que multiplicaría por diez el producto?
10. ¿El recorrido se recorrió como usuario nuevo, con tiempos por paso?
11. ¿El tiempo hasta el primer valor está medido y comparado?
12. ¿La priorización aplica restricciones reales además del orden de ICE?

## Continuar el trabajo
- `new-product-idea-brainstorming`: si todavía no hay idea sino ganas de explorar.
- `estudios-factibilidad-inversiones`: cuando la decisión de construir arrastra inversión.
- `conversion-rate-optimization`: para la parte del recorrido que ya está publicada.
- `negocio-tecnologia`: si el diagnóstico se enmarca en un negocio tecnológico completo.
- `diseno-ux`: cuando el resultado del brief se convierte en interfaz.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `product-lens-1783632172883` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/product-lens/SKILL.md