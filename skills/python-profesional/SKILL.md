---
name: python-profesional
description: "Escribe y revisa Python moderno (3.11-3.13) con tipado estatico, entornos virtuales, pytest, ruff y empaquetado correcto. Usala para estructurar proyectos, decidir entre asyncio y hilos, arreglar imports o dependencias, y dejar un proyecto reproducible en Windows."
category: programacion
tags: ["python", "typing", "pytest", "ruff", "asyncio", "venv", "packaging"]
---

# Python profesional (3.11 - 3.13)

## Cuando usar
- Crear o reorganizar un proyecto Python.
- Hay imports rotos, dependencias en conflicto o "funciona en mi maquina".
- Hay que paralelizar (asyncio vs hilos vs procesos) o perfilar.
- Hay que empaquetar o publicar una libreria/CLI.

## Localizar el interprete (no asumas rutas)
Este equipo puede no ser el tuyo: no fijes rutas ni versiones.
1. `where python` / `python --version` (Windows) o `command -v python3` (Linux/macOS).
2. Si no esta en PATH, busca en instalaciones habituales y portables:
   `%LOCALAPPDATA%\Programs\Python`, `%ProgramFiles%\Python*`, `C:\Python*`, `~/.pyenv`,
   `/usr/bin`, `/usr/local/bin`, `~/scoop/apps`, o cualquier carpeta portable (WinPython, Anaconda).
   Busqueda acotada (`Get-ChildItem -Filter python.exe -Depth 3`), nunca de todo el disco.
3. Si hay varios interpretes, usa el del proyecto (`.venv`, `.python-version`) y dilo.
4. Si no aparece, **pregunta al usuario**: «No encuentro Python. ¿Donde esta instalado, o lo usas
   en version portable?».
5. Anota la ruta y reutilizala: si el interprete no esta en PATH, usa esa ruta absoluta en los
   comandos siguientes.

Procedimiento completo: skill `descubrir-herramientas`.

## Flujo de trabajo
1. **Entorno aislado**: `python -m venv .venv` y activa con `.venv\Scripts\activate`.
   Nunca instales dependencias del proyecto en el Python global.
2. **Dependencias declaradas**: `pyproject.toml` con `[project.dependencies]`. Fija versiones
   minimas y prueba; los `requirements.txt` con `==` para todo solo en despliegues.
3. **Tipado**: anota las funciones publicas. `mypy --strict` o `pyright` como gate.
4. **Formato y lint**: `ruff format` + `ruff check --select ALL` (silencia lo que no aplique
   con justificacion). Sustituye a black/flake8/isort.
5. **Tests**: `pytest` con `-q`, fixtures y `tmp_path`. Cobertura con `--cov` sin obsesion.

## Reglas de codigo
- **`pathlib.Path`** en vez de concatenar cadenas con `\\` o `/`.
- **`with` para todo recurso**: ficheros, conexiones, locks.
- **Excepciones especificas**: nunca `except Exception: pass`. Si capturas, registra y
  re-lanza o transforma en un error propio.
- **`dataclass(slots=True)`** o `NamedTuple` para estructuras; no dicts con claves magicas.
- **`Enum`** para estados; `Literal` cuando el conjunto es pequeno.
- **Funciones puras primero**, efectos secundarios en el borde (I/O, red, CLI).
- **`logging`**, no `print`, en librerias. El `print` se queda en scripts de un solo uso.

## Concurrencia
| Necesitas | Usa |
|---|---|
| I/O de red o disco concurrente | `asyncio` |
| Llamadas bloqueantes o librerias sync | `ThreadPoolExecutor` |
| CPU pura (calculo numerico) | `ProcessPoolExecutor` o numba/numpy |
- Nunca mezcles `asyncio.run` dentro de codigo ya async: usa `await`.
- `asyncio.TaskGroup` (3.11+) para cancelacion estructurada.

## Verificacion
```
python -m ruff format --check .
python -m ruff check .
python -m mypy src
python -m pytest -q
python -m pip check
```

## Errores tipicos
- Instalar con `pip install` olvidando que no esta en PATH el interprete correcto.
- Dependencias de desarrollo mezcladas con las de produccion.
- `datetime.now()` sin zona horaria: usa `datetime.now(timezone.utc)`.
- Mutar listas por defecto como argumento (`def f(x=[])`).
- F-strings con logica pesada dentro: calcula antes.

## Referencias
- Documentacion oficial: https://docs.python.org/es/3/
- Ruff: https://docs.astral.sh/ruff/
- pytest: https://docs.pytest.org/