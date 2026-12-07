"""Utilidades de audio con biblioteca estándar y, si existe, ffmpeg.

Regla de diseño: `wave` de la biblioteca estándar cubre leer, medir, unir y
escribir silencio en WAV. ffmpeg solo se necesita para formatos comprimidos
(mp3/ogg/m4a), para reescribir el formato de una muestra externa y para el
análisis/corrección de sonoridad. Si no hay ffmpeg, las rutas WAV siguen
funcionando: el motor degrada, no falla.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import wave
from array import array
from pathlib import Path

# ── descubrimiento de ffmpeg ────────────────────────────────────────────────

_FFMPEG: str | None = None
_FFMPEG_RESUELTO = False


def ffmpeg() -> str | None:
    """Devuelve la ruta de ffmpeg o None. Se resuelve una sola vez."""
    global _FFMPEG, _FFMPEG_RESUELTO
    if _FFMPEG_RESUELTO:
        return _FFMPEG
    _FFMPEG_RESUELTO = True
    candidatos: list[str] = []
    env = (os.environ.get("VOICE_FORGE_FFMPEG") or "").strip()
    if env:
        candidatos.append(env)
    propio = shutil.which("ffmpeg") or shutil.which("ffmpeg.exe")
    if propio:
        candidatos.append(propio)
    try:  # el paquete imageio-ffmpeg trae un binario estático
        import imageio_ffmpeg  # type: ignore

        candidatos.append(imageio_ffmpeg.get_ffmpeg_exe())
    except Exception:
        pass
    # junto al propio proyecto (carpeta bin/)
    local = Path(__file__).resolve().parent.parent / "bin"
    for nombre in ("ffmpeg.exe", "ffmpeg"):
        if (local / nombre).exists():
            candidatos.append(str(local / nombre))
    for c in candidatos:
        if c and Path(c).exists():
            _FFMPEG = str(c)
            return _FFMPEG
    _FFMPEG = None
    return None


def ejecutar(orden: list[str], timeout: int = 900) -> tuple[int, str]:
    proc = subprocess.run(orden, capture_output=True, timeout=timeout)
    salida = (proc.stderr or proc.stdout or b"").decode("utf-8", "replace")
    return proc.returncode, salida


# ── medidas y operaciones WAV (biblioteca estándar) ─────────────────────────

def duracion(ruta: Path) -> float:
    ruta = Path(ruta)
    if ruta.suffix.lower() == ".wav":
        with wave.open(str(ruta), "rb") as w:
            return w.getnframes() / float(w.getframerate())
    ff = ffmpeg()
    if ff:
        code, salida = ejecutar([ff, "-i", str(ruta)], timeout=60)
        for linea in salida.splitlines():
            if "Duration:" in linea:
                trozo = linea.split("Duration:")[1].split(",")[0].strip()
                h, m, s = trozo.split(":")
                return int(h) * 3600 + int(m) * 60 + float(s)
    raise RuntimeError(f"No se puede medir la duración de {ruta} (sin ffmpeg y no es WAV)")


def es_wav(ruta: Path) -> bool:
    return Path(ruta).suffix.lower() == ".wav"


def datos_wav(ruta: Path) -> tuple[wave._wave_params, bytes]:  # type: ignore[attr-defined]
    with wave.open(str(ruta), "rb") as w:
        return w.getparams(), w.readframes(w.getnframes())


def silencio(segundos: float, destino: Path, hz: int = 24000) -> Path:
    """Escribe un WAV mono de 16 bits con silencio de la duración pedida."""
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    muestras = array("h", bytes(2 * int(hz * max(0.0, segundos))))
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(hz)
        w.writeframes(muestras.tobytes())
    return destino


def anadir_silencio(ruta: Path, segundos: float, destino: Path | None = None) -> float:
    """Añade silencio al final del WAV y devuelve la duración TOTAL resultante.

    Devolver el total (voz + silencio) es el contrato que espera el montaje: la
    suma de las duraciones del guion tiene que cuadrar con la duración del audio
    final, o los subtítulos se desincronizan. La parte hablada se mide aparte.
    """
    ruta = Path(ruta)
    destino = Path(destino) if destino else ruta
    with wave.open(str(ruta), "rb") as w:
        params = w.getparams()
        cuadros = w.readframes(w.getnframes())
        hablado = w.getnframes() / float(w.getframerate())
    relleno = array("h", bytes(params.sampwidth * params.nchannels * int(params.framerate * segundos)))
    with wave.open(str(destino), "wb") as w:
        w.setparams(params)
        w.writeframes(cuadros)
        w.writeframes(relleno.tobytes())
    return hablado + segundos


def reencuadrar_wav(ruta: Path, hz: int = 24000, canales: int = 1, muestras: int = 2) -> Path:
    """Reescribe un WAV al formato pedido usando solo la biblioteca estándar.

    Convierte canales (promediando) y remuestrea por interpolación lineal; es
    suficiente para preparar una referencia de voz, donde no se busca calidad
    de masterización sino formato correcto y sin recortes.
    """
    ruta = Path(ruta)
    with wave.open(str(ruta), "rb") as w:
        ch, sw, fr, n = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
        crudo = w.readframes(n)
    if sw != 2:
        raise RuntimeError(f"{ruta.name}: solo se soportan WAV de 16 bits (tiene {sw * 8})")
    orig = array("h")
    orig.frombytes(crudo)
    if ch > 1:  # mezcla a mono
        mono = array("h")
        for i in range(0, len(orig) - ch + 1, ch):
            suma = 0
            for c in range(ch):
                suma += orig[i + c]
            mono.append(int(suma / ch))
        orig = mono
    if fr != hz and len(orig) > 1:  # remuestreo lineal
        salida = array("h")
        factor = fr / float(hz)
        total = int(len(orig) / factor)
        for i in range(total):
            pos = i * factor
            i0 = int(pos)
            i1 = min(i0 + 1, len(orig) - 1)
            frac = pos - i0
            salida.append(int(orig[i0] * (1 - frac) + orig[i1] * frac))
        orig = salida
    if muestras != 2:
        raise RuntimeError("solo se soportan muestras de 16 bits")
    destino = ruta.with_name(ruta.stem + f".{hz}.mono.wav")
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(hz)
        w.writeframes(orig.tobytes())
    return destino


def pico_dbfs(ruta: Path) -> float:
    import math

    with wave.open(str(ruta), "rb") as w:
        if w.getsampwidth() != 2:
            return 0.0
        datos = array("h")
        datos.frombytes(w.readframes(w.getnframes()))
    if not datos:
        return -120.0
    pico = max(abs(min(datos)), abs(max(datos))) or 1
    return 20 * math.log10(pico / 32768.0)


def unir_wavs(rutas: list[Path], destino: Path, hz: int = 24000) -> float:
    """Une WAVs mono de 16 bits. Fuerza el mismo formato para que nunca falle."""
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    total = 0.0
    with wave.open(str(destino), "wb") as salida:
        salida.setnchannels(1)
        salida.setsampwidth(2)
        salida.setframerate(hz)
        for ruta in rutas:
            with wave.open(str(ruta), "rb") as w:
                if (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (1, 2, hz):
                    normalizado = reencuadrar_wav(Path(ruta), hz=hz)
                    with wave.open(str(normalizado), "rb") as w2:
                        total += w2.getnframes() / float(hz)
                        salida.writeframes(w2.readframes(w2.getnframes()))
                    continue
                total += w.getnframes() / float(hz)
                salida.writeframes(w.readframes(w.getnframes()))
    return total


def concat_lista(rutas: list[Path], destino: Path) -> Path:
    """Escribe la lista de concatenación de ffmpeg (rutas relativas al archivo)."""
    destino = Path(destino)
    lineas = []
    for r in rutas:
        nombre = Path(r).name.replace("'", "'\\''")
        lineas.append(f"file '{nombre}'\n")
    destino.write_text("".join(lineas), encoding="utf-8")
    return destino


# ── ffmpeg: conversión y sonoridad ──────────────────────────────────────────

def a_formato(origen: Path, destino: Path, formato: str = "wav") -> Path:
    """Convierte a wav/mp3/ogg/m4a con ffmpeg.

    Ojo: pedir WAV no significa «copiar». Un MP3 renombrado a .wav no es un WAV
    (no empieza por RIFF) y `wave` lo rechaza; si el origen no es WAV, hay que
    decodificarlo de verdad.
    """
    origen, destino = Path(origen), Path(destino)
    formato = (formato or "wav").lower().lstrip(".")
    if formato == "wav" and es_wav(origen):
        if origen != destino:
            shutil.copyfile(origen, destino)
        return destino
    ff = ffmpeg()
    if not ff:
        raise RuntimeError(
            "Para convertir a " + formato + " hace falta ffmpeg. Instálalo "
            "(pip install imageio-ffmpeg) o usa muestras y salidas en WAV."
        )
    orden = [ff, "-y", "-i", str(origen)]
    if formato == "wav":
        orden += ["-ac", "1", "-ar", "24000", "-c:a", "pcm_s16le"]
    elif formato == "mp3":
        orden += ["-codec:a", "libmp3lame", "-b:a", "192k"]
    elif formato == "ogg":
        orden += ["-codec:a", "libvorbis", "-q:a", "5"]
    elif formato == "m4a":
        orden += ["-codec:a", "aac", "-b:a", "192k"]
    else:
        raise ValueError(f"Formato no soportado: {formato}")
    orden.append(str(destino))
    code, salida = ejecutar(orden)
    if code != 0 or not destino.exists():
        raise RuntimeError(f"ffmpeg falló al convertir a {formato}: {salida[-400:]}")
    return destino


def normalizar(origen: Path, destino: Path, lufs: float = -16.0, pico: float = -1.0) -> Path:
    """Normaliza sonoridad con loudnorm. Sin ffmpeg devuelve el original."""
    ff = ffmpeg()
    if not ff:
        return origen
    orden = [
        ff, "-y", "-i", str(origen),
        "-af", f"loudnorm=I={lufs}:TP={pico}:LRA=11",
        "-ar", "24000", "-ac", "1", str(destino),
    ]
    code, salida = ejecutar(orden)
    if code != 0 or not Path(destino).exists():
        return origen
    return Path(destino)


def recortar_extremos(origen: Path, destino: Path, inicio: float = 0.05, fin: float = 0.05) -> Path:
    """Recorta silencio de los extremos (y chasquidos) con ffmpeg."""
    ff = ffmpeg()
    if not ff:
        return origen
    orden = [
        ff, "-y", "-i", str(origen),
        "-af", f"silenceremove=start_periods=1:start_silence={inicio}:start_threshold=-45dB:"
               f"stop_periods=1:stop_silence={fin}:stop_threshold=-45dB",
        str(destino),
    ]
    code, _ = ejecutar(orden)
    return Path(destino) if code == 0 and Path(destino).exists() else origen


def diagnostico() -> dict:
    ff = ffmpeg()
    return {
        "python": sys.version.split()[0],
        "ffmpeg": ff or "",
        "ffmpeg_ok": bool(ff),
    }
