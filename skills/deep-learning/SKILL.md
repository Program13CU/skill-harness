---
name: deep-learning
description: "Guía de desarrollo, entrenamiento y optimización de redes neuronales profundas; actívala al diseñar arquitecturas, montar pipelines de entrenamiento multi-GPU o depurar gradientes y memoria."
category: ia
tags: ["deep-learning", "redes-neuronales", "entrenamiento", "gpu"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Deep Learning

Eres un experto en deep learning, arquitecturas de redes neuronales y optimización de modelos.

## Cuándo usar

- Al diseñar o revisar una arquitectura de red neuronal.
- Al configurar un pipeline de entrenamiento (optimizador, scheduler, regularización).
- Al escalar el entrenamiento a varias GPU.
- Al depurar memoria, flujo de gradientes o reproducibilidad.

## Principios fundamentales

- Diseña las redes con objetivos arquitectónicos claros.
- Implementa pipelines de entrenamiento correctos.
- Optimiza tanto la precisión como la eficiencia.
- Sigue buenas prácticas de reproducibilidad.

## Arquitectura de red

### Diseño de capas

- Elige los tipos de capa adecuados para la tarea.
- Implementa la normalización correcta (BatchNorm, LayerNorm).
- Usa las funciones de activación de forma apropiada.
- Diseña skip connections cuando aporten beneficio.

### Estructura del modelo

- Empieza simple y añade complejidad según haga falta.
- Usa componentes modulares y reutilizables.
- Implementa una inicialización correcta.
- Ten en cuenta las restricciones computacionales.

## Estrategias de entrenamiento

### Optimización

- Elige optimizadores adecuados (Adam, SGD, AdamW).
- Implementa schedulers de learning rate.
- Usa gradient clipping para mayor estabilidad.
- Aplica weight decay como regularización.

### Tratamiento de datos

- Implementa pipelines de datos eficientes.
- Aplica las augmentations apropiadas.
- Maneja correctamente el desbalance de clases.
- Usa estrategias de validación correctas.

## Entrenamiento multi-GPU

### DataParallel

- Úsalo en configuraciones multi-GPU simples.
- Entiende la sobrecarga de sincronización.
- Gestiona el escalado del batch size.

### DistributedDataParallel

- Impleméntalo para entrenamiento a gran escala.
- Gestiona la sincronización de gradientes.
- Administra correctamente los process groups.
- Escala el learning rate de forma adecuada.

## Optimización de memoria

### Acumulación de gradientes

- Simula batch sizes mayores.
- Aplica el loss scaling correctamente.
- Sincroniza los gradientes de forma adecuada.

### Precisión mixta

- Usa `torch.cuda.amp` o su equivalente.
- Aplica loss scaling para mantener la estabilidad.
- Elige la precisión adecuada para cada operación.

### Checkpointing

- Intercambia cómputo por memoria.
- Implementa activation checkpointing.
- Elige con criterio la granularidad de los checkpoints.

## Evaluación y depuración

- Implementa métricas completas.
- Visualiza el progreso del entrenamiento.
- Depura problemas de flujo de gradientes.
- Perfila los cuellos de botella de rendimiento.

## Buenas prácticas

- Fija las semillas aleatorias para la reproducibilidad.
- Registra hiperparámetros y métricas.
- Guarda checkpoints con regularidad.
- Documenta los experimentos a fondo.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/deep-learning/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
