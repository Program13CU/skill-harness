#!/usr/bin/env python3
"""Descarga una voz VITS/Piper para el motor sherpa (local, sin red después).

Las voces vienen de las publicaciones oficiales de sherpa-onnx: un único
`.tar.bz2` (~60-75 MB) con el modelo `.onnx`, `tokens.txt` y `espeak-ng-data`,
que es justo lo que necesita el motor.

    python scripts/descargar_voz.py --listar
    python scripts/descargar_voz.py es_ES-davefx-medium
    python scripts/descargar_voz.py es_MX-claude-high --destino D:/voces

Tras descargarla, el motor sherpa la detecta solo (aparece en voice_list).
"""
from __future__ import annotations

import argparse
import shutil
import sys
import tarfile
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from voice_forge import config  # noqa: E402

BASE = "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/"

# Solo voces cuya URL se ha comprobado que existe (HTTP 200).
VOCES = {
    "es_ES-davefx-medium": {
        "url": BASE + "vits-piper-es_ES-davefx-medium.tar.bz2",
        "tamano": "64 MB", "variante": "español de España", "calidad": "media",
        "nota": "Voz masculina, clara y estable. Buen equilibrio tamaño/calidad.",
    },
    "es_ES-sharvard-medium": {
        "url": BASE + "vits-piper-es_ES-sharvard-medium.tar.bz2",
        "tamano": "77 MB", "variante": "español de España", "calidad": "media",
        "nota": "Corpus académico; entonación algo más plana.",
    },
    "es_MX-claude-high": {
        "url": BASE + "vits-piper-es_MX-claude-high.tar.bz2",
        "tamano": "64 MB", "variante": "español de México", "calidad": "alta",
        "nota": "La mejor calidad del trío verificado para público latinoamericano.",
    },
}


def listar() -> None:
    print("Voces disponibles (verificadas):\n")
    for nombre, datos in VOCES.items():
        print(f"  {nombre}")
        print(f"    {datos['variante']} · {datos['tamano']} · calidad {datos['calidad']}")
        print(f"    {datos['nota']}\n")
    print(f"Se instalan en: {config.models_dir() / 'sherpa'}")


def _descargar(url: str, destino: Path, intentos: int = 8) -> None:
    """Descarga con reanudación por rangos.

    Las conexiones lentas se cortan a mitad (sobre todo en publicaciones de
    GitHub): en vez de empezar de cero, se pide el resto con `Range` y se
    continúa. Es la diferencia entre terminar y no terminar nunca.
    """
    for intento in range(1, intentos + 1):
        ya = destino.stat().st_size if destino.exists() else 0
        cabeceras = {"Range": f"bytes={ya}-"} if ya else {}
        try:
            peticion = urllib.request.Request(url, headers=cabeceras)
            with urllib.request.urlopen(peticion, timeout=120) as r:
                if ya and r.status != 206:  # el servidor ignoró el rango: se rehace
                    ya = 0
                modo = "ab" if ya else "wb"
                total = ya + int(r.headers.get("Content-Length") or 0)
                if r.status == 206:
                    print(f"  reanudando desde {ya / 1048576:.1f} MB")
                elif intento > 1:
                    print("  el servidor no admite reanudación: se descarga de nuevo")
                with open(destino, modo) as f:
                    leido = ya
                    ultimo = time.time()
                    while True:
                        bloque = r.read(1 << 18)
                        if not bloque:
                            break
                        f.write(bloque)
                        leido += len(bloque)
                        ahora = time.time()
                        if ahora - ultimo > 20:
                            ultimo = ahora
                            pct = f"{leido * 100 / total:.0f}%" if total else f"{leido >> 20} MB"
                            print(f"  {pct}", flush=True)
                if total and leido < total:
                    raise IOError(f"incompleto: {leido} de {total} bytes")
            return
        except Exception as exc:
            print(f"  corte en el intento {intento}/{intentos}: {type(exc).__name__}: {exc}", flush=True)
            if intento == intentos:
                raise
            time.sleep(min(30, 3 * intento))
    raise RuntimeError("No se pudo completar la descarga.")


def descargar(nombre: str, destino: Path) -> Path:
    if nombre not in VOCES:
        raise SystemExit(f"Voz desconocida: {nombre}. Usa --listar para ver las disponibles.")
    datos = VOCES[nombre]
    destino.mkdir(parents=True, exist_ok=True)
    final = destino / nombre
    if final.is_dir() and any(final.glob("*.onnx")):
        print(f"Ya está instalada: {final}")
        return final
    comprimido = destino / f"{nombre}.tar.bz2"

    print(f"Descargando {nombre} ({datos['tamano']})…")
    inicio = time.time()
    _descargar(datos["url"], comprimido)
    print(f"Descargado en {time.time() - inicio:.0f} s. Extrayendo…")
    with tarfile.open(comprimido, "r:bz2") as tar:
        # 'data' filtra rutas absolutas y enlaces peligrosos; en Python < 3.12
        # el argumento no existe y se extrae como siempre.
        try:
            tar.extractall(destino, filter="data")
        except TypeError:
            tar.extractall(destino)
    comprimido.unlink(missing_ok=True)

    # El tar trae una carpeta con el nombre de la voz; se normaliza a `nombre`.
    candidatos = [p for p in destino.iterdir() if p.is_dir() and any(p.glob("*.onnx"))]
    if candidatos and candidatos[0].name != nombre:
        if final.exists():
            shutil.rmtree(final)
        shutil.move(str(candidatos[0]), str(final))
    if not any(final.glob("*.onnx")):
        raise SystemExit(f"La extracción no dejó ningún .onnx en {final}")
    print(f"Voz lista: {final}")
    return final


def main() -> int:
    ap = argparse.ArgumentParser(description="Descarga una voz local para el motor sherpa.")
    ap.add_argument("voz", nargs="?", help="identificador de la voz (ver --listar)")
    ap.add_argument("--listar", action="store_true")
    ap.add_argument("--destino", default=str(config.models_dir() / "sherpa"))
    args = ap.parse_args()
    if args.listar or not args.voz:
        listar()
        return 0
    descargar(args.voz, Path(args.destino))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
