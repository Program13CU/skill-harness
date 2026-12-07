#!/usr/bin/env python3
"""Locucion con varios personajes: una voz distinta por personaje.

Pensado para historias con dialogo (varios personajes) en vez de una sola voz en
off. Cada linea del guion se sintetiza con la voz de su personaje, se mide su
duracion real y se deja una pista unica con todas las voces y sus pausas.

Entradas:
  --guion    lista de lineas: [{"personaje": "...", "texto": "...", "panel": "P01", "pausa": 0.4}]
  --reparto  mapa personaje -> { "voz": "...", "rate": "+0%", "pitch": "+0Hz", "volumen": "+0%" }
             (las claves son las mismas que acepta edge-tts)

Salidas en <out>/:
  eNNN.wav                      una linea por archivo, con su pausa
  dialogo.wav                   todas las lineas unidas
  reparto_con_duraciones.json   lineas con la duracion medida (lo lee narracion_a_srt.py)
  reparto_usado.json            reparto normalizado, para dejarlo documentado

Motor: edge-tts (gratis, sin clave, muchas voces por pais). Para listar voces:
  python -m edge_tts --list-voices

Dependencias: edge-tts, soundfile, numpy.
  python -m pip install edge-tts soundfile numpy
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path

try:
    import edge_tts
except ImportError:  # pragma: no cover
    sys.exit("Falta edge-tts: python -m pip install edge-tts soundfile numpy")

try:
    import numpy as np
    import soundfile as sf
except ImportError:  # pragma: no cover
    sys.exit("Faltan soundfile y numpy: python -m pip install edge-tts soundfile numpy")

VOZ_POR_DEFECTO = 'es-ES-AlvaroNeural'


async def sintetizar(texto: str, destino: Path, voz: str, rate: str, pitch: str, volumen: str) -> None:
    com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, volume=volumen)
    await com.save(str(destino))


def mp3_a_wav(mp3: Path, wav: Path, hz_objetivo: int | None = None) -> tuple[int, int]:
    datos, hz = sf.read(str(mp3), dtype='float32', always_2d=False)
    if datos.ndim > 1:
        datos = datos.mean(axis=1)
    if hz_objetivo and hz != hz_objetivo:
        # Remuestreo lineal sencillo: suficiente para voz.
        proporcion = hz_objetivo / float(hz)
        indices = np.arange(int(len(datos) * proporcion)) / proporcion
        datos = np.interp(indices, np.arange(len(datos)), datos).astype('float32')
        hz = hz_objetivo
    sf.write(str(wav), datos, hz, subtype='PCM_16')
    return len(datos), hz


def main() -> int:
    ap = argparse.ArgumentParser(description="Locucion multivotz: una voz por personaje.")
    ap.add_argument('--guion', type=Path, required=True, help='JSON con las lineas del dialogo')
    ap.add_argument('--reparto', type=Path, help='JSON con personaje -> voz y ajustes')
    ap.add_argument('--out', type=Path, required=True, help='carpeta de salida')
    ap.add_argument('--voz-defecto', default=VOZ_POR_DEFECTO, help='voz para personajes sin reparto')
    ap.add_argument('--pausa', type=float, default=0.35, help='pausa por defecto tras cada linea')
    ap.add_argument('--silencio-inicial', type=float, default=0.4)
    ap.add_argument('--silencio-final', type=float, default=1.2)
    cfg = ap.parse_args()

    if not cfg.guion.exists():
        sys.exit(f'No existe: {cfg.guion}')
    lineas = json.loads(cfg.guion.read_text(encoding='utf-8-sig'))
    if not isinstance(lineas, list):
        sys.exit('El guion debe ser una lista de lineas')

    reparto = {}
    if cfg.reparto and cfg.reparto.exists():
        reparto = json.loads(cfg.reparto.read_text(encoding='utf-8-sig'))
        if not isinstance(reparto, dict):
            sys.exit('El reparto debe ser un objeto personaje -> ajustes')

    cfg.out.mkdir(parents=True, exist_ok=True)
    usados: dict[str, dict] = {}
    bloques: list[Path] = []
    guion: list[dict] = []

    if cfg.silencio_inicial > 0:
        ini = cfg.out / 'e000_intro.wav'
        sf.write(str(ini), np.zeros(int(22050 * cfg.silencio_inicial), dtype='float32'), 22050, subtype='PCM_16')
        bloques.append(ini)

    hz_comun: int | None = None
    for i, linea in enumerate(lineas, start=1):
        personaje = (linea.get('personaje') or 'Narrador').strip()
        texto = (linea.get('texto') or '').strip()
        pausa = float(linea.get('pausa', cfg.pausa))
        ajustes = reparto.get(personaje, {}) or {}
        voz = ajustes.get('voz') or cfg.voz_por_defecto
        rate = ajustes.get('rate', '+0%')
        pitch = ajustes.get('pitch', '+0Hz')
        volumen = ajustes.get('volumen', '+0%')
        usados[personaje] = {'voz': voz, 'rate': rate, 'pitch': pitch, 'volumen': volumen}

        mp3 = cfg.out / f'e{i:03d}.mp3'
        wav = cfg.out / f'e{i:03d}.wav'
        if not mp3.exists() or mp3.stat().st_size < 1000:
            asyncio.run(sintetizar(texto, mp3, voz, rate, pitch, volumen))
        n, hz = mp3_a_wav(mp3, wav, hz_comun)
        hz_comun = hz
        hablado = n / hz

        datos, _ = sf.read(str(wav), dtype='float32', always_2d=False)
        relleno = np.zeros(int(hz * pausa), dtype='float32')
        sf.write(str(wav), np.concatenate([datos, relleno]), hz, subtype='PCM_16')

        duracion = hablado + pausa
        guion.append({
            'panel': linea.get('panel', f'plano_{i:03d}'),
            'personaje': personaje,
            'texto': texto,
            'duracion': round(duracion, 3),
            'pausa': 0,
            'audio': wav.name,
            'audio_hablado': round(hablado, 3),
            'voz': voz,
        })
        bloques.append(wav)
        print(f'  {wav.name}  {personaje:<14} {hablado:5.2f} s + {pausa:.2f} = {duracion:5.2f} s  ({voz})')

    if cfg.silencio_final > 0:
        fin = cfg.out / f'e{len(lineas) + 1:03d}_outro.wav'
        sf.write(str(fin), np.zeros(int(hz_comun * cfg.silencio_final), dtype='float32'), hz_comun, subtype='PCM_16')
        bloques.append(fin)

    partes = []
    for b in bloques:
        datos, _ = sf.read(str(b), dtype='float32', always_2d=False)
        partes.append(datos)
    todo = np.concatenate(partes)
    sf.write(str(cfg.out / 'dialogo.wav'), todo, hz_comun, subtype='PCM_16')

    (cfg.out / 'reparto_con_duraciones.json').write_text(
        json.dumps(guion, ensure_ascii=False, indent=2), encoding='utf-8')
    (cfg.out / 'reparto_usado.json').write_text(
        json.dumps(usados, ensure_ascii=False, indent=2), encoding='utf-8')

    total = len(todo) / hz_comun
    print('')
    print(f'lineas: {len(guion)} | personajes: {len(usados)} | dialogo: {total:.1f} s')
    print(f'  {cfg.out / "dialogo.wav"}')
    print(f'  {cfg.out / "reparto_con_duraciones.json"}')
    print(f'  {cfg.out / "reparto_usado.json"}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())