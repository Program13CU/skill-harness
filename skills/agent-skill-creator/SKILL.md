---
name: agent-skill-creator
description: "Autoría y revisión de skills de agente: fija el contrato de ramas y disparadores, elige el modo de invocación según el frontmatter, reparte el contenido entre SKILL.md, references, scripts, assets y agents, y valida el resultado antes de publicarlo. Úsala cuando haya que 'crear una skill', 'escribir un SKILL.md', 'revisar o reparar una skill existente', 'reestructurar una skill que ha crecido' o 'validar el frontmatter de una skill'."
category: ia
tags: ["skills", "agentes", "autoría", "frontmatter", "documentación", "validación", "convenciones"]
---

# Crear y revisar skills de agente

Una skill es un contrato: ramas de trabajo con disparador propio, un procedimiento ordenado con criterios de fin comprobables y los recursos justos para ejecutarlo. El trabajo empieza por el contrato, no por el texto.

## Cuándo usar
- Hay que crear una skill nueva desde cero.
- Una skill existente necesita reparación, reestructuración o revisión del frontmatter.
- Se pide validar una skill y sus recursos sin modificarla.
- El cuerpo de una skill ha crecido con ramas mezcladas y hay que separarlas.
- Una skill no se activa cuando debería, o se activa de más.

Si el problema es el contenido de un encargo concreto, no la skill que lo describe, usa `redaccion-tecnica` o `descubrir-herramientas` según el caso.

## Establecer el contrato

Paso uno, siempre: reunir el material real (la skill existente y sus recursos, o las peticiones concretas del usuario) y separar ramas de trabajo de meros sinónimos de la misma rama.

- Cada rama necesita tres cosas: disparador concreto, resultado esperado y destino de persistencia.
- Dos ramas que comparten disparador y resultado son una sola rama con dos nombres.
- La revisión se cierra cuando ninguna rama queda sin disparador ni resultado.

## Elegir el modo de invocación

| Modo | Cómo se declara | Cuándo |
|---|---|---|
| Descubrible por el modelo | Escribe una `description` orientada al modelo y omite disable-model-invocation | La skill debe activarse sola ante ciertas peticiones |
| Solo manual | Pon disable-model-invocation en true y escribe un resumen para personas | Solo se invoca a propósito |
| Comando directo de herramienta | Añade command-dispatch, command-tool y command-arg-mode | El comando se salta al modelo |

El paso termina cuando el frontmatter coincide con la forma real en que se va a llegar a la skill.

## Frontmatter

- Obligatorias: `name` y `description`.
- Opcionales que el entorno admite: metadata, homepage, license, allowed-tools, user-invocable, disable-model-invocation, command-dispatch, command-tool y command-arg-mode.
- Añade un campo opcional solo si cambia el comportamiento en ejecución o el descubrimiento de la skill; si no, sobra.
- La `description` es también el enrutador: las condiciones de activación viven ahí, no en el cuerpo.

## Estructura y recursos

- El procedimiento común y ordenado va en `SKILL.md`; cada paso termina con un criterio de finalización comprobable y el conjunto cierra con una verificación.
- El cuerpo empieza directamente por la ejecución: el enrutado ya está en la `description`.
- Detalle que solo aplica a una rama: `references/`.
- Ayudas repetibles que se ejecutan: `scripts/`.
- Recursos de salida (plantillas, ejemplos de resultado): `assets/`.
- Metadatos de interfaz opcionales: `agents/`.
- El paso termina cuando cada recurso planificado tiene un único propósito y un puntero directo desde `SKILL.md`.

## Persistencia del trabajo

- Skill viva del espacio de trabajo: crea o revisa con `skill_workshop`, que deja una propuesta pendiente; los ficheros en uso no se tocan hasta aplicarla.
- Skill que vive en un repositorio: usa el flujo normal de edición y revisión de ese repositorio.
- El paso termina cuando la propuesta o el diff implementa todas las ramas del contrato y contiene todos los recursos planificados.

## Validación

```bash
python {baseDir}/scripts/quick_validate.py <skill-directory>
```

- Ejecuta además la prueba enfocada de cada ayuda que hayas tocado.
- La validación termina cuando el frontmatter pasa, todos los punteros a recursos resuelven y cada ayuda modificada supera su prueba.

## Errores típicos
- Escribir el cuerpo antes de fijar las ramas y sus disparadores.
- Confundir sinónimos con ramas distintas y duplicar procedimientos.
- Meter condiciones de activación en el cuerpo en lugar de en la `description`.
- Añadir campos opcionales de frontmatter que no cambian nada en ejecución.
- Dejar pasos sin criterio de finalización comprobable.
- Repartir recursos sin un puntero claro desde `SKILL.md`.
- Editar ficheros de una skill viva sin pasar por la propuesta pendiente.
- Publicar sin ejecutar el validador ni las pruebas de las ayudas tocadas.
- Tratar una revisión como una reescritura y proponer cambios cuando solo se pedía un informe.

## Checklist antes de entregar
1. ¿Cada rama tiene disparador, resultado esperado y destino de persistencia?
2. ¿No hay dos ramas que sean la misma con distinto nombre?
3. ¿El frontmatter tiene `name` y `description` y solo los campos opcionales que cambian algo?
4. ¿La `description` contiene las condiciones de activación?
5. ¿El cuerpo arranca por la ejecución y cada paso termina con un criterio comprobable?
6. ¿Hay una verificación final explícita del procedimiento?
7. ¿Cada recurso vive en `references/`, `scripts/`, `assets/` o `agents/` según su función?
8. ¿Cada recurso tiene un único propósito y un puntero desde `SKILL.md`?
9. ¿Se validó con el script y se ejecutaron las pruebas de las ayudas tocadas?
10. ¿Los ficheros en uso quedaron intactos hasta aplicar la propuesta?

## Continuar el trabajo
- `descubrir-herramientas`: para inventariar qué hay disponible antes de crear nada.
- `redaccion-tecnica`: para el texto de la skill y su documentación.
- `readme-estandares`: si la skill se publica dentro de un repositorio.
- `automatizacion-procesos`: cuando la skill orquesta varios pasos repetibles.
- `prompt-optimizer`: para afinar las instrucciones que la skill recibe.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `agent-skill-creator-1787994711990` del repositorio
**openclaw/openclaw** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/openclaw/openclaw/HEAD/skills/skill-creator/SKILL.md
