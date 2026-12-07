"""Motor piper: voces VITS/Piper en ONNX con el paquete `piper-tts`.

Es la forma que **sí funciona en Windows** para narrar sin red: las ruedas de
sherpa-onnx se compilan sin espeak-ng y no pueden fonemizar las voces Piper,
mientras que `piper-tts` trae su propio fonemizador. Usa los mismos modelos
(`.onnx` + `.onnx.json`), así que una voz descargada sirve para los dos.

No clona la voz: usa modelos entrenados. Para clonar, xtts o elevenlabs.
"""
from __future__ import annotations

import os
import wave
from pathlib import Path

from .. import audio, config
from .base import Motor, hay_modulo


def _modulo_piper():
    """El paquete se renombro a `piper_tts`; se aceptan los dos nombres."""
    try:
        import piper_tts  # type: ignore

        return piper_tts
    except ImportError:
        import piper  # type: ignore

        return piper


class MotorPiper(Motor):
    id = "piper"
    nombre = "Piper (voces ONNX locales)"
    clona = False
    nube = False
    naturalidad = 3
    licencia = "MIT (piper); cada voz, la suya (Piper suele ser libre)"
    nota = ("Offline y rápido en CPU, con voces de 20-80 MB. No clona tu voz. "
            "El motor local más fiable en Windows.")

    def _raices(self) -> list[Path]:
        raices = []
        propio = (os.environ.get("VOICE_FORGE_PIPER_MODEL") or "").strip()
        if propio:
            raices.append(Path(propio))
        raices += [config.models_dir() / "piper", config.models_dir() / "sherpa"]
        return raices

    def _modelos(self) -> list[Path]:
        vistos: list[Path] = []
        for raiz in self._raices():
            if not raiz.is_dir():
                continue
            if any(raiz.glob("*.onnx")):
                vistos.append(raiz)
                continue
            for sub in sorted(p for p in raiz.iterdir() if p.is_dir()):
                if any(sub.glob("*.onnx")):
                    vistos.append(sub)
        return vistos

    def disponible(self) -> tuple[bool, str]:
        if not (hay_modulo("piper") or hay_modulo("piper_tts")):
            return False, "falta piper-tts: python -m pip install piper-tts"
        modelos = self._modelos()
        if not modelos:
            return False, (f"sin voces: descarga una con scripts/descargar_voz.py "
                           f"(se instalan en {config.models_dir() / 'sherpa'})")
        return True, f"{len(modelos)} voces locales"

    def voces(self) -> list[dict]:
        return [{"voz": str(p), "nombre": p.name, "tipo": "modelo local"} for p in self._modelos()]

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
        modelos = self._modelos()
        carpeta = Path(voz) if voz else (modelos[0] if modelos else None)
        if not carpeta or not carpeta.exists():
            raise RuntimeError(
                "No hay voces locales. Descarga una con `python scripts/descargar_voz.py "
                "--listar` (por ejemplo es_MX-claude-high)."
            )
        piper_mod = _modulo_piper()
        PiperVoice = piper_mod.PiperVoice

        onnx = sorted(carpeta.glob("*.onnx"))[0]
        configuracion = onnx.with_suffix(".onnx.json")
        if not configuracion.exists():
            candidatas = sorted(carpeta.glob("*.onnx.json"))
            configuracion = candidatas[0] if candidatas else None
        if not configuracion:
            raise RuntimeError(f"Falta el .onnx.json de configuración en {carpeta}")

        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        modelo = PiperVoice.load(str(onnx), config_path=str(configuracion))
        trozos = self.trocear(texto, 400) or [texto]
        partes: list[Path] = []

        def _sintetizar(trozo: str, ruta: Path) -> None:
            with wave.open(str(ruta), "wb") as w:
                try:  # piper-tts >= 1.3
                    cfg = piper_mod.SynthesisConfig(length_scale=1.0 / max(0.5, velocidad))
                    modelo.synthesize_wav(trozo, w, syn_config=cfg)
                except (AttributeError, TypeError):  # piper-tts 1.2
                    modelo.synthesize(trozo, w, length_scale=1.0 / max(0.5, velocidad))

        for i, trozo in enumerate(trozos, start=1):
            parte = destino.with_name(f"{destino.stem}.parte{i:02d}.wav") if len(trozos) > 1 else destino
            _sintetizar(trozo, parte)
            if not parte.exists() or parte.stat().st_size < 1024:
                raise RuntimeError(
                    f"Piper no generó audio con {onnx.name}: revisa que el .onnx.json "
                    "corresponda al modelo."
                )
            partes.append(parte)

        if len(partes) > 1:
            audio.unir_wavs(partes, destino, hz=24000)
            for p in partes:
                Path(p).unlink(missing_ok=True)
        else:
            preparado = audio.reencuadrar_wav(destino, hz=24000, canales=1)
            if preparado != destino:
                preparado.replace(destino)
        return {"ruta": str(destino), "motor": self.id, "voz": carpeta.name}

    def instalar(self) -> dict:
        return {
            "motor": self.id,
            "pasos": ["python -m pip install piper-tts",
                      "python scripts/descargar_voz.py --listar   (y descargar una voz)"],
            "tamano_aproximado": "~60-80 MB por voz",
            "nota": "Offline y sin GPU. No clona la voz; para eso, xtts o elevenlabs.",
        }