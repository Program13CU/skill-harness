---
name: redis-estandares
description: "Aplica buenas prácticas de Redis: convenciones de nombres de claves, elección de estructuras de datos, patrones de caché, TTL y memoria, transacciones y Lua, alta disponibilidad, persistencia y seguridad. Actívala al usar Redis para caché, sesiones, colas o analítica en tiempo real."
category: datos
tags: ["redis", "cache", "clave-valor", "rendimiento", "alta-disponibilidad"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Buenas prácticas de Redis

Directrices para caché, estructuras de datos y operaciones clave-valor de alto rendimiento. En los ejemplos, el separador «·» indica comandos distintos que se ejecutan por separado.

## Cuándo usar

- Al usar Redis para caché, sesiones, analítica en tiempo real o colas de mensajes.
- Al elegir la estructura de datos adecuada para un caso de uso.
- Al definir nombres de claves, expiración, memoria, alta disponibilidad, persistencia o seguridad.

## Principios básicos

- Usa Redis para caché, sesiones, analítica en tiempo real y colas de mensajes, con la estructura de datos apropiada en cada caso.
- Define convenciones de nombres de claves y políticas de expiración, diseña pensando en alta disponibilidad y persistencia, y monitoriza el uso de memoria para optimizar el rendimiento.

## Nombres de claves

- Usa dos puntos como separador de espacios de nombres, incluye tipo de objeto e identificador, y mantén claves cortas pero descriptivas con un patrón consistente.

```
user:1234:profile   user:1234:sessions   order:5678:items   cache:api:products:list
queue:email:pending   session:abc123def456   rate_limit:api:user:1234
```

## Estructuras de datos

- **Strings**: almacenamiento simple, contadores y caché; usa `MGET`/`MSET` para lotes.
- **Hashes**: objetos con varios campos; más eficientes en memoria que varias claves string y admiten actualización parcial.
- **Lists**: colas, elementos recientes y muros de actividad; considera operaciones bloqueantes para consumidores.
- **Sets**: colecciones únicas, etiquetas y relaciones; admiten unión, intersección y diferencia.
- **Sorted sets**: rankings, colas de prioridad y series temporales; ordenados por puntuación.
- **Streams**: streaming de eventos y logs; admiten grupos de consumidores para procesamiento distribuido.

```redis
SET cache:user:1234 '{"name":"John","email":"john@example.com"}' EX 3600
INCR stats:pageviews:homepage · INCRBY stats:downloads:file123 5 · SETNX lock:resource:456 "owner:abc" EX 30

HSET user:1234 name "John Doe" email "john@example.com" created_at "2024-01-15"
HGET user:1234 email · HMGET user:1234 name email · HINCRBY user:1234 login_count 1 · HGETALL user:1234

LPUSH queue:emails '{"to":"user@example.com","subject":"Welcome"}' · RPOP queue:emails · BRPOP queue:emails 30
LPUSH user:1234:activity "viewed product 567" · LTRIM user:1234:activity 0 99 · LRANGE user:1234:activity 0 9

SADD user:1234:interests "technology" "music" "travel" · SISMEMBER user:1234:interests "music"
SINTER user:1234:interests user:5678:interests · SADD online:users "user:1234" · SREM online:users "user:1234" · SMEMBERS online:users

ZADD leaderboard:game1 1500 "player:123" 2000 "player:456" · ZREVRANGE leaderboard:game1 0 9 WITHSCORES
ZREVRANK leaderboard:game1 "player:123" · ZADD events:user:1234 1705329600 "login"
ZRANGEBYSCORE events:user:1234 1705329600 1705333200

XADD events:orders * customer_id 1234 product_id 567 amount 99.99 · XREAD COUNT 10 STREAMS events:orders 0
XGROUP CREATE events:orders order-processors $ MKSTREAM
XREADGROUP GROUP order-processors worker1 COUNT 10 STREAMS events:orders > · XACK events:orders order-processors 1234567890-0
```

## Patrones de caché

```python
def get_user(user_id):                       # cache-aside
    cached = redis.get(f"cache:user:{user_id}")
    if cached: return json.loads(cached)
    user = database.get_user(user_id)        # fallo de caché
    redis.setex(f"cache:user:{user_id}", 3600, json.dumps(user))
    return user
def update_user(user_id, data):              # write-through
    database.update_user(user_id, data)
    redis.setex(f"cache:user:{user_id}", 3600, json.dumps(data))
```

```redis
DEL cache:user:1234
SCAN 0 MATCH cache:user:* COUNT 100          # por patrón: usa SCAN, no KEYS, en producción
SADD cache:tags:user:1234 "cache:user:1234:profile" "cache:user:1234:orders"  # invalidación por etiquetas
SMEMBERS cache:tags:user:1234                # después borra cada clave
```

## Expiración, memoria, transacciones y Pub/Sub

- Define siempre TTL en las claves de caché, añade jitter para evitar el efecto estampida (thundering herd) y considera expiración deslizante para sesiones.
- Usa `MULTI`/`EXEC` con `WATCH` para bloqueo optimista y scripts Lua para operaciones atómicas complejas.

```redis
SET cache:data:123 "value" EX 3600 · EXPIRE cache:data:123 3600 · TTL cache:data:123 · PERSIST cache:data:123
INFO memory · MEMORY USAGE cache:large:object
CONFIG SET maxmemory 2gb · CONFIG SET maxmemory-policy allkeys-lru

MULTI · INCR stats:views · LPUSH recent:views "page:123" · EXEC
WATCH user:1234:balance · balance = GET user:1234:balance
MULTI · SET user:1234:balance (balance - 100) · EXEC

PUBLISH channel:notifications '{"type":"alert","message":"New order"}'
SUBSCRIBE channel:notifications · PSUBSCRIBE channel:*
EVAL "return redis.call('GET', KEYS[1])" 1 mykey
```

```lua
-- Límite de tasa (se ejecuta de forma atómica)
local key, limit, window = KEYS[1], tonumber(ARGV[1]), tonumber(ARGV[2])
local current = tonumber(redis.call('GET', key) or '0')
if current >= limit then return 0 end
redis.call('INCR', key)
if current == 0 then redis.call('EXPIRE', key, window) end
return 1
```

## Alta disponibilidad y persistencia

- Replicación: usa réplicas para escalar lecturas y configura persistencia adecuada en el maestro — `REPLICAOF master_host 6379` y `INFO replication` para el estado.
- Sentinel: failover automático con al menos 3 instancias. Cluster: escalado horizontal con datos fragmentados entre nodos; usa hash tags para mantener claves relacionadas en el mismo slot (`SET {user:1234}:profile "data"`).
- Persistencia: snapshots RDB con `BGSAVE` y `CONFIG SET save "900 1 300 10 60 10000"`; AOF con `CONFIG SET appendonly yes`, `CONFIG SET appendfsync everysec` y `BGREWRITEAOF`.

## Seguridad, monitorización y rendimiento

- Exige autenticación, usa TLS, ata la instancia a interfaces concretas y deshabilita los comandos peligrosos (`CONFIG SET requirepass "your_strong_password"` y `AUTH your_strong_password`; en `redis.conf`: `rename-command FLUSHALL ""`, `rename-command FLUSHDB ""`, `rename-command KEYS ""`).
- Usa pool de conexiones con timeouts adecuados, pipelining para lotes, evita claves grandes (más de 100 KB) y usa `SCAN` en lugar de `KEYS` en producción.
- Monitoriza con `INFO`, `INFO memory`, `INFO keyspace`, `CLIENT LIST` y `SLOWLOG GET 10`; `MONITOR` solo para depuración.

```python
pool = redis.ConnectionPool(host='localhost', port=6379, max_connections=50,
                            socket_timeout=5, socket_connect_timeout=5)
redis_client = redis.Redis(connection_pool=pool)
pipe = redis.pipeline()          # pipelining
pipe.get("key1") · pipe.get("key2") · pipe.set("key3", "value") · results = pipe.execute()
```

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/redis-best-practices/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
