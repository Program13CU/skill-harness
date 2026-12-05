---
name: tensorflow-estandares
description: "Buenas prácticas para construir, entrenar, evaluar y desplegar redes neuronales con TensorFlow y Keras; actívala al escribir pipelines tf.data, definir o entrenar un modelo Keras, configurar callbacks o exportar un modelo para serving."
category: ia
tags: ["tensorflow", "keras", "tf-data", "despliegue"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---
# TensorFlow y Deep Learning
Cubre estructura de proyecto, desarrollo del modelo, entrenamiento, evaluación y despliegue de redes neuronales con TensorFlow y Keras.
## Cuándo usar
- Al escribir pipelines de entrada con `tf.data` o al definir y entrenar un modelo Keras.
- Al configurar callbacks de checkpointing y early stopping; al evaluar un modelo entrenado o exportarlo para serving.
## Flujo de trabajo para entrenar y publicar un modelo
1. **Separa responsabilidades en módulos** — datos, definición del modelo, entrenamiento, evaluación y serving en archivos distintos; los notebooks son solo exploratorios.
2. **Construye primero el pipeline de entrada** — usa `tf.data.Dataset` para un procesamiento escalable con prefetch; valida formas, dtypes, rangos de etiquetas y balance de clases antes de escribir código del modelo.
3. **Divide antes de cualquier ajuste** — crea las divisiones train/validación/test antes de calcular estadísticas de normalización o parámetros de aumento, para evitar fugas de datos.
4. **Empieza con una línea base mínima** — haz un test de sobreajuste con pocos ejemplos hasta que la pérdida llegue a ~0, para probar el bucle de entrenamiento antes de escalar.
5. **Entrena con callbacks** — conecta `ModelCheckpoint` (guarda el mejor por métrica de validación, no la última época), `EarlyStopping`, un scheduler de learning rate y logging de `TensorBoard`.
6. **Evalúa con métricas propias de la tarea** — usa el conjunto de test reservado solo para el informe final, nunca para ajustar.
7. **Exporta con firma explícita y haz un smoke test** — guarda con `model.export()` o `tf.saved_model.save()` con firmas de entrada explícitas, carga el modelo exportado y ejecuta inferencia con entradas de ejemplo antes de desplegar.
## Estructura del proyecto
- Separa carga de datos, definición del modelo, entrenamiento, evaluación y serving en módulos distintos (`data.py`, `model.py`, `train.py`, `evaluate.py`, `serve.py`); guarda los hiperparámetros en objetos de configuración tipados (dataclasses) o archivos de config, no como literales dispersos.
- Almacena checkpoints, logs y modelos exportados fuera del código (p. ej. `artifacts/`) para que no acaben en el control de versiones, y mantén los notebooks como exploración: el código repetible va a módulos ejecutables cubiertos por pruebas.
```
project/
  data.py  model.py  config.py  train.py  evaluate.py  serve.py   # módulos del pipeline
  artifacts/                                                     # checkpoints, logs, modelos guardados
```
## Pipeline de entrada (tf.data)
```python
import tensorflow as tf

def build_dataset(file_pattern: str, batch_size: int, shuffle: bool) -> tf.data.Dataset:
    files = tf.data.Dataset.list_files(file_pattern, shuffle=shuffle)
    ds = files.interleave(
        tf.data.TFRecordDataset,
        cycle_length=tf.data.AUTOTUNE,
        num_parallel_calls=tf.data.AUTOTUNE,
    )
    ds = ds.map(_parse_example, num_parallel_calls=tf.data.AUTOTUNE)
    if shuffle:
        ds = ds.shuffle(buffer_size=10_000)
    ds = ds.batch(batch_size, drop_remainder=False)
    return ds.prefetch(tf.data.AUTOTUNE)

def _parse_example(record: tf.Tensor) -> tuple[tf.Tensor, tf.Tensor]:
    feature_spec = {
        "features": tf.io.FixedLenFeature([32], tf.float32),
        "label": tf.io.FixedLenFeature([], tf.int64),
    }
    parsed = tf.io.parse_single_example(record, feature_spec)
    return parsed["features"], parsed["label"]
```
- Usa `num_parallel_calls=tf.data.AUTOTUNE` en `.map()`/`.interleave()` y termina siempre con `.prefetch(tf.data.AUTOTUNE)`; baraja antes de agrupar en lotes, con un buffer que aproxime un shuffle completo.
- Valida formas, dtypes, rangos de etiquetas y balance de clases sobre un lote de muestra antes de lanzar un entrenamiento largo.
## Desarrollo del modelo
- Usa capas y modelos de Keras (`tf.keras.Model`, `tf.keras.Sequential`) salvo que necesites el control de bajo nivel de `tf.GradientTape`; prefiere formas de entrada explícitas y entradas/salidas con nombre, que facilitan las firmas de serving y la depuración.
- Empieza con un modelo base pequeño y confirma que puede sobreajustar un subconjunto mínimo (pérdida cercana a cero) antes de escalar profundidad, anchura o dataset; así detectas antes fallos del pipeline y de la función de pérdida.
- Fija las semillas (`tf.random.set_seed`, `numpy.random.seed`) donde importe la reproducibilidad, pero documenta que en GPU algunas operaciones pueden seguir siendo no deterministas (p. ej. ciertas reducciones de cuDNN).
- Activa la precisión mixta (`tf.keras.mixed_precision.set_global_policy("mixed_float16")`) solo tras validar la estabilidad numérica en precisión completa; algunas pérdidas (con `log` o `exp`) necesitan loss scaling para evitar underflow.
```python
import tensorflow as tf

def build_model(input_dim: int, num_classes: int) -> tf.keras.Model:
    inputs = tf.keras.Input(shape=(input_dim,), name="features")
    x = tf.keras.layers.Dense(128, activation="relu")(inputs)
    x = tf.keras.layers.Dropout(0.3)(x)
    x = tf.keras.layers.Dense(64, activation="relu")(x)
    outputs = tf.keras.layers.Dense(num_classes, activation="softmax", name="predictions")(x)
    return tf.keras.Model(inputs=inputs, outputs=outputs, name="baseline_classifier")
```
## Entrenamiento
```python
import tensorflow as tf

model = build_model(input_dim=32, num_classes=10)
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)
callbacks = [
    tf.keras.callbacks.ModelCheckpoint(
        filepath="artifacts/checkpoints/best.keras",
        monitor="val_accuracy",
        save_best_only=True,
    ),
    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=5, restore_best_weights=True,
    ),
    tf.keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss", factor=0.5, patience=3, min_lr=1e-6,
    ),
    tf.keras.callbacks.TensorBoard(log_dir="artifacts/logs"),
]
train_ds = build_dataset("data/train-*.tfrecord", batch_size=64, shuffle=True)
val_ds = build_dataset("data/val-*.tfrecord", batch_size=64, shuffle=False)
history = model.fit(train_ds, validation_data=val_ds, epochs=50, callbacks=callbacks)
```
- Divide los datos en train/validación/test antes de ajustar cualquier capa de normalización o parámetro de aumento; hacerlo sobre el dataset completo filtra estadísticas de test al entrenamiento.
- Usa el conjunto de validación para ajustar (arquitectura, learning rate, regularización) y reserva otro conjunto de test solo para el informe final, consultado una única vez.
- Registra curvas de pérdida, métricas, learning rate y uso de recursos (`TensorBoard` o un tracker) en cada ejecución, y guarda el checkpoint con la mejor métrica de validación (`save_best_only=True`), no los pesos de la última época: con `EarlyStopping`, la última no es necesariamente la mejor.
## Evaluación
- Informa métricas propias de la tarea: AUROC/F1/calibración en clasificación, perplejidad o BLEU/ROUGE en lenguaje, MAE/RMSE en regresión; incluye matrices de confusión o cortes por clase, porque la accuracy agregada oculta fallos a nivel de clase.
- Evalúa casos límite y cambios de distribución conocidos cuando los datos lo permitan (p. ej. un corte reservado de otro periodo o fuente).
- Compara con líneas base no neuronales (regresión logística, gradient boosting) cuando el dataset sea pequeño o tabular; un modelo profundo que rinde peor que una base simple es una señal, no una nota al pie.
```python
test_ds = build_dataset("data/test-*.tfrecord", batch_size=64, shuffle=False)
results = model.evaluate(test_ds, return_dict=True)
print(results)  # {'loss': ..., 'accuracy': ...}
```
## Despliegue
- Exporta los modelos con una firma de entrada explícita para que la infraestructura de serving (TF Serving, Vertex AI, etc.) conozca la forma y el dtype esperados:
```python
model.export("artifacts/saved_model/v1")

# O con una firma de serving explícita:
@tf.function(input_signature=[tf.TensorSpec(shape=[None, 32], dtype=tf.float32, name="features")])
def serve_fn(features):
    return {"predictions": model(features, training=False)}

tf.saved_model.save(model, "artifacts/saved_model/v1", signatures={"serving_default": serve_fn})
```
- Mantén el preprocesado idéntico entre entrenamiento y serving: integra normalización/tokenización en el grafo exportado (p. ej. `tf.keras.layers.Normalization` dentro del modelo) en lugar de duplicar la lógica en un script aparte.
- Añade un smoke test que cargue el `SavedModel` exportado y ejecute inferencia con unas pocas entradas conocidas, comprobando forma y rango esperados, antes de promover el modelo a producción.
- Monitoriza latencia, memoria, deriva de predicciones y cambios de esquema de entrada tras desplegar: un modelo correcto al exportar puede degradarse en silencio si los datos de origen cambian.
## Errores comunes
- Ajustar la arquitectura antes de verificar etiquetas y calidad de los datos: un bug de datos sobrevive a cualquier cambio de arquitectura.
- Filtrar validación o test mediante preprocesado o aumento ajustado sobre el dataset completo en vez de solo sobre el split de entrenamiento.
- Confiar solo en la accuracy con datasets desbalanceados (usa precisión/recall, F1 o AUROC) y desplegar un modelo que solo existe en un notebook, sin script reproducible ni dependencias fijadas.
- Ignorar diferencias de batch size, dtype o dispositivo (CPU/GPU) entre entrenamiento e inferencia, que pueden cambiar los resultados numéricos en silencio (sobre todo con precisión mixta).
## Origen y licencia
- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/tensorflow-deep-learning/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
