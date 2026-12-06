---
name: uncloud-cluster-management
description: "Opera un clúster autoalojado de Uncloud con la CLI uc: alta de máquinas, despliegue de servicios desde Compose, publicación de puertos HTTP/HTTPS/TCP/UDP, ingress con Caddy, rutas hacia dispositivos fuera del clúster, escalado, volúmenes y diagnóstico con logs. Úsala cuando pidan 'despliega esto en Uncloud', 'publica el puerto con Caddy' o 'añade una máquina al clúster'."
category: infraestructura
tags: ["uncloud", "docker", "self-hosting", "caddy", "wireguard", "despliegue", "cli"]
---

# Gestión de clústeres Uncloud

Uncloud es una plataforma de autoalojamiento descentralizada: contenedores Docker repartidos en máquinas iguales, red mesh WireGuard entre ellas y Caddy como proxy inverso global. La CLI `uc` es la interfaz para todo el ciclo: máquinas, servicios, imágenes, volúmenes, DNS y contexto.

## Cuándo usar

- Arrancar un clúster con `uc machine init` o unir una máquina con `uc machine add`.
- Desplegar servicios desde un fichero Compose con `uc deploy`.
- Publicar puertos HTTP, HTTPS, TCP o UDP.
- Configurar el ingress con `x-caddy`, `x-ports` o `--caddyfile`.
- Exponer por el proxy del clúster un dispositivo de la red local que no corre contenedores.
- Revisar logs, estado de servicios, volúmenes, DNS o colocación de réplicas.

Si el destino es Kubernetes gestionado, esto no aplica: usa `kubernetes-operacion`. Para preparar la máquina base, `vps-ubuntu`; para aprovisionar la infraestructura como código, `terraform-infraestructura`.

## Cómo funciona

- **Sin plano de control central.** Todas las máquinas son pares iguales unidos por WireGuard.
- **Caddy corre como servicio global** en cada máquina y obtiene los certificados TLS de Let's Encrypt.
- **Red overlay** por defecto en `10.210.0.0/16`, con DNS propio dentro del mesh.
- **El Caddyfile se autogenera.** No lo edites a mano: usa las extensiones de Compose o `--caddyfile`.
- **Los despliegues son sin caída por defecto:** Uncloud espera a los health checks antes de terminar los contenedores antiguos.

```bash
uc machine init user@host --name machine-1
uc service run --name web -p app.example.com:8080/https nginx:latest
uc deploy
```

## Máquinas

| Comando | Para qué |
|---|---|
| `uc machine init user@host` | Arrancar la primera máquina y el clúster |
| `uc machine add user@host` | Unir una máquina al clúster existente |
| `uc machine ls` | Listar máquinas |
| `uc machine update NAME --public-ip IP` | Actualizar la IP pública del ingress |
| `uc machine rm NAME` | Quitar una máquina |

Opciones útiles de `init`: `--name`, `--network 10.210.0.0/16`, `--no-caddy`, `--no-dns` y `--public-ip auto|IP|none`.

## Servicios

| Comando | Para qué |
|---|---|
| `uc service ls` o `uc ls` | Listar servicios |
| `uc service run IMAGE` | Ejecutar un servicio de un solo contenedor |
| `uc deploy` | Desplegar desde `compose.yaml` |
| `uc deploy --no-build` | Desplegar imágenes ya empujadas, sin recompilar |
| `uc deploy --recreate` | Forzar la recreación de los servicios |
| `uc scale SERVICE N` | Fijar el número de réplicas |
| `uc service logs SERVICE` / `uc service exec SERVICE` | Ver logs / abrir shell en el contenedor |
| `uc service inspect SERVICE` | Información detallada |
| `uc service rm SERVICE` | Eliminar el servicio (conserva volúmenes con nombre) |
| `uc ps` | Todos los contenedores del clúster |

```bash
uc build --push && uc deploy --no-build   # compilar y desplegar en pasos separados
uc logs --since 1h web
uc exec web /bin/sh -c "env"
uc image push myapp:latest -m machine1,machine2
uc volume ls -m machine1
```

## Publicación de puertos

HTTP y HTTPS pasan por el proxy inverso de Caddy:

| Ejemplo | Significado |
|---|---|
| `-p 8080/https` | HTTPS con hostname automático del servicio |
| `-p app.example.com:8080/https` | HTTPS con hostname propio |
| `-p 8080/http` | Solo HTTP, sin TLS |

TCP y UDP se enlazan al host y se saltan Caddy:

| Ejemplo | Significado |
|---|---|
| `-p 5432:5432@host` | TCP 5432 en todas las interfaces |
| `-p 127.0.0.1:5432:5432@host` | TCP 5432 solo en loopback |
| `-p 53:5353/udp@host` | UDP |

`--caddyfile` no puede combinarse con puertos publicados que no sean `@host`.

## Extensiones de Compose

```yaml
services:
  app:
    image: app:latest
    x-ports:
      - example.com:8000/https
    x-caddy: |
      example.com {
        redir https://www.example.com{uri} permanent
      }
    x-machines: machine-1
```

- `x-ports` publica con dominio y protocolo, igual que el argumento de `uc service run`.
- `x-caddy` inyecta configuración propia del servicio. Dentro hay funciones de plantilla: `{{upstreams servicio puerto}}` devuelve las IPs sanas, `{{.Name}}` el nombre del servicio y `{{.Upstreams}}` el mapa completo de servicio a IPs.
- `x-machines` restringe la colocación a una máquina (valor simple) o a una lista.
- Las plantillas de etiqueta de imagen aceptan `{{gitsha N}}`, `{{gitdate "formato"}}` y `{{date "formato"}}`, por ejemplo `myapp:{{gitdate "20060102"}}.{{gitsha 7}}`.

## Rutas a dispositivos fuera del clúster

Para publicar por Caddy un BMC, un NAS o la interfaz de un router sin contenedor real:

1. Crea el fragmento de Caddyfile (`~/device.caddyfile`) con `reverse_proxy` hacia la IP interna. Para certificados autofirmados añade `transport http { tls_insecure_skip_verify }`.
2. Regístralo como servicio con un contenedor que no hace nada:

```bash
uc service run --name device-bmc --caddyfile ~/device.caddyfile registry.k8s.io/pause:3.9
```

3. Verifica que el bloque aparece en `uc caddy config`.

Un registro DNS comodín (`*.tudominio.com` apuntando a la IP pública del clúster) hace que cualquier subdominio nuevo funcione sin tocar DNS otra vez.

## DNS interno, escalado y Caddy

| Nombre | Resuelve a |
|---|---|
| `service-name` o `service-name.internal` | Cualquier contenedor sano |
| `rr.service-name.internal` y `nearest.service-name.internal` | Round-robin y máquina local primero |

```bash
uc scale web 5          # reparte las replicas entre maquinas
uc caddy config         # Caddyfile generado (solo lectura)
uc caddy deploy         # desplegar o actualizar Caddy
uc dns reserve          # reservar un dominio *.uncld.dev
uc ctx use prod         # cambiar de contexto de cluster
```

Para un servicio global, con un contenedor por máquina, usa `deploy: mode: global` en el Compose.

## Errores típicos

- Editar el Caddyfile a mano: el siguiente despliegue lo sobrescribe.
- Proxear un upstream HTTPS con certificado autofirmado sin `tls_insecure_skip_verify`.
- Combinar `--caddyfile` con puertos publicados que no son `@host`.
- Publicar bases de datos con `@host` en todas las interfaces en lugar de loopback.
- Creer que `uc service rm` borra los volúmenes con nombre.
- Buscar bloques propios en `uc caddy config` cuando el socket de administración no responde: revisa `uc inspect caddy` y sus logs.
- Dar por hecho que un contenedor llega a una IP de la LAN sin comprobar el encaminamiento del host.
- Trabajar en el contexto equivocado y desplegar en el clúster que no era.

## Checklist antes de entregar

1. ¿Todas las máquinas previstas están en `uc machine ls` y con IP pública correcta?
2. ¿Los servicios desplegados están sanos y con las réplicas pedidas?
3. ¿Cada puerto publicado usa `@host` solo cuando de verdad debe saltarse Caddy?
4. ¿La configuración personalizada de Caddy va por `x-caddy` o `--caddyfile`, no editada a mano?
5. ¿Las restricciones de colocación en `x-machines` son las buscadas?
6. ¿Las credenciales y contraseñas llegan por variables de entorno, no escritas en el Compose?
7. ¿Los volúmenes con datos están identificados y sobreviven a `uc service rm`?
8. ¿El contexto activo es el clúster correcto?
9. ¿Hay una ruta de vuelta atrás si el despliegue falla a medias?

## Continuar el trabajo

- `vps-ubuntu` para preparar y endurecer las máquinas que entran al clúster.
- `kubernetes-operacion` si el destino final es un orquestador gestionado.
- `terraform-infraestructura` para aprovisionar la infraestructura de forma reproducible.
- `devsecops` para encadenar el despliegue con el escaneo y las puertas de seguridad.
- `automatizacion-redes` para el diagnóstico de conectividad y del mesh WireGuard.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `uncloud-cluster-management` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/uncloud/SKILL.md