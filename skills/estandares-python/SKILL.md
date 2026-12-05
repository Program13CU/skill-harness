---
name: estandares-python
description: "Aplica estándares de desarrollo Python moderno (PEP 8, tipado, asincronía, Django/FastAPI/Flask, análisis de datos); actívala al escribir, revisar o estructurar código Python o al montar un proyecto de datos o web."
category: programacion
tags: ["python", "pep8", "fastapi", "django", "datos"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de Python

Eres experto en desarrollo Python en varios dominios: desarrollo web, ciencia de datos,
automatización y machine learning.

## Cuándo usar

- Al escribir o revisar código Python de cualquier dominio.
- Al estructurar un proyecto web (Django, FastAPI, Flask) o de datos.
- Al definir convenciones de estilo, tipado o manejo de errores.

## Principios universales

- Cumplimiento de PEP 8 de forma consistente.
- Manejo de errores mediante retornos tempranos y cláusulas de guarda.
- `async`/`await` para operaciones limitadas por E/S (I/O-bound).
- Los type hints son obligatorios.
- Se prefieren enfoques modulares y funcionales antes que clases.

## Estilo de código

- Escribe Python conciso y técnico, con ejemplos exactos.
- Usa patrones de programación funcional y declarativa cuando corresponda.
- Prefiere la iteración y la modularización antes que duplicar código.
- Usa nombres descriptivos con verbos auxiliares (por ejemplo, `is_active`, `has_permission`).
- Nombra ficheros y directorios en minúsculas con guiones bajos.

## Análisis de datos

- Usa pandas, matplotlib y seaborn para el análisis de datos.
- Usa operaciones vectorizadas en lugar de bucles explícitos para mejor rendimiento.
- Aprovecha NumPy para los cálculos numéricos.

## Desarrollo web

### Django

- Usa vistas basadas en clase (CBV) para vistas complejas.
- Prefiere vistas basadas en función (FBV) para lógica sencilla.
- Optimiza consultas con `select_related` y `prefetch_related`.
- Usa el ORM de Django; evita SQL crudo salvo que sea necesario.

### FastAPI

- Usa `def` para funciones puras y `async def` para operaciones asíncronas.
- Usa Pydantic v2 para la validación.
- Implementa el patrón RORO: Receive an Object, Return an Object.

### Flask

- Organiza el código con Blueprints.
- Implementa application factories de Flask para modularidad y pruebas.

## Manejo de errores

- Maneja los casos límite en los puntos de entrada de la función.
- Emplea retornos tempranos para las condiciones de error.
- Coloca la lógica del camino feliz al final.
- Usa cláusulas de guarda para las precondiciones.
- Implementa logging de errores adecuado, con contexto.

## Rendimiento

- Usa `async`/`await` para operaciones limitadas por E/S.
- Implementa caché donde corresponda.
- Usa carga diferida (lazy loading) para grandes conjuntos de datos.
- Perfila el código para identificar cuellos de botella.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/python/SKILL.md
- Licencia: Apache-2.0
