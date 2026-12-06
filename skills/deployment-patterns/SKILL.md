---
name: deployment-patterns
description: "Patrones de despliegue sin caída y puesta en producción: elección entre rolling, azul-verde y canario, imágenes Docker multi-etapa, pipeline de CI/CD, sondas de salud, configuración por entorno y plan de reversión. Úsala cuando haya que 'preparar un despliegue', 'dockerizar la app', 'montar el pipeline' o 'revisar si está listo para producción'."
category: infraestructura
tags: ["despliegue", "ci-cd", "docker", "kubernetes", "rollback", "produccion", "observabilidad"]
---

# Patrones de despliegue

Flujos de puesta en producción y CI/CD para aplicaciones web, con el foco en no perder disponibilidad ni quedarse sin marcha atrás.

## Cuándo usar
- Se monta un pipeline de CI/CD desde cero.
- Hay que dockerizar una aplicación y dejar la imagen reproducible.
- Se elige estrategia de despliegue: rolling, azul-verde o canario.
- Se definen sondas de salud o comprobaciones de preparación.
- Se prepara una entrega a producción y hay que revisar la lista previa.

Si el problema es el clúster en sí (endurecimiento, políticas, RBAC), usa `kubernetes-operacion`. Si es la infraestructura como código, `terraform-infraestructura`. Para servidores propios, `vps-ubuntu`.

## Estrategias de despliegue
| Estrategia | Cómo funciona | Ventaja | Coste | Cuándo |
| --- | --- | --- | --- | --- |
| Rolling | Se sustituyen instancias por tandas; conviven dos versiones | Sin caída | Exige cambios compatibles hacia atrás | Despliegue habitual |
| Azul-verde | Dos entornos idénticos y cambio atómico de tráfico | Reversión instantánea | Duplica infraestructura durante el cambio | Servicios críticos |
| Canario | Un porcentaje pequeño de tráfico va a la versión nueva | Detecta fallos con tráfico real | Necesita reparto de tráfico y métricas | Alto tráfico y cambios arriesgados |

- En rolling, la base de datos debe aguantar que la versión vieja y la nueva escriban a la vez.
- En azul-verde, el entorno antiguo queda en espera hasta confirmar la versión nueva.
- En canario, sube el porcentaje por tramos (5 % → 50 % → 100 %) y mira las métricas en cada salto.

## Docker: imagen multi-etapa
```dockerfile
# Etapa 1: dependencias
FROM node:22-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --production=false

# Etapa 2: compilacion
FROM node:22-alpine AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build
RUN npm prune --production

# Etapa 3: imagen final
FROM node:22-alpine AS runner
WORKDIR /app
RUN addgroup -g 1001 -S appgroup && adduser -S appuser -u 1001
USER appuser
COPY --from=builder --chown=appuser:appgroup /app/node_modules ./node_modules
COPY --from=builder --chown=appuser:appgroup /app/dist ./dist
COPY --from=builder --chown=appuser:appgroup /app/package.json ./
ENV NODE_ENV=production
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/health || exit 1
CMD ["node", "dist/server.js"]
```

Variantes por lenguaje:
- Go: compilar con `CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w"` en `golang:1.22-alpine` y copiar el binario a `alpine:3.19` con `ca-certificates`.
- Python: instalar dependencias con `uv pip install --system --no-cache` en `python:3.12-slim` y copiar `site-packages` a la imagen final; ejecutar con `gunicorn`.

Reglas de la imagen:
- Etiqueta de versión fija (`node:22-alpine`, nunca `:latest`).
- Copia primero los ficheros de dependencias para aprovechar la caché de capas.
- Usuario sin privilegios y `.dockerignore` con `node_modules`, `.git` y pruebas.
- Instrucción `HEALTHCHECK` y límites de CPU y memoria en el orquestador.
- Secretos por variables de entorno o gestor de secretos, jamás dentro de la imagen.

## Pipeline de CI/CD
```yaml
name: CI/CD
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm run typecheck
      - run: npm test -- --coverage
```

Construcción y publicación: en la misma ejecución, tras pasar las pruebas, se construye la imagen con Buildx y se publica en el registro (por ejemplo `ghcr.io`) con la etiqueta del SHA del commit, nunca con `latest`. El login usa `GITHUB_TOKEN` y la caché se guarda en el propio GitHub Actions para no recompilar capas que no cambiaron.

Etapas esperadas:
- En cada pull request: lint, tipos, unidades, integración y despliegue de vista previa.
- Al fusionar en la rama principal: lo anterior, construir imagen, desplegar en staging, pruebas de humo y producción.

## Sondas de salud
- `/health` responde 200 con un JSON mínimo; `/health/detailed` comprueba base de datos, caché y APIs externas y devuelve 503 si algo falla.
- Incluye versión y tiempo en marcha en la respuesta detallada para correlacionar con los despliegues.
- Las comprobaciones externas llevan tiempo límite; una sonda que espera indefinidamente no sirve.
- En Kubernetes: `livenessProbe` con `periodSeconds: 30` y `failureThreshold: 3`; `readinessProbe` más agresiva (10 s) para sacar la instancia del balanceador; `startupProbe` con `failureThreshold: 30` para arranques lentos.
- Nunca apuntes la sonda de vida al mismo endpoint que consulta dependencias: un fallo de base de datos reiniciaría todo el servicio.

## Configuración por entorno
- Doce factores: toda la configuración por variables de entorno, nada en el código.
- Variables típicas: `DATABASE_URL`, `REDIS_URL`, `LOG_LEVEL`, `PORT`, `NODE_ENV` y los secretos inyectados por el gestor.
- Valida la configuración al arrancar y falla rápido: un esquema con `zod` que exija URL válida, `JWT_SECRET` de 32 caracteres o más y entorno enumerado evita arranques a medias.
- Registra la configuración efectiva sin valores sensibles para poder comparar entornos.

## Reversión
```bash
kubectl rollout undo deployment/app          # Kubernetes: imagen anterior
vercel rollback                              # Vercel: promocionar el despliegue previo
railway up --commit <sha-anterior>           # Railway: volver al commit anterior
npx prisma migrate resolve --rolled-back <migracion>
```

Antes de dar por bueno un despliegue:
- La imagen anterior existe y está etiquetada.
- Las migraciones son compatibles hacia atrás, sin cambios destructivos.
- Hay banderas de funcionalidad para apagar lo nuevo sin desplegar.
- Las alertas de tasa de error están configuradas.
- La reversión se probó en staging.

## Antes de producción
- Aplicación: pruebas en verde, sin secretos embebidos, errores cubiertos, logs estructurados sin datos personales, endpoint de salud con sentido.
- Infraestructura: imagen reproducible con versiones fijas, variables documentadas y validadas, límites de recursos, escalado horizontal definido, TLS en todos los endpoints.
- Observabilidad: métricas de peticiones, latencia y errores; alertas por umbral; agregación de logs; vigilancia del endpoint de salud.
- Seguridad: dependencias escaneadas, CORS restringido a orígenes conocidos, límite de peticiones, autenticación y autorización verificadas, cabeceras CSP, HSTS y `X-Frame-Options`.
- Operación: plan de reversión documentado, migración probada con datos de tamaño real, guion de incidentes y turno de guardia con escalado.

## Errores típicos
- Usar `:latest` y no saber qué versión está en producción.
- Construir la imagen con dependencias de desarrollo dentro.
- Ejecutar el contenedor como `root`.
- Un solo `COPY` con todo el repositorio y sin caché de capas.
- Desplegar sin endpoint de salud o con una sonda que siempre responde 200.
- Migraciones destructivas sin posibilidad de volver atrás.
- Guardar secretos en la imagen o en el repositorio.
- Configuración distinta entre staging y producción sin documentar.
- Desplegar en viernes sin plan de reversión probado.
- Confundir la sonda de vida con la de preparación y reiniciar instancias sanas.

## Checklist antes de entregar
1. ¿Está elegida y justificada la estrategia de despliegue?
2. ¿La imagen usa versiones fijas y multi-etapa?
3. ¿El contenedor corre sin privilegios y con límites de recursos?
4. ¿El pipeline ejecuta lint, tipos y pruebas antes de construir?
5. ¿El endpoint de salud distingue sano, degradado y caído?
6. ¿Las sondas de Kubernetes tienen umbrales y periodos razonables?
7. ¿Toda la configuración viene del entorno y se valida al arrancar?
8. ¿Hay secretos fuera del código y de la imagen?
9. ¿La reversión está documentada y se probó en staging?
10. ¿Las migraciones son compatibles hacia atrás?
11. ¿Están las alertas de errores y latencia configuradas?
12. ¿Se cubrieron las comprobaciones de seguridad antes de publicar?

## Continuar el trabajo
- `kubernetes-operacion`: para el día a día del clúster una vez desplegado.
- `terraform-infraestructura`: si la infraestructura se define como código.
- `devsecops`: para integrar el escaneo de seguridad en el propio pipeline.
- `database-migration-patterns`: cuando el riesgo principal son los cambios de esquema.
- `vps-ubuntu`: para desplegar sin orquestador en un servidor propio.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `deployment-patterns-1783631602674` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/deployment-patterns/SKILL.md
