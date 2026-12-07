"""Contrato común de los motores de voz.

Un motor declara si clona la voz, si necesita red, cómo de natural suena
(puntuación orientativa 1-5, medida por la experiencia de uso, no por folletos)
y expone tres operaciones: `estado`, `voces` y `sintetizar`. La clonación es
opcional: solo la implementan los motores que la soportan.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path


def hay_modulo(nombre: str) -> bool:
    """Comprueba si un módulo está instalado sin importarlo (importar torch tarda)."""
    try:
        return importlib.util.find_spec(nombre) is not None
    except (ImportError, ValueError):
        return False


class Motor:
    id: str = ""
    nombre: str = ""
    clona: bool = False
    nube: bool = False
    naturalidad: int = 3          # 1-5, orientativo
    nota: str = ""
    licencia: str = ""

    # ── estado ─────────────────────────────────────────────────────────────
    def disponible(self) -> tuple[bool, str]:
        raise NotImplementedError

    def estado(self) -> dict:
        ok, detalle = self.disponible()
        return {
            "id": self.id,
            "nombre": self.nombre,
            "disponible": ok,
            "detalle": detalle,
            "clona": self.clona,
            "nube": self.nube,
            "naturalidad": self.naturalidad,
            "nota": self.nota,
            "licencia": self.licencia,
        }

    # ── voz ────────────────────────────────────────────────────────────────
    def voces(self) -> list[dict]:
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
        raise NotImplementedError

    def clonar(self, nombre: str, muestras: list[str], **kw) -> dict:
        raise NotImplementedError(f"El motor {self.id} no clona voces.")

    # ── ayudas ─────────────────────────────────────────────────────────────
    @staticmethod
    def trocear(texto: str, maximo: int = 320) -> list[str]:
        """Parte el texto por frases sin pasar de `maximo` caracteres por trozo.

        Los motores neuronales pierden calidad (o fallan) con textos muy largos;
        trocear por frase conserva la entonación mucho mejor que cortar por
        número de caracteres.
        """
        limpio = " ".join((texto or "").split())
        if not limpio:
            return []
        if len(limpio) <= maximo:
            return [limpio]
        import re

        frases = re.split(r"(?<=[.!?…:;])\s+", limpio)
        trozos: list[str] = []
        actual = ""
        for frase in frases:
            if not actual:
                actual = frase
            elif len(actual) + 1 + len(frase) <= maximo:
                actual += " " + frase
            else:
                trozos.append(actual)
                actual = frase
        if actual:
            trozos.append(actual)
        # una frase sola más larga que el máximo: se parte por comas y, si no, a lo bruto
        salida: list[str] = []
        for t in trozos:
            if len(t) <= maximo:
                salida.append(t)
                continue
            for parte in re.split(r"(?<=,)\s+", t):
                while len(parte) > maximo:
                    corte = parte.rfind(" ", 0, maximo) or maximo
                    salida.append(parte[:corte].strip())
                    parte = parte[corte:].strip()
                if parte:
                    salida.append(parte)
        return [s for s in salida if s]
