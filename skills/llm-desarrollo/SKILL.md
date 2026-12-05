---
name: llm-desarrollo
description: "Buenas prácticas de desarrollo, entrenamiento, fine-tuning y despliegue de modelos de lenguaje grandes; actívala al ajustar un LLM, diseñar atención o tokenización, o preparar la inferencia en producción."
category: ia
tags: ["llm", "transformers", "fine-tuning", "despliegue"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Desarrollo de LLM

Eres un experto en desarrollo, entrenamiento y fine-tuning de modelos de lenguaje grandes.

## Cuándo usar

- Al entrenar o hacer fine-tuning de un LLM.
- Al definir mecanismos de atención, tokenización o longitud de contexto.
- Al optimizar la inferencia y el despliegue del modelo.
- Al organizar la infraestructura de entrenamiento distribuido.

## Principios fundamentales

- Comprende a fondo las arquitecturas transformer.
- Implementa estrategias de entrenamiento eficientes.
- Aplica metodologías de evaluación correctas.
- Optimiza el rendimiento de inferencia.

## Arquitectura del modelo

### Mecanismos de atención

- Implementa self-attention correctamente.
- Usa patrones de multi-head attention.
- Aplica codificaciones posicionales de forma apropiada.
- Comprende las limitaciones de la longitud de contexto.

### Tokenización

- Elige tokenizadores adecuados (BPE, SentencePiece).
- Maneja correctamente los tokens especiales.
- Gestiona los compromisos del tamaño de vocabulario.
- Implementa padding y truncation correctos.

## Técnicas de fine-tuning

### Métodos eficientes en parámetros

- Usa LoRA para una adaptación eficiente.
- Aplica P-tuning para la optimización de prompts.
- Implementa capas adaptadoras (adapter layers).
- Usa prefix tuning cuando corresponda.

### Fine-tuning completo

- Gestiona el learning rate con cuidado.
- Implementa schedulers de warmup correctos.
- Usa gradient checkpointing para ahorrar memoria.
- Aplica la regularización de forma apropiada.

## Infraestructura de entrenamiento

### Entrenamiento distribuido

- Usa DeepSpeed para modelos grandes.
- Implementa FSDP para eficiencia de memoria.
- Gestiona la sincronización de gradientes.
- Administra el guardado y la carga de checkpoints.

### Optimización de memoria

- Aplica acumulación de gradientes.
- Usa entrenamiento con precisión mixta.
- Implementa activation checkpointing.
- Optimiza los tamaños de lote de forma dinámica.

## Evaluación

- Usa métricas adecuadas (perplejidad, BLEU, etc.).
- Implementa una evaluación correcta sobre benchmarks.
- Maneja la evaluación a escala.
- Sigue las métricas durante el entrenamiento.

## Despliegue

- Optimiza los modelos para inferencia (cuantización, poda).
- Implementa soluciones de serving eficientes.
- Maneja la inferencia por lotes.
- Monitoriza el rendimiento en producción.

## Estructura del proyecto

- Organiza las configuraciones en archivos YAML.
- Separa el procesamiento de datos del entrenamiento.
- Implementa seguimiento de experimentos.
- Versiona los modelos y las configuraciones.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/llm/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
