---
name: docker-patterns
description: "Patrones de Docker y Docker Compose para desarrollo y producción: pilas multiservicio, Dockerfile de varias etapas, redes y volúmenes, secretos, endurecimiento del contenedor y contenedores aislados para probar instaladores. Actívala con 'monta el docker-compose', 'revisa este Dockerfile', 'por qué no resuelve el nombre del servicio' o 'prueba el instalador en Debian y Ubuntu'."
category: infraestructura
tags: ["docker", "compose", "contenedores", "despliegue", "seguridad", "redes", "volumenes"]
---

# Patrones de Docker y Docker Compose

Contenedores para desarrollo y producción. Dos principios ordenan lo demás: un
proceso por contenedor y ningún dato importante dentro del contenedor.

## Cuándo usar

- Escribir o revisar un `Dockerfile` y sus etapas.
- Levantar una pila local multiservicio con Compose.
- Depurar redes, volúmenes o permisos entre contenedores.
- Aislar la prueba de un instalador para que no toque el repositorio real y
  endurecer imágenes antes de desplegarlas.

Si el destino es Kubernetes, usa `kubernetes-operacion` o
`cloud-kubernetes-security-hardening`; si es analizar vulnerabilidades de la
imagen, `container-security-scanning-with-trivy`; si es desplegar sin
contenedores, `vps-ubuntu`.

## Compose para desarrollo local
```yaml
services:
  app:
    build: { context: ., target: dev }
    ports: ["3000:3000"]
    volumes: [.:/app, /app/node_modules]
    environment: [DATABASE_URL=postgres://postgres:postgres@db:5432/app_dev]
    depends_on: { db: { condition: service_healthy } }
  db:
    image: postgres:16-alpine
    environment: [POSTGRES_PASSWORD=postgres, POSTGRES_DB=app_dev]
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck: { test: ["CMD-SHELL", "pg_isready -U postgres"], interval: 5s, timeout: 3s, retries: 5 }
volumes:
  pgdata:
```

El montaje del código da recarga en caliente y el volumen anónimo
`/app/node_modules` protege las dependencias del contenedor de las del anfitrión.
`condition: service_healthy` espera a que la base esté lista de verdad, no solo
arrancada.

## Dockerfile de varias etapas
```dockerfile
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --production
FROM node:22-alpine AS production
WORKDIR /app
RUN addgroup -g 1001 -S appgroup && adduser -S appuser -u 1001
USER appuser
COPY --from=build --chown=appuser:appgroup /app/dist ./dist
COPY --from=build --chown=appuser:appgroup /app/node_modules ./node_modules
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://localhost:3000/health || exit 1
CMD ["node", "dist/server.js"]
```

`npm ci` en una etapa propia hace que la caché de capas solo se invalide cuando
cambian las dependencias; la etapa final no lleva herramientas de compilación ni
usuario root.

## Entornos, redes y volúmenes
```bash
docker compose up                       # desarrollo, carga el override
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
docker compose -f compose.yaml config --quiet   # valida antes de construir
```

`docker-compose.override.yml` se carga solo con los ajustes de desarrollo; para
producción se usa un fichero explícito.

- Dentro de la misma red, cada servicio se resuelve por su nombre: desde `app`,
  el anfitrión `db` es el contenedor de base de datos.
- Segmenta por redes (la base solo en la de backend) y publica puertos en
  `127.0.0.1` si solo los necesitas desde el anfitrión; en producción omite
  `ports`.
- Volumen con nombre para lo persistente, montaje de directorio para el código y
  volumen anónimo para lo que genera el contenedor.
- Ante un fallo de resolución, comprueba con `nslookup` dentro del contenedor
  antes de tocar el YAML.
- En producción, `restart: always` y límites de CPU y memoria; Compose solo no
  sustituye a un orquestador para cargas multiservicio serias.

## Endurecimiento y secretos
```yaml
services:
  app:
    security_opt: [no-new-privileges:true]
    read_only: true
    tmpfs: [/tmp, /app/.cache]
    cap_drop: [ALL]
    cap_add: [NET_BIND_SERVICE]   # solo si hay que escuchar en puertos < 1024
```

- Etiquetas fijas y, si se puede, imagen base por digest; nunca `:latest`.
- Usuario no root con UID y GID numéricos, `read_only: true` y `pids_limit`
  finito; solo los temporales que la aplicación necesita quedan escribibles.
- Secretos por `env_file` con un `.env` ignorado por git o por secretos de Docker
  en modo Swarm; nunca `ENV API_KEY=...` en el Dockerfile, porque queda en las
  capas y en el historial.

## Contenedores para probar instaladores

- Linux real (Debian, Ubuntu) en contenedor, con una copia desechable del
  proyecto para que la prueba no modifique el repositorio original. macOS no
  puede correr como contenedor de Linux porque comparte kernel: se prueba
  nativo. Windows necesita un motor para Windows y la lógica multiplataforma va
  en un runner nativo.
- Monta el repositorio en solo lectura y copia el proyecto a un espacio de
  escritura temporal antes de cualquier cambio; el espacio de trabajo va con
  `noexec`, UID/GID 1000 y `mode=0700`.
- Servicio por defecto con `network_mode: none`; la red se añade solo con un
  servicio de acceso explícito y visible.
- No pases credenciales del anfitrión dentro del contenedor ni montes sus
  directorios.
- Por defecto, simulación (`dry-run`); los modos que escriben se piden uno a uno.
- Nada de interpolar rutas en comandos de shell: usa vectores de argumentos.
- Limpia el contenedor con nombre exacto al terminar; los recursos del proyecto
  de Compose se retiran con `down --remove-orphans`.

Si el flujo necesita autenticación por navegador, el callback escucha en
`127.0.0.1` dentro del contenedor y la publicación de puertos no llega al bucle
local: hay que puentearlo con un relay. Borra el contenedor al acabar, porque el
token queda dentro.

## Depuración

Sin `.dockerignore` (`node_modules`, `.git`, `.env`, `dist`, `coverage`, `*.log`),
`COPY . .` mete secretos y dependencias en la imagen.

```bash
docker compose logs -f app
docker compose exec app nslookup db      # resolucion entre servicios
docker compose down                      # -v borra tambien los volumenes
```

## Errores típicos

- Desplegar en producción con Compose sin orquestador ni límites de recursos.
- Guardar datos solo dentro del contenedor y perderlos al recrearlo.
- Ejecutar como root por comodidad.
- Usar `:latest` y romper la reproducibilidad del build.
- Meter todos los servicios en un único contenedor.
- Escribir secretos en el compose, en el Dockerfile o copiarlos con la imagen.
- Publicar la base de datos en `0.0.0.0` sin necesidad.
- Dar red al contenedor de pruebas sin querer, por una variable de entorno.

## Checklist antes de entregar

1. ¿Cada servicio ejecuta un solo proceso y está claro cuál?
2. ¿Las etiquetas de imagen están fijadas por versión o digest, y corre como
   usuario no root?
3. ¿Los datos persistentes viven en volúmenes con nombre?
4. ¿Los servicios de los que dependen otros tienen comprobación de salud?
5. ¿La red expone solo los puertos y servicios necesarios?
6. ¿Los secretos entran por entorno o por fichero ignorado por git?
7. ¿`docker compose config --quiet` valida sin errores?
8. ¿El contenedor de pruebas monta el repositorio en solo lectura y sin red?
9. ¿Se limpiaron los contenedores, redes y volúmenes de la prueba?

## Continuar el trabajo

- `devsecops` para escanear imágenes y llevar los controles al pipeline.
- `container-security-scanning-with-trivy` para el análisis de vulnerabilidades.
- `kubernetes-operacion` cuando el despliegue pasa a un clúster.
- `terraform-infraestructura` para la infraestructura que aloja los contenedores.
- `vps-ubuntu` para el servidor de destino sin orquestador.
- `automatizacion-procesos` para encadenar builds y despliegues.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `docker-patterns-1783628298922` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/docker-patterns/SKILL.md