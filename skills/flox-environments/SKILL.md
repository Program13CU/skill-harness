---
name: flox-environments
description: "Crea entornos de desarrollo reproducibles y multiplataforma con Flox, el gestor declarativo basado en Nix: paquetes de sistema (compiladores, bases de datos, librerías nativas), versiones fijadas para todo el equipo, servicios locales como PostgreSQL o Redis y un manifiesto .flox/env/manifest.toml que se versiona en git. Úsala con 'no me funciona en mi máquina', 'monta el entorno del proyecto', 'fija las versiones del equipo', 'levanta Postgres y Redis' o 'el agente necesita instalar herramientas sin sudo'."
category: infraestructura
tags: ["entornos", "nix", "reproducibilidad", "toolchain", "devops", "flox", "servicios", "onboarding"]
---

# Entornos reproducibles con Flox

Un manifiesto TOML define el entorno completo: todo el equipo obtiene los mismos
paquetes, herramientas y configuración en macOS y Linux, sin contenedores. Va
sobre Nix, con más de 150 000 paquetes.

## Cuándo usar

- El proyecto necesita **paquetes de sistema** (compiladores, bases de datos,
  utilidades de CLI) además de las dependencias del lenguaje.
- La reproducibilidad importa: debe funcionar igual en el portátil de un
  compañero, en CI o en una máquina recién instalada.
- Varias herramientas tienen que convivir: Python 3.11 + PostgreSQL 16 + Redis +
  Node.js en un solo entorno, en macOS y Linux desde la misma configuración.
- **Un agente de IA necesita instalar herramientas** sin sudo, sin ensuciar el
  sistema y sin chocar con el sandbox.
- Frases que la activan: "no funciona en mi máquina", "monta el entorno", "fija
  versiones", "levanta los servicios", "instala esto sin sudo".

Fuera de alcance: para un solo runtime sin dependencias de sistema bastan `nvm`,
`pyenv` o `rustup`; para aislamiento de sistema operativo completo, un contenedor.
Flox ocupa el punto intermedio. Requisito previo: Flox instalado (macOS, Linux y
Docker en `flox.dev/docs`).

## Rutas y comandos

| Ruta | Qué es |
|---|---|
| `.flox/env/manifest.toml` | Definición del entorno; se versiona en git |
| `$FLOX_ENV` | Paquetes en ejecución; contiene `bin/`, `lib/`, `include/` |
| `$FLOX_ENV_CACHE` | Almacén local persistente para cachés, venvs y datos |
| `$FLOX_ENV_PROJECT` | Raíz del proyecto, donde vive `.flox/` |

```bash
flox init                       # crear entorno
flox search <package> [--all]   # buscar paquetes
flox show <package>             # ver versiones disponibles
flox install <package>          # anadir paquete
flox list                       # listar instalados
flox activate                   # entrar en el entorno
flox activate -- <cmd>          # ejecutar sin abrir subshell
flox edit                       # editar el manifiesto
```

Lo que no está en el manifiesto no existe para el resto del equipo.

## Manifiesto: instalación, versiones y plataformas

```toml
# .flox/env/manifest.toml

[install]
ripgrep.pkg-path = "ripgrep"
nodejs.pkg-path = "nodejs"
nodejs.version = "^20.0"                    # rango semver
postgres.pkg-path = "postgresql"
postgres.version = "16.2"                   # version exacta
valgrind.pkg-path = "valgrind"
valgrind.systems = ["x86_64-linux", "aarch64-linux"]
gcc.pkg-path = "gcc12"
gcc.priority = 3                            # gana el priority mas bajo
clang.pkg-path = "clang_18"
clang.priority = 5
python.pkg-path = "python311"
python.pkg-group = "python-stack"           # se resuelven juntos
pip.pkg-path = "python311Packages.pip"
pip.pkg-group = "python-stack"

[vars]
DATABASE_URL = "postgres://localhost:5432/myapp"

[hook]
on-activate = """
  echo "Environment ready"
"""

[options]
systems = ["x86_64-linux", "aarch64-linux", "x86_64-darwin", "aarch64-darwin"]
```

- `[install]`: núcleo del entorno, un paquete por entrada.
- `[vars]`: variables estáticas.
- `[hook]`: preparación no interactiva, en cada activación.
- `[profile]`: funciones y alias de la shell interactiva.
- `[options]`: plataformas soportadas.

Los paquetes que solo existen en una plataforma se restringen con `systems`. En
C/C++ hay una trampa conocida: `gcc` por sí solo no expone las cabeceras de
`libstdc++`; hay que añadir también `gcc-unwrapped`.

## Hooks, profile y servicios

Regla: **si debe ocurrir solo, va en `[hook]`; si la persona debe poder teclearlo,
va en `[profile]`.** Los hooks corren en cada activación y deben ser rápidos e
idempotentes, con guardas de caché y banderas como
`$FLOX_ENV_CACHE/.deps_installed`.

```toml
[services]
postgres.command = "postgres -D $FLOX_ENV_CACHE/pgdata -k $FLOX_ENV_CACHE"
redis.command = "redis-server --port 6379 --daemonize no"
```

Arranque con servicios: `flox activate --start-services`. Un entorno de API en
Python con PostgreSQL lleva `python311`, `uv`, `postgresql_16`, `redis` y `jq` en
`[install]`, la caché de `uv` y las URLs en `[vars]`, `initdb` guardado por
comprobación de directorio y el venv con `uv` en `[hook]`, y `serve` y `migrate`
en `[profile]`.

## Compartir entornos

```bash
git add .flox/ && git commit -m "Add Flox environment"
flox push                         # publicar en FloxHub
flox activate -r owner/env-name   # activar un entorno remoto
```

Los entornos de base se reutilizan con `[include]` y `base.floxhub =
"myorg/python-base"`. Un compañero clona, entra en el directorio y ejecuta
`flox activate`: no hay instrucciones de instalación que mantener.

## Agentes y depuración

Un agente que necesita un compilador, una base de datos o un linter lo añade al
manifiesto del proyecto sin sudo, sin tocar paquetes globales y sin salir del
sandbox. Todo cambio queda en `manifest.toml` y se revierte limpiamente.

- Paquete no encontrado: la búsqueda distingue mayúsculas; prueba `--all`.
- Fallo de hook: usa `return`, no `exit`, y protege con `${FLOX_ENV_CACHE:-}`.
- Dependencias obsoletas: borra `$FLOX_ENV_CACHE/.deps_installed`.

## Errores típicos

- Rutas absolutas en `[vars]`; usa `$FLOX_ENV_PROJECT`.
- `exit` dentro de un hook: mata la shell.
- Guardar secretos en el manifiesto, que va a git.
- Hooks lentos sin guarda de idempotencia: reinstalan en cada activación.
- Poner funciones de usuario en `[hook]`: no existen en la shell interactiva.
- Escribir datos dentro del entorno en vez de en `$FLOX_ENV_CACHE`.
- No fijar versión y despertar con una actualización silenciosa.
- Declarar paquetes de macOS sin `systems` y romper el CI de Linux.
- No versionar `.flox/` y dejar el entorno en una sola máquina.

## Checklist antes de entregar

1. ¿El manifiesto está en `.flox/env/manifest.toml` y versionado?
2. ¿Las rutas usan `$FLOX_ENV`, `$FLOX_ENV_CACHE` o `$FLOX_ENV_PROJECT`?
3. ¿Las versiones críticas están fijadas con rango o exactas?
4. ¿Los paquetes por plataforma declaran `systems`?
5. ¿Los conflictos de binarios están resueltos con `priority` o `pkg-group`?
6. ¿Los hooks son idempotentes y no usan `exit`?
7. ¿Lo que la persona debe teclear está en `[profile]`?
8. ¿Los servicios usan `--start-services` y `$FLOX_ENV_CACHE`?
9. ¿No hay secretos en el manifiesto?
10. ¿Se probó `flox activate` desde un clon limpio?

## Continuar el trabajo

- `vps-ubuntu` para llevar el mismo entorno a un servidor.
- `devsecops` si el entorno entra en la cadena de CI y seguridad.
- `terraform-infraestructura` cuando la infraestructura va más allá del entorno.
- `automatizacion-procesos` para encadenar el arranque con el resto del flujo.
- `secrets-management` para los valores que no deben vivir en el manifiesto.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `flox-environments-9` del repositorio
**affaan-m/everything-claude-code** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/everything-claude-code/HEAD/skills/flox-environments/SKILL.md