"""Motor edge: voces neuronales de Microsoft Edge (gratis, sin clave de API).

Es el mejor equilibrio para narración: voces neuronales de calidad alta, en
español de España, México, Argentina, Colombia, Chile, Perú, Venezuela y Estados
Unidos, sin coste y sin registro. Contrapartida: necesita internet y **no clona
la voz**; para clonar hay que ir a XTTS (local) o ElevenLabs (nube).
"""
from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path

from .. import audio, config
from .base import Motor, hay_modulo

VOCES_ES = [
    "es-ES-ElviraNeural", "es-ES-AlvaroNeural", "es-ES-IsidoraNeural", "es-ES-XimenaNeural",
    "es-MX-DaliaNeural", "es-MX-JorgeNeural", "es-MX-CandelaNeural", "es-MX-CarlotaNeural",
    "es-AR-ElenaNeural", "es-AR-TomasNeural",
    "es-CO-SalomeNeural", "es-CO-GonzaloNeural",
    "es-CL-CatalinaNeural", "es-CL-LorenzoNeural",
    "es-PE-CamilaNeural", "es-PE-AlexNeural",
    "es-VE-PaolaNeural", "es-VE-SebastianNeural",
    "es-US-PalomaNeural", "es-US-AlonsoNeural",
    "es-NI-FedericoNeural", "es-NI-YolandaNeural",
    "es-BO-SofiaNeural", "es-BO-MarceloNeural",
    "es-CR-MariaNeural", "es-CR-JuanNeural",
    "es-CU-BelkysNeural", "es-CU-ManuelNeural",
    "es-DO-RamonaNeural", "es-DO-EmilioNeural",
    "es-EC-AndreaNeural", "es-EC-LuisNeural",
    "es-GQ-TeresaNeural", "es-GT-MartaNeural", "es-GT-AndresNeural",
    "es-HN-KarlaNeural", "es-HN-CarlosNeural",
    "es-PA-MargaritaNeural", "es-PA-RobertoNeural",
    "es-PR-KarinaNeural", "es-PR-VictorNeural",
    "es-PY-TaniaNeural", "es-PY-MarioNeural",
    "es-SV-LorenaNeural", "es-SV-RodrigoNeural",
    "es-UY-ValentinaNeural", "es-UY-MateoNeural",
]


class MotorEdge(Motor):
    id = "edge"
    nombre = "Edge (voces neuronales de Microsoft)"
    clona = False
    nube = True
    naturalidad = 4
    licencia = "Servicio de Microsoft Edge (gratuito, sin clave; uso sujeto a sus términos)"
    nota = ("Natural y gratis, con muchas variantes de español. Requiere internet "
            "y no permite clonar tu voz.")

    def disponible(self) -> tuple[bool, str]:
        if not hay_modulo("edge_tts"):
            return False, "falta edge-tts: python -m pip install edge-tts"
        return True, "listo (necesita internet)"

    # ── catálogo de voces ──────────────────────────────────────────────────
    def _cache(self) -> Path:
        return config.home() / "cache" / "edge-voices.json"

    def voces(self) -> list[dict]:
        cache = self._cache()
        datos = None
        if cache.exists() and (time.time() - cache.stat().st_mtime) < 86400:
            try:
                datos = json.loads(cache.read_text(encoding="utf-8"))
            except Exception:
                datos = None
        if datos is None:
            ok, _ = self.disponible()
            if not ok:
                return []
            try:
                datos = asyncio.run(self._listar())
                cache.parent.mkdir(parents=True, exist_ok=True)
                cache.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
            except Exception:
                datos = []
        salida = []
        for v in datos:
            nombre = v.get("ShortName") or ""
            if not nombre.lower().startswith("es-"):
                continue
            salida.append({
                "voz": nombre,
                "genero": v.get("Gender", ""),
                "locale": v.get("Locale", ""),
                "frecuente": nombre in VOCES_ES,
            })
        return sorted(salida, key=lambda x: (not x["frecuente"], x["voz"]))

    @staticmethod
    async def _listar() -> list[dict]:
        import edge_tts

        return list(await edge_tts.list_voices())

    @staticmethod
    async def _guardar(texto: str, voz: str, rate: str, pitch: str, volumen: str, destino: Path) -> None:
        import edge_tts

        com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, volume=volumen)
        await com.save(str(destino))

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
        nombre_voz = voz or opciones.get("voz_edge") or "es-ES-ElviraNeural"
        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        rate = f"{(velocidad - 1.0) * 100:+.0f}%"
        pitch = opciones.get("tono", "+0Hz")          # p. ej. "+20Hz" (más agudo)
        volumen = opciones.get("volumen", "+0%")

        bruto = destino.with_suffix(".edge.mp3") if destino.suffix.lower() == ".wav" else destino
        trozos = self.trocear(texto, 900)
        if not trozos:
            raise ValueError("El texto está vacío.")
        partes: list[Path] = []
        for i, trozo in enumerate(trozos):
            trozo_destino = bruto if len(trozos) == 1 else bruto.with_name(f"{bruto.stem}.{i:03d}.mp3")
            ultimo_error = None
            for intento in range(3):
                try:
                    asyncio.run(self._guardar(trozo, nombre_voz, rate, pitch, volumen, trozo_destino))
                    if trozo_destino.exists() and trozo_destino.stat().st_size > 0:
                        ultimo_error = None
                        break
                    ultimo_error = "archivo vacío"
                except Exception as exc:  # red intermitente
                    ultimo_error = f"{type(exc).__name__}: {exc}"
                    time.sleep(1.5 * (intento + 1))
            if ultimo_error:
                raise RuntimeError(f"edge-tts falló con la voz {nombre_voz}: {ultimo_error}")
            partes.append(trozo_destino)

        if destino.suffix.lower() != ".wav":
            if len(partes) > 1:
                raise RuntimeError("Con varias partes de texto, exporta en WAV.")
            return {"ruta": str(partes[0]), "motor": self.id, "voz": nombre_voz}

        # a WAV mono 24 kHz para poder unir y montar sin depender del formato
        temporales: list[Path] = []
        for p in partes:
            w = p.with_suffix(".conv.wav")
            audio.a_formato(p, w, "wav")
            temporales.append(w)
            temporales.append(audio.reencuadrar_wav(w, hz=24000, canales=1))
        audio.unir_wavs([t for t in temporales if t.name.endswith(".mono.wav")], destino, hz=24000)
        for p in set(partes + temporales):  # no dejar intermedios en la carpeta del usuario
            try:
                Path(p).unlink()
            except OSError:
                pass
        return {"ruta": str(destino), "motor": self.id, "voz": nombre_voz}
