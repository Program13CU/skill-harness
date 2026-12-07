"""Rutas y configuración del proyecto.

Todo es relativo o derivado de variables de entorno, para que el mismo código
funcione en la carpeta de instalación y en cualquier otro equipo:

  VOICE_FORGE_HOME   raíz de datos (perfiles de voz, salidas, modelos)
  DSH_HOME           si no hay VOICE_FORGE_HOME, se usa <DSH_HOME>/data/voice-forge
  VOICE_FORGE_FFMPEG ruta explícita al ejecutable de ffmpeg
  ELEVENLABS_API_KEY clave para el motor de clonación en la nube
"""
from __future__ import annotations

import os
from pathlib import Path


def _base() -> Path:
    raw = (os.environ.get("VOICE_FORGE_HOME") or "").strip()
    if raw:
        return Path(raw).expanduser()
    dsh = (os.environ.get("DSH_HOME") or "").strip()
    if dsh:
        return Path(dsh).expanduser() / "data" / "voice-forge"
    return Path.home() / ".voice-forge"


def home() -> Path:
    p = _base()
    p.mkdir(parents=True, exist_ok=True)
    return p


def voices_dir() -> Path:
    p = home() / "voices"
    p.mkdir(parents=True, exist_ok=True)
    return p


def out_dir() -> Path:
    p = home() / "out"
    p.mkdir(parents=True, exist_ok=True)
    return p


def models_dir() -> Path:
    p = home() / "models"
    p.mkdir(parents=True, exist_ok=True)
    return p


def tmp_dir() -> Path:
    p = home() / "tmp"
    p.mkdir(parents=True, exist_ok=True)
    return p


def info() -> dict:
    return {
        "home": str(home()),
        "voices": str(voices_dir()),
        "out": str(out_dir()),
        "models": str(models_dir()),
        "ffmpeg_env": os.environ.get("VOICE_FORGE_FFMPEG", ""),
    }
