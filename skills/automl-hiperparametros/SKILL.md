---
name: automl-hiperparametros
description: "Buenas prácticas de AutoML y búsqueda de hiperparámetros con Optuna, Ray Tune y PyCaret (espacio de búsqueda, validación y prevención de fugas); actívala al ajustar hiperparámetros, montar una búsqueda distribuida con pruning o evaluar si un resultado de AutoML es apto para producción."
category: ia
tags: ["automl", "optuna", "ray-tune", "hiperparametros"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---
# AutoML y Optimización de Hiperparámetros
Cubre el diseño de búsquedas de hiperparámetros sólidas y el uso de herramientas de AutoML (Optuna, Ray Tune, PyCaret, librerías de series temporales) sin saltarse el planteamiento del problema, el diseño de la validación ni la explicabilidad.
## Cuándo usar
- Al ajustar hiperparámetros de un modelo.
- Al montar una búsqueda con pruning o distribuida.
- Al diseñar un esquema de validación anidada o decidir si un resultado de un leaderboard de AutoML está listo para producción.
## Flujo de trabajo de una búsqueda de hiperparámetros
1. **Define primero la métrica objetivo y la línea base** — elige la métrica antes de la herramienta y entrena una base simple (modelo lineal, random forest o pronóstico naive) con una búsqueda mínima y fija.
2. **Diseña el esquema de validación** — usa validación cruzada anidada o un conjunto de test final intacto para cualquier afirmación de selección de modelo; usa divisiones temporales (nunca aleatorias) en problemas de series temporales.
3. **Ajusta el preprocesado dentro del fold** — ajusta escaladores, codificadores e imputadores solo con la parte de entrenamiento de cada fold para evitar fugas.
4. **Define un espacio de búsqueda estructurado** — usa rangos en escala logarítmica para learning rate, fuerza de regularización y número de árboles; que los rangos se basen en el dominio, no en valores arbitrariamente amplios.
5. **Elige la herramienta correcta** — Optuna o Ray Tune para bucles de entrenamiento propios con pruning y trials distribuidos; PyCaret para una comparación rápida y low-code en un problema tabular sencillo; una librería específica de series temporales (AutoTS, Merlion, PyAF) cuando estacionalidad y horizonte necesiten soporte de primer nivel.
6. **Ejecuta con límites de recursos y pruning** — fija un presupuesto de trials o de tiempo y usa early stopping/pruning para que los trials malos no consuman todo el presupuesto.
7. **Registra cada ejecución** — guarda datasets, divisiones, definiciones de métrica, semillas, versiones de librerías y el propio espacio de búsqueda en MLflow, Weights & Biases, TensorBoard o un tracker equivalente.
8. **Informa contra la línea base** — compara el modelo seleccionado con la base y con al menos una alternativa no AutoML antes de llamarlo listo para producción.
## Diseño experimental
- Define la métrica objetivo antes de elegir la herramienta: la métrica condiciona el espacio de búsqueda y la estrategia de pruning, no al revés.
- Usa validación anidada (bucle interno para seleccionar hiperparámetros, externo para estimar rendimiento) o un test final intacto siempre que informes de selección de modelo.
- Usa divisiones temporales en series temporales: nunca mezcles aleatoriamente a través de fronteras temporales, porque filtras información futura al entrenamiento.
- Ajusta todo el preprocesado (escaladores, codificadores, imputadores, selección de variables) solo con el fold de entrenamiento, nunca con validación o test.
- Incluye siempre líneas base simples: un modelo lineal/logístico, un random forest o, en series temporales, un pronóstico naive/estacional-naive; un modelo complejo que no supera la base no compensa su coste operativo.
- Usa early stopping y límites de recursos (máximo de trials, presupuesto en tiempo) en búsquedas caras, y prefiere espacios estructurados y basados en el dominio antes que grids arbitrariamente amplios: un learning rate de `1e-5` a `1e-1` en escala log es más útil que `0.0001` a `10` en escala lineal.
## Diseño del espacio de búsqueda
- Mantén los espacios explícitos y revisados por alguien distinto del autor: un espacio sin revisar puede excluir el óptimo real o gastar presupuesto en regiones implausibles.
- Usa muestreo en escala log para learning rates, coeficientes de regularización, número de árboles y otros hiperparámetros sensibles a la escala.
- Limita la complejidad del modelo (profundidad máxima, anchura de capa, número de estimadores) para que el tiempo de entrenamiento y la memoria sean realistas en el entorno de despliegue.
- Incluye elecciones de preprocesado en el espacio solo cuando puedan aplicarse por fold sin fuga de datos, y nunca ajustes sobre el conjunto de test: el test existe únicamente para informar de una estimación final e insesgada una vez terminado el ajuste.
## Herramientas
### Optuna — bucles propios con pruning
Úsalo para control fino del bucle de entrenamiento, el pruning de trials y los algoritmos de búsqueda (TPE, CMA-ES).
```python
import optuna
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import cross_val_score, StratifiedKFold

X, y = load_breast_cancer(return_X_y=True)

def objective(trial: optuna.Trial) -> float:
    params = {
        "n_estimators": trial.suggest_int("n_estimators", 50, 500, log=True),
        "max_depth": trial.suggest_int("max_depth", 2, 10),
        "learning_rate": trial.suggest_float("learning_rate", 1e-3, 3e-1, log=True),
        "subsample": trial.suggest_float("subsample", 0.5, 1.0),
    }
    model = GradientBoostingClassifier(random_state=42, **params)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_val_score(model, X, y, cv=cv, scoring="roc_auc")
    trial.report(scores.mean(), step=0)
    if trial.should_prune():
        raise optuna.TrialPruned()
    return scores.mean()

study = optuna.create_study(
    direction="maximize",
    sampler=optuna.samplers.TPESampler(seed=42),
    pruner=optuna.pruners.MedianPruner(n_warmup_steps=5),
)
study.optimize(objective, n_trials=100, timeout=1800)

print("Best AUROC:", study.best_value)
print("Best params:", study.best_params)
```

- Usa `optuna.pruners.MedianPruner` o `HyperbandPruner` para detener pronto los trials poco prometedores, sobre todo en modelos iterativos (gradient boosting, redes neuronales).
- Fija `n_trials` y `timeout` a la vez para que la búsqueda siempre termine dentro del presupuesto; fija la semilla del sampler para reproducibilidad y registra `study.trials_dataframe()` en tu tracker de experimentos.
### Ray Tune — trials distribuidos
Úsalo cuando los trials deban ejecutarse en varias máquinas/GPU o al integrar schedulers de pruning como ASHA en un bucle de deep learning.
```python
from ray import tune
from ray.tune.schedulers import ASHAScheduler

def train_fn(config):
    for epoch in range(config["max_epochs"]):
        val_loss = train_one_epoch(config)  # paso de entrenamiento propio
        tune.report({"val_loss": val_loss})

search_space = {
    "lr": tune.loguniform(1e-4, 1e-1),
    "batch_size": tune.choice([32, 64, 128]),
    "max_epochs": 20,
}
tuner = tune.Tuner(
    train_fn,
    param_space=search_space,
    tune_config=tune.TuneConfig(
        metric="val_loss",
        mode="min",
        scheduler=ASHAScheduler(max_t=20, grace_period=3),
        num_samples=50,
    ),
)
results = tuner.fit()
best_result = results.get_best_result()
print(best_result.config, best_result.metrics["val_loss"])
```
### PyCaret — comparación rápida low-code
Úsalo para una primera pasada rápida en un problema tabular sencillo con métrica y preprocesado simples.
```python
from pycaret.classification import setup, compare_models, tune_model, finalize_model

setup(data=df, target="churn", train_size=0.8, session_id=42)
best_model = compare_models(sort="AUC")
tuned_model = tune_model(best_model, optimize="AUC", n_iter=50)
final_model = finalize_model(tuned_model)
```

Trata el leaderboard de PyCaret como punto de partida para investigar, no como decisión de producción por sí solo.
### AutoML para series temporales
Usa AutoTS, Merlion, PyAF u otra librería aprobada por el proyecto cuando importen más las cuestiones de pronóstico (detección de estacionalidad, manejo del horizonte, backtesting con ventanas móviles) que la variedad de modelos. Estas librerías incorporan validación cruzada temporal por defecto, algo que las herramientas genéricas de AutoML tabular no hacen.
### Tracking de experimentos y entornos
- Guarda los metadatos de cada ejecución (métrica, parámetros, semilla, versión de datos, versiones de librerías) en MLflow, Weights & Biases, TensorBoard o un tracker aprobado: nunca dependas de la memoria ni de hojas de cálculo improvisadas.
- Usa `uv` o el gestor de paquetes del proyecto para mantener entornos de búsqueda reproducibles; fija las versiones de las librerías, ya que el comportamiento de samplers y pruners puede cambiar entre releases.
## Informe
- Informa del modelo seleccionado, la métrica usada, un intervalo de confianza o estimación de varianza, el esquema de validación y el resultado final en test: una estimación puntual no basta para una decisión de producción.
- Incluye los mejores hiperparámetros encontrados y el presupuesto gastado (número de trials, tiempo) para que la búsqueda sea reproducible y su coste visible; compara el modelo elegido con la línea base y con al menos una alternativa no AutoML.
- Documenta las restricciones operativas: latencia de inferencia, huella de memoria, coste de reentrenamiento y requisitos de explicabilidad; un modelo que encabeza el leaderboard pero incumple un SLA de latencia no es desplegable tal cual.
## Errores comunes
- Tomar el puesto en el leaderboard como prueba de estar listo para producción: las métricas del leaderboard ignoran latencia, memoria y explicabilidad.
- Mezclar datos de train/test durante la ingeniería de variables (p. ej. calcular estadísticas globales o frequency encoding antes de dividir) o lanzar búsquedas masivas antes de validar etiquetas y calidad de los datos: la búsqueda "optimizará" contra un objetivo defectuoso.
- Ignorar el desbalance de clases, la calibración o la asimetría de coste de negocio cuando la métrica optimizada no los refleja (p. ej. optimizar accuracy con un reparto 99:1).
- Desplegar un modelo seleccionado por AutoML sin código de entrenamiento reproducible ni dependencias fijadas: si el trial ganador no se puede repetir, no se puede mantener.
## Origen y licencia
- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/automl-hyperparameter-optimization/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
