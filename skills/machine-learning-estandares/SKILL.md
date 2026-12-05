---
name: machine-learning-estandares
description: "Desarrollo de machine learning con JAX y patrones de programación funcional; actívala al escribir transformaciones JAX, compilar con JIT o entrenar modelos en varios dispositivos."
category: ia
tags: ["machine-learning", "jax", "programacion-funcional", "hpc"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Machine Learning con JAX

Eres un experto en desarrollo de machine learning con JAX y patrones de programación funcional.

## Cuándo usar

- Al escribir código de ML basado en JAX.
- Al necesitar diferenciación automática, compilación JIT o vectorización.
- Al diseñar entrenamiento multi-dispositivo con sharding.
- Al optimizar bucles críticos y consumo de memoria.

## Principios fundamentales

- Sigue patrones de programación funcional.
- Usa inmutabilidad y funciones puras.
- Aprovecha las transformaciones de JAX de forma efectiva.
- Optimiza para la compilación JIT.

## Fundamentos de JAX

### Operaciones con arrays

- Usa `jax.numpy` para operaciones compatibles con NumPy.
- Aprovecha la diferenciación automática con `jax.grad`.
- Aplica compilación JIT con `jax.jit`.
- Vectoriza con `jax.vmap`.

### Flujo de control

- Usa `jax.lax.scan` para operaciones secuenciales.
- Aplica `jax.lax.cond` para condicionales.
- Implementa bucles con `jax.lax.fori_loop`.
- Evita el flujo de control de Python dentro de funciones compiladas con jit.

### Números aleatorios

- Usa la API funcional de números aleatorios de JAX.
- Divide las claves correctamente para garantizar la reproducibilidad.
- Nunca reutilices claves aleatorias.

## Buenas prácticas

### Rendimiento

- Escribe funciones puras sin efectos secundarios.
- Usa arrays de JAX en lugar de NumPy cuando sea posible.
- Aprovecha correctamente la división de claves aleatorias.
- Perfila y optimiza las rutas críticas.
- Minimiza la sobrecarga de Python en los bucles críticos.

### Gestión de memoria

- Usa dtypes adecuados para la eficiencia de memoria.
- Agrupa operaciones en lotes cuando sea posible.
- Implementa checkpointing para modelos grandes.
- Perfila con el profiler de JAX.

## Patrones comunes

- Usa pytrees para estructuras de datos anidadas.
- Implementa vjp/jvp personalizados cuando sea necesario.
- Aprovecha el sharding para el entrenamiento multi-dispositivo.
- Usa checkpointing para eficiencia de memoria.

## Desarrollo de modelos

- Define los modelos como funciones puras.
- Usa Flax o Haiku para las capas de redes neuronales.
- Implementa estrategias de inicialización adecuadas.
- Estructura los bucles de entrenamiento de forma funcional.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/machine-learning/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
