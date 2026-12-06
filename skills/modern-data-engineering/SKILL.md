---
name: modern-data-engineering
description: "Diseña y revisa plataformas de datos: pipelines batch y streaming, lakehouse y warehouse moderno (Delta Lake, Iceberg, Snowflake, BigQuery, Databricks), transformaciones con dbt, orquestación con Airflow o Dagster, y control de calidad, linaje y coste. Actívala con 'monta un pipeline de datos', 'diseña el lakehouse', 'ingesta CDC de Postgres a BigQuery', 'por qué falla este DAG de Airflow' o 'reduce el coste del warehouse'."
category: datos
tags: ["datos", "etl", "lakehouse", "streaming", "dbt", "airflow", "calidad-de-datos", "gobernanza"]
---

# Ingeniería de datos moderna

Plataformas de datos fiables y rentables: ingesta, transformación, servido y
gobierno. La decisión que más condiciona el resto es la arquitectura de
almacenamiento; el resto son piezas que se eligen después.

## Cuándo usar

- Diseñar pipelines batch o de streaming, con sus contratos y SLAs.
- Construir o migrar un warehouse, un lago o un lakehouse.
- Implementar calidad de datos, linaje, catálogo o gobierno.
- Diagnosticar un DAG lento o frágil, o un coste de consulta desbocado.

No la actives para análisis exploratorio suelto ni para entrenar modelos sin
tubería de datos detrás. Si el encargo es modelado SQL y esquemas, usa
`bases-de-datos`; si es validación de datos concretos, `data-quality`; si es
migrar esquemas entre motores, `database-migration-patterns`.

## Arquitectura: lago, warehouse y lakehouse

| Opción | Piezas | Cuándo encaja |
|---|---|---|
| Lago | S3, Azure Data Lake, GCS con carpetas organizadas | Datos crudos, semiestructurados, coste bajo. |
| Warehouse | Snowflake, BigQuery, Redshift, Databricks SQL | Analítica SQL gobernada y concurrencia alta. |
| Lakehouse | Delta Lake, Apache Iceberg, Apache Hudi | Transacciones ACID y tiempo de viaje sobre el lago. |
| Data mesh | Dominios con propiedad de sus productos de datos | Organizaciones grandes con equipos autónomos. |
| Analítica en tiempo real | Apache Pinot, ClickHouse, Apache Druid | Consultas sub-segundo sobre eventos. |

El lakehouse se impone cuando quieres un solo almacenamiento para crudo y
servido; el coste es mantener compactación, catálogo y control de versiones.
Sin catálogo (DataHub, Apache Atlas, Collibra) el lago se convierte en un
vertedero sin dueño.

## Ingesta y CDC

- Conectores gestionados: Fivetran o Airbyte hacia el warehouse; el stack
  típico es Fivetran/Airbyte + dbt + Snowflake/BigQuery + herramienta de BI.
- Change data capture (CDC) para replicar cambios sin recargar la tabla entera.
- Ingesta de archivos con descubrimiento automático de esquema (AWS Glue).
- Streaming: Kafka y Confluent, Apache Pulsar para geo-replicación,
  AWS Kinesis, Azure Event Hubs y Google Pub/Sub.
- Define siempre contrato de esquema y política de evolución antes de encender
  la tubería; la compatibilidad hacia atrás se rompe sola.

```bash
# Ejemplo: consumir un topic y escribir parquet particionado por fecha
kafka-console-consumer.sh --bootstrap-server broker:9092 \
  --topic orders --from-beginning --max-messages 1000 > orders.jsonl
```

## Transformación y modelado

- dbt Core o dbt Cloud para transformar con control de versiones y tests.
- Modelado dimensional: esquema estrella y copo de nieve.
- Data vault para almacenes empresariales con historial auditable.
- One Big Table y tablas anchas para analítica simple y rápida.
- Dimensiones de cambio lento (SCD tipo 1, 2 y 3) según se necesite historia.
- Carga incremental y CDC en lugar de truncar y recargar.
- Procesamiento a medida con pandas, Polars o Ray cuando dbt no llega.

Regla práctica: cada modelo declara su granularidad y su clave única. Si no la
tiene, el test de unicidad no se puede escribir y el modelo no es un producto
de datos.

## Orquestación

| Herramienta | Fuerte en |
|---|---|
| Apache Airflow | DAGs maduros, operadores propios, generación dinámica. |
| Prefect | Ejecución dinámica y flujos de Python. |
| Dagster | Orquestación por activos (assets) y linaje. |
| AWS Step Functions, Azure Data Factory | Flujos nativos de cada nube. |
| GitHub Actions, GitLab CI/CD | Automatizar despliegues de datos. |
| Argo Workflows, CronJobs de Kubernetes | Programación nativa de contenedores. |

La orquestación no es solo ordenar tareas: incluye reintentos con espera
exponencial, alertas por fallo y por duración, y recuperación desde el punto
de fallo sin reprocesar todo.

## Streaming y procesamiento de eventos

- Apache Flink y Kafka Streams para procesamiento de eventos complejo.
- Ventanas, agregaciones y uniones en flujo, no solo en batch.
- Evolución de esquema en el topic; los consumidores viejos y nuevos conviven.
- CDC hacia almacenes analíticos para tablas casi en tiempo real.
- Ingeniería de variables en tiempo real para modelos de ML.

Un pipeline de streaming sin cuarentena para eventos malformados se atasca en
cuanto llega el primer mensaje corrupto. Define ventana de retraso tolerable y
qué hacer con eventos tardíos o fuera de orden.

## Calidad, gobierno y seguridad

- Great Expectations o validadores propios antes de escribir en el destino.
- Linaje e impacto con DataHub, Apache Atlas o Collibra.
- Catálogo con metadatos, propietario y clasificación por sensibilidad.
- Enmascarado y anonimización para entornos no productivos.
- Control de acceso con seguridad a nivel de fila y columna.
- Cumplimiento según el dato: GDPR, CCPA e HIPAA tienen exigencias distintas.
- Cifrado en tránsito y en reposo, y registro de auditoría de accesos.
- Los datos personales no se copian a producción sin base legal y retención
  definida.

## Rendimiento y coste

- Particionar por la columna que filtran las consultas; agrupar (clustering)
  por la que ordena.
- Vistas materializadas y caché para agregados repetidos.
- Optimización de consultas por motor: no se ajusta igual Trino que BigQuery.
- Escalado automático e instancias puntuales en trabajos batch.
- Formato columnar y compresión antes de tocar la lógica.
- Paralelismo adecuado: más no es mejor, el reparto y el sesgo mandan.
- Documenta el coste por modelo o por consulta crítica y revísalo cada mes.

## Errores típicos

- Montar el lago sin catálogo ni propietario de los conjuntos de datos.
- Elegir tecnología antes de fijar latencia, volumen y consistencia exigidas.
- Repartir la lógica de negocio entre dbt y Airflow sin criterio.
- Cargar sin validar y descubrir los nulos en el panel de negocio.
- Reprocesar todo el histórico por un fallo de una hora.
- Ignorar los eventos tardíos y fuera de orden en el flujo.
- Dejar `SELECT *` entre capas: el coste y el acoplamiento crecen solos.
- Poner secretos y cadenas de conexión en el propio DAG.
- Medir solo el rendimiento y no el coste por consulta.
- Confundir "sin alertas" con "datos correctos": nadie comprobó el dato.

## Checklist antes de entregar

1. ¿Están inventariadas las fuentes, sus SLAs y sus contratos de datos?
2. ¿La arquitectura elegida responde a latencia, volumen y consistencia?
3. ¿Cada modelo tiene granularidad, clave única y test de unicidad?
4. ¿La carga es incremental o CDC en lugar de recarga completa?
5. ¿Hay validación y cuarentena antes del destino productivo?
6. ¿El linaje permite responder de dónde sale cada cifra del panel?
7. ¿Los reintentos, alertas y recuperación parcial están definidos?
8. ¿Particionado y agrupación siguen los filtros reales de las consultas?
9. ¿Los datos personales están clasificados, enmascarados y con retención?
10. ¿Existe un runbook con el coste esperado y su margen de desviación?
11. ¿Se probó la tubería con datos tardíos, nulos y esquema cambiado?
12. ¿Quién es el propietario del conjunto de datos y quién responde por él?

## Continuar el trabajo

- `bases-de-datos` para el modelo relacional y el SQL de cada motor.
- `data-quality` para reglas de validación y perfiles de datos.
- `sql-estandares` para el estilo de las consultas del proyecto.
- `database-migration-patterns` si hay que mover esquemas entre plataformas.
- `dashboard-builder` para la capa de servido y los paneles.
- `devsecops` para llevar las comprobaciones de datos al pipeline.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `modern-data-engineering` del repositorio
**sickn33/antigravity-awesome-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sickn33/antigravity-awesome-skills/HEAD/skills/data-engineer/SKILL.md
