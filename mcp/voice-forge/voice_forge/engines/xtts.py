"""Motor xtts: XTTS v2 (coqui-tts), clonación de voz local y multilingüe.

Es la vía para **clonar tu voz sin subirla a ningún sitio**: se le da un WAV de
referencia de 6-30 s y sintetiza con ese timbre en 17 idiomas (español incluido).

Coste real en este tipo de equipo (CPU sin CUDA): el modelo pesa ~1,8 GB, tarda
en cargar la primera vez y genera a un ritmo de 2-6 veces el tiempo real, es
decir, una frase de 8 s puede tardar entre 20 y 50 s. Para un cómic de 10
viñetas es perfectamente asumible; para un audiolibro entero, no.
"""
from __future__ import annotations

import os
import shutil
from pathlib import Path

from .. import audio, config
from .base import Motor, hay_modulo

IDIOMAS = {
    "es": "español", "en": "inglés", "fr": "francés", "de": "alemán", "it": "italiano",
    "pt": "portugués", "pl": "polaco", "tr": "turco", "ru": "ruso", "nl": "neerlandés",
    "cs": "checo", "ar": "árabe", "zh-cn": "chino", "ja": "japonés", "hu": "húngaro",
    "ko": "coreano", "hi": "hindi",
}


class MotorXTTS(Motor):
    id = "xtts"
    nombre = "XTTS v2 (clonación local)"
    clona = True
    nube = False
    naturalidad = 4
    licencia = "Coqui Public Model License (uso no comercial en el modelo XTTS v2)"
    nota = ("Clona tu voz sin salir del equipo. Necesita ~2,5 GB de instalación "
            "(torch + modelo) y en CPU tarda varias veces el tiempo real.")

    _modelo = None

    def disponible(self) -> tuple[bool, str]:
        if not hay_modulo("torch"):
            return False, "falta torch: python -m pip install torch --index-url https://download.pytorch.org/whl/cpu"
        if not hay_modulo("TTS"):
            return False, "falta coqui-tts: python -m pip install coqui-tts"
        return True, "listo (CPU; la primera síntesis descarga el modelo)"

    def voces(self) -> list[dict]:
        return [
            {"voz": idioma, "nombre": nombre, "tipo": "idioma (requiere perfil clonado)"}
            for idioma, nombre in IDIOMAS.items()
        ]

    def _cargar(self):
        if MotorXTTS._modelo is not None:
            return MotorXTTS._modelo
        os.environ.setdefault("COQUI_TOS_AGREED", "1")
        os.environ.setdefault("TTS_HOME", str(config.models_dir()))
        try:
            import torch

            hilos = max(1, (os.cpu_count() or 4))
            torch.set_num_threads(hilos)
        except Exception:
            pass
        from TTS.api import TTS  # type: ignore

        MotorXTTS._modelo = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cpu")
        return MotorXTTS._modelo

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
        if not perfil:
            raise RuntimeError(
                "XTTS necesita un perfil de voz clonada. Crea uno con la herramienta "
                "voice_clone a partir de 6-30 s de tu voz."
            )
        referencia = Path(perfil.get("_ref") or "")
        if not referencia.exists():
            raise RuntimeError(f"La referencia del perfil no existe: {referencia}")
        idioma = (perfil.get("idioma") or idioma or "es").lower()
        if idioma not in IDIOMAS:
            idioma = "es"
        modelo = self._cargar()
        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)

        trozos = self.trocear(texto, int(opciones.get("max_caracteres", 240)))
        if not trozos:
            raise ValueError("El texto está vacío.")
        partes: list[Path] = []
        for i, trozo in enumerate(trozos, start=1):
            parte = destino.with_name(f"{destino.stem}.parte{i:02d}.wav")
            argumentos = dict(
                text=trozo, speaker_wav=str(referencia), language=idioma,
                file_path=str(parte), speed=float(velocidad),
            )
            try:
                modelo.tts_to_file(**argumentos)
            except TypeError:  # versiones antiguas sin algunos parámetros
                argumentos.pop("speed", None)
                modelo.tts_to_file(**argumentos)
            partes.append(parte)
        if len(partes) == 1:
            shutil.move(str(partes[0]), str(destino))
        else:
            audio.unir_wavs(partes, destino, hz=24000)
            for p in partes:
                try:
                    Path(p).unlink()
                except OSError:
                    pass
        return {"ruta": str(destino), "motor": self.id, "voz": f"perfil:{perfil.get('id')}",
                "idioma": idioma}

    def clonar(self, nombre: str, muestras: list[str], **kw) -> dict:
        from .. import profiles

        return profiles.crear(nombre, muestras, motor=self.id, **kw)

    def instalar(self) -> dict:
        """Comando exacto de instalación (no lo ejecuta el motor)."""
        return {
            "motor": self.id,
            "pasos": [
                "python -m pip install torch --index-url https://download.pytorch.org/whl/cpu",
                "python -m pip install coqui-tts soundfile",
            ],
            "tamano_aproximado": "~2,5 GB (torch CPU + modelo XTTS v2)",
            "nota": "En CPU funciona; con GPU NVIDIA sería 10-20 veces más rápido.",
        }
