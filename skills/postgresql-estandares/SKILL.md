---
name: postgresql-estandares
description: "Aplica buenas prácticas de PostgreSQL para diseño de esquema, tipos nativos (UUID, JSONB, ARRAY), particionado, indexación (GIN, GiST, BRIN), optimización de consultas, transacciones, seguridad con RLS y mantenimiento. Actívala al modelar datos en PostgreSQL, al optimizar consultas o al administrar el servidor."
category: datos
tags: ["postgresql", "bases-de-datos", "sql", "jsonb", "optimizacion"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Buenas prácticas de PostgreSQL

Directrices para modelado, consultas y administración de PostgreSQL.

## Cuándo usar

- Al diseñar o revisar un esquema PostgreSQL.
- Al elegir tipos nativos (`UUID`, `JSONB`, `ARRAY`, `INET`, `CIDR`), índices o particiones.
- Al optimizar consultas lentas y al configurar conexiones, seguridad o mantenimiento (VACUUM, backups).

## Principios básicos

- Aprovecha las funciones avanzadas de PostgreSQL para un modelado robusto y usa sus tipos nativos de forma adecuada.
- Optimiza con `EXPLAIN ANALYZE` y una estrategia de indexación correcta.
- Implementa pool de conexiones y gestión de recursos, y sigue las prácticas de seguridad específicas de PostgreSQL.

## Esquema

- Tipos: usa `UUID`, `JSONB`, `ARRAY`, `INET`, `CIDR`; prefiere `TIMESTAMPTZ` sobre `TIMESTAMP` con zonas horarias; `TEXT` en lugar de `VARCHAR` sin límite de longitud; `NUMERIC` para decimales precisos (finanzas); `SERIAL`/`BIGSERIAL` para IDs autoincrementales y `UUID` en sistemas distribuidos.
- Define siempre claves primarias, usa claves foráneas con `ON DELETE`/`ON UPDATE` adecuados, añade `NOT NULL` y usa `CHECK` para validar datos.
- Considera particionado declarativo para tablas grandes (millones de filas) con estrategia `RANGE`, `LIST` o `HASH`, y crea los índices después de particionar.

```sql
CREATE TABLE orders (
    order_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    customer_id UUID NOT NULL REFERENCES customers(customer_id),
    order_data JSONB NOT NULL DEFAULT '{}', tags TEXT[] DEFAULT '{}',
    total_amount NUMERIC(12, 2) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY, sku VARCHAR(50) NOT NULL UNIQUE, name TEXT NOT NULL,
    price NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    status VARCHAR(20) NOT NULL DEFAULT 'active' CHECK (status IN ('active','inactive','discontinued')),
    metadata JSONB DEFAULT '{}'
);
CREATE TABLE events (
    event_id BIGSERIAL, event_type VARCHAR(50) NOT NULL, payload JSONB, created_at TIMESTAMPTZ NOT NULL
) PARTITION BY RANGE (created_at);
CREATE TABLE events_2024_q1 PARTITION OF events FOR VALUES FROM ('2024-01-01') TO ('2024-04-01');
```

## Indexación

- B-tree (por defecto) para igualdad y rangos; `GIN` para JSONB, arrays y full-text; `GiST` para datos geométricos y tipos de rango; `BRIN` para datos grandes ordenados naturalmente; índices parciales para consultas filtradas.
- Ejecuta `ANALYZE` con regularidad, usa `REINDEX` con índices inflados, vigila `pg_stat_user_indexes` y elimina los índices no usados para reducir el coste de escritura.

```sql
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_data ON orders USING GIN (order_data);
CREATE INDEX idx_active_products ON products(name) WHERE status = 'active';
CREATE INDEX idx_orders_covering ON orders(customer_id) INCLUDE (order_date, total_amount);
SELECT schemaname, relname, indexrelname, idx_scan, idx_tup_read FROM pg_stat_user_indexes ORDER BY idx_scan ASC;
```

## Optimización de consultas

- Analiza los planes de las consultas lentas, busca escaneos secuenciales en tablas grandes, identifica índices que faltan y vigila estimaciones de filas muy alejadas de las reales.
- Usa CTE para organizar consultas complejas (actúan como barrera de optimización en versiones antiguas; en PostgreSQL 12+ puedes usar `MATERIALIZED`/`NOT MATERIALIZED`) y funciones de ventana para analítica.

```sql
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT c.name, COUNT(o.order_id) FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE c.created_at > '2024-01-01' GROUP BY c.customer_id, c.name;

WITH recent_orders AS MATERIALIZED (
    SELECT customer_id, COUNT(*) AS order_count, SUM(total) AS total_spent
    FROM orders WHERE order_date > CURRENT_DATE - INTERVAL '30 days' GROUP BY customer_id
)
SELECT c.name, ro.order_count, ro.total_spent FROM customers c
JOIN recent_orders ro ON c.customer_id = ro.customer_id WHERE ro.total_spent > 1000;

SELECT order_id, customer_id, total_amount,
    SUM(total_amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total,
    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS order_rank
FROM orders;
```

## JSONB

- Usa `JSONB` en lugar de `JSON` por rendimiento e indexación, crea índices GIN en las columnas que consultes, usa operadores de contención (`@>`, `<@`) y extrae a columnas normales los campos consultados con frecuencia: `SELECT * FROM products WHERE metadata @> '{"category": "electronics"}';` y `SELECT product_id, metadata->>'brand' AS brand, (metadata->>'rating')::numeric AS rating FROM products WHERE metadata ? 'rating';`

## Conexiones, transacciones y bloqueos

- Usa PgBouncer o pgpool-II para el pool, ajusta los tamaños a la carga y usa pooling por transacción para conexiones cortas: `SET statement_timeout = '30s'; SET lock_timeout = '10s'; SET idle_in_transaction_session_timeout = '60s';`
- Mantén las transacciones cortas con el nivel de aislamiento adecuado y usa bloqueos de asesoramiento (advisory locks) para coordinación a nivel de aplicación: `SELECT pg_advisory_lock(hashtext('resource_name'));` … `SELECT pg_advisory_unlock(hashtext('resource_name'));`

```sql
-- Consultas bloqueadas
SELECT blocked_locks.pid AS blocked_pid, blocking_locks.pid AS blocking_pid,
       blocked_activity.query AS blocked_query
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
    AND blocking_locks.relation = blocked_locks.relation AND blocking_locks.pid != blocked_locks.pid
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid;
```

## Mantenimiento y copias de seguridad

- Activa autovacuum y ajústalo a tu carga; ejecuta `VACUUM ANALYZE` manual tras operaciones masivas y vigila la inflación de tablas con `SELECT schemaname, relname, n_live_tup, n_dead_tup, round(n_dead_tup * 100.0 / nullif(n_live_tup + n_dead_tup, 0), 2) AS dead_pct FROM pg_stat_user_tables WHERE n_dead_tup > 1000 ORDER BY n_dead_tup DESC;`
- Usa `pg_dump` para copias lógicas y `pg_basebackup` para físicas, implementa recuperación a un punto en el tiempo (PITR) con archivado de WAL y prueba la restauración con regularidad.

## Seguridad y monitorización

- Usa SSL/TLS en las conexiones, implementa seguridad a nivel de fila (RLS) para multi-tenant, controla el acceso con roles y `GRANT`/`REVOKE` y audita con pgAudit.
- Monitoriza con `pg_stat_statements` y `pg_stat_activity`; configura alertas de retraso de replicación, número de conexiones y uso de disco.

```sql
ALTER TABLE documents ENABLE ROW LEVEL SECURITY;
CREATE POLICY documents_tenant_policy ON documents FOR ALL
    USING (tenant_id = current_setting('app.tenant_id')::uuid);
GRANT SELECT, INSERT, UPDATE ON orders TO app_user;
GRANT USAGE ON SEQUENCE orders_order_id_seq TO app_user;

CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
SELECT query, calls, mean_exec_time, total_exec_time FROM pg_stat_statements
ORDER BY mean_exec_time DESC LIMIT 10;   -- consultas lentas
```

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/postgresql-best-practices/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
