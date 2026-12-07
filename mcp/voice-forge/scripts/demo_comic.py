#!/usr/bin/env python3
"""Demo: narra una mini historia de cómic con dos voces distintas.

Genera audio de verdad en examples/demo_comic/ usando el mejor motor disponible
(sin clonar nada). Sirve para dos cosas: comprobar que el flujo completo
funciona de punta a punta y tener un ejemplo escuchable de cómo suena cada motor
en español.

    python scripts/demo_comic.py
    python scripts/demo_comic.py --motor sapi      # prueba el motor offline
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SERVIDOR = RAIZ / "voice_forge" / "server.py"

GUION = [
    {"panel": "p001_v01", "texto": "La ciudad amanece gris sobre el muelle y nadie mira hacia arriba.",
     "hablante": "narrador", "pausa": 0.5, "voz": "es-ES-ElviraNeural"},
    {"panel": "p001_v02", "texto": "El chico lleva tres noches sin dormir bajo techo.",
     "hablante": "narrador", "pausa": 0.4, "voz": "es-ES-ElviraNeural"},
    {"panel": "p001_v03", "texto": "¿Otra vez tú? Creía que no ibas a volver.",
     "hablante": "chico", "pausa": 0.5, "voz": "es-MX-JorgeNeural"},
    {"panel": "p002_v01", "texto": "Entonces el edificio de enfrente se parte en dos sin hacer ruido.",
     "hablante": "narrador", "pausa": 0.4, "voz": "es-ES-ElviraNeural"},
    {"panel": "p002_v02", "texto": "Nadie más lo nota. Pero él sí.",
     "hablante": "narrador", "pausa": 0.6, "voz": "es-ES-ElviraNeural"},
    {"panel": "p002_v03", "texto": "", "duracion": 1.4, "nota": "atmósfera, sin voz"},
]


def main() -> int:
    ap = argparse.ArgumentParser(description="Demo de narración de una mini historia.")
    ap.add_argument("--motor", default="auto")
    ap.add_argument("--out", default=str(RAIZ / "examples" / "demo_comic"))
    args = ap.parse_args()

    proceso = subprocess.Popen(
        [sys.executable, str(SERVIDOR)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(RAIZ),
    )

    def llamar(nombre: str, argumentos: dict) -> dict:
        mensaje = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                   "params": {"name": nombre, "arguments": argumentos}}
        proceso.stdin.write(json.dumps(mensaje).encode("utf-8") + b"\n")
        proceso.stdin.flush()
        respuesta = json.loads(proceso.stdout.readline().decode("utf-8"))
        resultado = respuesta.get("result", {})
        texto = (resultado.get("content") or [{}])[0].get("text", "")
        if resultado.get("isError"):
            raise SystemExit(f"{nombre}: {texto[:500]}")
        return json.loads(texto)

    try:
        proceso.stdin.write(json.dumps({
            "jsonrpc": "2.0", "id": 0, "method": "initialize",
            "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                       "clientInfo": {"name": "demo", "version": "1"}},
        }).encode("utf-8") + b"\n")
        proceso.stdin.flush()
        proceso.stdout.readline()

        salida = llamar("voice_story", {
            "guion": GUION, "out": args.out, "motor": args.motor,
            "silencio_inicial": 0.5, "silencio_final": 1.5, "subtitulos": True,
        })
        print(json.dumps(salida, ensure_ascii=False, indent=2))

        duraciones = Path(salida["duraciones"]).read_text(encoding="utf-8")
        print("\n--- narracion_con_duraciones.json ---")
        print(duraciones[:1200])
        print("\n--- narracion.srt ---")
        print(Path(salida["subtitulos"]).read_text(encoding="utf-8")[:800])
    finally:
        proceso.stdin.close()
        try:
            proceso.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proceso.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
