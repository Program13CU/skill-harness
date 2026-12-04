---
name: modelos-ia-entrenamiento
description: "Disena, entrena y evalua modelos de IA bajo parametros concretos: preparar dataset, elegir entre prompt, RAG y fine-tuning, fijar hiperparametros, medir y evitar sobreajuste. Usala al crear un modelo propio, ajustar uno existente o decidir si de verdad hace falta entrenar."
category: datos
tags: ["ia", "entrenamiento", "fine-tuning", "dataset", "rag", "evaluacion", "hiperparametros"]
---

# Entrenamiento y creacion de modelos de IA

## Cuando usar
- Hay que crear un modelo para una tarea concreta.
- Se quiere ajustar (fine-tuning) un modelo existente.
- Un modelo entrenado da resultados malos y no se sabe por que.
- Hay que decidir entre prompt, RAG y entrenamiento.

## Decide antes de gastar GPU
| Situacion | Enfoque |
|---|---|
| El modelo base ya sabe la tarea, falta contexto | **prompt** bien disenado |
| Falta conocimiento actualizado o privado | **RAG** (recuperar documentos) |
| Falta estilo, formato o una jerga muy concreta | **fine-tuning** |
| Tarea estrecha y datos etiquetados abundantes | modelo pequeno propio |
| Clasificacion tabular | gradient boosting (XGBoost/LightGBM), no un LLM |
- Fine-tuning con 200 ejemplos suele empeorar las cosas. Empieza por prompt y RAG.

## Dataset: el 80 % del resultado
- **Una fila = un ejemplo completo** de entrada y salida esperada.
- **Limpieza**: duplicados, etiquetas contradictorias, textos truncados, ruido.
- **Balance**: si una clase es el 95 %, el modelo aprendera a decir siempre esa.
- **Split** train/validacion/test (80/10/10) y **nunca** test visto durante el entrenamiento.
- **Fuga de datos**: el mismo documento en train y test infla las metricas a mentira.
- Formato: JSONL con `{"messages":[{"role":"user",...},{"role":"assistant",...}]}` para
  fine-tuning de chat; CSV para clasico.

## Hiperparametros que importan
| Parametro | Efecto | Rango tipico |
|---|---|---|
| learning rate | velocidad de aprendizaje | 1e-5 a 5e-4 en fine-tuning |
| batch size | estabilidad y memoria | lo que quepa en VRAM |
| epochs | pasadas al dataset | 1-3 (mas = sobreajuste) |
| LoRA rank (r) | capacidad del adaptador | 8-64 |
| LoRA alpha | escala del adaptador | 2x el rank |
| max_seq_len | contexto | el que necesite la tarea |
| weight decay | regularizacion | 0.01-0.1 |
- Cambia **un parametro a la vez** y registra el resultado.

## Evaluacion
- Define la metrica **antes** de entrenar: exactitud, F1, BLEU/ROUGE, o juicio humano por
  rúbrica para generacion.
- Para LLM: un set de 50-200 casos con respuesta esperada, evaluado por reglas y por un
  juez (humano o modelo) con rúbrica explicita.
- Compara siempre contra la **linea base** (el modelo sin ajustar). Si no mejora, no sirve.
- Revisa los fallos uno a uno: 20 fallos leidos valen mas que 1000 metricas.

## Practicas de ingenieria
- **Reproducibilidad**: fija semillas, versiona dataset y codigo, guarda el hash.
- **Registro de experimentos**: MLflow, Weights & Biases o un CSV con (params, metrica, fecha).
- **Checkpoints**: guarda cada N pasos; el entrenamiento se cae.
- **Coste**: estima horas de GPU antes de lanzar; un run de 8 h mal parametrizado es dinero.
- **Datos personales**: anonimiza; no entrenes con informacion de clientes sin base legal.

## Despliegue
- Versiona el modelo y el tokenizador juntos.
- Sirve con un endpoint con limite de tokens y timeout.
- Monitoriza: latencia, coste por peticion, tasa de respuestas rechazadas o vacias.
- Ten un plan de vuelta al modelo anterior.

## Errores tipicos
- Entrenar sin linea base y sin saber si mejora.
- Test contaminado con el train.
- Etiquetas inconsistentes entre anotadores (define la guia antes).
- Ajustar todos los hiperparametros a la vez y no saber que funciono.
- Evaluar con la misma metrica que se optimizo sin mirar casos reales.

## Referencias
- Hugging Face: https://huggingface.co/docs
- PEFT/LoRA: https://huggingface.co/docs/peft
- MLflow: https://mlflow.org/docs/latest/
- scikit-learn metricas: https://scikit-learn.org/stable/modules/model_evaluation.html