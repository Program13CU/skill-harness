"""Registro de motores y elección automática.

`auto()` no elige el motor más famoso, sino el mejor que **de verdad** funciona
en este equipo: primero comprueba disponibilidad real y luego ordena por lo que
se busca (clonar la voz o solo narrar con naturalidad).
"""
from __future__ import annotations

from .base import Motor
from .edge import MotorEdge
from .elevenlabs import MotorElevenLabs
from .piper import MotorPiper
from .sapi import MotorSapi
from .sherpa import MotorSherpa
from .xtts import MotorXTTS

# Orden de preferencia para narración (naturalidad primero, coste y red después).
PREFERENCIA_NARRAR = ["edge", "elevenlabs", "piper", "xtts", "sherpa", "sapi"]
# Para clonar la voz solo sirven los que la clonan.
PREFERENCIA_CLONAR = ["elevenlabs", "xtts"]

_CLASES = [MotorElevenLabs, MotorXTTS, MotorEdge, MotorPiper, MotorSherpa, MotorSapi]
_INSTANCIAS: dict[str, Motor] = {c.id: c() for c in _CLASES}


def todos() -> dict[str, Motor]:
    return dict(_INSTANCIAS)


def obtener(motor_id: str) -> Motor:
    if motor_id not in _INSTANCIAS:
        raise ValueError(f"Motor desconocido: {motor_id}. Hay: {', '.join(_INSTANCIAS)}")
    return _INSTANCIAS[motor_id]


def estado() -> list[dict]:
    return [m.estado() for m in _INSTANCIAS.values()]


def auto(*, clonar: bool = False, preferencia: list[str] | None = None,
         excluir: list[str] | None = None) -> Motor:
    orden = list(preferencia or (PREFERENCIA_CLONAR if clonar else PREFERENCIA_NARRAR))
    if clonar:
        orden = [m for m in orden if _INSTANCIAS[m].clona]
    for malo in (excluir or []):
        orden = [m for m in orden if m != malo]
    for motor_id in orden:
        motor = _INSTANCIAS.get(motor_id)
        if motor and motor.disponible()[0]:
            return motor
    detalle = "; ".join(f"{m.id}: {m.disponible()[1]}" for m in _INSTANCIAS.values())
    criollo = "clonar la voz" if clonar else "narrar"
    raise RuntimeError(f"No hay ningún motor disponible para {criollo}. Estado: {detalle}")
