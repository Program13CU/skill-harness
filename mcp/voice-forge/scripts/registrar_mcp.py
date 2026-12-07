#!/usr/bin/env python3
"""Registra (o quita) el servidor MCP voice-forge en el harness.

Toca dos sitios, porque en este equipo conviven los dos gestores de MCP:

  * MCP Center  ->  <DSH_HOME>/mcp-center.json
  * Panel Central -> <DSH_HOME>/data/panel-central/mcp-servers.json

Ambos reciben una copia de seguridad `.bak-voice-forge-<fecha>` antes de
escribirse, el script es idempotente (repetirlo no duplica la entrada) y
`--quitar` deshace exactamente lo que hizo.

Uso:
    python scripts/registrar_mcp.py --mostrar     # solo enseña qué haría
    python scripts/registrar_mcp.py               # registra
    python scripts/registrar_mcp.py --quitar      # elimina la entrada
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import secrets
import shutil
import sys
from pathlib import Path

NOMBRE = "voice-forge"
RAIZ = Path(__file__).resolve().parent.parent
SERVIDOR = RAIZ / "voice_forge" / "server.py"


def dsh_home() -> Path:
    propio = (os.environ.get("DSH_HOME") or "").strip()
    if propio:
        return Path(propio)
    return Path.home() / ".dsh"


def _id_panel_central(nombre: str) -> str:
    return hashlib.sha1(nombre.encode("utf-8")).hexdigest()[:12]


def _id_legado() -> str:
    return secrets.token_urlsafe(9)[:11]


def _leer(ruta: Path, defecto: dict) -> dict:
    if not ruta.exists():
        return defecto
    try:
        return json.loads(ruta.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise SystemExit(f"No puedo leer {ruta}: {exc}. Arréglalo o pásame --ruta.")


def _copiar(ruta: Path) -> Path | None:
    if not ruta.exists():
        return None
    marca = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    destino = ruta.with_name(ruta.name + f".bak-voice-forge-{marca}")
    shutil.copyfile(ruta, destino)
    return destino


def _escribir(ruta: Path, datos: dict, mostrar: bool) -> None:
    texto = json.dumps(datos, ensure_ascii=False, indent=2) + "\n"
    if mostrar:
        print(f"\n--- {ruta} (no se escribe: --mostrar) ---\n{texto}")
        return
    ruta.parent.mkdir(parents=True, exist_ok=True)
    copia = _copiar(ruta)
    ruta.write_text(texto, encoding="utf-8")
    print(f"escrito: {ruta}" + (f"  (copia: {copia.name})" if copia else ""))


# ── Panel Central ───────────────────────────────────────────────────────────

def registrar_panel_central(home: Path, entorno: dict, mostrar: bool, quitar: bool) -> bool:
    ruta = home / "data" / "panel-central" / "mcp-servers.json"
    datos = _leer(ruta, {"version": 1, "servers": []})
    servidores = datos.setdefault("servers", [])
    previos = [s for s in servidores if s.get("name") == NOMBRE]
    servidores = [s for s in servidores if s.get("name") != NOMBRE]
    if quitar:
        if not previos:
            print(f"panel-central: no había entrada {NOMBRE}; nada que quitar.")
            return False
        datos["servers"] = servidores
        _escribir(ruta, datos, mostrar)
        print(f"panel-central: entrada {NOMBRE} eliminada.")
        return True
    entrada = {
        "id": _id_panel_central(NOMBRE),
        "name": NOMBRE,
        "type": "stdio",
        "enabled": True,
        "installedFrom": "local",
        "installedAt": int(dt.datetime.now().timestamp() * 1000),
        "command": sys.executable,
        "args": [str(SERVIDOR)],
        "env": entorno,
        "cwd": str(RAIZ),
    }
    datos["servers"] = servidores + [entrada]
    _escribir(ruta, datos, mostrar)
    print(f"panel-central: {NOMBRE} -> {sys.executable} {SERVIDOR.name}"
          + ("  (actualizado)" if previos else ""))
    return True


# ── MCP Center (esquema antiguo) ────────────────────────────────────────────

def registrar_mcp_center(home: Path, entorno: dict, mostrar: bool, quitar: bool) -> bool:
    ruta = home / "mcp-center.json"
    if not ruta.exists():
        print(f"mcp-center: no existe {ruta}; se omite.")
        return False
    datos = _leer(ruta, {"servers": []})
    servidores = datos.setdefault("servers", [])
    previos = [s for s in servidores if s.get("name") == NOMBRE]
    servidores = [s for s in servidores if s.get("name") != NOMBRE]
    if quitar:
        datos["servers"] = servidores
        _escribir(ruta, datos, mostrar)
        print(f"mcp-center: entrada {NOMBRE} eliminada.")
        return True
    entrada = {
        "id": (previos[0].get("id") if previos else _id_legado()),
        "name": NOMBRE,
        "type": "stdio",
        "command": sys.executable,
        "args": [str(SERVIDOR)],
        "env": entorno,
        "enabled": True,
        "cwd": str(RAIZ),
    }
    datos["servers"] = servidores + [entrada]
    _escribir(ruta, datos, mostrar)
    print(f"mcp-center: {NOMBRE} -> {sys.executable} {SERVIDOR.name}"
          + ("  (actualizado)" if previos else ""))
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="Registra voice-forge como servidor MCP.")
    ap.add_argument("--mostrar", action="store_true", help="no escribe; enseña el resultado")
    ap.add_argument("--quitar", action="store_true", help="elimina la entrada")
    ap.add_argument("--dsh-home", help="raíz de DSH (por defecto, $DSH_HOME o ~/.dsh)")
    args = ap.parse_args()

    if not SERVIDOR.exists():
        raise SystemExit(f"No encuentro el servidor: {SERVIDOR}")
    if not args.mostrar and not args.quitar:
        # comprobación real del servidor antes de tocar nada
        import subprocess

        proc = subprocess.run([sys.executable, str(SERVIDOR), "--selftest"],
                              capture_output=True, timeout=180)
        if proc.returncode != 0:
            raise SystemExit("El servidor no pasa la autoprueba:\n"
                             + (proc.stderr or b"").decode("utf-8", "replace")[:800])
        print("autoprueba del servidor: correcta")

    home = Path(args.dsh_home) if args.dsh_home else dsh_home()
    entorno = {"VOICE_FORGE_HOME": str(home / "data" / "voice-forge")}
    print(f"DSH_HOME: {home}")
    print(f"servidor: {sys.executable} {SERVIDOR}")
    print(f"entorno : {entorno}")

    cambios = 0
    cambios += 1 if registrar_mcp_center(home, entorno, args.mostrar, args.quitar) else 0
    cambios += 1 if registrar_panel_central(home, entorno, args.mostrar, args.quitar) else 0

    if not args.mostrar:
        print("\nHecho. Para que las herramientas aparezcan hace falta una sesión nueva:")
        print("  las herramientas se exponen como mcp__voice-forge__voice_speak, etc.")
        print("  Si usas Panel Central, recarga su panel para ver el servidor en la lista.")
    return 0 if cambios else 1


if __name__ == "__main__":
    raise SystemExit(main())
