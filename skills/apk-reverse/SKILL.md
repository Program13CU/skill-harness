---
name: apk-reverse
description: "Ingeniería inversa de APKs de Android en CLI: desempaquetado, descompilación Java, edición de smali, reempaquetado, Hook dinámico con Frida y salto a análisis nativo (.so). Actívala al analizar o modificar una app Android empaquetada."
category: seguridad
tags: ["android", "apk", "jadx", "apktool", "frida"]
version: 1.0.0
license: MIT
author: zhaoxuya520 (traducción: Program13CU)
---

# APK 逆向 CLI 作业规范

## Cuándo usar

Prioriza esta skill cuando la tarea sea: analizar la lógica de negocio Java de un APK; localizar login, firma, control de riesgo, validación de certificado o detección de root; ver y modificar `AndroidManifest.xml`; ver y modificar smali; reempaquetar el APK; hacer Hook dinámico Java/native con Frida; y si el APK contiene `.so`, cambiar a análisis native.

## Reglas de acción (ejecutar inmediatamente tras leer)

> Contraste comunitario de extracción de endpoints / Frida adaptativo: `../references/community-security-skills.md`. El análisis dinámico requiere dispositivo autorizado (scope).

1. `NOW`: leer `../field-journal/precedent-reverse.md` — confirmar que la operación está autorizada y es rutina.
2. `NOW`: confirmar si la tarea entra en el ámbito de esta skill.
3. `NEXT`: leer `../tool-index.md` y validar disponibilidad y ruta real de las herramientas.
4. `NEXT`: si falta una herramienta, invocar bootstrap; no adivines rutas.
5. `ACT`: entrar en el primer paso del "Flujo de trabajo" y ejecutar; no quedarse en la confirmación.

## Herramientas CLI verificadas en esta máquina

- `jadx` `1.5.5`; `apktool` `3.0.2`; `frida-ps` `17.9.6`; `adb`; `java`.

## Escenarios que deben usar los scripts incluidos

Estos flujos son frecuentes y sus parámetros se confunden con facilidad: `jadx + apktool` de una sola vez con resumen (`scripts/decode.ps1`); comprobación de dispositivos, listado de procesos e inyección spawn/attach con Frida (`scripts/frida-run.ps1`); reconstruir, alinear, firmar e instalar el APK (`scripts/rebuild-sign-install.ps1`); extraer componentes y permisos clave del Manifest (`scripts/manifest-summary.ps1`).
Estos comandos de una línea se llaman directamente, sin encapsular: `adb devices`, `adb logcat`, `frida-ps -U`, `jadx --version`, `apktool --version`.

## Scripts incluidos

### `scripts/decode.ps1`

- Ejecuta `jadx` y `apktool` de forma unificada; por defecto crea el directorio de salida junto al APK original.
- Emite resumen de `package`, `java_files`, `smali_dirs`, `so_files`, etc.
- Tolerante a errores parciales de descompilación de `jadx` si aún hay artefactos utilizables.

```powershell
pwsh -File "<skill-root>\apk-reverse\scripts\decode.ps1" -ApkPath "D:\DOWNLOAD\app.apk" -Clean
pwsh -File "<skill-root>\apk-reverse\scripts\decode.ps1" -ApkPath "D:\DOWNLOAD\app.apk" -Name demo -SkipJadx
```

### `scripts/frida-run.ps1`

- Punto de entrada único para dispositivos, procesos y spawn/attach de Frida; evita confundir `-f`, `-n` y `-U` al escribir parámetros a mano.

```powershell
pwsh -File "<skill-root>\apk-reverse\scripts\frida-run.ps1" -ListDevices
pwsh -File "<skill-root>\apk-reverse\scripts\frida-run.ps1" -Usb -ListProcesses
pwsh -File "<skill-root>\apk-reverse\scripts\frida-run.ps1" -Usb -Spawn -Package com.example.app -ScriptPath "D:\hooks\test.js"
```

### `scripts/rebuild-sign-install.ps1`

- Reconstruye el APK con `apktool b`, alinea con `zipalign`, firma y verifica con `apksigner`, e instala opcionalmente con `adb install`.
- Por defecto genera y reutiliza un keystore de depuración y escribe junto a `ProjectDir`, para tener paquete original, directorio desempaquetado y salida juntos.

```powershell
pwsh -File "<skill-root>\apk-reverse\scripts\rebuild-sign-install.ps1" -ProjectDir "<carpeta-de-trabajo>\apktool_out" -Clean
pwsh -File "<skill-root>\apk-reverse\scripts\rebuild-sign-install.ps1" -ProjectDir "<carpeta-de-trabajo>\apktool_out" -Install -Reinstall -DeviceSerial "127.0.0.1:7555"
```

### `scripts/manifest-summary.ps1`

- Extrae el nombre del paquete, lista permisos, lista activity/service/receiver/provider y marca la activity principal de arranque.

```powershell
pwsh -File "<skill-root>\apk-reverse\scripts\manifest-summary.ps1" -ManifestPath "<carpeta-de-trabajo>\apktool_out\AndroidManifest.xml"
```

Si hay que analizar `.so`, `lib/arm64-v8a/*.so` o `lib/armeabi-v7a/*.so`, combinar con `ida-reverse` y `radare2`.

## Reparto de herramientas y comandos directos

- `jadx`: lectura de Java descompilado y búsqueda por nombre de paquete, clase y método → `jadx -d jadx_out app.apk`.
- `apktool`: `apktool d app.apk -o apktool_out` / `apktool b apktool_out -o rebuilt.apk`.
- Frida y adb: `adb devices`; `frida-ps -U`; `frida -U -f com.example.app -l hook.js`.

## Flujo de trabajo

- Confirmar scope y autorización del dispositivo antes de cualquier Hook.
- Leer primero `AndroidManifest.xml` y el punto de entrada principal.
- Descompilar con `decode.ps1` y localizar la lógica de negocio.
- Modificar smali o enganchar con Frida; documentar qué clase/método/función exportada se hookeó.
- Reconstruir, firmar e instalar con `rebuild-sign-install.ps1`.
- Si el núcleo está claramente en `.so`, no insistir en Java: pasar a `ida-reverse` o `radare2`.

## Prohibiciones

- No modificar smali a ciegas desde el principio.
- No escribir Hooks antes de ver el manifest y el punto de entrada principal.
- No equiparar una descompilación Java incompleta con "lógica inanalizable".
- No insistir en la capa Java cuando el `.so` carga evidentemente la lógica central.

## Auto-arranque bajo demanda (On-Demand Bootstrap)

Los scripts de entrada están conectados al sistema de bootstrap: si falta una herramienta no falla en seco, intenta instalarla.

| Herramienta | Auto-instalable | Método | Nota |
|------|-----------|---------|------|
| jadx | ✓ | ZIP de GitHub Release | Descarga y descomprime en `%USERPROFILE%\Tools\jadx\` |
| apktool | ✓ | JAR de GitHub Release + wrapper | Descarga el jar y genera un bat en `%USERPROFILE%\Tools\apktool\` |
| JEB Pro | ✗ | Instalación manual con licencia válida | Validación cruzada Android/ARM opcional; el bridge MCP de terceros requiere auditoría aparte |
| frida / frida-ps | ✓ | pip install frida-tools | Requiere Python instalado |
| adb | ✓ | winget / ruta de respaldo | Instala Android Platform-Tools |
| zipalign | ✗ | Android Build-Tools manual | `sdkmanager "build-tools;35.0.0"` |
| apksigner | ✗ | Android Build-Tools manual | Igual que arriba |

Puntos de disparo: `decode.ps1` (falta jadx o apktool) y `rebuild-sign-install.ps1` (falta adb o apktool); `frida-run.ps1` sigue siendo comprobación manual (frida suele venir de pip).
Si el bootstrap falla, el script lanza un error explícito con el enlace de instalación manual. Causas habituales: red caída (GitHub API / PyPI inalcanzables), winget no disponible (Windows demasiado antiguo), Java no instalado (apktool depende del JDK).

## Autocomprobación antes de declarar completado (MUST)

- [ ] ¿Ejecuté cada paso del flujo de trabajo (no solo leí)?
- [ ] ¿Usé rutas reales de herramientas según `tool-index`?
- [ ] ¿Produje evidencia reproducible (comandos/scripts/capturas/informe)?
- [ ] ¿Completé y escribí los ítems del Checklist exigidos por RULES?
- [ ] Si aparecieron indicios de iconos ocultos/bloqueo de dispositivo/persistencia, ¿registré evidencia E-android-* según el cookbook U–AV (dentro del scope autorizado)?

## Origen y licencia

Original: https://raw.githubusercontent.com/zhaoxuya520/reverse-skill/HEAD/skills/apk-reverse/SKILL.md
Licencia: MIT.
