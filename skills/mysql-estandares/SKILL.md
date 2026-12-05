---
name: mysql-estandares
description: "Aplica buenas prácticas de MySQL para diseño de esquema, tipos de datos, indexación, optimización de consultas, transacciones, seguridad y mantenimiento. Actívala al crear o revisar esquemas MySQL, al diagnosticar consultas lentas o al ajustar la configuración del servidor."
category: datos
tags: ["mysql", "bases-de-datos", "sql", "optimizacion", "indices"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Buenas prácticas de MySQL

Directrices para diseño de esquema, consultas y administración de MySQL/MariaDB.

## Cuándo usar

- Al diseñar o revisar un esquema MySQL/MariaDB.
- Al diagnosticar consultas lentas o planes de ejecución malos, decidir tipos de datos, índices o motor de almacenamiento, o ajustar la configuración del servidor.

## Principios básicos

- Diseña con el motor adecuado (InnoDB para la mayoría de casos) y tipos de datos ajustados para minimizar almacenamiento y mejorar rendimiento.
- Optimiza con `EXPLAIN` y una indexación correcta, usa pool de conexiones y caché de consultas cuando corresponda, y aplica prácticas de endurecimiento de seguridad específicas de MySQL.

## Esquema

- Motores: InnoDB por defecto (ACID, bloqueo a nivel de fila); MyISAM solo para cargas de lectura intensiva sin transacciones; MEMORY para tablas temporales rápidas.
- Tipos: usa el más pequeño que cubra tus necesidades, `INT UNSIGNED` frente a `BIGINT`, `DECIMAL` para finanzas (nunca `FLOAT`/`DOUBLE`), `ENUM` para conjuntos fijos, `VARCHAR` para longitud variable y `CHAR` para fija; usa siempre el charset `utf8mb4` para Unicode completo.
- Claves primarias: enteras `AUTO_INCREMENT`; considera UUID como `BINARY(16)` en sistemas distribuidos y evita claves primarias compuestas.

```sql
CREATE TABLE orders (
    order_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, customer_id INT UNSIGNED NOT NULL,
    order_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP, total_amount DECIMAL(12, 2) NOT NULL,
    status ENUM('pending','processing','shipped','delivered','cancelled') NOT NULL DEFAULT 'pending',
    INDEX idx_customer (customer_id), INDEX idx_date_status (order_date, status),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE products (
    product_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, sku VARCHAR(50) NOT NULL,
    name VARCHAR(255) NOT NULL, description TEXT, price DECIMAL(10, 2) NOT NULL,
    quantity SMALLINT UNSIGNED NOT NULL DEFAULT 0, weight DECIMAL(8, 3),
    is_active TINYINT(1) NOT NULL DEFAULT 1, created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_sku (sku)
) ENGINE=InnoDB;

CREATE TABLE distributed_events ( -- UUID optimizado como BINARY(16)
    event_id BINARY(16) PRIMARY KEY, event_type VARCHAR(50) NOT NULL,
    payload JSON, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO distributed_events (event_id, event_type, payload)
VALUES (UUID_TO_BIN(UUID()), 'user_signup', '{"user_id": 123}');
SELECT * FROM distributed_events WHERE event_id = UUID_TO_BIN('550e8400-e29b-41d4-a716-446655440000');
```

## Indexación

- Usa B-tree (por defecto) para la mayoría de consultas, `FULLTEXT` para búsqueda de texto y `SPATIAL` para datos geográficos.
- Indexa las columnas usadas en `WHERE`, `JOIN`, `ORDER BY` y `GROUP BY`, poniendo las más selectivas primero en índices compuestos; evita indexar en solitario columnas de baja cardinalidad y elimina los índices que no se usan.

```sql
CREATE INDEX idx_orders_customer_date ON orders(customer_id, order_date);
CREATE INDEX idx_orders_covering ON orders(customer_id, order_date, status, total_amount);
ALTER TABLE products ADD FULLTEXT INDEX ft_name_desc (name, description);
SELECT * FROM products WHERE MATCH(name, description) AGAINST('wireless bluetooth' IN NATURAL LANGUAGE MODE);
SELECT table_schema, table_name, index_name, seq_in_index, column_name, cardinality   -- uso de índices
FROM information_schema.STATISTICS WHERE table_schema = 'your_database'
ORDER BY table_name, index_name, seq_in_index;
```

## Optimización de consultas

- Analiza los planes con `EXPLAIN`: busca escaneos completos (`type: ALL`), comprueba el uso de índices y compara filas examinadas frente a devueltas.
- Evita `SELECT *` en producción, usa `LIMIT` para paginar, prefiere `JOIN` a subconsultas y sentencias preparadas para consultas repetidas.

```sql
EXPLAIN FORMAT=JSON
SELECT c.name, COUNT(o.order_id) AS order_count
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE c.created_at > '2024-01-01' GROUP BY c.customer_id;

SELECT order_id, order_date, total_amount FROM orders          -- paginación
WHERE customer_id = ? ORDER BY order_date DESC LIMIT 20 OFFSET 0;
SELECT order_id, order_date, total_amount FROM orders          -- paginación por keyset
WHERE customer_id = ? AND (order_date, order_id) < (?, ?)
ORDER BY order_date DESC, order_id DESC LIMIT 20;

-- Errores frecuentes
SELECT * FROM orders WHERE YEAR(order_date) = 2024;                    -- evitar: función sobre columna indexada
SELECT * FROM orders WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01';  -- preferible: rango
SELECT * FROM users WHERE user_id = '123';                             -- evitar: conversión implícita (user_id INT)
SELECT * FROM users WHERE user_id = 123;                               -- preferible
SELECT * FROM products WHERE name LIKE '%phone%';                      -- evitar: comodín inicial
SELECT * FROM products WHERE MATCH(name) AGAINST('phone');             -- preferible: fulltext
```

## JSON, transacciones y replicación

- Usa el tipo `JSON` (MySQL 5.7+) y crea columnas generadas para los campos que consultes con frecuencia.
- Usa InnoDB para tablas transaccionales, mantén las transacciones cortas (`START TRANSACTION` … `COMMIT`, comprobando errores) y elige el nivel de aislamiento adecuado (`SET TRANSACTION ISOLATION LEVEL READ COMMITTED`); dirige las lecturas a réplicas con separación lectura/escritura y vigila el retraso de replicación (`SHOW SLAVE STATUS\G` y `SELECT TIMESTAMPDIFF(SECOND, MAX(LAST_APPLIED_TRANSACTION_END_APPLY_TIMESTAMP), NOW()) AS lag_seconds FROM performance_schema.replication_applier_status_by_worker;`).

```sql
CREATE TABLE events (
    event_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, event_type VARCHAR(50) NOT NULL,
    payload JSON NOT NULL, user_id INT UNSIGNED AS (payload->>'$.user_id') STORED,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, INDEX idx_user_id (user_id)
);
SELECT event_id, event_type, JSON_EXTRACT(payload, '$.action') AS action
FROM events WHERE JSON_EXTRACT(payload, '$.user_id') = 123;
SELECT * FROM events WHERE payload->'$.user_id' = 123;
```

## Seguridad, mantenimiento y configuración

- Usa contraseñas fuertes y SSL/TLS, aplica el principio de mínimo privilegio, usa sentencias preparadas contra inyección SQL y audita las operaciones sensibles: `CREATE USER 'app_user'@'%' IDENTIFIED BY 'secure_password'; GRANT SELECT, INSERT, UPDATE, DELETE ON mydb.* TO 'app_user'@'%'; FLUSH PRIVILEGES; ALTER USER 'app_user'@'%' REQUIRE SSL; SHOW GRANTS FOR 'app_user'@'%';`
- Mantenimiento y diagnóstico: `ANALYZE TABLE orders, customers, products;` · `OPTIMIZE TABLE orders;` (reclama espacio y desfragmenta) · `CHECK TABLE orders;` (integridad) · `SELECT * FROM mysql.slow_log ORDER BY query_time DESC LIMIT 10;` · `SHOW FULL PROCESSLIST;` · `SHOW ENGINE INNODB STATUS;` · tamaño de las tablas: `SELECT table_name, ROUND(data_length/1024/1024, 2) AS data_mb, ROUND(index_length/1024/1024, 2) AS index_mb, table_rows FROM information_schema.TABLES WHERE table_schema = 'your_database' ORDER BY data_length DESC;`

```ini
# my.cnf
[mysqld]
innodb_buffer_pool_size = 70%_of_RAM
innodb_log_file_size = 256M
innodb_flush_log_at_trx_commit = 1
innodb_flush_method = O_DIRECT
max_connections = 500
wait_timeout = 300
interactive_timeout = 300
query_cache_type = 0              # caché de consultas (deshabilitada en MySQL 8.0+)
slow_query_log = 1
slow_query_log_file = /var/log/mysql/slow.log
long_query_time = 2
```

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/mysql-best-practices/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
