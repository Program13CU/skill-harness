"""Motor elevenlabs: clonación instantánea por API (la naturalidad más alta).

Sube 1-3 minutos de voz y devuelve un `voice_id` que se puede reutilizar. Es el
motor con mejor naturalidad de todos los probados en este proyecto, y el único
que clona sin instalar nada; a cambio, cuesta dinero por carácter, exige clave y
el guion sale del equipo.

Sin clave configurada el motor queda inactivo y no molesta a los demás.
"""
from __future__ import annotations

import json
import mimetypes
import os
import urllib.error
import urllib.request
import uuid
from pathlib import Path

from .. import audio, config
from .base import Motor

BASE = "https://api.elevenlabs.io/v1"
MODELOS = ["eleven_multilingual_v2", "eleven_turbo_v2_5", "eleven_flash_v2_5"]
VOCES_PUBLICAS = [
    ("21m00Tcm4TlvDq8ikWAM", "Rachel (narración, inglés)"),
    ("EXAVITQu4vr4xnSDxMaL", "Sarah (suave, inglés)"),
    ("ErXwobaYiN019PkySvjV", "Antoni (cálido, inglés)"),
]


def _clave() -> str:
    return (os.environ.get("ELEVENLABS_API_KEY") or os.environ.get("XI_API_KEY") or "").strip()


def _peticion(ruta: str, *, metodo: str = "GET", datos: bytes | None = None,
              tipo: str = "application/json", aceptar: str = "application/json",
              timeout: int = 300) -> bytes:
    clave = _clave()
    if not clave:
        raise RuntimeError(
            "Falta la clave de ElevenLabs. Define la variable de entorno "
            "ELEVENLABS_API_KEY (o XI_API_KEY) y reinicia el servidor MCP."
        )
    req = urllib.request.Request(
        f"{BASE}{ruta}", data=datos, method=metodo,
        headers={"xi-api-key": clave, "Content-Type": tipo, "Accept": aceptar},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as exc:
        detalle = exc.read().decode("utf-8", "replace")[:400]
        raise RuntimeError(f"ElevenLabs respondió {exc.code}: {detalle}") from exc


def _multipart(campos: dict[str, str], archivos: list[tuple[str, Path]]) -> tuple[bytes, str]:
    frontera = f"----voiceforge{uuid.uuid4().hex}"
    trozos: list[bytes] = []
    for nombre, valor in campos.items():
        trozos.append(
            f"--{frontera}\r\nContent-Disposition: form-data; name=\"{nombre}\"\r\n\r\n{valor}\r\n".encode()
        )
    for i, (campo, ruta) in enumerate(archivos):
        tipo = mimetypes.guess_type(ruta.name)[0] or "audio/wav"
        trozos.append(
            (
                f"--{frontera}\r\nContent-Disposition: form-data; name=\"{campo}\"; "
                f"filename=\"{ruta.name}\"\r\nContent-Type: {tipo}\r\n\r\n"
            ).encode()
            + Path(ruta).read_bytes()
            + b"\r\n"
        )
    trozos.append(f"--{frontera}--\r\n".encode())
    return b"".join(trozos), f"multipart/form-data; boundary={frontera}"


class MotorElevenLabs(Motor):
    id = "elevenlabs"
    nombre = "ElevenLabs (clonación por API)"
    clona = True
    nube = True
    naturalidad = 5
    licencia = "Servicio comercial (plan de pago para clonar tu voz)"
    nota = ("La voz más natural y la clonación más rápida. Requiere clave y plan de "
            "pago; el texto y la muestra de voz salen del equipo.")

    def disponible(self) -> tuple[bool, str]:
        if not _clave():
            return False, "sin clave: define ELEVENLABS_API_KEY para activarlo"
        return True, "clave configurada"

    def voces(self) -> list[dict]:
        if not _clave():
            return [{"voz": vid, "nombre": nombre, "tipo": "integrada"} for vid, nombre in VOCES_PUBLICAS]
        try:
            crudo = _peticion("/voices", timeout=60)
            datos = json.loads(crudo)
            salida = [
                {"voz": v["voice_id"], "nombre": v.get("name", ""), "tipo": v.get("category", "")}
                for v in datos.get("voices", [])
            ]
            if salida:
                return salida
        except Exception:
            pass
        return [{"voz": vid, "nombre": nombre, "tipo": "integrada"} for vid, nombre in VOCES_PUBLICAS]

    def sintetizar(
        self,
        texto: str,
        destino: Path,
        *,
        voz: str | None = None,
        perfil: dict | None = None,
        velocidad: float = 1.0,
        idioma: str = "es",
        opciones: dict | None = None,
    ) -> dict:
        opciones = opciones or {}
        voice_id = (
            (perfil or {}).get("motor_ref", {}).get("voice_id")
            or voz
            or opciones.get("voice_id")
            or VOCES_PUBLICAS[0][0]
        )
        modelo = opciones.get("modelo", MODELOS[0])
        ajustes = {
            "stability": float(opciones.get("stability", 0.45)),
            "similarity_boost": float(opciones.get("similarity", 0.85)),
            "style": float(opciones.get("style", 0.25)),
            "use_speaker_boost": bool(opciones.get("speaker_boost", True)),
        }
        if velocidad > 1.02:
            ajustes["speed"] = round(min(1.2, velocidad), 2)
        elif velocidad < 0.98:
            ajustes["speed"] = round(max(0.7, velocidad), 2)
        cuerpo = {"text": texto, "model_id": modelo, "voice_settings": ajustes}
        crudo = _peticion(
            f"/text-to-speech/{voice_id}", metodo="POST",
            datos=json.dumps(cuerpo).encode("utf-8"), aceptar="audio/mpeg",
        )
        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        mp3 = destino.with_suffix(".eleven.mp3")
        mp3.write_bytes(crudo)
        if destino.suffix.lower() == ".wav":
            audio.a_formato(mp3, destino, "wav")
            preparado = audio.reencuadrar_wav(destino, hz=24000, canales=1)
            mp3.unlink(missing_ok=True)
            if preparado != destino:
                preparado.replace(destino)
        else:
            mp3.replace(destino)
        return {"ruta": str(destino), "motor": self.id, "voz": voice_id, "modelo": modelo}

    def clonar(self, nombre: str, muestras: list[str], **kw) -> dict:
        from .. import profiles

        archivos = [(f"files[{i}]", Path(m)) for i, m in enumerate(muestras)]
        for _, ruta in archivos:
            if not Path(ruta).exists():
                raise FileNotFoundError(f"No existe la muestra: {ruta}")
        campos = {
            "name": nombre,
            "description": kw.get("descripcion", "") or "Perfil creado desde voice-forge",
            "remove_background_noise": "true" if kw.get("limpiar_ruido", True) else "false",
        }
        cuerpo, tipo = _multipart(campos, archivos)
        crudo = _peticion("/voices/add", metodo="POST", datos=cuerpo, tipo=tipo, timeout=600)
        datos = json.loads(crudo)
        voice_id = datos.get("voice_id")
        perfil = profiles.crear(
            nombre, muestras, motor=self.id, idioma=kw.get("idioma", "es"),
            descripcion=kw.get("descripcion", ""), motor_ref={"voice_id": voice_id},
        )
        return {"perfil": perfil, "voice_id": voice_id}

    def instalar(self) -> dict:
        return {
            "motor": self.id,
            "pasos": ["Crear cuenta en elevenlabs.io y copiar la clave de API",
                      "Definir ELEVENLABS_API_KEY en el entorno del servidor MCP"],
            "nota": "La clonación instantánea (Instant Voice Cloning) requiere plan de pago.",
        }
