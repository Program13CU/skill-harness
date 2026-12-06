---
name: descubrir-herramientas
description: "Localiza de forma pasiva las herramientas que necesita una tarea (compiladores, interpretes, SDK, CLIs, binarios portables) sin asumir rutas ni versiones, y pregunta al usuario cuando no aparecen. Usala antes de proponer comandos que dependan de un ejecutable, o cuando algo falle con «no se reconoce el comando»."
category: infraestructura
tags: ["entorno", "portatil", "path", "herramientas", "descubrimiento"]
version: 1.0.0
license: MIT
author: Program13CU
---

# Descubrir herramientas en cualquier equipo

## Cuando usar
- Antes de escribir comandos que invoquen un ejecutable (`python`, `gcc`, `ffmpeg`, `adb`...).
- Cuando un comando falla con «no se reconoce», «command not found» o un `ENOENT`.
- Al empezar en un equipo nuevo, o cuando el usuario dice que tiene las cosas «en portable».

## Regla de oro
**Nunca fijes una ruta absoluta ni una version por costumbre.** El equipo del usuario no es el tuyo:
puede tener las herramientas instaladas en otro sitio, en otra version, en modo portable, o no
tenerlas. Una skill solo debe asumir que la herramienta **puede existir en algun lado**, y su
trabajo es encontrarla o preguntar.

## Procedimiento
1. **PATH primero** (lo barato):
   - Windows: `where <herramienta>` o `Get-Command <herramienta>`.
   - Linux/macOS: `command -v <herramienta>` o `which <herramienta>`.
   - Version: `<herramienta> --version` (algunas usan `-V` o `-version`).
2. **Variables de entorno que apuntan a la instalacion**: `JAVA_HOME`, `PYTHON_HOME`, `IDF_PATH`,
   `ANDROID_HOME`, `CARGO_HOME`, `GOPATH`, `NODE_PATH`. Si existen, comprueba que apunten a algo real.
3. **Ubicaciones habituales y portables** (búsqueda acotada, nunca de todo el disco):
   - Windows: `%ProgramFiles%`, `%ProgramFiles(x86)%`, `%LOCALAPPDATA%\Programs`,
     `%USERPROFILE%\scoop\apps`, `%USERPROFILE%\AppData\Local\Microsoft\WinGet\Links`,
     `C:\tools`, `D:\tools`, `%USERPROFILE%\Desktop`, carpetas `portable*` o `*_portable`.
   - Linux/macOS: `/usr/bin`, `/usr/local/bin`, `~/.local/bin`, `~/bin`, `/opt`,
     Homebrew (`/opt/homebrew/bin`, `/usr/local/bin`), `~/.cargo/bin`, `~/go/bin`.
   - Ejemplo acotado: `Get-ChildItem -Path 'C:\tools','D:\portables' -Filter '<exe>' -Recurse -Depth 3`.
4. **Gestores que pueden revelarlo**: `winget list`, `scoop list`, `choco list`,
   `apt list --installed`, `brew list`, `pipx list`, `uv tool list`, `npm ls -g --depth=0`,
   `cargo install --list`.
5. **Pregunta al usuario** si los pasos anteriores no dan resultado. Plantilla:
   > No encuentro `<herramienta>`. ¿La tienes instalada, o la usas en version portable?
   > Si es portable, dime la carpeta y la uso desde ahi. Si prefieres, te indico como instalarla.
6. **Si no está instalada**, ofrece dos vías y **no instales nada sin permiso**:
   - gestor del sistema (`winget install`, `scoop install`, `apt install`, `brew install`);
   - version portable (descarga oficial, se descomprime y se usa desde esa carpeta; ideal si no
     hay permisos de administrador o el equipo no es tuyo).
7. **Registra lo encontrado** (ruta y version) y reutilízalo durante la sesion: no repitas la
   búsqueda en cada comando. Si la ruta tiene espacios, cita siempre (`"C:\ruta con espacios\app.exe"`).

## Cuando hay varias versiones
- Pregunta cual corresponde al proyecto en lugar de elegir la más nueva por defecto.
- Respeta el archivo del proyecto cuando exista: `.nvmrc`, `.python-version`, `global.json`,
  `go.mod`, `rust-toolchain.toml`, un `pom.xml` con `<release>`.
- No mezcles versiones dentro del mismo build ni del mismo entorno virtual.

## Herramientas portables: reglas practicas
- Una carpeta descomprimida es una instalacion valida: no exijas un instalador.
- Puede requerir añadirla al `PATH` **solo del proceso** (no del sistema) para la sesion.
- Suele traer su propia configuracion: no la muevas ni la renombres sin avisar.
- Si depende de DLLs o de un runtime (VC++ Redistributable, JRE), comprueba que ese runtime existe.

## Errores tipicos
- Dar por hecho que la herramienta esta en el `PATH` global.
- Inventar una ruta concreta de otro equipo y presentarla como si fuera la del usuario.
- Instalar software sin preguntar, o cambiar variables de entorno del sistema sin permiso.
- Buscar en todo el disco (`-Recurse` desde `C:\`): lento y molesto; acota a carpetas candidatas.
- Confundir el runtime con el SDK (JRE vs JDK, Node vs npm, cliente vs servidor).

## Referencias
- Windows: `where`, `Get-Command`, `vswhere`, `winget`, `scoop`.
- POSIX: `command -v`, `type`, `update-alternatives`, `brew`.
- Variables de entorno habituales: https://learn.microsoft.com/windows/win32/procthread/environment-variables