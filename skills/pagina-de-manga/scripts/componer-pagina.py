#!/usr/bin/env python3
"""Compone paginas de manga a partir de las ilustraciones, aplicando la skill.

Reparte la pagina en una reticula con ritmo, coloca el dibujo, ajusta niveles,
pone el rotulo de narrador en caja, los bocadillos con cola y, en las paginas de
impacto, las lineas de velocidad y la onomatopeya. La reticula y el texto los
hace el codigo, no el generador de imagenes.

Uso:
  python componer-pagina.py --ilustraciones ilustraciones --guion guion.json --out paginas
  python componer-pagina.py --ilustraciones ilustraciones --guion guion.json --plan plan.json --out paginas

El guion es una lista de lineas con `panel`, `personaje` y `texto` (el mismo
formato que produce la skill de voz). El plan es opcional: un objeto que asocia
cada panel con su reticula y, si toca, su onomatopeya:

  { "P01": ["espejo", null], "P02": ["dos-filas", null], "P06": ["splash", "¡DOOON!"] }

Reticulas disponibles: `espejo`, `dos-filas`, `escalera`, `tres-y-dos`, `splash`.
Si un panel no tiene ilustracion, se reutiliza otra y se avisa por consola.

Depende de Pillow.
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1440, 2048
MARGEN, CALLE = 64, 26
NEGRO = (16, 16, 18)
BLANCO = (252, 252, 250)


def fuente(tam, negrita=True):
    import os
    raiz = pathlib.Path(os.environ.get('WINDIR', 'C:\\Windows')) / 'Fonts'
    for n in (['seguisb.ttf', 'arialbd.ttf'] if negrita else ['segoeui.ttf', 'arial.ttf']):
        r = raiz / n
        if r.exists():
            return ImageFont.truetype(str(r), tam)
    return ImageFont.load_default()


def ajustar(im: Image.Image) -> Image.Image:
    """Niveles: estira el histograma y sube un poco las luces."""
    g = im.convert('L')
    lo, hi = g.getextrema()
    if hi - lo < 20:
        return im.convert('RGB')
    escala = 255.0 / (hi - lo)
    tabla = [min(255, max(0, int((v - lo) * escala * 1.12))) for v in range(256)]
    return g.point(tabla).convert('RGB')


def recorte_centro(im: Image.Image, fx=0.5, fy=0.45, ancho_rel=0.5, alto_rel=0.5) -> Image.Image:
    w, h = im.size
    aw, ah = int(w * ancho_rel), int(h * alto_rel)
    x = int(w * fx - aw / 2)
    y = int(h * fy - ah / 2)
    x = max(0, min(w - aw, x))
    y = max(0, min(h - ah, y))
    return im.crop((x, y, x + aw, y + ah))


def panel(lienzo: Image.Image, caja, imagen: Image.Image, borde=6) -> None:
    x0, y0, x1, y1 = [int(v) for v in caja]
    w, h = x1 - x0 - 2 * borde, y1 - y0 - 2 * borde
    esc = max(w / imagen.width, h / imagen.height)
    im = imagen.resize((max(1, int(imagen.width * esc)), max(1, int(imagen.height * esc))), Image.LANCZOS)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    lienzo.paste(im.crop((x, y, x + w, y + h)), (x0 + borde, y0 + borde))
    d = ImageDraw.Draw(lienzo)
    d.rectangle((x0, y0, x1, y1), outline=NEGRO, width=borde)


def envolver(d, texto, f, ancho_max):
    palabras, lineas, actual = texto.split(), [], ''
    for p in palabras:
        prueba = f'{actual} {p}'.strip()
        if d.textlength(prueba, font=f) <= ancho_max or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = p
    if actual:
        lineas.append(actual)
    return lineas


def rotulo(lienzo: Image.Image, texto: str, caja) -> None:
    """Caja rectangular de narrador (convencion de manga)."""
    d = ImageDraw.Draw(lienzo)
    x0, y0, x1, y1 = caja
    d.rectangle(caja, fill=BLANCO, outline=NEGRO, width=5)
    f = fuente(34)
    lineas = envolver(d, texto, f, (x1 - x0) - 40)
    y = y0 + 20
    for l in lineas:
        d.text((x0 + 20, y), l, font=f, fill=NEGRO)
        y += 42


def bocadillo(lienzo: Image.Image, texto: str, caja, cola: str = 'abajo', tam: int = 36) -> None:
    d = ImageDraw.Draw(lienzo)
    x0, y0, x1, y1 = caja
    d.rounded_rectangle(caja, radius=50, fill=BLANCO, outline=NEGRO, width=5)
    if cola == 'abajo':
        d.polygon([(x0 + 70, y1 - 8), (x0 + 150, y1 - 8), (x0 + 74, y1 + 56)], fill=BLANCO, outline=NEGRO)
        d.line((x0 + 74, y1 - 6, x0 + 148, y1 - 6), fill=BLANCO, width=8)
    elif cola == 'izquierda':
        d.polygon([(x0 - 44, y1 - 90), (x0 + 6, y1 - 120), (x0 + 6, y1 - 50)], fill=BLANCO, outline=NEGRO)
        d.line((x0 - 40, y1 - 88, x0 + 4, y1 - 60), fill=BLANCO, width=8)
    else:
        d.polygon([(x1 - 70, y1 - 8), (x1 - 150, y1 - 8), (x1 - 74, y1 + 56)], fill=BLANCO, outline=NEGRO)
        d.line((x1 - 74, y1 - 6, x1 - 148, y1 - 6), fill=BLANCO, width=8)
    f = fuente(tam)
    lineas = envolver(d, texto, f, (x1 - x0) - 44)
    alto = len(lineas) * (tam + 6)
    y = (y0 + y1) / 2 - alto / 2
    for l in lineas:
        a = d.textlength(l, font=f)
        d.text(((x0 + x1) / 2 - a / 2, y), l, font=f, fill=NEGRO)
        y += tam + 6


def onomatopeya(lienzo: Image.Image, texto: str, centro, tam=170, angulo=-6) -> None:
    capa = Image.new('RGBA', lienzo.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    f = fuente(tam)
    a = d.textlength(texto, font=f)
    x, y = centro[0] - a / 2, centro[1] - tam / 2
    for dx, dy in ((-9, 0), (9, 0), (0, -9), (0, 9), (-7, -7), (7, 7), (-7, 7), (7, -7)):
        d.text((x + dx, y + dy), texto, font=f, fill=(255, 255, 255, 255))
    d.text((x, y), texto, font=f, fill=(16, 16, 18, 255))
    if angulo:
        capa = capa.rotate(angulo, resample=Image.BICUBIC, center=centro)
    lienzo.paste(capa, (0, 0), capa)


def lineas_impacto(lienzo: ImageDraw.ImageDraw, caja, foco, cantidad=110):
    x0, y0, x1, y1 = caja
    import random
    r = random.Random(7)
    for _ in range(cantidad):
        ang = r.uniform(0, math.tau)
        largo = r.uniform(0.4, 1.0)
        ini = r.uniform(0.05, 0.25)
        ax = foco[0] + math.cos(ang) * (x1 - x0) * ini
        ay = foco[1] + math.sin(ang) * (y1 - y0) * ini
        bx = foco[0] + math.cos(ang) * (x1 - x0) * largo
        by = foco[1] + math.sin(ang) * (y1 - y0) * largo
        lienzo.line((ax, ay, bx, by), fill=NEGRO, width=r.choice([2, 2, 3]))


# ── Retículas ───────────────────────────────────────────────────────────────
def reticula(tipo):
    """Devuelve la lista de cajas de panel (sin el marco de la pagina)."""
    x0, y0, x1, y1 = MARGEN, MARGEN, W - MARGEN, H - MARGEN
    cw = x1 - x0
    ch = y1 - y0
    if tipo == 'splash':
        return [(x0, y0, x1, y1)]
    if tipo == 'dos-filas':
        return [(x0, y0, x1, y0 + ch * 0.60), (x0, y0 + ch * 0.60 + CALLE, x1, y1)]
    if tipo == 'espejo':
        m = (cw - CALLE) / 2
        return [(x0, y0, x1, y0 + ch * 0.52),
                (x0, y0 + ch * 0.52 + CALLE, x0 + m, y1),
                (x0 + m + CALLE, y0 + ch * 0.52 + CALLE, x1, y1)]
    if tipo == 'escalera':
        t = (ch - 2 * CALLE) / 3
        return [(x0, y0, x0 + cw * 0.66, y0 + t),
                (x0 + cw * 0.34, y0 + t + CALLE, x1, y0 + 2 * t + CALLE),
                (x0, y0 + 2 * (t + CALLE), x1, y1)]
    # tres-arriba-dos-abajo
    t = (ch - CALLE) * 0.42
    w3 = (cw - 2 * CALLE) / 3
    w2 = (cw - CALLE) / 2
    y2 = y0 + t + CALLE
    return [(x0, y0, x0 + w3, y0 + t),
            (x0 + w3 + CALLE, y0, x0 + 2 * w3 + CALLE, y0 + t),
            (x0 + 2 * (w3 + CALLE), y0, x1, y0 + t),
            (x0, y2, x0 + w2, y1),
            (x0 + w2 + CALLE, y2, x1, y1)]


def main() -> int:
    ap = argparse.ArgumentParser(description='Compone paginas de manga con reticula y rotulos.')
    ap.add_argument('--ilustraciones', type=pathlib.Path, required=True, help='carpeta con una imagen por panel (P01.png, P02.png...)')
    ap.add_argument('--guion', type=pathlib.Path, required=True, help='JSON con las lineas (panel, personaje, texto)')
    ap.add_argument('--plan', type=pathlib.Path, help='JSON opcional: panel -> [reticula, onomatopeya]')
    ap.add_argument('--out', type=pathlib.Path, required=True, help='carpeta de salida')
    ap.add_argument('--ancho', type=int, default=1440, help='ancho de la pagina en px')
    ap.add_argument('--alto', type=int, default=2048, help='alto de la pagina en px')
    cfg = ap.parse_args()

    # Las funciones de dibujo usan estas constantes de modulo.
    global W, H
    W, H = cfg.ancho, cfg.alto
    ia = cfg.ilustraciones
    cfg.out.mkdir(parents=True, exist_ok=True)

    if not cfg.guion.exists():
        sys.exit(f'No existe el guion: {cfg.guion}')
    if not ia.is_dir():
        sys.exit(f'No existe la carpeta de ilustraciones: {ia}')

    lineas = json.loads(cfg.guion.read_text(encoding='utf-8-sig'))
    por_pagina = {}
    for l in lineas:
        por_pagina.setdefault(l['panel'], []).append(l)

    if cfg.plan:
        plan = {k: tuple(v) for k, v in json.loads(cfg.plan.read_text(encoding='utf-8-sig')).items()}
    else:
        # Plan por defecto: ritmo alterno y una pagina a sangre en el clímax.
        ids = sorted(por_pagina)
        tipos = ['espejo', 'dos-filas', 'dos-filas', 'espejo', 'dos-filas', 'splash', 'espejo', 'dos-filas']
        plan = {}
        for i, pid in enumerate(ids):
            tipo = tipos[i % len(tipos)]
            onoma = '¡DOOON!' if tipo == 'splash' else None
            plan[pid] = (tipo, onoma)

    disponibles = sorted(ia.glob('*.png')) + sorted(ia.glob('*.jpg'))
    if not disponibles:
        sys.exit(f'No hay ilustraciones en {ia}')

    for pid, (tipo, onoma) in plan.items():
        origen = None
        for ext in ('.png', '.jpg'):
            candidato = ia / f'{pid}{ext}'
            if candidato.exists():
                origen = candidato
                break
        if origen is None:
            # Sin ilustracion para ese panel: se reutiliza otra y se avisa.
            try:
                indice = (int(pid.lstrip('Pp')) - 1) % len(disponibles) if pid.lstrip('Pp').isdigit() else 0
            except ValueError:
                indice = 0
            origen = disponibles[indice]
            print(f'  aviso: {pid} sin ilustracion propia; se usa {origen.name}')
        ilu = ajustar(Image.open(origen))
        lienzo = Image.new('RGB', (W, H), BLANCO)
        cajas = reticula(tipo)

        # Panel principal con la ilustracion; el resto, recortes de la misma.
        panel(lienzo, cajas[0], ilu)
        for i, caja in enumerate(cajas[1:], start=1):
            detalle = recorte_centro(ilu, fx=0.5 if i % 2 else 0.42, fy=0.42, ancho_rel=0.62, alto_rel=0.55)
            panel(lienzo, caja, detalle)

        # Lineas de impacto: van SOBRE el dibujo, dentro del panel (como en el manga)
        if onoma:
            capa = Image.new('RGB', (W, H), BLANCO)
            d = ImageDraw.Draw(capa)
            c = cajas[0]
            lineas_impacto(d, (c[0] + 6, c[1] + 6, c[2] - 6, c[3] - 6), ((c[0] + c[2]) / 2, (c[1] + c[3]) / 2))
            mascara = Image.new('L', (W, H), 0)
            ImageDraw.Draw(mascara).rectangle((c[0] + 6, c[1] + 6, c[2] - 6, c[3] - 6), fill=255)
            lienzo.paste(capa, (0, 0), mascara)

        # Rotulo de narrador y bocadillos con el texto real
        narrador = [l['texto'] for l in por_pagina.get(pid, []) if l['personaje'] == 'Narrador']
        dialogos = [l for l in por_pagina.get(pid, []) if l['personaje'] != 'Narrador']

        if narrador:
            rotulo(lienzo, ' '.join(narrador), (MARGEN + 22, MARGEN + 22, W - MARGEN - 22, MARGEN + 150))

        alto_bocadillo = 190
        y = MARGEN + 190
        for i, l in enumerate(dialogos[:3]):
            texto = l['texto']
            ancho = min(820, 380 + len(texto) * 9)
            if i % 2 == 0:
                caja = (MARGEN + 30, y, MARGEN + 30 + ancho, y + alto_bocadillo)
                bocadillo(lienzo, texto, caja, cola='abajo')
            else:
                caja = (W - MARGEN - 30 - ancho, H - MARGEN - 250 - i * 40, W - MARGEN - 30, H - MARGEN - 60 - i * 40)
                bocadillo(lienzo, texto, caja, cola='izquierda')
            y += alto_bocadillo + 30

        if onoma:
            c = cajas[0]
            onomatopeya(lienzo, onoma, ((c[0] + c[2]) / 2, c[1] + (c[3] - c[1]) * 0.28))

        destino = cfg.out / f'{pid}.png'
        lienzo.save(destino)
        print(f'  {pid}: reticula={tipo:14} paneles={len(cajas)} dialogos={len(dialogos)} narrador={len(narrador)}')

    print(f'paginas compuestas en {cfg.out}: {len(plan)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
