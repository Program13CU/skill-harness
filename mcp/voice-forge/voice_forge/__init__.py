"""voice-forge: motor de voz y clonación de voz para DeepSeek Harness.

Núcleo sin dependencias obligatorias: solo biblioteca estándar. Cada motor
(edge, sapi, xtts, elevenlabs, sherpa) se carga bajo demanda y anuncia si está
disponible, de modo que el servidor MCP arranca siempre, incluso sin torch.
"""

__version__ = "1.0.0"
APP = "voice-forge"
