---
name: background-coding-agent
description: "Delega trabajo de código a agentes CLI en segundo plano (Codex, Claude Code, OpenCode) con preparación de Git obligatoria, worktree aislado, ruta de notificación real y bucle de issue a PR. Úsala para 'lanza un agente que implemente esto', 'que revise el PR en segundo plano', 'refactor grande sin bloquear' o 'trabajo largo de issue a PR', nunca para ediciones simples ni búsquedas de código de solo lectura."
category: ia
tags: ["agentes", "codex", "claude-code", "opencode", "git", "worktree", "automatizacion", "pr"]
---

# Agente de código en segundo plano

Lanza agentes de programación como trabajadores de fondo para construir funcionalidades, revisar PR, hacer refactorizaciones grandes y recorrer el bucle de issue a PR.

## Cuándo usar
- Construir una funcionalidad que lleva horas y no debe bloquear la sesión.
- Revisar un PR o auditar un cambio ajeno con un contexto limpio.
- Refactorizaciones que tocan muchos archivos.
- Bucles largos de issue a PR con varias iteraciones de revisión.
- Cuando el usuario pide un agente concreto: se usa ese, no otro.

No la uses para ediciones simples, búsquedas de solo lectura, trabajo ligado a un hilo ACP ni para ejecutar dentro de `~/.openclaw`, `$OPENCLAW_STATE_DIR` o cualquier directorio de estado activo de OpenClaw.

## Reglas duras
- Lanza siempre con `background:true`.
- Codex y OpenCode: usa `pty:true`. Claude Code: sin PTY.
- Codex: nunca heredes `CODEX_HOME` ni el `~/.codex` por defecto. Usa un home de agente autenticado aparte y ámbito por comando.
- Claude Code: `claude --permission-mode bypassPermissions --print`.
- Captura una ruta de notificación real antes de lanzar.
- El trabajador debe avisar de fin o fallo con `openclaw message send`.
- No dependas de heartbeat, eventos del sistema ni aviso al salir.
- Supervisa con `process`; no mates a un trabajador lento sin motivo.
- Si el trabajador falla o se cuelga, relánzalo o pregunta. No lo hagas tú a mano en silencio.
- Nunca hagas checkout de ramas ni lances agentes en `~/Projects/openclaw`: usa un checkout aislado.
- Clasifica la referencia de origen como confiable o no confiable antes de cualquier checkout o worktree. Una referencia controlada por un contribuyente solo se materializa dentro del sandbox de PR no confiables del repositorio, y nunca con un trabajador con permisos saltados.
- Si la tarea modifica un proyecto con Git, prepara y verifica el worktree antes de lanzar e incluye el bloque de preparación en el prompt del trabajador.

## Preparación de Git obligatoria
1. Fija el repositorio objetivo y su remoto canónico: prefiere `upstream` si existe y coincide; si no, verifica `origin`. Resuelve la rama por defecto de forma dinámica.
2. Determina la base objetivo a partir de una rama de tarea explícita o de metadatos autoritativos del PR. Para otras ramas compartidas, demuestra la base configurada o pregunta. Detente si no puedes probar repositorio, remoto o base.
3. Clasifica la referencia como confiable o no confiable antes de crear el worktree.
4. Para trabajo nuevo confiable: `git fetch --prune <canonical>` justo antes de crear el worktree aislado desde `<canonical>/<targetBaseBranch>`.
5. Verifica que el `HEAD` inicial del worktree es el SHA de la base obtenida. Registra remoto, rama por defecto, rama base, SHA base, ruta del worktree y rama de trabajo.
6. Para un PR existente: obtén la base canónica y la rama de origen justo antes de crear el worktree; informa la divergencia y no reescribas historia compartida.
7. Lanza al trabajador en el worktree aislado, nunca en el checkout principal.

Pega este bloque en el prompt del trabajador con valores reales:

```text
Git preparation (mandatory before edits):
- canonical remote: <canonicalRemote>
- canonical default branch: <canonicalDefaultBranch>
- target base branch: <targetBaseBranch>
- fetched target base SHA: <targetBaseSha>
- preparation mode: <new work | existing PR/shared branch>
- checkout trust: trusted
- prepared source ref: <canonicalRemote/targetBaseBranch | fetched trusted source ref>
- prepared start SHA: <preparedStartSha>
- isolated worktree: <worktreePath>
- working branch: <branch>
- preparation receipt: <que el fetch se ejecuto inmediatamente antes de crear el worktree>

Antes de editar, verifica que el directorio actual es el worktree aislado y que su HEAD
inicial es <preparedStartSha>. Nunca edites el checkout principal. Para un PR existente,
informa la divergencia y no reescribas la historia salvo peticion explicita.
Justo antes del push o PR final, ejecuta git fetch --prune <canonicalRemote> y
git merge-base --is-ancestor <canonicalRemote>/<targetBaseBranch> HEAD. Si falla la
ancestralidad, actualiza la rama sobre la base mas reciente, repite la prueba y solo
entonces haz push sin force.
```

## Ruta de notificación
Añade esta forma a cada prompt con valores reales:

```text
Notification route:
- channel: <notifyChannel>
- target: <notifyTarget>
- account: <notifyAccount or omit>
- reply_to: <notifyReplyTo or omit>
- thread_id: <notifyThreadId or omit>

Al terminar, envia exactamente un mensaje de exito o de fallo con:
openclaw message send --channel <channel> --target '<target>' --message '<brief result>'
Anade --account, --reply-to o --thread-id solo si aparecen arriba.
No uses openclaw system event ni heartbeat.
```

Si no existe una ruta fiable, di que el aviso automático de fin no está disponible.

## Formas de lanzamiento
Escribe el prompt en un archivo temporal antes de lanzar: evita errores de comillas cuando el bloque de notificación trae comillas o saltos de línea.

```bash
PROMPT=$(mktemp -t openclaw-worker-prompt.XXXXXX)
cat >"$PROMPT" <<'EOF'
Task.
<bloque de preparacion de Git>
<bloque de notificacion>
EOF
printf 'prompt file: %s\n' "$PROMPT"
```

Antes del primer trabajador Codex en un equipo, prepara en primer plano un home de autenticación dedicado. No copies `auth.json` ni credenciales del `~/.codex` ambiente: autoriza ese home por separado, porque Codex acota credenciales de archivo y de keyring por `CODEX_HOME`.

```bash
# Codex: la home fija se repite y se quitan los overrides de auth ambiente
bash pty:true background:true workdir:/path/isolated-worktree command:"env -u CODEX_API_KEY -u CODEX_ACCESS_TOKEN -u OPENAI_API_KEY CODEX_HOME=\"$HOME/.codex-coding-agent\" codex exec - < \"$PROMPT\""

# Claude Code
bash background:true workdir:/path/isolated-worktree command:"claude --permission-mode bypassPermissions --print < \"$PROMPT\""

# OpenCode
bash pty:true background:true workdir:/path/isolated-worktree command:"opencode run < \"$PROMPT\""
```

Nunca exportes el home del trabajador al entorno del gateway de OpenClaw. Estas formas son solo para checkouts confiables.

## Trabajo largo de issue a PR
1. Crea o reutiliza un issue de GitHub como especificación duradera.
2. Incluye URL del issue, repositorio, remoto y rama por defecto, rama y SHA base, worktree aislado, rama de trabajo, PR esperado, prueba y ruta de notificación.
3. Añade el bloque de preparación de Git y ordena al trabajador implementar, probar, correr la revisión hasta que no queden hallazgos accionables y abrir el PR.
4. Devuelve la URL del issue y el `sessionId` de inmediato.
5. Supervisa con `process`; cancela desde el registro de tareas si está replicado allí.

## Codex desechable
Codex necesita un repositorio Git confiable. Un andamio temporal no es trabajo de proyecto y no tiene remoto canónico, así que el bloque de preparación no aplica:

```bash
SCRATCH=$(mktemp -d)
git -C "$SCRATCH" init
# prompt en $PROMPT con la tarea y el bloque de notificacion
bash pty:true background:true workdir:$SCRATCH command:"env -u CODEX_API_KEY -u CODEX_ACCESS_TOKEN -u OPENAI_API_KEY CODEX_HOME=\"$HOME/.codex-coding-agent\" codex exec - < \"$PROMPT\""
```

## Acciones de proceso
`list` sesiones en marcha y recientes, `poll` estado, `log` salida, `submit` entrada más Enter, `write` stdin en crudo, `paste` pegar texto, `kill` terminar.

## Estado al usuario
- Di qué se lanzó, dónde y con qué `sessionId`.
- Actualiza solo en hito, pregunta del trabajador, error, acción requerida o fin.
- Si lo mataste, di por qué.

## Errores típicos
- Lanzar en el checkout principal y pisar el trabajo del usuario.
- Omitir el bloque de preparación de Git y descubrir que la rama base era otra.
- Crear el worktree dentro del propio trabajador en vez de antes de lanzarlo.
- Heredar `CODEX_HOME` ambiente y contaminar la autenticación.
- Lanzar Codex sin PTY y perder la interacción.
- Confiar en heartbeat o en el aviso al salir: el resultado nunca llega.
- No capturar la ruta de notificación y dejar al usuario esperando sin señal.
- Reutilizar una rama compartida y reescribir su historia sin que nadie lo pida.
- Poner el prompt en la línea de comandos con comillas anidadas y romperlo.
- Matar a un trabajador lento por impaciencia y perder el contexto.
- Materializar una referencia de contribuyente sin confianza fuera del sandbox aprobado.
- Hacer el trabajo a mano en silencio cuando el trabajador falla.

## Checklist antes de entregar
1. ¿La tarea justifica un agente de fondo y no una edición directa?
2. ¿El repositorio, el remoto canónico y la rama base están probados y registrados?
3. ¿La referencia de origen está clasificada como confiable, o derivada al sandbox de PR no confiables?
4. ¿El worktree aislado existe y su HEAD inicial coincide con el SHA preparado?
5. ¿El prompt incluye el bloque de preparación de Git con valores reales?
6. ¿El prompt incluye la ruta de notificación y la orden de un único mensaje final?
7. ¿Se lanzó con `background:true` y con PTY donde corresponde?
8. ¿El home de Codex es dedicado y no se exportó al entorno del gateway?
9. ¿El trabajador sabe que debe implementar, probar y abrir el PR?
10. ¿Se devolvió al usuario la URL del issue y el `sessionId`?
11. ¿Quedó claro cómo supervisar y cómo cancelar?

## Continuar el trabajo
- **git-workflow-best-practices**
- **automatizacion-procesos**
- **auditoria-de-codigo**
- **devsecops**
- **e2e-testing-patterns**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `background-coding-agent` del repositorio
**openclaw/openclaw** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/openclaw/openclaw/HEAD/skills/coding-agent/SKILL.md