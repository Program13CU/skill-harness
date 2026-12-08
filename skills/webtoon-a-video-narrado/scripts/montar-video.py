#!/usr/bin/env python3
"""Monta el video final de una historia narrada a partir de las paginas ya hechas.

Hace el ultimo tramo del flujo: compone cada pagina sobre un lienzo del formato
pedido (con fondo desenfocado, sin deformar la pagina), le da movimiento de
camara (zoom o paneo lento), une los planos, anade la voz y quema los subtitulos
con el tamano y la posicion ya calibrados.

Uso tipico:
  python montar-video.py --paginas paginas --audio voz/dialogo.wav \\
      --duraciones voz/reparto_con_duraciones.json --srt narracion.srt \\
      --ancho 1080 --alto 1920 --titulo "EL CUADERNO" --subtitulo "DE ITO" \\
      --out historia.mp4

Detalles que importan y por que estan asi:
  - `Fontsize` 6-8 y `MarginV` 14-18: libass mide en un lienzo interno de 288
    unidades, no en pixeles. Con valores "normales" el texto sale enorme y
    flotando por el centro. Comprueba con `medir-subtitulos.py`.
  - El audio se rellena con `apad`: si la voz dura menos que el montaje, un
    `-shortest` a secas corta la tarjeta de creditos y el video acaba antes.
  - Las paginas se ajustan al alto o al ancho (lo que las deje completas) y el
    hueco se rellena con la propia imagen desenfocada.

Depende de: Pillow e imageio-ffmpeg (o ffmpeg en el PATH).
  python -m pip install pillow imageio-ffmpeg
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS_POR_DEFECTO = 30


def ffmpeg() -> str:
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return 'ffmpeg'


def fuente(tam: int, negrita: bool = True) -> ImageFont.FreeTypeFont:
    import os

    raiz = pathlib.Path(os.environ.get('WINDIR', 'C:\\Windows')) / 'Fonts'
    nombres = ['seguisb.ttf', 'segoeuib.ttf', 'arialbd.ttf'] if negrita else ['segoeui.ttf', 'arial.ttf']
    for n in nombres:
        r = raiz / n
        if r.exists():
            return ImageFont.truetype(str(r), tam)
    return ImageFont.load_default()


def lamina(origen: pathlib.Path, destino: pathlib.Path, W: int, H: int) -> None:
    """Pagina completa sobre fondo desenfocado del mismo dibujo, sin deformar."""
    im = Image.open(origen).convert('RGB')
    esc = max(W / im.width, H / im.height)
    fondo = im.resize((int(im.width * esc) + 1, int(im.height * esc) + 1), Image.LANCZOS)
    x = max(0, (fondo.width - W) // 2)
    y = max(0, (fondo.height - H) // 2)
    fondo = fondo.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(W / 22))
    fondo = Image.eval(fondo, lambda v: int(v * 0.5))
    esc2 = min(W / im.width, H / im.height)
    fg = im.resize((max(1, int(im.width * esc2)), max(1, int(im.height * esc2))), Image.LANCZOS)
    lienzo = fondo.copy()
    lienzo.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    lienzo.save(destino, quality=92)


def tarjeta(destino: pathlib.Path, W: int, H: int, titular: str, lineas: list[tuple[str, int, tuple[int, int, int]]]) -> None:
    lienzo = Image.new('RGB', (W, H), (14, 12, 16))
    d = ImageDraw.Draw(lienzo)
    f = fuente(int(H * 0.062))
    a = d.textlength(titular, font=f)
    d.text(((W - a) / 2, H * 0.32), titular, font=f, fill=(240, 236, 228))
    y = H * 0.44
    for texto, tam, color in lineas:
        ft = fuente(tam)
        ancho = d.textlength(texto, font=ft)
        d.text(((W - ancho) / 2, y), texto, font=ft, fill=color)
        y += tam * 1.7
    lienzo.save(destino, quality=92)


def correr(args: list[str]) -> None:
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit('ffmpeg fallo: ' + (r.stderr or '')[-500:])


def plano(ff: str, lam: pathlib.Path, segundos: float, modo: str, destino: pathlib.Path, W: int, H: int, fps: int) -> None:
    frames = max(2, int(round(segundos * fps)))
    if modo == 'in':
        z, x, y = 'min(zoom+0.0006,1.12)', 'iw/2-(iw/zoom/2)', 'ih/2-(ih/zoom/2)'
    elif modo == 'out':
        z, x, y = 'if(eq(on,1),1.12,max(zoom-0.0006,1.0))', 'iw/2-(iw/zoom/2)', 'ih/2-(ih/zoom/2)'
    else:  # paneo
        z, x, y = '1.08', 'iw/2-(iw/zoom/2)', f'(ih-ih/zoom)*on/{frames}'
    correr([ff, '-hide_banner', '-loglevel', 'error', '-y', '-loop', '1', '-i', str(lam),
            '-vf', f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={W}x{H}:fps={fps}",
            '-frames:v', str(frames), '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast',
            '-pix_fmt', 'yuv420p', str(destino)])


def main() -> int:
    ap = argparse.ArgumentParser(description='Monta el video final de una historia narrada.')
    ap.add_argument('--paginas', type=pathlib.Path, required=True, help='carpeta con las paginas (P01.png, P02.png...)')
    ap.add_argument('--audio', type=pathlib.Path, required=True, help='voz o dialogo ya unido (wav)')
    ap.add_argument('--out', type=pathlib.Path, required=True, help='mp4 de salida')
    ap.add_argument('--duraciones', type=pathlib.Path, help='JSON con duracion por panel (lo produce reparto.py)')
    ap.add_argument('--srt', type=pathlib.Path, help='subtitulos a quemar')
    ap.add_argument('--ancho', type=int, default=1080)
    ap.add_argument('--alto', type=int, default=1920)
    ap.add_argument('--fps', type=int, default=FPS_POR_DEFECTO)
    ap.add_argument('--segundos-por-pagina', type=float, default=0.0, help='si no hay duraciones: segundos fijos por pagina')
    ap.add_argument('--titulo', help='caratula: texto grande (si se omite, no hay caratula)')
    ap.add_argument('--subtitulo', help='caratula: texto pequeno')
    ap.add_argument('--creditos', help='tarjeta final; lineas separadas por |')
    ap.add_argument('--segundos-caratula', type=float, default=4.0)
    ap.add_argument('--segundos-creditos', type=float, default=5.0)
    ap.add_argument('--fontsize', default='6', help='tamano de subtitulo para libass (6-8)')
    ap.add_argument('--marginv', default='16', help='margen inferior para libass (12-20)')
    ap.add_argument('--trabajo', type=pathlib.Path, help='carpeta de trabajo (por defecto, junto al mp4)')
    cfg = ap.parse_args()

    if not cfg.paginas.is_dir():
        sys.exit(f'No existe la carpeta de paginas: {cfg.paginas}')
    if not cfg.audio.exists():
        sys.exit(f'No existe el audio: {cfg.audio}')
    paginas = sorted([p for p in cfg.paginas.iterdir() if p.suffix.lower() in ('.png', '.jpg', '.jpeg')])
    if not paginas:
        sys.exit(f'No hay imagenes en {cfg.paginas}')

    W, H, fps = cfg.ancho, cfg.alto, cfg.fps
    trabajo = cfg.trabajo or (cfg.out.parent / (cfg.out.stem + '-trabajo'))
    trabajo.mkdir(parents=True, exist_ok=True)
    ff = ffmpeg()

    # Duraciones por pagina: del JSON de reparto si lo hay; si no, reparto uniforme.
    duraciones: dict[str, float] = {}
    if cfg.duraciones and cfg.duraciones.exists():
        for l in json.loads(cfg.duraciones.read_text(encoding='utf-8-sig')):
            duraciones[l['panel']] = duraciones.get(l['panel'], 0.0) + float(l['duracion'])
    if not duraciones and cfg.segundos_por_pagina <= 0:
        sys.exit('Hace falta --duraciones o --segundos-por-pagina')

    print(f'paginas: {len(paginas)} | formato {W}x{H} | planos por duracion real: {bool(duraciones)}')
    segmentos: list[pathlib.Path] = []
    modos = ['in', 'out', 'pan']

    if cfg.titulo:
        caratula = trabajo / 'lam_caratula.jpg'
        lineas = [(cfg.subtitulo or '', int(H * 0.036), (200, 195, 185))] if cfg.subtitulo else []
        tarjeta(caratula, W, H, cfg.titulo, lineas)
        seg = trabajo / 'seg_000.mp4'
        plano(ff, caratula, cfg.segundos_caratula, 'in', seg, W, H, fps)
        segmentos.append(seg)

    for i, pagina in enumerate(paginas):
        lam = trabajo / f'lam_{pagina.stem}.jpg'
        lamina(pagina, lam, W, H)
        dur = duraciones.get(pagina.stem, cfg.segundos_por_pagina) or cfg.segundos_por_pagina
        if dur <= 0:
            print(f'  aviso: {pagina.stem} sin duracion; se salta')
            continue
        partes = 1 if dur <= 18 else 2
        for k in range(partes):
            seg = trabajo / f'seg_{pagina.stem}_{k}.mp4'
            plano(ff, lam, dur / partes, modos[(i + k) % 3], seg, W, H, fps)
            segmentos.append(seg)
        print(f'  {pagina.stem}: {dur:.1f} s')

    if cfg.creditos:
        final_card = trabajo / 'lam_creditos.jpg'
        lineas = [(t, int(H * 0.023), (170, 168, 165)) for t in cfg.creditos.split('|') if t.strip()]
        tarjeta(final_card, W, H, 'FIN', lineas)
        seg = trabajo / 'seg_999.mp4'
        plano(ff, final_card, cfg.segundos_creditos, 'in', seg, W, H, fps)
        segmentos.append(seg)
    elif not cfg.titulo:
        pass

    print(f'uniendo {len(segmentos)} planos...')
    lista = trabajo / 'planos.txt'
    lista.write_text(''.join(f"file '{s.name}'\n" for s in segmentos), encoding='utf-8')
    mudo = trabajo / 'mudo.mp4'
    correr([ff, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0',
            '-i', str(lista), '-c', 'copy', str(mudo)])

    args = [ff, '-hide_banner', '-loglevel', 'error', '-y', '-i', str(mudo), '-i', str(cfg.audio)]
    cwd = None
    if cfg.srt and cfg.srt.exists():
        estilo = (f"FontName=Arial,Fontsize={cfg.fontsize},PrimaryColour=&H00FFFFFF,"
                  f"OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=1,MarginV={cfg.marginv}")
        # El filtro `subtitles` no digiere las rutas absolutas de Windows: los dos
        # puntos de la unidad se comen el separador de opciones. Se ejecuta ffmpeg
        # desde la carpeta del srt y se pasa por nombre.
        cwd = str(cfg.srt.parent)
        args += ['-vf', f"subtitles={cfg.srt.name}:force_style='{estilo}'"]
    args += ['-af', 'apad', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p',
             '-c:a', 'aac', '-b:a', '192k', '-shortest', str(cfg.out)]
    r = subprocess.run(args, capture_output=True, text=True, cwd=cwd)
    if r.returncode != 0:
        raise SystemExit('ffmpeg fallo: ' + (r.stderr or '')[-500:])

    print('')
    print(f'LISTO: {cfg.out} ({cfg.out.stat().st_size / 1048576:.1f} MB)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
