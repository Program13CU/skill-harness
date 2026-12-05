---
name: ida-reverse
description: "Análisis de binarios con IDA Pro y su servidor MCP (idalib): abrir exe/dll/so/elf/macho/sys, descompilar, seguir xrefs, depurar y parchear ASM, gestionando el supervisor HTTP con los scripts del skill. Actívala siempre que haya que analizar un binario, incluso si el usuario no menciona IDA ni reversing."
category: seguridad
tags: ["ida-pro", "mcp", "idalib", "reverse-engineering", "descompilador"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# Análisis de binarios con IDA Pro

## Cuándo usar

Cuando el usuario mencione reversing, descompilación, análisis de binarios/PE/ELF/APK/DLL/SO, cracking, búsqueda de contraseñas, análisis de vulnerabilidades, análisis de virus o firmware, o haya que analizar ficheros exe/dll/so/elf/macho/sys. **Usa esta skill siempre que haya que analizar cualquier binario**, aunque no se mencione "IDA" ni "reverse engineering" (p. ej. "mira este exe", "analiza esta dll", "ayúdame a crackearlo", "busca la contraseña", "cómo se registra este programa"). Usa los scripts incluidos (`scripts/start.ps1`, `scripts/open.ps1`) para gestionar el servidor y abrir ficheros de forma determinista; **NO** escribas comandos PowerShell ad hoc para estas operaciones.

## Reglas de acción (ejecutar inmediatamente tras leer)

1. `NOW`: leer `../field-journal/precedent-reverse.md` — confirmar que la operación está autorizada.
2. `NOW`: confirmar si la tarea entra en el ámbito de esta skill.
3. `NEXT`: leer `../tool-index.md` y validar herramientas y rutas reales.
4. `NEXT`: si falta una herramienta, invocar bootstrap; no adivines rutas.
5. `NEXT`: si la tarea incluye **depurador** o **parcheo ASM automático guiado por prompt** → leer `references/debugger-and-auto-patch.md`.
6. `ACT`: entrar en el primer paso del flujo y ejecutar; no quedarse en la confirmación.

## Problemas conocidos y lecciones (lectura obligatoria)

1. **`idb_open` (antiguo `idalib_open`) no debe llamarse directamente desde algunos clientes MCP de IA**: la validación del output schema falla con `Structured content does not match the tool's output schema`. Solución: usar `scripts/open.ps1`, que llama al HTTP API directamente y salta la capa de validación MCP. En ida-pro-mcp 2.x los nombres son `idb_open` / `idb_list` / `idb_save` (ya no `idalib_*`). Al abrir un fichero devuelve un `session_id` (database) que deben llevar las llamadas posteriores.
2. **Ficheros de `C:\Windows\System32\` sin permiso de apertura**: idalib no puede leerlos directamente. `open.ps1` los detecta y los copia a un directorio temporal antes de abrir.
3. **El comando de arranque del servidor bloquea la conversación**: `idalib-mcp` emite logs INFO continuos. Solución: `scripts/start.ps1` (arranque silencioso en segundo plano con `-WindowStyle Hidden`); espera a que el servicio esté listo y sale sin bloquear.
4. **El nombre del servidor MCP no puede llevar guiones**: con `ida-pro-mcp` había problemas de registro. Configuración actual: servidor `idapro`, prefijo de herramientas `idapro_*`.
5. **Remote HTTP vs Local Stdio**: `type:"local"` (stdio) también tiene el problema de validación de schema con `idalib_open`; `type:"remote"` (HTTP) permite abrir primero con el script y luego usar las herramientas MCP. Solución actual: modo Remote HTTP.
6. **El PR #389 corrigió parte de los problemas de schema** (autor mrexodia, tras el issue #388) para structuredContent en modo HTTP, pero la validación del lado del cliente de IA sigue fallando. Ya está instalada la versión más reciente de la rama `main`.
7. **Los timeouts de idalib dejan procesos worker huérfanos con el fichero bloqueado**: tras un timeout de `open.ps1`, el worker Python de idalib queda huérfano aferrado a `.id0`/`.id1`/`.nam` y cualquier herramienta posterior o el arrastre manual a la GUI de IDA falla con "permisos insuficientes". **Prohibido** usar `taskkill /F /T` (el `/T` mata también el `ida.exe` GUI hijo). Solución: `start.ps1` solo reemplaza el supervisor gestionado cuando nadie escucha en el puerto, o cuando `tools/list` responde rápido pero falta `py_eval` (supervisor antiguo); si hay timeout RPC y el 13337 sigue escuchando, se considera ocupado y **no se mata**. Al abrir, `open.ps1` escribe `opening.lock` y el watchdog no debe usar `-Force`. **Excepción de deadlock**: solo si `tools/list` falla de forma continua más de 3 minutos (según timestamp last-healthy, no de creación del proceso), no hay `opening.lock` en curso y la GUI no ocupa el puerto, se puede reemplazar el supervisor con `-Force`, sin matar `ida.exe`. **Fallback**: si `open.ps1` detecta una base antigua bloqueada, la copia a Temp con prefijo GUID.
8. **Abrir con análisis automático parece colgado**: `idalib_open(run_auto_analysis=true)` puede tardar mucho en responder mientras el backend sigue analizando; antes se veía como "PowerShell sin salida" y se malinterpretaba como bloqueo. Solución actual: `open.ps1` acepta `-TimeoutSeconds` y usa petición en segundo plano + sondeo en primer plano + progreso periódico. Devuelve `OK:fichero:session_id` en cuanto la sesión está lista, o `ERR:open_timeout_xxs` al agotar el tiempo.
9. **El MCP HTTP se cierra en silencio tras el login**: los clientes `type: http` (Cursor/Claude) no levantan el proceso y la tarea programada antigua solo corría al iniciar sesión; `pythonw` no tiene consola y un crash deja vacío el log de Aplicación. Solución: `start.ps1` reutiliza si está sano; `watchdog.ps1` revisa cada minuto; logs en `%LOCALAPPDATA%\reverse-skill\ida-mcp\`. Instalación: `scripts/install-autostart.ps1`. Si el puerto aún no está arriba al iniciar el cliente HTTP, hay que refrescar una vez el panel MCP.
10. **El GET `/mcp` de Streamable HTTP bloquea al supervisor de un solo hilo**: algunos clientes abren un GET largo (SSE) y el `HTTPServer` stock con `background=False` atiende una petición a la vez; resultado: `tools/list` expira y el cliente marca `idapro` como error. Solución: `run-supervisor.py` cambia a `ThreadingHTTPServer` y acepta GET `/mcp`; si el parche falla se omite y el supervisor arranca igualmente. Si se atasca, usar `scripts/recover.ps1` (fuerza `-Force` de inmediato).

## Principios del flujo

| Paso | Qué hacer | Con qué |
|------|--------|------|
| 1 | Asegurar que el servidor HTTP está en marcha | `scripts/start.ps1` (sin parámetros) |
| 2 | Abrir el binario objetivo | `scripts/open.ps1 -Path "xxx.exe"` |
| 3 | Analizar con las herramientas MCP | llamar a `idapro_*` / HTTP tools (~65 según versión) |
| 4 | Terminar el análisis | herramientas disponibles automáticamente |

## Recursos de scripts

### `scripts/start.ps1` — arrancar el servidor MCP HTTP

- Resuelve `IDADIR` automáticamente (variable de entorno / ruta de escritorio de la versión portátil / rutas de instalación habituales); prioriza `Python314\python.exe -m ida_pro_mcp.idalib_supervisor` incluido en IDA; sondea primero `http://127.0.0.1:13337/mcp` y si está sano emite `OK:<n>:reuse` y sale.
- Si 13337 escucha pero `tools/list` expira → `WARN:busy` / `OK:busy:reuse`, **no mata** (con base abierta o GUI ocupando el puerto no puede responder).
- Si `tools/list` falla de forma continua más de 3 minutos (timestamp last-healthy) y no hay `opening.lock` → deadlock: emite `INFO:deadlock` y reemplaza el supervisor con `-Force`. Un `idb_open` en curso y la GUI no pasan por esta ruta.
- Solo reemplaza el supervisor gestionado si nadie escucha en el puerto, falta `py_eval` o hay el deadlock descrito; **nunca mata `ida.exe` ni usa `taskkill /T`**. Si la GUI ocupa 13337 emite `WARN:gui_busy` y sale sin levantar otro supervisor.
- Éxito → `OK:<nº de herramientas>` (actualmente ~66); fallo → `ERR:timeout`. Log: `%LOCALAPPDATA%\reverse-skill\ida-mcp\supervisor.log`. Corre en segundo plano sin bloquear la conversación. Invocación: `powershell -File "<skill-root>\ida-reverse\scripts\start.ps1"`.

### `watchdog.ps1` / `recover.ps1` / `install-autostart.ps1` — mantener vivo el servicio

- `watchdog.ps1`: sondea 13337; reutiliza si está sano (y refresca last-healthy); reutiliza si la GUI / el lock de `open.ps1` / last-healthy con menos de 3 minutos indican busy; solo lanza `start.ps1 -Force` si `tools/list` falla más de 3 minutos seguidos.
- `recover.ps1`: ejecuta `start.ps1 -Force` de inmediato (sin matar `ida.exe`). Úsalo cuando el cliente HTTP marca `idapro` como error.
- `install-autostart.ps1`: registra la tarea programada `reverse-skill-ida-mcp` (al iniciar sesión y cada minuto). Log: `%LOCALAPPDATA%\reverse-skill\ida-mcp\watchdog.log`.

### `scripts/open.ps1` — abrir un binario

- Llama directo a `idb_open` por HTTP API (salta la validación de schema MCP); detecta rutas de System32 y copia a un directorio temporal; limpia bases antiguas homónimas (`.id0`/`.id1`/`.nam`/`.til`/`.i64`).
- Si la base antigua está bloqueada, degrada automáticamente copiando a Temp con prefijo GUID; si falla, reintenta con la copia en Temp.
- Lanza la petición en segundo plano, soporta `-TimeoutSeconds` (al expirar devuelve `ERR:open_timeout_xxs`) y emite `INFO:opening:transcurrido/límite` cada 10 segundos.
- Éxito → `OK:fichero:session_id`; si degradó, añade `(temp copy)`.

```powershell
powershell -File "<skill-root>\ida-reverse\scripts\open.ps1" -Path "C:\path\to\file.exe"
powershell -File "scripts\open.ps1" -Path "file.exe" -TimeoutSeconds 600   # recomendado con análisis automático
# Salida al agotar el tiempo: ERR:open_timeout_600s
```

- `Snipaste.exe` con análisis automático tarda ~324 s en devolver éxito: es "análisis lento", no "script bloqueado"; con programas GUI o muestras complejas fija `-TimeoutSeconds 600`.
- Si aparece `ERR:idalib_license:...`, cambia al modo B (GUI) en lugar de reintentar `open.ps1` una y otra vez.

## Buenas prácticas de análisis

1. **Puerta dura**: antes de escribir en evidencia la vista de imports / el resumen clasificado (o un ancla equivalente legítima), MUST NOT pasar al paso 4 (conclusiones del survey) ni afirmar que el survey terminó. Si la import table está vacía o la consulta falla, MUST registrar igualmente el fallo. Si falla la reparación de IAT de un binario empaquetado, MUST registrar `E-iat-repair-fail` y pasar a depuración dinámica para capturar APIs; prohibido empeñarse estáticamente. Si el usuario pide rehacer la comprobación de import table/IAT, MUST rehacer el paso señalado (ante bloqueo, puerta de viabilidad: explicar + confirmar; si se fuerza, marcar `quality=unreadable`), sin cambiar de paso.
2. **Anotar y renombrar continuamente** — actualizar nombres de funciones y variables durante el análisis mejora la precisión posterior.
3. **Seguir referencias cruzadas** — ante datos o cadenas interesantes, usar `xrefs_to` para ver quién las referencia.
4. **Código ofuscado** — preprocesar primero: descifrado de cadenas, eliminación de imports por hash, eliminación de aplanamiento de flujo de control. **C++ STL**: identificar funciones de librería con FLIRT/Lumina y luego analizar la lógica de negocio. **No fuerza bruta**: derivar la solución del desensamblado; usar Python simple como apoyo de cálculo.
5. **"No database bound"** — no hay binario abierto: ejecutar primero `open.ps1`. **"Failed to open database"** — probable base antigua bloqueada; `open.ps1` degrada a copia en Temp (salida con `(temp copy)`).
6. **GUI/muestras complejas con análisis automático** — añadir por defecto `-TimeoutSeconds 600` y no confundir el `INFO:opening:...` prolongado con un script bloqueado.

## Contexto de enrutado

**Entrada ascendente**: `skills/SKILL.md` (control maestro), `routing.md`. **Alternativa ascendente**: `radare2/` (reconocimiento rápido con r2 sin abrir IDA). **Salidas descendentes**: validación dinámica con Frida o ejecución simbólica/angr → `reverse-engineering/tools-dynamic.md`; metodología general → `reverse-engineering/SKILL.md`. **Módulo hermano**: `radare2/` (alternativa si IDA no está disponible).

## Auto-arranque bajo demanda (On-Demand Bootstrap)

| Herramienta | Auto-instalable | Método | Nota |
|------|-----------|---------|------|
| idalib-mcp | ✓ | pip install (desde GitHub) | `start.ps1` lo instala si falta |
| IDA Pro | ✗ | Software comercial, instalación manual | Definir la variable `IDADIR` apuntando al directorio de instalación |

```cmd
:: 1. Fijar la ruta de IDA (sustituir por tu directorio real)
setx IDADIR "<tu_directorio_de_IDA>"
:: 2. Instalar ida-pro-mcp desde GitHub (¡el paquete ida-mcp de PyPI es OTRO proyecto, no confundir!)
pip install git+https://github.com/mrexodia/ida-pro-mcp.git
:: 3. Instalar el plugin de IDA (elegir Streamable HTTP + Global + todos los clientes)
ida-pro-mcp --install
:: 4. Reiniciar IDA Pro y abrir el fichero objetivo (el plugin escucha en 127.0.0.1:13337)
:: 5. Verificar
ida-pro-mcp --config
```

> ⚠️ **Atención**: el paquete `ida-mcp` de PyPI (autor jtsylve) es otro proyecto. Hay que instalar `mrexodia/ida-pro-mcp` desde GitHub.

Puntos de disparo: `scripts/start.ps1` llama a `bootstrap-reverse.ps1` si falta `idalib-mcp`; el bootstrap escribe `idapro` en la configuración MCP de Claude. Requisitos: IDA Pro instalado y `IDADIR` definido (o rutas por defecto correctas en el script); se recomienda el `ida-pro-mcp` del Python314 incluido en IDA (la versión portátil ya lo trae). Configuración habitual: variable de usuario `IDADIR` → directorio de IDA (con `ida.exe`); opcional `~\Tools\bin\idalib-mcp.cmd` / `ida-pro-mcp.cmd`; nombre de servidor MCP en el cliente solo `idapro` → `http://127.0.0.1:13337/mcp`.

## Autocomprobación antes de declarar completado (MUST)

- [ ] ¿Ejecuté cada paso del flujo (no solo leí)? ¿Usé rutas reales de herramientas según `tool-index`? ¿Produje evidencia reproducible (comandos/scripts/capturas/informe)? ¿Completé los ítems del Checklist de RULES?
- [ ] ¿Se escribió el survey/imports en evidencia (E-imports o equivalente)? ¿DLL/SYS incluye E-exports? ¿Se registró `E-iat-repair-fail` si la IAT falló?
- [ ] Si el usuario pidió rehacer la import table/IAT, ¿se rehizo el mismo paso?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/ida-reverse/SKILL.md
Licencia: MIT.
