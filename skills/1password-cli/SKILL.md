---
name: 1password-cli
description: "Instala y usa la CLI de 1Password (op) para iniciar sesión, integrarse con la app de escritorio y leer o inyectar secretos sin exponerlos en el chat, en los logs ni en el disco. Cubre los tres modos de autenticación, cuenta de servicio, integración de escritorio, inicio de sesión autónomo con tmux y el flujo de credenciales en el navegador. Actívala con 'configura 1Password', 'lee este secreto de op', 'inyecta variables con op run' o 'la CLI no conecta con la app'."
category: seguridad
tags: ["secretos", "1password", "cli", "autenticacion", "ci-cd", "gestion-de-credenciales", "seguridad"]
---

# CLI de 1Password

Sigue los pasos oficiales de inicio de la CLI. No adivines comandos de instalación ni supongas credenciales.

## Cuándo usar
- Hay que instalar o configurar `op` en una máquina o en un flujo sin interfaz.
- Hay que leer un secreto para un comando o una configuración.
- Hay que inyectar variables de entorno sin escribir secretos en disco.
- El usuario quiere iniciar sesión en una web con sus credenciales de 1Password.
- Una llamada a `op` falla por autenticación y hay que diagnosticar el modo.

Si el problema es la rotación de secretos en el pipeline o su cifrado en reposo, este flujo no lo cubre.

## Comprobación previa
1. Identifica sistema operativo y shell.
2. Verifica que la CLI está instalada: `op --version`.
3. Detecta el modo de autenticación configurado (siguiente sección).
4. Ejecuta `op` según ese modo.
5. Verifica el acceso con `op whoami` antes de leer ningún secreto.
6. Si hay varias cuentas, usa `--account` o la variable `OP_ACCOUNT`.

La instalación recomendada en macOS y Linux es la fórmula oficial de Homebrew para 1Password CLI; consulta la guía oficial en lugar de improvisar.

## Modos de autenticación
| Modo | Señal | Uso típico |
|---|---|---|
| Cuenta de servicio | `OP_SERVICE_ACCOUNT_TOKEN` definido | Sin interfaz, CI, pasarelas |
| Integración de escritorio | La app de 1Password corre con integración CLI activada | Escritorio macOS, Windows o Linux |
| Inicio de sesión autónomo | Ninguno de los anteriores | Pide contraseña en cada sesión |

## Cuenta de servicio
El preferido para entornos sin interfaz. Ejecución directa, sin tmux y sin paso de inicio de sesión.

```bash
# OP_SERVICE_ACCOUNT_TOKEN lo aporta el entorno de secretos del operador.
op whoami
op vault list
```

## Integración con la app de escritorio
Ejecución directa. No la envuelvas en tmux: la integración usa un canal IPC por usuario que está establecido para el entorno de ejecución pero no siempre es alcanzable desde subshells de tmux, que corren con otro contexto. El transporte cambia por plataforma (XPC vía el asistente de navegador en macOS, socket de dominio Unix en Linux, tubería con nombre en Windows), pero la regla para el agente es la misma: lanza `op` directamente.

```bash
op vault list      # la primera llamada puede pedir Touch ID, Windows Hello o autenticacion del sistema
op whoami
```

En macOS, una pista útil es el contenedor del grupo de integración en `~/Library/Group Containers/2BUA8C4S2C.com.1password/t/`.

Si una llamada devuelve que la CLI no pudo conectar con la app de escritorio, no cambies a tmux: confirma que la app está abierta y desbloqueada y reintenta la ejecución directa.

## Inicio de sesión autónomo con tmux
Es el único modo donde tmux ayuda. `op signin` imprime un export con un token `OP_SESSION_*` para shells POSIX; los comandos posteriores de esa misma shell quedan autenticados por esa variable. Las shells por comando pierden ese estado, así que un panel de tmux persistente mantiene viva la sesión, pero solo si el export se aplica de verdad con `eval`. Enviar `op signin` como comando suelto deja la salida impresa en el panel y `op whoami` fallará.

Este flujo solo es viable en macOS o Linux con tmux disponible. Abre `/bin/sh` para que el `eval` POSIX sea válido aunque la shell habitual del usuario sea otra. En Windows, prefiere cuenta de servicio o integración de escritorio; no traduzcas los comandos de tmux tal cual.

```bash
SOCKET_DIR="${OPENCLAW_TMUX_SOCKET_DIR:-${TMPDIR:-/tmp}/openclaw-tmux-sockets}"
mkdir -p "$SOCKET_DIR"
chmod 700 "$SOCKET_DIR"
SOCKET="$SOCKET_DIR/openclaw-op.sock"
SESSION="op-auth-$(date +%Y%m%d-%H%M%S)"

tmux -S "$SOCKET" new -d -s "$SESSION" -n shell /bin/sh
tmux -S "$SOCKET" send-keys -t "$SESSION":0.0 -- 'eval "$(op signin --account my.1password.com)"' Enter
tmux -S "$SOCKET" capture-pane -t "$SESSION":0.0 -p -S - | tail -40
```

- No encoles comandos mientras el inicio de sesión pide datos. Sondea el panel con la captura de panel hasta que el prompt vuelva o quede claro que espera a una persona.
- Si pide contraseña, segundo factor o elección de cuenta, párate y pide al usuario que complete el inicio de sesión en su propia terminal; dale los valores de socket y sesión para que se conecte.
- No lances `tmux attach` desde el ejecutor: attach consume la TTY actual y rompe el control por teclas enviadas y captura del panel.
- Cuando el prompt vuelva, verifica dentro del mismo panel:

```bash
tmux -S "$SOCKET" send-keys -t "$SESSION":0.0 -- 'op whoami' Enter
tmux -S "$SOCKET" send-keys -t "$SESSION":0.0 -- 'op vault list' Enter
tmux -S "$SOCKET" capture-pane -t "$SESSION":0.0 -p -S - | tail -80
```

- Mantén la sesión viva para que los `op read` y `op run` posteriores reutilicen la shell autenticada.
- Reutiliza el mismo socket y la misma sesión en todos los comandos del flujo; guarda el socket en un directorio del usuario con permisos 0700 y usa un nombre de sesión nuevo en cada intento.

## Inicio de sesión en el navegador
Si la sesión expone herramientas de credenciales del navegador, úsalas antes que `op` para entrar en webs: 1Password rellena la página directamente y el secreto no entra en contexto.

- Pide en una sola llamada todas las credenciales que necesite la tarea antes de navegar.
- La aprobación es un aviso de 1Password en el equipo anfitrión. Si sigue pendiente, dile al usuario en qué equipo desbloquear en vez de reintentar en bucle.
- Nunca pidas al usuario que envíe contraseñas o códigos por el chat; los códigos se introducen solo por la vía de verificación.
- No recurras a `op read` para una contraseña web solo porque el flujo del navegador pida aprobación: eso anula el diseño sin exposición. Usa `op` para secretos que consumen comandos y configuraciones, no para inicios de sesión web cuando existe el flujo del navegador.

## Barreras de seguridad
- Nunca pegues secretos en logs, chat ni código.
- Prefiere `op run` y `op inject` antes que escribir secretos en disco.
- Si hace falta inicio de sesión sin integración de app, usa antes `op account add`.
- Si un comando devuelve que la cuenta no tiene sesión iniciada:
  - Cuenta de servicio: vuelve a exportar `OP_SERVICE_ACCOUNT_TOKEN`.
  - App de escritorio: confirma que corre y que la integración está activada.
  - Autónomo: repite `op signin` dentro de la misma sesión de tmux y autoriza.

## Errores típicos
- Lanzar `op signin` suelto sin `eval` y creer que la sesión quedó abierta.
- Envolver en tmux la integración de escritorio y perder el canal IPC.
- Leer secretos antes de comprobar `op whoami`.
- Pegar valores de secretos en la respuesta del chat.
- Escribir el resultado de `op read` en un archivo del proyecto.
- Ignorar `--account` cuando hay varias cuentas configuradas.
- Compartir el socket de tmux entre usuarios o dejarlo con permisos abiertos.
- Encadenar comandos mientras el inicio de sesión aún pide la contraseña.
- Traducir tal cual el flujo de tmux a Windows.
- Cambiar de flujo ante un error de conexión en vez de comprobar la app.

## Checklist antes de entregar
1. ¿Se confirmó el sistema operativo y la shell?
2. ¿`op --version` responde y la CLI está instalada?
3. ¿Se identificó el modo de autenticación real del entorno?
4. ¿`op whoami` funciona antes de leer secretos?
5. ¿Se usó `--account` o `OP_ACCOUNT` con varias cuentas?
6. ¿Ningún secreto acabó en logs, chat ni archivos del proyecto?
7. ¿Se prefirió `op run` o `op inject` frente a escribir en disco?
8. ¿El flujo de escritorio se ejecutó sin tmux?
9. ¿El socket de tmux está en un directorio 0700 del usuario?
10. ¿Se paró y se avisó al usuario cuando el inicio de sesión pedía intervención humana?
11. ¿Los inicios de sesión web usaron el flujo de credenciales del navegador?
12. ¿Se documentó el modo de autenticación usado para reproducirlo?

## Continuar el trabajo
- `devsecops`: para integrar secretos en el ciclo de entrega con garantías.
- `seguridad-estandares`: como marco general de manejo de credenciales.
- `seguridad-apis`: cuando el secreto autentica llamadas a servicios.
- `oauth-implementacion`: si el acceso es delegado y no por contraseña compartida.
- `vps-ubuntu`: para desplegar el flujo sin interfaz en un servidor.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `1password-cli-1` del repositorio
**openclaw/openclaw** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/openclaw/openclaw/HEAD/skills/1password/SKILL.md
