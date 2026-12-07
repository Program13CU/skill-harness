#!/usr/bin/env python3
"""Prueba de humo de voice-forge: handshake MCP + síntesis real + guion.

Se ejecuta sin argumentos y comprueba, en este orden:

  1. el servidor importa y arranca (initialize, tools/list);
  2. cada herramienta se puede invocar y responde JSON válido;
  3. se genera audio de verdad con el primer motor disponible;
  4. el guion por viñetas produce los archivos del flujo de cómic.

Devuelve 0 si todo lo comprobable pasa, 1 si algo falla.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SERVIDOR = RAIZ / "voice_forge" / "server.py"


def hablar(proceso: subprocess.Popen, mensaje: dict) -> dict:
    proceso.stdin.write(json.dumps(mensaje).encode("utf-8") + b"\n")
    proceso.stdin.flush()
    linea = proceso.stdout.readline()
    if not linea:
        raise RuntimeError("El servidor cerró la salida sin responder.")
    return json.loads(linea.decode("utf-8"))


def llamar(proceso: subprocess.Popen, nombre: str, argumentos: dict) -> dict:
    respuesta = hablar(proceso, {
        "jsonrpc": "2.0", "id": 99, "method": "tools/call",
        "params": {"name": nombre, "arguments": argumentos},
    })
    resultado = respuesta.get("result", {})
    texto = (resultado.get("content") or [{}])[0].get("text", "")
    if resultado.get("isError"):
        raise RuntimeError(f"{nombre} devolvió error: {texto[:400]}")
    return json.loads(texto)


def main() -> int:
    fallos: list[str] = []
    proceso = subprocess.Popen(
        [sys.executable, str(SERVIDOR)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(RAIZ),
    )
    try:
        init = hablar(proceso, {
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                       "clientInfo": {"name": "smoke", "version": "1"}},
        })
        print("initialize:", init["result"]["serverInfo"], init["result"]["protocolVersion"])

        herramientas = hablar(proceso, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        nombres = [h["name"] for h in herramientas["result"]["tools"]]
        print("herramientas:", ", ".join(nombres))
        for esperada in ["voice_engines", "voice_list", "voice_clone", "voice_speak",
                         "voice_story", "voice_preview", "voice_delete", "voice_setup"]:
            if esperada not in nombres:
                fallos.append(f"falta la herramienta {esperada}")

        estado = llamar(proceso, "voice_engines", {})
        listos = [m["id"] for m in estado["motores"] if m["disponible"]]
        print("motores listos:", listos or "ninguno")
        for motor in estado["motores"]:
            print(f"  - {motor['id']:11s} {'OK ' if motor['disponible'] else 'NO '} {motor['detalle']}")
        if not listos:
            fallos.append("ningún motor disponible: no se puede generar audio")

        with tempfile.TemporaryDirectory(prefix="voice-forge-smoke-") as tmp:
            tmp = Path(tmp)
            if "edge" in listos:
                audio = llamar(proceso, "voice_preview", {
                    "motor": "edge", "voz": "es-ES-ElviraNeural", "salida": str(tmp / "muestra.wav"),
                    "texto": "Prueba de voz de voice forge. Uno, dos, tres.",
                })
                print("preview edge:", audio["segundos"], "s ->", audio["archivo"])
                if audio["segundos"] < 1:
                    fallos.append("la muestra de edge dura menos de 1 s")
            elif "sapi" in listos:
                audio = llamar(proceso, "voice_preview", {
                    "motor": "sapi", "salida": str(tmp / "muestra.wav"),
                    "texto": "Prueba de voz de voice forge.",
                })
                print("preview sapi:", audio["segundos"], "s")

            guion = [
                {"panel": "p001_v01", "texto": "La ciudad amanece gris sobre el muelle.",
                 "hablante": "narrador", "pausa": 0.4},
                {"panel": "p001_v02", "texto": "Nadie mira hacia arriba.", "hablante": "narrador"},
                {"panel": "p001_v03", "texto": "", "duracion": 1.0, "nota": "atmósfera"},
            ]
            historia = llamar(proceso, "voice_story", {
                "guion": guion, "out": str(tmp / "historia"), "motor": "auto",
                "silencio_inicial": 0.3, "silencio_final": 0.6,
            })
            print("historia:", historia["segundos_total"], "s,", historia["bloques"], "bloques")
            for clave in ("narracion", "duraciones", "lista_concat", "subtitulos"):
                ruta = Path(historia.get(clave, ""))
                if not ruta.exists():
                    fallos.append(f"no se generó {clave}: {ruta}")
            duraciones = json.loads(Path(historia["duraciones"]).read_text(encoding="utf-8"))
            campos = {"panel", "texto", "duracion", "audio", "audio_hablado"}
            if not campos.issubset(duraciones[1]):
                fallos.append(f"faltan campos de compatibilidad en el JSON: {duraciones[1]}")

        print("\nlistar perfiles:", len(llamar(proceso, "voice_list", {})["perfiles"]), "perfiles")
    finally:
        proceso.stdin.close()
        try:
            proceso.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proceso.kill()
        resto = proceso.stderr.read().decode("utf-8", "replace")
        if resto.strip():
            print("\n--- stderr del servidor ---\n" + resto.strip()[:1500])

    if fallos:
        print("\nFALLOS:")
        for f in fallos:
            print(" -", f)
        return 1
    print("\nTodo correcto.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
