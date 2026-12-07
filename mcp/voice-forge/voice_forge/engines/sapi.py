"""Motor sapi: voces instaladas en Windows, sin red y sin instalar nada.

Usa System.Speech (SAPI 5) desde PowerShell. Es el motor de emergencia: no
clona y suena más plano que las voces neuronales, pero funciona sin internet,
sin claves y sin dependencias de Python, así que es la red de seguridad cuando
todo lo demás no está disponible.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from .. import audio, config
from .base import Motor

_PS = r"""
param(
  [string]$Texto = '',
  [string]$Voz = '',
  [int]$Rate = 0,
  [int]$Volumen = 100,
  [string]$Salida = '',
  [int]$Listar = 0
)
$ErrorActionPreference = 'Stop'
try {
  Add-Type -AssemblyName System.Speech
  $sin = New-Object System.Speech.Synthesis.SpeechSynthesizer
  if ($Listar -eq 1) {
    $sin.GetInstalledVoices() | ForEach-Object {
      $i = $_.VoiceInfo
      [pscustomobject]@{ Name = $i.Name; Culture = $i.Culture.Name; Gender = "$($i.Gender)"; Age = "$($i.Age)" }
    } | ConvertTo-Json -Compress
    exit 0
  }
  if ($Voz -ne '') { $sin.SelectVoice($Voz) }
  $sin.Rate = $Rate
  $sin.Volume = $Volumen
  if ($Salida -eq '') { throw 'Falta -Salida' }
  $texto = [IO.File]::ReadAllText($Texto, [Text.Encoding]::UTF8)
  $sin.SetOutputToWaveFile($Salida)
  $sin.Speak($texto)
  $sin.Dispose()
  exit 0
} catch {
  [Console]::Error.WriteLine($_.Exception.Message)
  exit 2
}
"""


def _pwsh() -> str | None:
    for c in ("powershell.exe", "powershell", "pwsh.exe", "pwsh"):
        ruta = shutil.which(c)
        if ruta:
            return ruta
    return None


class MotorSapi(Motor):
    id = "sapi"
    nombre = "Windows (SAPI 5, sin red)"
    clona = False
    nube = False
    naturalidad = 2
    licencia = "Voces instaladas en el sistema (Microsoft)"
    nota = ("Funciona sin internet ni instalación. Voz más plana; úsalo como respaldo "
            "o para pruebas rápidas de duración.")

    def disponible(self) -> tuple[bool, str]:
        if sys.platform != "win32":
            return False, "solo Windows"
        if not _pwsh():
            return False, "no encuentro PowerShell"
        voces = self.voces()
        if not voces:
            return False, "Windows no tiene voces instaladas"
        return True, f"{len(voces)} voces del sistema"

    def _script(self) -> Path:
        ruta = config.tmp_dir() / "sapi.ps1"
        if not ruta.exists() or ruta.read_text(encoding="utf-8") != _PS:
            ruta.write_text(_PS, encoding="utf-8")
        return ruta

    def _llamar(self, **kw) -> subprocess.CompletedProcess:
        exe = _pwsh()
        if not exe:
            raise RuntimeError("No hay PowerShell disponible.")
        orden = [exe, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                 "-File", str(self._script())]
        for clave, valor in kw.items():
            orden += [f"-{clave}", str(valor)]
        return subprocess.run(orden, capture_output=True, timeout=600)

    def voces(self) -> list[dict]:
        if sys.platform != "win32":
            return []
        cache = config.home() / "cache" / "sapi-voices.json"
        try:
            proc = self._llamar(Listar=1)
            salida = (proc.stdout or b"").decode("utf-8", "replace").strip()
            if salida.startswith("["):
                datos = json.loads(salida)
            elif salida.startswith("{"):
                datos = [json.loads(salida)]
            else:
                datos = []
            lista = [{"voz": d.get("Name"), "genero": d.get("Gender"), "locale": d.get("Culture")}
                     for d in datos if d.get("Name")]
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps(lista, ensure_ascii=False), encoding="utf-8")
            return lista
        except Exception:
            if cache.exists():
                return json.loads(cache.read_text(encoding="utf-8"))
            return []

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
        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        disponibles = self.voces()
        elegida = voz or opciones.get("voz_sapi")
        if not elegida:
            espanolas = [v["voz"] for v in disponibles if (v.get("locale") or "").lower().startswith("es")]
            elegida = (espanolas or [v["voz"] for v in disponibles] or [""])[0]
        rate = max(-10, min(10, round((velocidad - 1.0) * 10)))
        texto_tmp = config.tmp_dir() / "sapi-texto.txt"
        texto_tmp.write_text(texto, encoding="utf-8")
        destino_ps = config.tmp_dir() / "sapi-salida.wav"
        if destino_ps.exists():
            destino_ps.unlink()
        proc = self._llamar(
            Texto=str(texto_tmp), Voz=elegida or "", Rate=rate,
            Volumen=int(opciones.get("volumen_pct", 100)), Salida=str(destino_ps),
        )
        if proc.returncode != 0 or not destino_ps.exists():
            err = (proc.stderr or b"").decode("utf-8", "replace")[:400]
            raise RuntimeError(f"Windows no pudo sintetizar con la voz {elegida!r}: {err}")
        if destino.suffix.lower() == ".wav":
            try:
                preparado = audio.reencuadrar_wav(destino_ps, hz=24000, canales=1)
                shutil.move(str(preparado), str(destino))
            except Exception:
                shutil.move(str(destino_ps), str(destino))
        else:
            audio.a_formato(destino_ps, destino, destino.suffix.lstrip(".").lower())
        return {"ruta": str(destino), "motor": self.id, "voz": elegida}
