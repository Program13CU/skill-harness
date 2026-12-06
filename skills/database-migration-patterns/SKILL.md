---
name: database-migration-patterns
description: "Cambios de esquema en producción sin caídas y sin pasos irreversibles: migraciones solo hacia delante, renombrados con expand-contract, índices concurrentes, rellenos de datos por lotes y flujos concretos para PostgreSQL, Prisma, Drizzle, Kysely, Django y golang-migrate. Úsala cuando pidan 'escribe la migración', 'añade una columna a una tabla grande', 'planifica el rollback' o 'prepara un despliegue sin downtime'."
category: datos
tags: ["migraciones", "postgresql", "prisma", "drizzle", "django", "esquema", "cero-downtime", "sql"]
---

# Patrones de migración de bases de datos

Cambiar el esquema de una base de datos en producción es un despliegue más: tiene ventana de error, plan de vuelta atrás y datos que ya existen. Estas son las reglas y los comandos que evitan bloqueos largos, resultados a medias y entornos desalineados.

## Cuándo usar

- Vas a crear o alterar tablas, columnas o índices.
- Añades, quitas o renombras una columna en una tabla con millones de filas.
- Necesitas rellenar o transformar datos existentes.
- Planificas un despliegue sin downtime y su ventana de rollback.
- Montas la herramienta de migraciones de un proyecto nuevo.

Si el trabajo es solo consultar o modelar datos, esto no aplica: usa `postgresql-estandares` o `bases-de-datos`. Para el diseño del esquema antes de migrarlo, `sql-estandares`. Para la verificación posterior de los datos movidos, `data-quality`.

## Principios que no se negocian

1. **Todo cambio es una migración.** Nunca se altera producción a mano: sin migración no hay auditoría ni repetición.
2. **En producción se avanza, no se retrocede.** El rollback es otra migración nueva hacia delante.
3. **Esquema y datos van separados.** No mezcles DDL y DML en el mismo fichero.
4. **Prueba contra datos de tamaño real.** Lo que funciona con 100 filas puede bloquear una tabla con 10 millones.
5. **Una migración desplegada es inmutable.** No la edites: crea la siguiente.

## PostgreSQL: columnas, índices y borrados

```sql
-- Columna anulable: sin reescritura de tabla, pero toma ACCESS EXCLUSIVE
ALTER TABLE users ADD COLUMN avatar_url TEXT;
-- PostgreSQL 11+: un default no volatil evita la reescritura de la tabla
ALTER TABLE users ADD COLUMN is_active BOOLEAN NOT NULL DEFAULT true;
-- MAL sobre tabla con datos: not_null_violation (SQLSTATE 23502), no rellena nada
ALTER TABLE users ADD COLUMN role TEXT NOT NULL;
```

- Evitar la reescritura **no** evita el bloqueo: `ADD COLUMN` toma `ACCESS EXCLUSIVE` hasta que termina la transacción. Mantén la transacción corta y acota la espera con `lock_timeout`.
- Un default volátil como `clock_timestamp()` sí fuerza reescritura, y sobre tabla vacía un `NOT NULL` sin default puede pasar: ninguno de los dos casos sirve como prueba con datos.
- Para índice en tabla grande: `CREATE INDEX CONCURRENTLY`, que permite escrituras durante la construcción y **no puede ejecutarse dentro de un bloque de transacción**. Casi todas las herramientas necesitan un tratamiento especial para esto.

## Renombrar una columna sin downtime

Para un renombrado puro, expand-contract. `username` manda hasta el corte de lectura:

```sql
-- 1. Expandir
ALTER TABLE users ADD COLUMN display_name TEXT;

-- 2. Desplegar la app v2: lee username y escribe AMBAS columnas de forma atomica en todos los INSERT/UPDATE (trabajos, importaciones, admin).

-- 3. Rellenar por rangos de clave primaria (migracion de datos aparte)
BEGIN;
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
SET LOCAL lock_timeout = '2s';
UPDATE users SET display_name = username
WHERE id > 0 AND id <= 10000
  AND display_name IS DISTINCT FROM username;
COMMIT;

-- 4. Validar cuando todos los rangos terminen, con doble escritura activa
SELECT count(*) AS mismatched_rows FROM users
WHERE display_name IS DISTINCT FROM username;

-- 5. App v3: lee display_name y sigue escribiendo AMBAS
-- 6. Cerrar ventana de rollback: parar el relleno, mover restricciones e indices
-- 7. Contrato en migracion aparte
ALTER TABLE users DROP COLUMN username;
```

- Confirma cada rango por separado y reintenta solo el lote fallido. Ajusta los límites al espacio real de claves, incluidos el cero y los negativos.
- `IS DISTINCT FROM` corrige valores rancios y trata los pares nulos sin reescribirlos en bucle.
- No traigas el valor viejo a memoria de la aplicación y lo escribas después: copia el valor actual de la fila en el mismo `UPDATE`. En Read Committed las escrituras concurrentes se serializan y PostgreSQL reevalúa el predicado tras esperar.
- La doble escritura no repara la deriva anterior por sí sola: drena a los escritores antiguos, valida paridad antes de cambiar las lecturas y, cuando solo escriba el código nuevo, no reinicies el relleno ni vuelvas a lectores antiguos sin plan de reconciliación.

## Rellenos de datos por lotes

```sql
-- MAL: actualiza todo en una transaccion y bloquea la tabla
UPDATE users SET normalized_email = LOWER(email);

-- BIEN: por lotes, con progreso y sin bloquear filas ajenas
DO $$
DECLARE
  batch_size INT := 10000; rows_updated INT;
BEGIN
  LOOP
    UPDATE users SET normalized_email = LOWER(email)
    WHERE id IN (
      SELECT id FROM users WHERE normalized_email IS NULL
      LIMIT batch_size FOR UPDATE SKIP LOCKED
    );
    GET DIAGNOSTICS rows_updated = ROW_COUNT;
    RAISE NOTICE 'Updated % rows', rows_updated;
    EXIT WHEN rows_updated = 0;
    COMMIT;
  END LOOP;
END $$;
```

`FOR UPDATE SKIP LOCKED` es lo que permite que el relleno conviva con el tráfico normal. Si el proceso se cae, el punto de reanudación es la propia condición del `WHERE`.

## Expand-contract en tres fases

| Fase | Qué se despliega | Qué se comprueba |
|---|---|---|
| Expandir | Columna o tabla nueva, anulable o con default | Escritura doble en todos los caminos |
| Migrar | Lectura desde la nueva, escritura en ambas | Paridad de datos y ventana de rollback |
| Contratar | Solo la nueva; se suelta la vieja | Sin lectores pendientes ni dependencias |

La línea de tiempo son puertas de despliegue, no días garantizados: cada paso espera a que el anterior esté drenado y validado. Antes de soltar la columna vieja, revisa vistas, disparadores, índices, claves foráneas y cualquier lector que no sea la aplicación.

## Herramientas por ecosistema

| Herramienta | Crear | Aplicar en producción |
|---|---|---|
| Prisma | `npx prisma migrate dev --name add_user_avatar` | `npx prisma migrate deploy` |
| Drizzle | `npx drizzle-kit generate` | `npx drizzle-kit migrate` |
| Kysely | `kysely migrate make add_user_avatar` | `kysely migrate latest` |
| Django | `python manage.py makemigrations` | `python manage.py migrate` |
| golang-migrate | `migrate create -ext sql -dir migrations -seq add_user_avatar` | `migrate -path migrations -database "$DATABASE_URL" up` |

- **Prisma:** `--create-only` genera la migración vacía para escribir SQL a mano cuando la operación no es expresable (índices concurrentes, rellenos). `migrate reset` es solo de desarrollo.
- **Drizzle:** `drizzle-kit push` empuja el esquema sin fichero de migración; úsalo solo en desarrollo.
- **Kysely:** en las migraciones tipa siempre `Kysely<any>`, no la interfaz de la base de datos: una migración está congelada en el tiempo y no debe depender del esquema actual. `allowUnorderedMigrations` solo en desarrollo, porque desactiva la validación del orden temporal.
- **Django:** `showmigrations` para ver el estado y `makemigrations --empty app_name -n descripcion` para SQL propio. `SeparateDatabaseAndState` saca el campo del modelo sin lanzar el `DROP COLUMN`, que va en la migración siguiente.
- **golang-migrate:** cada migración es un par `.up.sql` / `.down.sql`. Si el estado queda sucio, `migrate ... force VERSION` fija la versión a mano.

## Antipatrones

| Antipatrón | Por qué falla | Qué hacer |
|---|---|---|
| SQL a mano en producción | Sin rastro ni repetición | Siempre fichero de migración |
| Editar una migración ya desplegada | Deriva entre entornos | Crear otra migración |
| `NOT NULL` sin default en tabla con datos | Las filas existentes quedarían nulas | Anulable, rellenar, luego `NOT NULL` |
| Índice en línea sobre tabla grande | Bloquea escrituras durante la construcción | `CREATE INDEX CONCURRENTLY` |
| Esquema y datos en la misma migración | Rollback difícil y transacción larga | Migraciones separadas |
| Soltar la columna antes del código | Errores por columna ausente | Quitar el código y soltar después |

## Errores típicos

- Confundir "no reescribe la tabla" con "no bloquea": el bloqueo sigue ahí.
- Lanzar `ADD COLUMN ... NOT NULL` sin default sobre una tabla con filas.
- Meter `CREATE INDEX CONCURRENTLY` dentro de una transacción y llevarse un error de la herramienta.
- Rellenar millones de filas en un único `UPDATE` y bloquear la tabla media hora.
- Validar la paridad antes de que terminen todos los rangos del relleno.
- Cambiar las lecturas a la columna nueva con escritores antiguos aún vivos.
- Dejar la columna vieja sin plan de reconciliación y volver atrás a ciegas.
- Desplegar sin `lock_timeout` y quedarse esperando un lock detrás de una consulta larga.

## Checklist antes de entregar

1. ¿La migración tiene subida y bajada, o está marcada explícitamente como irreversible?
2. ¿Revisaste el modo de bloqueo y el tiempo que se va a retener?
3. ¿En tablas con datos, la columna nueva es anulable o tiene un default compatible con sus restricciones?
4. ¿Los índices se crean de forma concurrente y fuera de la transacción?
5. ¿El relleno es una migración distinta del cambio de esquema?
6. ¿Se probó contra una copia de datos de tamaño comparable a producción?
7. ¿El relleno va por lotes con límite y reanudación?
8. ¿Hay validación de paridad antes de cambiar las lecturas?
9. ¿Está escrito el plan de rollback, con sus migraciones hacia delante y con quién cierra la ventana?
10. ¿Se comprobó que no quedan lectores de la columna antigua?

## Continuar el trabajo

- `postgresql-estandares` para el detalle del motor y sus bloqueos.
- `sql-estandares` para el diseño del esquema y las consultas.
- `data-quality` para verificar los datos movidos después del relleno.
- `bases-de-datos` para la elección y operación del motor.
- `integration-patterns` para coordinar el despliegue de la aplicación con el cambio de esquema.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `database-migration-patterns-1783631706404` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/database-migrations/SKILL.md