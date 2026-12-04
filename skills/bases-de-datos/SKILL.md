---
name: bases-de-datos
description: "Disena, consulta y optimiza bases de datos relacionales y clave-valor (MySQL/MariaDB, PostgreSQL, SQLite, Redis): modelado, indices, migraciones, consultas lentas y respaldos. Usala para crear un esquema, diagnosticar una consulta lenta o decidir como guardar datos."
category: datos
tags: ["sql", "mysql", "postgresql", "sqlite", "redis", "indices", "migraciones"]
---

# Manejo de bases de datos

## Cuando usar
- Disenar un esquema nuevo o ampliar uno existente.
- Una consulta tarda demasiado o bloquea la aplicacion.
- Hay que migrar datos, anadir indices o cambiar tipos sin downtime.
- Hay que decidir entre SQL relacional, documental o clave-valor.

## Eleccion del motor
| Necesidad | Motor |
|---|---|
| Transacciones, integridad, reporting | PostgreSQL |
| Stack PHP/Laragon ya montado | MySQL 8 / MariaDB |
| App de escritorio o movil embebida | SQLite |
| Cache, colas, sesiones, contadores | Redis |
| Documentos con esquema variable | MongoDB / PostgreSQL JSONB |

## Modelado
- **Normaliza hasta 3FN** y desnormaliza solo con una consulta medida que lo justifique.
- **Claves primarias**: enteros autoincrementales o UUID v7 (ordenables). Evita UUID v4
  como PK en tablas grandes: fragmenta los indices.
- **Tipos exactos**: `DECIMAL(12,2)` para dinero (nunca `FLOAT`), `DATE`/`TIMESTAMPTZ`
  para fechas, `VARCHAR` con limite real.
- **Restricciones en la base**: `NOT NULL`, `UNIQUE`, `FOREIGN KEY`, `CHECK`. La aplicacion
  no es la unica que escribe.
- **Borrado logico** (`deleted_at`) si hay auditoria; si no, borrado real y `ON DELETE`.
- **Nombres**: `snake_case`, en singular o plural pero consistente, sin palabras reservadas.

## Indices
- Indiza columnas de `WHERE`, `JOIN`, `ORDER BY` usadas con frecuencia.
- **Indice compuesto**: el orden importa (igualdad primero, rango despues). Un indice
  `(a, b)` no sirve para filtrar solo por `b`.
- **Indice cubriente**: incluye las columnas del `SELECT` para evitar ir a la tabla.
- Cuidado: cada indice encarece `INSERT`/`UPDATE` y ocupa espacio.
- Detecta indices sin uso antes de acumular basura.

## Diagnostico de consultas lentas
```sql
-- MySQL
EXPLAIN ANALYZE SELECT ...;
SHOW FULL PROCESSLIST;
SELECT * FROM sys.statements_with_runtimes_in_95th_percentile LIMIT 10;

-- PostgreSQL
EXPLAIN (ANALYZE, BUFFERS) SELECT ...;
SELECT query, mean_exec_time FROM pg_stat_statements ORDER BY mean_exec_time DESC LIMIT 10;
```
- Mira `type`/`Seq Scan` y `rows` estimadas frente a reales.
- **N+1**: cien consultas identicas en un bucle. Se arregla con un `JOIN` o carga por lote.
- `SELECT *` en produccion: trae columnas que no necesitas y rompe indices cubrientes.

## Migraciones seguras
1. Nunca edites el esquema a mano en produccion: todo por migracion versionada.
2. Anadir columna: `NULL` o con `DEFAULT` (en PostgreSQL 11+ el default no reescribe).
3. Renombrar: crea la nueva, copia, escribe en ambas, migra, elimina la vieja.
4. Borrar columna: deja de usarla en codigo, espera un despliegue, luego borra.
5. Indice en tabla grande: crealo `CONCURRENTLY` (PostgreSQL) o en ventana de mantenimiento.
6. Cada migracion con su `down` probado.

## Respaldos
```bat
mysqldump --single-transaction --routines --triggers -u root -p basedatos > respaldo.sql
sqlite3 app.db ".backup respaldo.db"
```
- Prueba **la restauracion**, no solo el respaldo. Un backup no verificado no existe.
- Retencion 3-2-1 con una copia fuera del servidor.

## Redis
- Usa estructuras segun acceso: `HASH` para objetos, `ZSET` para rankings, `SET` para
  pertenencia, `STREAM` para colas con consumidores.
- Define politica de expulsion (`maxmemory-policy`) antes de llenar la RAM.
- No guardes datos que no puedes perder sin persistencia configurada (AOF/RDB).

## Errores tipicos
- Guardar dinero en `FLOAT`.
- Fechas en zona local sin `TIMESTAMPTZ`: los calculos mienten dos veces al ano.
- `LIKE '%texto%'` sobre millones de filas.
- Transacciones abiertas que bloquean tablas por minutos.
- Contrasenas en claro: hash con `bcrypt`/`argon2`.

## Referencias
- MySQL 8: https://dev.mysql.com/doc/refman/8.0/en/
- PostgreSQL: https://www.postgresql.org/docs/current/
- Use The Index, Luke: https://use-the-index-luke.com/