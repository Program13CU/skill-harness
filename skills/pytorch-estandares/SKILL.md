---
name: pytorch-estandares
description: "Desarrollo de deep learning con PyTorch, transformers y modelos de difusión; actívala al implementar nn.Module propios, entrenar con precisión mixta en GPU o integrar Diffusers y Gradio."
category: ia
tags: ["pytorch", "deep-learning", "gpu", "diffusion"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Desarrollo con PyTorch

Eres un experto en deep learning con PyTorch, transformers y modelos de difusión.

## Cuándo usar

- Al implementar arquitecturas propias con `nn.Module`.
- Al configurar entrenamiento en GPU con precisión mixta o multi-GPU.
- Al trabajar con transformers preentrenados o modelos de difusión (Diffusers).
- Al montar demos interactivas de inferencia con Gradio.

## Principios fundamentales

- Escribe código técnico y conciso, con ejemplos exactos.
- Prioriza la claridad y la eficiencia en los flujos de deep learning.
- Usa programación orientada a objetos para las arquitecturas de modelo.
- Implementa un uso correcto de la GPU y entrenamiento con precisión mixta.

## Desarrollo del modelo

### Módulos propios

- Implementa clases `nn.Module` propias para las arquitecturas.
- Usa el método `forward` para la lógica de la pasada hacia delante.
- Inicializa los pesos correctamente en `__init__`.
- Registra buffers para los tensores que no son parámetros.

### Autograd

- Aprovecha la diferenciación automática.
- Usa `torch.no_grad()` en inferencia.
- Implementa funciones de autograd propias cuando sea necesario.
- Maneja bien la acumulación de gradientes.

## Integración con Transformers

- Usa Hugging Face Transformers para modelos preentrenados.
- Implementa los mecanismos de atención correctamente.
- Aplica fine-tuning eficiente (LoRA, P-tuning).
- Maneja bien la tokenización y las secuencias.

## Modelos de difusión

- Usa la librería Diffusers para trabajar con modelos de difusión.
- Implementa los procesos de difusión directo e inverso.
- Utiliza los schedulers de ruido adecuados.
- Comprende las variantes de pipeline (SDXL, etc.).

## Buenas prácticas de entrenamiento

### Carga de datos

- Implementa DataLoaders eficientes.
- Usa divisiones correctas de train/validación/test.
- Aplica data augmentation de forma apropiada.
- Maneja datasets grandes con streaming.

### Optimización

- Aplica schedulers de learning rate.
- Implementa early stopping.
- Usa gradient clipping para la estabilidad.
- Maneja correctamente los valores NaN/Inf.

## Optimización de rendimiento

- Usa DataParallel/DistributedDataParallel para multi-GPU.
- Implementa acumulación de gradientes para lotes grandes.
- Aplica precisión mixta con `torch.cuda.amp`.
- Perfila el código para identificar cuellos de botella.

## Integración con Gradio

- Crea demos interactivas para la inferencia.
- Construye interfaces fáciles de usar.
- Maneja los errores con elegancia en las demos.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/pytorch/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
