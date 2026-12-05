#!/usr/bin/env python3
"""Convierte la narracion de un video en subtitulos (.srt) y en una linea de
tiempos (timeline.json) que el montaje puede consumir directamente.

Entrada, una de las dos:
  --narracion narracion.json    lista de escenas escritas por el agente
  --texto narracion.txt         parrafos separados por linea en blanco, emparejados
                                con las vinietas del manifest en orden

Formato de narracion.json:
  [
    { "panel": "p001_v01", "texto": "La ciudad amanece gris.", "pausa": 0.5 },
    { "panel": "p001_v02", "texto": "Tres noches sin techo.", "duracion": 3.4 },
    { "panel": "p002_v01", "texto": "", "duracion": 1.2, "nota": "atmosfera" }
  ]

La duracion de una escena con texto se calcula a 150 palabras por minuto
(configurable con --wpm). Si la escena trae "duracion", manda ese valor.

Salidas:
  <out>/narracion.srt    subtitulos, maximo 42 caracteres por linea y 2 lineas
  <out>/timeline.json    una entrada por plano, con inicio, duracion y fin
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ANCHO_LINEA = 42
LINEAS_POR_TARJETA = 2


def envolver(texto: str, ancho: int = ANCHO_LINEA) -> list[str]:
    lineas: list[str] = []
    actual = ""
    for palabra in texto.split():
        if not actual:
            actual = palabra
        elif len(actual) + 1 + len(palabra) <= ancho:
            actual += " " + palabra
        else:
            lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas


def tarjetas(texto: str) -> list[str]:
    """Trocea el texto en tarjetas de como mucho dos lineas."""
    lineas = envolver(texto)
    salida = []
    for i in range(0, len(lineas), LINEAS_POR_TARJETA):
        salida.append("\n".join(lineas[i:i + LINEAS_POR_TARJETA]))
    return salida or [""]


def sello(segundos: float) -> str:
    if segundos < 0:
        segundos = 0.0
    ms = int(round(segundos * 1000))
    h, resto = divmod(ms, 3_600_000)
    m, resto = divmod(resto, 60_000)
    s, ms = divmod(resto, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def cargar_texto_plano(ruta: Path, manifest: Path | None) -> list[dict]:
    parrafos = [p.strip() for p in ruta.read_text(encoding="utf-8-sig").split("\n\n") if p.strip()]
    ids: list[str] = []
    if manifest and manifest.exists():
        datos = json.loads(manifest.read_text(encoding="utf-8-sig"))
        ids = [p["id"] for p in datos.get("paneles", [])]
    if not ids:
        ids = [f"plano_{i:03d}" for i in range(1, len(parrafos) + 1)]
    escenas = []
    for i, ident in enumerate(ids):
        escenas.append({"panel": ident, "texto": parrafos[i] if i < len(parrafos) else ""})
    if len(parrafos) > len(ids):
        print(f"AVISO: sobran {len(parrafos) - len(ids)} parrafo(s) para {len(ids)} vinieta(s); "
              f"el resto no cabe en el video. Recorta texto o agrupa planos.", file=sys.stderr)
    return escenas


def main() -> int:
    ap = argparse.ArgumentParser(description="Genera subtitulos y linea de tiempos desde la narracion.")
    fuente = ap.add_mutually_exclusive_group(required=True)
    fuente.add_argument("--narracion", type=Path, help="JSON con la narracion por plano")
    fuente.add_argument("--texto", type=Path, help="TXT con un parrafo por plano")
    ap.add_argument("--manifest", type=Path, help="manifest.json de paneles, para --texto")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--wpm", type=float, default=150.0, help="palabras por minuto de la voz")
    ap.add_argument("--min", dest="minimo", type=float, default=1.2, help="duracion minima de un plano")
    ap.add_argument("--aviso-max", type=float, default=8.0, help="avisa si un plano con voz supera esto")
    ap.add_argument("--pausa", type=float, default=0.3, help="pausa por defecto tras cada plano")
    ap.add_argument("--silencio-inicial", type=float, default=0.4)
    ap.add_argument("--silencio-final", type=float, default=1.5)
    ap.add_argument("--objetivo", type=float, default=0.0, help="duracion objetivo en segundos, solo para comparar")
    ap.add_argument("--prefijo", default="paneles/", help="prefijo del archivo de imagen en timeline.json")
    cfg = ap.parse_args()

    cfg.out.mkdir(parents=True, exist_ok=True)

    if cfg.narracion:
        if not cfg.narracion.exists():
            sys.exit(f"No existe: {cfg.narracion}")
        escenas = json.loads(cfg.narracion.read_text(encoding="utf-8-sig"))
        if not isinstance(escenas, list):
            sys.exit("narracion.json debe ser una lista de escenas")
    else:
        if not cfg.texto.exists():
            sys.exit(f"No existe: {cfg.texto}")
        escenas = cargar_texto_plano(cfg.texto, cfg.manifest)

    cursor = cfg.silencio_inicial
    timeline = []
    avisos: list[str] = []
    total_palabras = 0

    for i, escena in enumerate(escenas, start=1):
        texto = (escena.get("texto") or "").strip()
        palabras = len(texto.split()) if texto else 0
        total_palabras += palabras
        pausa = float(escena.get("pausa", cfg.pausa))

        if escena.get("duracion") is not None:
            duracion = max(cfg.minimo, float(escena["duracion"]))
        elif palabras:
            duracion = max(cfg.minimo, palabras / cfg.wpm * 60.0)
        else:
            duracion = cfg.minimo
        duracion += pausa

        if palabras and duracion > cfg.aviso_max:
            avisos.append(
                f"{escena.get('panel', i)}: {palabras} palabras -> {duracion:.1f} s. "
                f"Recorta el texto o acepta el plano largo a proposito."
            )

        inicio = cursor
        cursor += duracion
        timeline.append({
            "id": f"e{i:03d}",
            "panel": escena.get("panel", f"plano_{i:03d}"),
            "archivo": f"{cfg.prefijo}{escena.get('panel', f'plano_{i:03d}')}.png",
            "inicio": round(inicio, 3),
            "duracion": round(duracion, 3),
            "fin": round(cursor, 3),
            "texto": texto,
            "palabras": palabras,
            "nota": escena.get("nota", ""),
        })

    total = cursor + cfg.silencio_final

    # Subtitulos: solo las escenas con texto, troceadas en tarjetas legibles.
    lineas_srt: list[str] = []
    cue = 0
    for escena in timeline:
        if not escena["texto"]:
            continue
        voz_inicio = escena["inicio"]
        voz_fin = escena["inicio"] + escena["duracion"] - float(0.0)
        voz_fin = min(voz_fin, escena["fin"])
        trozos = tarjetas(escena["texto"])
        tramo = (voz_fin - voz_inicio) / len(trozos)
        for j, trozo in enumerate(trozos):
            cue += 1
            a = voz_inicio + j * tramo
            b = voz_inicio + (j + 1) * tramo
            lineas_srt.append(f"{cue}\n{sello(a)} --> {sello(b)}\n{trozo}\n")

    (cfg.out / "narracion.srt").write_text("\n".join(lineas_srt), encoding="utf-8")
    (cfg.out / "timeline.json").write_text(
        json.dumps({
            "total": round(total, 3),
            "planos": len(timeline),
            "palabras": total_palabras,
            "wpm_global": round(total_palabras / (total / 60.0), 1) if total else 0,
            "escenas": timeline,
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"planos: {len(timeline)} | palabras: {total_palabras} | total: {total:.1f} s")
    print(f"subtitulos: {cfg.out / 'narracion.srt'}")
    print(f"tiempos:    {cfg.out / 'timeline.json'}")
    if cfg.objetivo:
        delta = total - cfg.objetivo
        signo = "sobra" if delta > 0 else "falta"
        print(f"objetivo: {cfg.objetivo:.1f} s | {signo} {abs(delta):.1f} s ({abs(delta) / cfg.objetivo * 100:.0f} %)")
    for aviso in avisos:
        print(f"AVISO: {aviso}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
