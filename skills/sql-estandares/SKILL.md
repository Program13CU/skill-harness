---
name: sql-estandares
description: "Aplica buenas prácticas SQL para consultas eficientes, seguras y mantenibles: formato, joins explícitos, índices, transacciones, seguridad y convenciones de nombres; actívala al escribir o revisar SQL o al optimizar consultas lentas."
category: programacion
tags: ["sql", "optimizacion", "indices", "transacciones", "seguridad"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Buenas prácticas SQL

## Cuándo usar

- Al escribir o revisar consultas SQL, o al optimizar una consulta lenta.
- Al diseñar índices, transacciones o convenciones de nombres en una base de datos.
- Al definir la seguridad de acceso a datos o al auditar consultas existentes.

## Principios centrales

- Escribe SQL claro y legible, con formato consistente y alias significativos; documenta las consultas complejas con comentarios en línea.
- Prioriza el rendimiento de las consultas mediante indexación y optimización adecuadas.
- Implementa buenas prácticas de seguridad para prevenir la inyección SQL y usa transacciones de forma apropiada para la integridad de los datos.

## Escritura de consultas

**Formato y estilo:** MAYÚSCULAS para las palabras clave SQL (SELECT, FROM, WHERE, JOIN); cada cláusula principal en una línea nueva; alias de tabla significativos (por ejemplo, `customers AS c`, no `customers AS x`); subconsultas y condiciones anidadas indentadas de forma consistente; listas de columnas y condiciones alineadas.

**Selección de columnas:** evita `SELECT *` en código de producción y lista explícitamente las columnas necesarias; usa alias de columna para aclarar la salida (`SELECT first_name AS "First Name"`); considera el orden de las columnas en el SELECT para una agrupación lógica.

```sql
SELECT c.customer_id, c.customer_name, o.order_date, o.total_amount
FROM customers AS c
INNER JOIN orders AS o ON c.customer_id = o.customer_id
WHERE o.order_date >= '2024-01-01' AND o.status = 'completed'
ORDER BY o.order_date DESC;
```

**Filtrado y condiciones:** coloca las condiciones más restrictivas primero en WHERE; prefiere `IN` sobre múltiples condiciones `OR`; usa `EXISTS` en lugar de `IN` en subconsultas cuando compruebes existencia; evita funciones sobre columnas indexadas (`WHERE YEAR(order_date) = 2024`) y prefiere la comparación por rango (`WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01'`); usa consultas parametrizadas para prevenir la inyección SQL.

```sql
-- Preferido: usar EXISTS para comprobar existencia
SELECT c.customer_name FROM customers AS c
WHERE EXISTS (SELECT 1 FROM orders AS o
    WHERE o.customer_id = c.customer_id AND o.order_date > '2024-01-01');
```

## Buenas prácticas con JOIN

- Usa siempre sintaxis de JOIN explícita en lugar de joins implícitos en el WHERE y especifica el tipo (INNER, LEFT, RIGHT, FULL OUTER).
- Ordena los joins de la tabla más grande a la más pequeña cuando sea posible, usa el tipo adecuado a los datos y sé prudente con los CROSS JOIN.

```sql
-- Join explícito (preferido)
SELECT c.name, o.order_id FROM customers AS c
INNER JOIN orders AS o ON c.customer_id = o.customer_id;
-- Evitar: join implícito
SELECT c.name, o.order_id FROM customers c, orders o
WHERE c.customer_id = o.customer_id;
```

## Optimización del rendimiento

**Indexación:** crea índices en las columnas usadas en WHERE, JOIN y ORDER BY; considera índices compuestos para consultas con varias columnas; evita el exceso de índices, pues cada uno añade coste de escritura; analiza y mantén los índices con regularidad; usa índices de cobertura (covering indexes) para consultas frecuentes.

**Consultas:** usa EXPLAIN / EXPLAIN ANALYZE para entender los planes de ejecución; limita los resultados con TOP/LIMIT cuando no necesites todos; usa paginación para conjuntos grandes; evita las subconsultas correlacionadas y usa JOIN; considera la caché de consultas para las frecuentes.

```sql
-- Paginación
SELECT product_id, product_name, price FROM products
ORDER BY product_id
LIMIT 20 OFFSET 40;
```

**Agregación:** filtra antes de agrupar cuando sea posible (WHERE frente a HAVING); usa las funciones de agregación adecuadas (COUNT, SUM, AVG, etc.); considera las funciones de ventana para totales acumulados y rankings.

```sql
-- Eficiente: filtrar antes de agregar
SELECT category_id, COUNT(*) AS product_count FROM products
WHERE active = true
GROUP BY category_id
HAVING COUNT(*) > 10;
```

## Gestión de transacciones

- Mantén las transacciones lo más cortas posible, usa el nivel de aislamiento adecuado e incluye siempre manejo de errores con ROLLBACK.
- Evita la interacción del usuario durante transacciones abiertas y usa savepoints para operaciones complejas de varios pasos.

```sql
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 100 WHERE account_id = 1;
UPDATE accounts SET balance = balance + 100 WHERE account_id = 2;
IF @@ERROR <> 0 ROLLBACK TRANSACTION; ELSE COMMIT TRANSACTION;
```

## Seguridad

- Usa siempre consultas parametrizadas o sentencias preparadas y nunca concatenes entrada del usuario directamente en cadenas SQL.
- Aplica el principio de mínimo privilegio en los usuarios de base de datos, audita y registra el acceso a datos sensibles, y cifra los datos sensibles en reposo y en tránsito.

```sql
-- Usar consultas parametrizadas (pseudocódigo)
PREPARE stmt FROM 'SELECT * FROM users WHERE username = ?';
EXECUTE stmt USING @username;
```

## Modificación de datos

- **INSERT:** especifica siempre los nombres de las columnas de forma explícita; usa inserciones masivas para varias filas cuando sea posible; considera MERGE/UPSERT para escenarios de insertar-o-actualizar.
- **UPDATE:** incluye siempre una cláusula WHERE (salvo que actualices todas las filas a propósito); prueba la consulta con un SELECT primero; usa transacciones en las actualizaciones críticas.
- **DELETE:** incluye siempre una cláusula WHERE; usa borrados lógicos (soft deletes) con indicadores de estado para datos recuperables; considera los efectos CASCADE en las tablas relacionadas.

```sql
INSERT INTO customers (customer_name, email, created_at)
VALUES ('John Doe', 'john@example.com', CURRENT_TIMESTAMP),
       ('Jane Smith', 'jane@example.com', CURRENT_TIMESTAMP);
```

## Convenciones de nombres

- Usa snake_case para tablas y columnas y sustantivos en singular (`customer`, no `customers`).
- Prefija las claves primarias con el nombre de la tabla (`customer_id`) y usa nombres descriptivos (`order_total`, no `ot`); prefija las columnas booleanas (`is_active`, `has_shipped`).

## Documentación

- Comenta la lógica de negocio compleja dentro de las consultas y documenta los procedimientos almacenados con propósito, parámetros y ejemplos.
- Mantén un diccionario de datos con descripciones de tablas y columnas y usa control de versiones para los cambios de esquema.

## Manejo de errores

- Implementa manejo de errores adecuado en los procedimientos almacenados y usa bloques TRY-CATCH donde estén soportados.
- Registra los errores con contexto suficiente para la depuración y devuelve mensajes de error significativos a las aplicaciones que llaman.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/sql-best-practices/SKILL.md
- Licencia: Apache-2.0
