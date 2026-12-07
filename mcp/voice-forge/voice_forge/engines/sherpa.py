"""Motor sherpa: modelos VITS/Piper en ONNX con sherpa-onnx.

Motor local rápido y ligero (decenas de MB por voz, sin torch), pensado para
narrar textos largos en CPU. No clona la voz: usa los modelos entrenados que
haya en la carpeta de modelos. Es el mismo motor que usa la skill
`voz-narrada-local`, así que ambos comparten las voces descargadas.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from .. import audio, config
from .base import Motor, hay_modulo


class MotorSherpa(Motor):
    id = "sherpa"
    nombre = "sherpa-onnx (VITS/Piper local)"
    clona = False
    nube = False
    naturalidad = 3
    licencia = "Apache-2.0 (motor); cada modelo, la suya"
    nota = ("Rápido en CPU y offline, con modelos de 20-80 MB. No clona tu voz: "
            "suena a locutor, no a ti.")

    def _raiz_modelos(self) -> Path:
        propio = (os.environ.get("VOICE_FORGE_SHERPA_MODEL") or "").strip()
        if propio:
            return Path(propio)
        raiz = config.models_dir() / "sherpa"
        raiz.mkdir(parents=True, exist_ok=True)
        return raiz

    def _modelos(self) -> list[Path]:
        raiz = self._raiz_modelos()
        if raiz.is_dir() and any(raiz.glob("*.onnx")):
            return [raiz]
        if not raiz.is_dir():
            return []
        return sorted(p for p in raiz.iterdir() if p.is_dir() and any(p.glob("*.onnx")))

    def disponible(self) -> tuple[bool, str]:
        if not hay_modulo("sherpa_onnx"):
            return False, "falta sherpa-onnx: python -m pip install sherpa-onnx"
        modelos = self._modelos()
        if not modelos:
            return False, (f"sin modelos: pon una voz (carpeta con .onnx y tokens.txt) en "
                           f"{self._raiz_modelos()}")
        # Las voces Piper necesitan un fonemizador (espeak-ng) que las ruedas de
        # Windows no traen: sin `lexicon.txt` la síntesis devuelve 0 muestras.
        # Es más honesto decirlo aquí que fallar a mitad de una tanda.
        utilizables = [m for m in modelos if (m / "lexicon.txt").exists()]
        if sys.platform == "win32" and not utilizables:
            return False, ("las voces instaladas son Piper y necesitan espeak-ng, que la rueda de "
                           "Windows no incluye: usa el motor `piper` con los mismos modelos")
        modelos = utilizables or modelos
        return True, f"{len(modelos)} voces en {self._raiz_modelos()}"

    def voces(self) -> list[dict]:
        modelos = self._modelos()
        if sys.platform == "win32":
            modelos = [m for m in modelos if (m / "lexicon.txt").exists()]
        return [{"voz": str(p), "nombre": p.name, "tipo": "modelo local"} for p in modelos]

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
                f"No hay modelo de voz. Descarga una voz VITS/Piper en {self._raiz_modelos()} "
                "(por ejemplo vits-piper-es_ES-* de Hugging Face) o indica otra con `voz`."
            )
        import sherpa_onnx

        onnx = sorted(carpeta.glob("*.onnx"))[0]
        tokens = carpeta / "tokens.txt"
        if not tokens.exists():
            raise RuntimeError(f"Falta tokens.txt en {carpeta}")
        lexicon, datos = carpeta / "lexicon.txt", carpeta / "espeak-ng-data"
        tts = sherpa_onnx.OfflineTts(
            sherpa_onnx.OfflineTtsConfig(
                model=sherpa_onnx.OfflineTtsModelConfig(
                    vits=sherpa_onnx.OfflineTtsVitsModelConfig(
                        model=str(onnx), tokens=str(tokens),
                        lexicon=str(lexicon) if lexicon.exists() else "",
                        data_dir=str(datos) if datos.is_dir() else "",
                    ),
                    num_threads=max(1, int(opciones.get("hilos", min(4, os.cpu_count() or 2)))),
                    provider="cpu",
                ),
                rule_fsts=",".join(str(f) for f in sorted(carpeta.glob("*.fst"))),
                max_num_sentences=1,
            )
        )
        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        trozos = self.trocear(texto, 400)
        partes: list[Path] = []
        for i, trozo in enumerate(trozos, start=1):
            parte = destino.with_name(f"{destino.stem}.parte{i:02d}.wav") if len(trozos) > 1 else destino
            sonido = tts.generate(trozo, sid=int(opciones.get("sid", 0)), speed=float(velocidad))
            if not sonido.samples:
                raise RuntimeError(
                    "sherpa-onnx no pudo convertir el texto en fonemas. En Windows, las ruedas "
                    "oficiales se compilan sin espeak-ng, así que no pueden usar voces Piper "
                    "(las que traen `espeak-ng-data`). Usa el motor `piper`, `edge` o `sapi`: "
                    "`voice_setup(motor=\"piper\", instalar=true)`."
                )
            sherpa_onnx.write_wave(str(parte), sonido.samples, sonido.sample_rate)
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
            "pasos": ["python -m pip install sherpa-onnx",
                      f"Descargar una voz VITS/Piper (carpeta con .onnx + tokens.txt) en {self._raiz_modelos()}"],
            "tamano_aproximado": "~20-80 MB por voz",
            "nota": "No clona la voz; es el motor rápido para narrar mucho texto.",
        }
