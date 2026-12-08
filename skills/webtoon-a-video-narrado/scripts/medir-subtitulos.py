#!/usr/bin/env python3
"""Mide como quedan los subtitulos quemados con el filtro `subtitles` de FFmpeg.

Para que sirve: libass no mide en pixeles. Trabaja sobre un lienzo interno de 288
unidades de alto y luego escala al video, asi que un `Fontsize` pequeno puede
salir enorme y un `MarginV` pequeno puede dejar el texto flotando por el centro.
Esta utilidad quema el .srt sobre un video NEGRO del mismo tamano que el video
final y mide la banda de texto: alto real, porcentaje de pantalla y distancia al
borde inferior. Sobre negro no hay dibujo que confunda la medida.

Uso:
  python medir-subtitulos.py --srt narracion.srt --ancho 1080 --alto 1920 --fontsize 6 --marginv 16
  # calibracion: prueba varios valores y elige el que deje el texto abajo y pequeno
  python medir-subtitulos.py --srt narracion.srt --ancho 1080 --alto 1920 --probar

Objetivo recomendado: la banda de texto por debajo del 6 % del alto y su borde
inferior entre 60 y 150 px. Valores medidos que funcionan: `Fontsize` 6-7 con
`MarginV` 14-18, tanto en horizontal como en vertical (el valor es relativo al
alto del video).

Depende de: ffmpeg (se usa el que trae `imageio-ffmpeg` si esta instalado),
numpy y Pillow.
  python -m pip install imageio-ffmpeg numpy pillow
"""
from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys
import tempfile


def ffmpeg_exe() -> str:
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return 'ffmpeg'


def medir(ff: str, srt: pathlib.Path, ancho: int, alto: int, fontsize: str, marginv: str, tmp: pathlib.Path) -> tuple[int, int] | None:
    import shutil

    import numpy as np
    from PIL import Image

    negro = tmp / 'negro.mp4'
    salida = tmp / 'medido.mp4'
    subprocess.run([ff, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi',
                    '-i', f'color=c=black:s={ancho}x{alto}:d=6:r=30', '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', str(negro)], check=True)
    # El filtro `subtitles` no digiere bien las rutas absolutas de Windows (los
    # dos puntos de la unidad se comen el separador de opciones del filtro). Se
    # copia el srt junto al video y se pasa por nombre, con el cwd en esa carpeta.
    copia = tmp / 'subtitulos.srt'
    shutil.copyfile(srt, copia)
    estilo = (f"FontName=Arial,Fontsize={fontsize},PrimaryColour=&H00FFFFFF,"
              f"OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=1,MarginV={marginv}")
    subprocess.run([ff, '-hide_banner', '-loglevel', 'error', '-y', '-i', 'negro.mp4',
                    '-vf', f"subtitles=subtitulos.srt:force_style='{estilo}'",
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', 'medido.mp4'],
                   check=True, cwd=str(tmp))
    frame = tmp / 'frame.png'
    subprocess.run([ff, '-hide_banner', '-loglevel', 'error', '-y', '-ss', '1.0', '-i', str(salida),
                    '-frames:v', '1', str(frame)], check=True)
    a = np.asarray(Image.open(frame).convert('L'))
    filas = [y for y in range(alto) if int((a[y] > 40).sum()) > ancho * 0.002]
    if not filas:
        return None
    return filas[0], filas[-1]


def main() -> int:
    ap = argparse.ArgumentParser(description='Mide los subtitulos quemados (alto y posicion reales).')
    ap.add_argument('--srt', type=pathlib.Path, required=True)
    ap.add_argument('--ancho', type=int, required=True)
    ap.add_argument('--alto', type=int, required=True)
    ap.add_argument('--fontsize', default='7')
    ap.add_argument('--marginv', default='16')
    ap.add_argument('--probar', action='store_true', help='prueba una rejilla de valores y sugiere el mejor')
    cfg = ap.parse_args()

    if not cfg.srt.exists():
        sys.exit(f'No existe: {cfg.srt}')
    ff = ffmpeg_exe()

    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        if not cfg.probar:
            r = medir(ff, cfg.srt, cfg.ancho, cfg.alto, cfg.fontsize, cfg.marginv, tmp)
            if not r:
                print(f'fontsize={cfg.fontsize} marginv={cfg.marginv} -> no se dibujo texto')
                return 1
            y0, y1 = r
            alto_txt = y1 - y0
            print(f'fontsize={cfg.fontsize} marginv={cfg.marginv} -> texto {alto_txt}px '
                  f'({alto_txt / cfg.alto * 100:.1f}% de {cfg.alto}px), borde inferior {cfg.alto - y1}px')
            if alto_txt / cfg.alto > 0.06 or (cfg.alto - y1) > 150:
                print('AVISO: sigue grande o demasiado alto en el cuadro; baja fontsize o marginv.')
                return 1
            return 0

        print(f'{"fontsize":>9} {"marginv":>8} {"alto":>7} {"% pantalla":>11} {"borde inf":>10}  veredicto')
        mejor = None
        for fs in (5, 6, 7, 8):
            for mv in (10, 14, 18, 22):
                r = medir(ff, cfg.srt, cfg.ancho, cfg.alto, str(fs), str(mv), tmp)
                if not r:
                    continue
                y0, y1 = r
                alto_txt = y1 - y0
                pct = alto_txt / cfg.alto * 100
                borde = cfg.alto - y1
                bien = pct <= 6 and 40 <= borde <= 150
                print(f'{fs:>9} {mv:>8} {alto_txt:>6}px {pct:>10.1f}% {borde:>9}px  {"OK" if bien else ""}')
                if bien and (mejor is None or pct > mejor[2]):
                    mejor = (fs, mv, pct, borde)
        if mejor:
            print('')
            print(f'sugerido: Fontsize={mejor[0]} MarginV={mejor[1]} '
                  f'({mejor[2]:.1f}% de pantalla, {mejor[3]}px del borde inferior)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
