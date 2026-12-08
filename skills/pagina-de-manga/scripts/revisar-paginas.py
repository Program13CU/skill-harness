#!/usr/bin/env python3
"""Revisa paginas de comic sin mirarlas: comprueba que no esten rotas ni vacias.

Para que sirve: cuando el dibujo lo genera una maquina o cuando hay muchas
paginas, no se pueden revisar una a una a ojo. Esta utilidad mide cada pagina y
avisa de lo que suele salir mal: pagina en blanco, pagina casi toda negra, falta
de paneles o falta de texto. Ademas monta una hoja de contactos para la revision
humana, que sigue siendo la que decide.

Uso:
  python revisar-paginas.py --carpeta paginas --out revision
  python revisar-paginas.py --carpeta paginas --patron 'P*.png' --min-tinta 0.02 --max-tinta 0.85

Criterios por defecto: tinta entre el 2 % y el 85 %, al menos 2 paneles
detectados y al menos 4 zonas con texto. Ajustalos segun el estilo: una pagina
nocturna legitima puede pasar del 75 % de tinta.

Depende de Pillow.
"""
from __future__ import annotations

import argparse
import pathlib
import sys

from PIL import Image, ImageDraw


def analizar(ruta: pathlib.Path) -> dict:
    im = Image.open(ruta).convert('L')
    w, h = im.size
    px = im.load()
    paso = 7
    oscuros = 0
    for y in range(0, h, paso):
        for x in range(0, w, paso):
            if px[x, y] < 128:
                oscuros += 1
    tinta = oscuros / ((h // paso) * (w // paso))

    filas_borde = 0
    for y in range(0, h, 3):
        cuenta = sum(1 for x in range(0, w, 11) if px[x, y] < 90)
        if cuenta > (w // 11) * 0.7:
            filas_borde += 1
    paneles = max(1, filas_borde // 2)

    zonas_texto = 0
    for y in range(0, h, 40):
        for x in range(0, w, 40):
            bloque = [px[min(w - 1, x + dx), min(h - 1, y + dy)] < 100
                      for dx in range(0, 40, 4) for dy in range(0, 40, 4)]
            if 0.08 < sum(bloque) / len(bloque) < 0.6:
                zonas_texto += 1
    return {'tinta': tinta, 'paneles': paneles, 'texto': zonas_texto, 'imagen': im}


def main() -> int:
    ap = argparse.ArgumentParser(description='Revision automatica de paginas de comic.')
    ap.add_argument('--carpeta', type=pathlib.Path, required=True)
    ap.add_argument('--patron', default='*.png')
    ap.add_argument('--out', type=pathlib.Path, help='carpeta para la hoja de contactos')
    ap.add_argument('--min-tinta', type=float, default=0.02)
    ap.add_argument('--max-tinta', type=float, default=0.85)
    ap.add_argument('--min-paneles', type=int, default=2)
    ap.add_argument('--min-texto', type=int, default=4)
    cfg = ap.parse_args()

    paginas = sorted(cfg.carpeta.glob(cfg.patron))
    if not paginas:
        sys.exit(f'No hay paginas en {cfg.carpeta} con el patron {cfg.patron}')

    print(f'{"pagina":<28}{"tinta":>8}{"paneles":>9}{"texto":>7}  diagnostico')
    con_avisos = 0
    minis = []
    for ruta in paginas:
        r = analizar(ruta)
        avisos = []
        if r['tinta'] < cfg.min_tinta:
            avisos.append('CASI VACIA')
        if r['tinta'] > cfg.max_tinta:
            avisos.append('DEMASIADO NEGRA')
        if r['paneles'] < cfg.min_paneles:
            avisos.append('SIN PANELES CLAROS')
        if r['texto'] < cfg.min_texto:
            avisos.append('POCO TEXTO')
        if avisos:
            con_avisos += 1
        print(f"{ruta.name:<28}{r['tinta']:>8.3f}{r['paneles']:>9}{r['texto']:>7}  {', '.join(avisos) or 'ok'}")
        mini = r['imagen'].copy()
        mini.thumbnail((360, 540))
        minis.append((ruta.stem, mini))

    if cfg.out:
        cfg.out.mkdir(parents=True, exist_ok=True)
        cols = min(4, len(minis))
        filas = (len(minis) + cols - 1) // cols
        hoja = Image.new('RGB', (cols * 380, filas * 580), (240, 240, 240))
        d = ImageDraw.Draw(hoja)
        for i, (nombre, mini) in enumerate(minis):
            x = (i % cols) * 380 + (380 - mini.width) // 2
            y = (i // cols) * 580 + 10
            hoja.paste(mini, (x, y))
            d.text(((i % cols) * 380 + 10, (i // cols) * 580 + 555), nombre, fill=(0, 0, 0))
        destino = cfg.out / 'contacto.png'
        hoja.save(destino)
        print('')
        print(f'hoja de contactos: {destino}')

    print('')
    print(f'paginas con avisos: {con_avisos} de {len(minis)}')
    return 1 if con_avisos else 0


if __name__ == '__main__':
    raise SystemExit(main())
