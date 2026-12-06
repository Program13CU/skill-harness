---
name: new-product-idea-brainstorming
description: "Ideación estructurada de funcionalidades para un producto nuevo en descubrimiento inicial: genera quince ideas concretas desde las perspectivas de product manager, diseñador e ingeniero, las prioriza por valor, velocidad de validación y diferenciación, y entrega las cinco mejores con su razonamiento y las suposiciones a comprobar. Actívala cuando el usuario diga 'hagamos brainstorming de ideas para un producto nuevo', 'explora funcionalidades para esta idea de startup', 'ideación inicial de producto' o 'por dónde empiezo a construir'."
category: creatividad
tags: ["producto", "ideacion", "descubrimiento", "brainstorming", "priorizacion", "startup", "validacion", "pm"]
---

# Ideación de producto nuevo

## Cuándo usar

- Arrancar el descubrimiento inicial de un producto que todavía no existe: visión, modelo de negocio y validación de mercado.
- Explorar funcionalidades para una idea de startup sin partir de un backlog previo.
- Generar ideas desde tres oficios distintos y quedarse con las que se pueden validar antes.
- Frases que la activan: "hagamos brainstorming para el producto nuevo", "explora funcionalidades para esta idea", "ideación inicial", "no sé qué construir primero".

Si el encargo es ordenar un backlog vivo, medir adopción de un producto ya en producción o redactar el documento final de producto, esto no es la skill adecuada: pasa a `redaccion-tecnica`, a `crm-client-lifecycle` o a `estudios-factibilidad-inversiones` según el caso.

## Descubrimiento inicial frente a descubrimiento continuo

| | Descubrimiento inicial | Descubrimiento continuo |
|---|---|---|
| Pregunta | ¿el producto debe existir? | ¿cómo mejora el producto vivo? |
| Foco | visión, modelo de negocio y validación de mercado | aprendizaje e iteración en paralelo a la entrega |
| Momento | antes de construir | durante toda la vida del producto |
| Esta skill | sí | no |

## Contexto mínimo antes de idear

1. Concepto de producto en una frase: qué es y para quién.
2. Segmento objetivo: a quién se dirige primero.
3. Resultado esperado por el usuario: qué quiere conseguir cuando usa el producto.
4. Si el usuario aporta ficheros (investigación de mercado, análisis competitivo), léelos antes de generar nada.
5. Si falta contexto de mercado, usa búsqueda web para cubrir el hueco antes de idear.

## Ideación desde tres perspectivas

| Perspectiva | Enfoque | Pregunta guía |
|---|---|---|
| Product manager | encaje de mercado, creación de valor y ventaja competitiva | ¿por qué alguien paga por esto? |
| Diseñador de producto | experiencia de usuario, onboarding y engagement | ¿cómo llega el usuario al primer valor? |
| Ingeniero de software | innovación técnica, integraciones de API y capacidades de plataforma | ¿qué habilita la tecnología que antes no era posible? |

Cinco ideas por perspectiva, quince en total, cada una concreta y enunciada como funcionalidad, no como deseo.

## Priorización de las cinco mejores

| Criterio | Pregunta | Peso en producto nuevo |
|---|---|---|
| Entrega de valor núcleo | ¿resuelve el problema principal? | alto |
| Velocidad de validación | ¿se puede probar rápido? | alto |
| Potencial de diferenciación | ¿se distingue de lo que ya existe? | alto |

- Con un producto que aún no está en el mercado, estos tres criterios pesan más que el ajuste fino o el coste de implementación.
- La selección es de cinco ideas sobre las quince, no de cinco por perspectiva.
- Cada idea que no entra en el top cinco se descarta explícitamente, sin dejarla en una lista de deseos.

## Ficha de idea priorizada

Por cada idea seleccionada:

1. Nombre de la idea, en una línea.
2. Razonamiento: por qué entra en el top cinco y a qué criterio responde.
3. Suposiciones clave a comprobar, cada una enunciada de forma que se pueda confirmar o refutar.
4. Perspectiva de la que procede (producto, diseño o ingeniería).

## Documento de salida

Guarda el resultado como documento Markdown cuando el volumen lo justifique; si no, la respuesta en el chat vale.

```markdown
# Ideas para <producto>
## Contexto
- Concepto, segmento y resultado esperado
## Quince ideas
### Producto / Diseno / Ingenieria
## Top cinco priorizadas
### <idea>
- Razonamiento:
- Suposiciones a comprobar:
## Descartadas y por que
```

## Errores típicos

- Mezclar descubrimiento inicial con mejoras de un producto ya lanzado.
- Idear sin segmento objetivo ni resultado esperado definidos.
- Generar ideas desde una sola perspectiva y llamarlo ideación multifunción.
- Entregar más de cinco ideas priorizadas y diluir la decisión.
- Priorizar por facilidad de implementación cuando el producto todavía no está validado.
- Aceptar ideas sin ninguna suposición que se pueda comprobar.
- Ignorar los ficheros de mercado que aportó el usuario y repetir lo que ya estaba escrito.
- Dejar la salida solo en el chat cuando el volumen pedía un documento.

## Checklist antes de entregar

1. ¿Están confirmados el concepto, el segmento y el resultado esperado?
2. ¿Se leyeron los ficheros aportados antes de idear?
3. ¿Hay cinco ideas por cada una de las tres perspectivas?
4. ¿Se seleccionaron cinco ideas en total, no cinco por perspectiva?
5. ¿Cada idea priorizada explica por qué entra?
6. ¿Cada idea priorizada lleva al menos una suposición comprobable?
7. ¿Los criterios aplicados son valor núcleo, velocidad de validación y diferenciación?
8. ¿Aparecen explícitamente las ideas descartadas y el motivo?
9. ¿La salida queda como documento cuando el volumen lo justifica?
10. ¿Se derivó a otra skill si el encargo era de otro tipo?

## Continuar el trabajo

- `estudios-factibilidad-inversiones` para contrastar la oportunidad con números.
- `negocio-tecnologia` para aterrizar el modelo y el segmento del sector.
- `crm-client-lifecycle` cuando el producto ya tiene usuarios y toca medir adopción.
- `redaccion-tecnica` para convertir la ideación en documento formal.
- `proposal-generation` si la idea se convierte en propuesta para un cliente.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `new-product-idea-brainstorming` del repositorio
**phuryn/pm-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/phuryn/pm-skills/HEAD/pm-product-discovery/skills/brainstorm-ideas-new/SKILL.md
