#!/usr/bin/env python3
"""Genera la voz en off de un video bloque a bloque, mide la duracion real de
cada uno y devuelve el guion con esas duraciones ya rellenas.

Motores:
  sherpa   usa sherpa-onnx con un modelo VITS/Piper en ONNX (local, por defecto)
  piper    llama al ejecutable piper
  prueba   no sintetiza: genera silencio con la duracion estimada, para montar
           y revisar el ritmo antes de tener la voz definitiva

Salidas en <out>/:
  e001.wav, e002.wav ...           un archivo por bloque, con su pausa final
  narracion.wav                    union de todos los bloques
  lista.txt                        lista para el concat de ffmpeg
  narracion_con_duraciones.json    el guion con la duracion medida de cada bloque

Ejemplos:
  python narrar.py --narracion narracion.json --out trabajo/voz --motor prueba
  python narrar.py --narracion narracion.json --out trabajo/voz --motor sherpa --voz voces/es/voz-es
  python narrar.py --texto guion.txt --out trabajo/voz --motor piper --piper C:/piper/piper.exe --voz voces/es/voz-es

Solo usa la biblioteca estandar; el motor que elijas anade lo suyo.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import wave
from array import array
from pathlib import Path

SILENCIO_HZ = 22050          # frecuencia de las pistas mudas del motor "prueba"
ANCHO_MUESTRA = 2            # 16 bits


# ── Utilidades de audio (biblioteca estandar) ────────────────────────────────

def duracion_wav(ruta: Path) -> float:
    """Duracion en segundos. Avisa claro si el motor dejo el wav vacio."""
    with wave.open(str(ruta), "rb") as w:
        hz = w.getframerate()
        if hz <= 0 or w.getnframes() <= 0:
            raise SystemExit(
                f"{ruta.name}: el motor genero un wav vacio (frecuencia {hz}, cuadros {w.getnframes()}). "
                "Suele pasar cuando la voz necesita un frontend fonetico que el motor no trae: "
                "prueba con --motor piper, o comprueba que la carpeta del modelo tiene tokens.txt, "
                "espeak-ng-data y el .onnx.json."
            )
        return w.getnframes() / float(hz)


def escribir_silencio(ruta: Path, segundos: float, hz: int = SILENCIO_HZ) -> None:
    muestras = array("h", bytes(ANCHO_MUESTRA * int(hz * segundos)))
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(ANCHO_MUESTRA)
        w.setframerate(hz)
        w.writeframes(muestras.tobytes())


def anadir_silencio(ruta: Path, segundos: float, destino: Path | None = None) -> float:
    """Anade silencio al final del wav y devuelve la duracion total resultante."""
    destino = destino or ruta
    with wave.open(str(ruta), "rb") as w:
        params = w.getparams()
        cuadros = w.readframes(w.getnframes())
    relleno = array("h", bytes(params.sampwidth * params.nchannels * int(params.framerate * segundos)))
    with wave.open(str(destino), "wb") as w:
        w.setparams(params)
        w.writeframes(cuadros)
        w.writeframes(relleno.tobytes())
    return len(cuadros) // (params.sampwidth * params.nchannels) / float(params.framerate) + segundos


def unir_wavs(rutas: list[Path], destino: Path) -> float:
    """Une wavs del mismo formato. Devuelve la duracion total."""
    if not rutas:
        escribir_silencio(destino, 0.01)
        return 0.01
    with wave.open(str(rutas[0]), "rb") as w0:
        params = w0.getparams()
    total = 0
    with wave.open(str(destino), "wb") as salida:
        salida.setparams(params)
        for ruta in rutas:
            with wave.open(str(ruta), "rb") as w:
                if w.getparams()[:3] != params[:3]:
                    raise SystemExit(
                        f"Formato distinto en {ruta.name}: no se puede unir sin recodificar. "
                        f"Convierte todos los bloques al mismo formato."
                    )
                cuadros = w.readframes(w.getnframes())
                total += w.getnframes() / float(w.getframerate())
                salida.writeframes(cuadros)
    return total


# ── Motores ──────────────────────────────────────────────────────────────────

def voces_disponibles(motor: str, voz: Path | None, piper: str | None) -> tuple[bool, str]:
    if motor == "prueba":
        return True, "silencio de duracion estimada"
    if motor == "sherpa":
        try:
            import sherpa_onnx  # noqa: F401
        except ImportError:
            return False, "falta sherpa-onnx: python -m pip install sherpa-onnx"
        if not voz or not voz.is_dir():
            return False, "indica --voz con la carpeta del modelo"
        return True, "sherpa-onnx"
    if motor == "piper":
        ruta = piper or shutil.which("piper") or shutil.which("piper.exe")
        if not ruta:
            return False, "no encuentro piper: usa --piper con la ruta del ejecutable"
        return True, f"piper ({ruta})"
    return False, f"motor desconocido: {motor}"


def piezas_del_modelo(voz: Path) -> dict:
    onnx = sorted(voz.glob("*.onnx"))
    if not onnx:
        raise SystemExit(f"No hay ningun .onnx en {voz}. Revisa la carpeta del modelo.")
    tokens = voz / "tokens.txt"
    if not tokens.exists():
        raise SystemExit(f"Falta tokens.txt en {voz}.")
    lexicon = voz / "lexicon.txt"
    datos = voz / "espeak-ng-data"
    reglas = sorted(voz.glob("*.fst"))
    return {
        "model": str(onnx[0]),
        "tokens": str(tokens),
        "lexicon": str(lexicon) if lexicon.exists() else "",
        "data_dir": str(datos) if datos.is_dir() else "",
        "rule_fsts": ",".join(str(r) for r in reglas),
    }


def sintetizar_sherpa(texto: str, voz: Path, destino: Path, velocidad: float, hilos: int) -> None:
    import sherpa_onnx
    if not hasattr(sintetizar_sherpa, "_tts"):
        p = piezas_del_modelo(voz)
        config = sherpa_onnx.OfflineTtsConfig(
            model=sherpa_onnx.OfflineTtsModelConfig(
                vits=sherpa_onnx.OfflineTtsVitsModelConfig(
                    model=p["model"], tokens=p["tokens"], lexicon=p["lexicon"], data_dir=p["data_dir"]
                ),
                num_threads=hilos,
                provider="cpu",
            ),
            rule_fsts=p["rule_fsts"],
            max_num_sentences=1,
        )
        sintetizar_sherpa._tts = sherpa_onnx.OfflineTts(config)
    audio = sintetizar_sherpa._tts.generate(texto, sid=0, speed=velocidad)
    sherpa_onnx.write_wave(str(destino), audio.samples, audio.sample_rate)


def sintetizar_piper(texto: str, voz: Path, destino: Path, velocidad: float, piper: str | None) -> None:
    exe = piper or shutil.which("piper") or shutil.which("piper.exe")
    onnx = sorted(voz.glob("*.onnx"))[0]
    orden = [exe, "--model", str(onnx), "--output_file", str(destino)]
    if velocidad != 1.0:
        orden += ["--length_scale", f"{1.0 / velocidad:.3f}"]
    proc = subprocess.run(orden, input=texto.encode("utf-8"), capture_output=True)
    if proc.returncode != 0 or not destino.exists():
        raise SystemExit(f"piper fallo: {proc.stderr.decode('utf-8', 'replace')[:300]}")


# ── Programa ─────────────────────────────────────────────────────────────────

def cargar_escenas(cfg: argparse.Namespace) -> list[dict]:
    if cfg.narracion:
        if not cfg.narracion.exists():
            sys.exit(f"No existe: {cfg.narracion}")
        datos = json.loads(cfg.narracion.read_text(encoding="utf-8-sig"))
        if not isinstance(datos, list):
            sys.exit("La narracion debe ser una lista de bloques.")
        return datos
    if not cfg.texto.exists():
        sys.exit(f"No existe: {cfg.texto}")
    parrafos = [p.strip() for p in cfg.texto.read_text(encoding="utf-8-sig").split("\n\n") if p.strip()]
    return [{"panel": f"plano_{i:03d}", "texto": p} for i, p in enumerate(parrafos, start=1)]


def main() -> int:
    ap = argparse.ArgumentParser(description="Genera voz narrada por bloques y mide duraciones reales.")
    fuente = ap.add_mutually_exclusive_group(required=True)
    fuente.add_argument("--narracion", type=Path, help="JSON con los bloques de narracion")
    fuente.add_argument("--texto", type=Path, help="TXT con un parrafo por bloque")
    ap.add_argument("--out", type=Path, required=True, help="carpeta de salida de la voz")
    ap.add_argument("--motor", choices=["sherpa", "piper", "prueba"], default="sherpa")
    ap.add_argument("--voz", type=Path, help="carpeta del modelo de voz")
    ap.add_argument("--piper", help="ruta del ejecutable piper")
    ap.add_argument("--velocidad", type=float, default=1.0, help="1.0 normal; 0.85-1.15 recomendado")
    ap.add_argument("--hilos", type=int, default=2)
    ap.add_argument("--wpm", type=float, default=150.0, help="palabras por minuto (motor prueba)")
    ap.add_argument("--pausa", type=float, default=0.35, help="silencio al final de cada bloque")
    ap.add_argument("--silencio-inicial", type=float, default=0.5)
    ap.add_argument("--silencio-final", type=float, default=1.5)
    ap.add_argument("--comprobar", action="store_true", help="solo comprueba el motor y sale")
    cfg = ap.parse_args()

    ok, detalle = voces_disponibles(cfg.motor, cfg.voz, cfg.piper)
    print(f"motor: {cfg.motor} | {detalle}")
    if cfg.comprobar:
        return 0 if ok else 1
    if not ok:
        return 1

    cfg.out.mkdir(parents=True, exist_ok=True)
    escenas = cargar_escenas(cfg)
    bloques: list[Path] = []
    guion: list[dict] = []
    avisos: list[str] = []

    if cfg.silencio_inicial > 0:
        inicial = cfg.out / "e000_intro.wav"
        escribir_silencio(inicial, cfg.silencio_inicial)
        bloques.append(inicial)

    for i, escena in enumerate(escenas, start=1):
        texto = (escena.get("texto") or "").strip()
        pausa = float(escena.get("pausa", cfg.pausa))
        destino = cfg.out / f"e{i:03d}.wav"

        if texto and cfg.motor == "sherpa":
            sintetizar_sherpa(texto, cfg.voz, destino, cfg.velocidad, cfg.hilos)
        elif texto and cfg.motor == "piper":
            sintetizar_piper(texto, cfg.voz, destino, cfg.velocidad, cfg.piper)
        else:
            segundos = max(0.2, len(texto.split()) / cfg.wpm * 60.0) if texto else 0.8
            escribir_silencio(destino, segundos)

        hablado = duracion_wav(destino)
        total = anadir_silencio(destino, pausa)
        bloques.append(destino)

        if texto and total > 8.0:
            avisos.append(f"e{i:03d}: {total:.1f} s con voz. Recorta el texto o acepta el bloque largo a proposito.")

        guion.append({
            "panel": escena.get("panel", f"plano_{i:03d}"),
            "texto": texto,
            "duracion": round(total, 3),
            "pausa": 0,
            "audio": destino.name,
            "audio_hablado": round(hablado, 3),
            "nota": escena.get("nota", ""),
        })

    if cfg.silencio_final > 0:
        final = cfg.out / f"e{len(escenas) + 1:03d}_outro.wav"
        escribir_silencio(final, cfg.silencio_final)
        bloques.append(final)

    total = unir_wavs(bloques, cfg.out / "narracion.wav")
    lista = cfg.out / "lista.txt"
    lista.write_text("".join(f"file '{b.name}'\n" for b in bloques), encoding="utf-8")
    (cfg.out / "narracion_con_duraciones.json").write_text(
        json.dumps(guion, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    palabras = sum(len(e["texto"].split()) for e in guion)
    print(f"bloques: {len(guion)} | palabras: {palabras} | total: {total:.1f} s")
    print(f"voz:     {cfg.out / 'narracion.wav'}")
    print(f"guion:   {cfg.out / 'narracion_con_duraciones.json'}")
    print(f"concat:  {lista}")
    print("siguiente: python skills/webtoon-a-video-narrado/scripts/narracion_a_srt.py "
          f"--narracion \"{cfg.out / 'narracion_con_duraciones.json'}\" --out <carpeta>")
    for aviso in avisos:
        print(f"AVISO: {aviso}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
