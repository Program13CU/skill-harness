#!/usr/bin/env python3
"""voz.py: clonación y narración de voz desde la línea de comandos.

Es el mismo motor que usa el servidor MCP voice-forge, sin necesidad de que el
MCP esté conectado al agente. Útil dentro de un script de montaje.

Localiza el paquete voice-forge en este orden:
  1. la variable de entorno VOICE_FORGE_ROOT
  2. que `voice_forge` ya esté en el PYTHONPATH
  3. rutas habituales de instalación (~/MCP/voice-forge, C:/MCP/voice-forge,
     ./voice-forge junto al proyecto)

Subcomandos:
    voz.py motores                      estado de los motores y qué falta
    voz.py listar                       perfiles de voz guardados
    voz.py clonar --nombre X --muestra ruta [--muestra ruta2]
    voz.py hablar --texto "..." [--perfil id] [--motor auto] [--out ruta]
    voz.py historia --guion guion.json --out carpeta [--perfil hablante=id]

Todo lo legible por máquina sale por stdout en JSON; los avisos, por stderr.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


def cargar_paquete() -> None:
    """Deja `voice_forge` importable o explica exactamente qué falta."""
    try:
        import voice_forge  # noqa: F401

        return
    except ImportError:
        pass
    candidatos: list[Path] = []
    entorno = (os.environ.get("VOICE_FORGE_ROOT") or "").strip()
    if entorno:
        candidatos.append(Path(entorno).expanduser())
    candidatos += [
        Path.home() / "MCP" / "voice-forge",
        Path("C:/MCP/voice-forge"),
        Path.cwd() / "voice-forge",
        Path(__file__).resolve().parents[2] / "voice-forge",
    ]
    for base in candidatos:
        if (base / "voice_forge" / "server.py").exists():
            sys.path.insert(0, str(base))
            try:
                import voice_forge  # noqa: F401

                return
            except ImportError:
                continue
    rutas = "\n  ".join(str(c) for c in candidatos)
    raise SystemExit(
        "No encuentro el paquete voice-forge. Opciones:\n"
        f"  1. Define VOICE_FORGE_ROOT con su carpeta. Buscado en:\n  {rutas}\n"
        "  2. Instálalo: https://github.com/Program13CU/dsh-panel-central "
        "(o pide el paquete voice-forge y ejecuta install.ps1).\n"
        "  3. Si ya lo tienes, exporta PYTHONPATH con su carpeta."
    )


cargar_paquete()

from voice_forge import audio, config, engines, profiles  # noqa: E402
from voice_forge.server import t_voice_clone, t_voice_setup, t_voice_speak, t_voice_story  # noqa: E402


def salir(datos: dict) -> int:
    print(json.dumps(datos, ensure_ascii=False, indent=2, default=str))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Voz clonada y narración por línea de comandos.")
    sub = ap.add_subparsers(dest="orden", required=True)

    sub.add_parser("motores", help="estado de los motores")

    sub.add_parser("listar", help="perfiles de voz guardados")

    p_clon = sub.add_parser("clonar", help="crea un perfil de voz clonada")
    p_clon.add_argument("--nombre", required=True)
    p_clon.add_argument("--muestra", action="append", required=True,
                        help="ruta de un audio con la voz (repetible)")
    p_clon.add_argument("--motor", default="auto")
    p_clon.add_argument("--idioma", default="es")
    p_clon.add_argument("--descripcion", default="")

    p_hab = sub.add_parser("hablar", help="sintetiza un texto")
    p_hab.add_argument("--texto", required=True)
    p_hab.add_argument("--perfil")
    p_hab.add_argument("--motor", default="auto")
    p_hab.add_argument("--voz")
    p_hab.add_argument("--out")
    p_hab.add_argument("--formato", default="wav", choices=["wav", "mp3", "ogg", "m4a"])
    p_hab.add_argument("--velocidad", type=float, default=1.0)
    p_hab.add_argument("--idioma", default="es")
    p_hab.add_argument("--lufs", type=float)

    p_his = sub.add_parser("historia", help="narra un guion por viñetas")
    p_his.add_argument("--guion", required=True, help="JSON con la lista de viñetas")
    p_his.add_argument("--out", required=True)
    p_his.add_argument("--perfil", action="append", default=[],
                       help="mapa hablante=perfil (repetible)")
    p_his.add_argument("--motor", default="auto")
    p_his.add_argument("--voz")
    p_his.add_argument("--velocidad", type=float, default=1.0)
    p_his.add_argument("--idioma", default="es")
    p_his.add_argument("--pausa", type=float, default=0.35)
    p_his.add_argument("--lufs", type=float)

    p_set = sub.add_parser("preparar", help="comprueba o instala un motor")
    p_set.add_argument("--motor", default="xtts")
    p_set.add_argument("--instalar", action="store_true")

    args = ap.parse_args()

    if args.orden == "motores":
        return salir({
            "entorno": config.info(),
            "audio": audio.diagnostico(),
            "motores": engines.estado(),
        })
    if args.orden == "listar":
        return salir({"perfiles": profiles.listar()})
    if args.orden == "clonar":
        return salir(t_voice_clone({
            "nombre": args.nombre, "muestras": args.muestra, "motor": args.motor,
            "idioma": args.idioma, "descripcion": args.descripcion,
        }))
    if args.orden == "hablar":
        peticion = {
            "texto": args.texto, "perfil": args.perfil, "motor": args.motor, "voz": args.voz,
            "salida": args.out, "formato": args.formato, "velocidad": args.velocidad,
            "idioma": args.idioma,
        }
        if args.lufs is not None:
            peticion["normalizar_lufs"] = args.lufs
        return salir(t_voice_speak(peticion))
    if args.orden == "historia":
        mapa = {}
        for par in args.perfil or []:
            if "=" not in par:
                raise SystemExit(f"--perfil espera hablante=perfil, no {par!r}")
            hablante, perfil_id = par.split("=", 1)
            mapa[hablante.strip()] = perfil_id.strip()
        return salir(t_voice_story({
            "guion": args.guion, "out": args.out, "perfiles": mapa, "motor": args.motor,
            "voz": args.voz, "velocidad": args.velocidad, "idioma": args.idioma,
            "pausa": args.pausa,
            **({"normalizar_lufs": args.lufs} if args.lufs is not None else {}),
        }))
    if args.orden == "preparar":
        return salir(t_voice_setup({"motor": args.motor, "instalar": args.instalar}))
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
