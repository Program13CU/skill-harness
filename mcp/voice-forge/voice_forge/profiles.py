"""Perfiles de voz: la muestra (o muestras) de audio con las que se clona una
voz, más los metadatos que hacen falta para reproducirla igual dentro de un mes.

Un perfil es una carpeta autocontenida:

    voices/<id>/
      perfil.json      metadatos (nombre, motor, idioma, muestras, notas)
      muestras/        los archivos originales, sin tocar
      ref.wav          referencia preparada: mono, 24 kHz, 16 bits
"""
from __future__ import annotations

import datetime as _dt
import json
import re
import shutil
import unicodedata
from pathlib import Path

from . import audio, config

ID_RE = re.compile(r"^[a-z0-9][a-z0-9\-_.]{1,63}$")


def slug(nombre: str) -> str:
    base = unicodedata.normalize("NFKD", nombre or "").encode("ascii", "ignore").decode("ascii")
    base = re.sub(r"[^A-Za-z0-9]+", "-", base).strip("-").lower()
    return (base or "voz")[:48]


def _ahora() -> str:
    return _dt.datetime.now().replace(microsecond=0).isoformat()


def ruta(perfil_id: str) -> Path:
    if not ID_RE.match(perfil_id or ""):
        raise ValueError(f"identificador de perfil no válido: {perfil_id!r}")
    return config.voices_dir() / perfil_id


def cargar(perfil_id: str) -> dict | None:
    f = ruta(perfil_id) / "perfil.json"
    if not f.exists():
        return None
    datos = json.loads(f.read_text(encoding="utf-8"))
    datos["_carpeta"] = str(f.parent)
    datos["_ref"] = str(f.parent / datos.get("ref", "ref.wav"))
    return datos


def listar() -> list[dict]:
    salida = []
    for carpeta in sorted(config.voices_dir().iterdir()):
        if not carpeta.is_dir():
            continue
        datos = cargar(carpeta.name)
        if datos:
            datos["segundos_referencia"] = (
                round(audio.duracion(Path(datos["_ref"])), 2)
                if Path(datos["_ref"]).exists()
                else None
            )
            salida.append(datos)
    return salida


def _preparar_referencia(carpeta: Path, muestras: list[Path]) -> tuple[Path, list[dict]]:
    """Convierte cada muestra a mono 24 kHz y las une en ref.wav."""
    partes: list[Path] = []
    detalle: list[dict] = []
    destino_muestras = carpeta / "muestras"
    destino_muestras.mkdir(parents=True, exist_ok=True)
    for i, origen in enumerate(muestras, start=1):
        origen = Path(origen)
        if not origen.exists():
            raise FileNotFoundError(f"No existe la muestra: {origen}")
        copia = destino_muestras / f"{i:02d}_{origen.name}"
        shutil.copyfile(origen, copia)
        try:
            preparada = audio.reencuadrar_wav(copia, hz=24000, canales=1)
        except Exception as exc:  # WAV no soportado (comprimido o no PCM)
            ff = audio.ffmpeg()
            if not ff:
                raise RuntimeError(
                    f"{origen.name}: {exc}. Para usar muestras mp3/m4a hace falta ffmpeg "
                    "(pip install imageio-ffmpeg) o exportar la muestra en WAV."
                ) from exc
            preparada = copia.with_suffix(".conv.wav")
            audio.a_formato(copia, preparada, "wav")
            preparada = audio.reencuadrar_wav(preparada, hz=24000, canales=1)
        dur = audio.duracion(preparada)
        detalle.append({"archivo": origen.name, "segundos": round(dur, 2)})
        if dur >= 1.0:
            partes.append(preparada)
        else:
            detalle[-1]["aviso"] = "menos de 1 s: descartada de la referencia"
    if not partes:
        raise RuntimeError("Ninguna muestra sirve: se necesita al menos 1 s de voz continua.")
    ref = carpeta / "ref.wav"
    audio.unir_wavs(partes, ref, hz=24000)
    return ref, detalle


def crear(
    nombre: str,
    muestras: list[str],
    *,
    motor: str = "xtts",
    idioma: str = "es",
    descripcion: str = "",
    perfil_id: str | None = None,
    motor_ref: dict | None = None,
) -> dict:
    """Crea (o reemplaza) un perfil de voz clonada a partir de muestras reales."""
    pid = perfil_id or slug(nombre)
    carpeta = ruta(pid)
    if carpeta.exists():
        shutil.rmtree(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    ref, detalle = _preparar_referencia(carpeta, [Path(m) for m in muestras])
    total = audio.duracion(ref)
    avisos = []
    if total < 5:
        avisos.append(
            f"La referencia dura {total:.1f} s. Para clonar con calidad hacen falta 6-30 s de voz "
            "limpia; con menos, el timbre sale inestable."
        )
    if total > 120:
        avisos.append(
            f"La referencia dura {total:.0f} s. Más de 60 s no mejora el clon y ralentiza cada síntesis."
        )
    perfil = {
        "id": pid,
        "nombre": nombre or pid,
        "motor": motor,
        "idioma": idioma,
        "descripcion": descripcion,
        "creado": _ahora(),
        "ref": ref.name,
        "muestras": detalle,
        "segundos_referencia": round(total, 2),
        "motor_ref": motor_ref or {},
        "avisos": avisos,
    }
    (carpeta / "perfil.json").write_text(
        json.dumps(perfil, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    perfil["_carpeta"] = str(carpeta)
    perfil["_ref"] = str(ref)
    return perfil


def actualizar(perfil_id: str, cambios: dict) -> dict:
    datos = cargar(perfil_id)
    if not datos:
        raise FileNotFoundError(f"No existe el perfil {perfil_id}")
    datos.pop("_carpeta", None)
    datos["_ref"] = None  # no se persiste
    datos.pop("_ref", None)
    datos.update(cambios)
    (ruta(perfil_id) / "perfil.json").write_text(
        json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return cargar(perfil_id) or {}


def borrar(perfil_id: str) -> bool:
    carpeta = ruta(perfil_id)
    if not carpeta.exists():
        return False
    shutil.rmtree(carpeta)
    return True
