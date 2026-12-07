#!/usr/bin/env python3
"""Compara motores de voz con el mismo texto, uno detrás de otro.

Genera un WAV por motor disponible para poder escucharlos seguidos y decidir con
el oído, que es lo único que decide en voz.

    python scripts/probar_motor.py --texto "Buenos días. Hoy probamos la voz." --todos
    python scripts/probar_motor.py --motor sapi
    python scripts/probar_motor.py --motor edge --voz es-MX-DaliaNeural
    python scripts/probar_motor.py --perfil mi-voz --texto "Hola, soy yo."
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from voice_forge import audio, config, engines, profiles  # noqa: E402

TEXTO = ("Buenos días. Esta es una prueba de voz para comprobar cómo suena cada motor. "
         "Uno, dos, tres, cuatro.")


def main() -> int:
    ap = argparse.ArgumentParser(description="Prueba y compara motores de voz.")
    ap.add_argument("--motor", default="auto")
    ap.add_argument("--todos", action="store_true", help="prueba todos los motores disponibles")
    ap.add_argument("--texto", default=TEXTO)
    ap.add_argument("--voz")
    ap.add_argument("--perfil")
    ap.add_argument("--out", default=str(RAIZ / "examples" / "pruebas"))
    ap.add_argument("--velocidad", type=float, default=1.0)
    args = ap.parse_args()

    perfil = profiles.cargar(args.perfil) if args.perfil else None
    if args.perfil and not perfil:
        raise SystemExit(f"No existe el perfil {args.perfil}")

    carpeta = Path(args.out)
    carpeta.mkdir(parents=True, exist_ok=True)

    if args.todos:
        candidatos = [e["id"] for e in engines.estado() if e["disponible"]]
    elif args.motor == "auto":
        candidatos = [engines.auto(clonar=bool(perfil)).id]
    else:
        candidatos = [args.motor]

    print(json.dumps({"texto": args.texto, "perfil": (perfil or {}).get("id"),
                      "motores": candidatos}, ensure_ascii=False, indent=2))
    resumen = []
    for motor_id in candidatos:
        motor = engines.obtener(motor_id)
        ok, detalle = motor.disponible()
        if not ok:
            print(f"- {motor_id}: NO ({detalle})")
            continue
        destino = carpeta / f"prueba_{motor_id}.wav"
        inicio = time.time()
        try:
            info = motor.sintetizar(
                args.texto, destino, voz=args.voz, perfil=perfil,
                velocidad=args.velocidad, idioma=(perfil or {}).get("idioma", "es"),
            )
        except Exception as exc:
            print(f"- {motor_id}: ERROR {type(exc).__name__}: {exc}")
            continue
        segundos = audio.duracion(Path(info["ruta"]))
        empleado = time.time() - inicio
        resumen.append({
            "motor": motor_id, "archivo": info["ruta"], "audio_s": round(segundos, 2),
            "tarda_s": round(empleado, 1),
            "factor_tiempo_real": round(empleado / segundos, 2) if segundos else None,
            "voz": info.get("voz"),
        })
        print(f"- {motor_id}: {segundos:.2f} s de audio en {empleado:.1f} s "
              f"({empleado / max(segundos, 0.01):.2f}x tiempo real)")

    (carpeta / "comparativa.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nresultados en {carpeta}")
    return 0 if resumen else 1


if __name__ == "__main__":
    raise SystemExit(main())
