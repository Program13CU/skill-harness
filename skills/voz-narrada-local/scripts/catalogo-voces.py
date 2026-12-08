#!/usr/bin/env python3
"""Saca el catalogo de voces disponibles, agrupado por idioma, genero y pais.

Para que sirve: al repartir personajes hay que saber que voces existen de verdad
antes de elegir. Este script consulta el motor de voz, filtra por los idiomas que
se le pidan y escribe una tabla en Markdown con el nombre exacto de cada voz, su
genero y su pais. Esa tabla es la que se usa para el reparto.

Uso:
  python catalogo-voces.py --idiomas es,en,ja --out VOCES.md
  python catalogo-voces.py --idiomas es --genero Femenina      # solo femeninas
  python catalogo-voces.py --motor edge --idiomas es           # motor explicito

Depende de: edge-tts (gratis, sin clave).
  python -m pip install edge-tts
"""
from __future__ import annotations

import argparse
import asyncio
import collections
import pathlib
import sys

NOMBRES = {
    'es': 'Español', 'en': 'Inglés', 'ja': 'Japonés', 'zh': 'Chino',
    'ru': 'Ruso', 'de': 'Alemán', 'fr': 'Francés', 'pt': 'Portugués',
    'it': 'Italiano', 'ko': 'Coreano', 'ar': 'Árabe', 'hi': 'Hindi',
}
PAISES = {
    'ES': 'España', 'MX': 'México', 'AR': 'Argentina', 'CO': 'Colombia', 'CU': 'Cuba',
    'US': 'Estados Unidos', 'CL': 'Chile', 'PE': 'Perú', 'VE': 'Venezuela', 'UY': 'Uruguay',
    'BO': 'Bolivia', 'CR': 'Costa Rica', 'DO': 'República Dominicana', 'EC': 'Ecuador',
    'GT': 'Guatemala', 'HN': 'Honduras', 'NI': 'Nicaragua', 'PA': 'Panamá',
    'PR': 'Puerto Rico', 'PY': 'Paraguay', 'SV': 'El Salvador',
    'JP': 'Japón', 'CN': 'China', 'TW': 'Taiwán', 'HK': 'Hong Kong', 'RU': 'Rusia',
    'GB': 'Reino Unido', 'AU': 'Australia', 'CA': 'Canadá', 'IN': 'India', 'IE': 'Irlanda',
    'DE': 'Alemania', 'AT': 'Austria', 'CH': 'Suiza', 'FR': 'Francia', 'BE': 'Bélgica',
    'BR': 'Brasil', 'PT': 'Portugal', 'IT': 'Italia', 'KR': 'Corea del Sur',
}
GENEROS = {'Female': 'Femenina', 'Male': 'Masculina'}


async def listar() -> list[dict]:
    try:
        import edge_tts
    except ImportError:
        sys.exit('Falta edge-tts: python -m pip install edge-tts')
    return await edge_tts.list_voices()


def main() -> int:
    ap = argparse.ArgumentParser(description='Catalogo de voces por idioma, genero y pais.')
    ap.add_argument('--motor', default='edge', help='motor de voz (de momento: edge)')
    ap.add_argument('--idiomas', default='es', help='codigos separados por comas, o "todos"')
    ap.add_argument('--genero', help='Femenina o Masculina')
    ap.add_argument('--out', type=pathlib.Path, help='fichero Markdown de salida')
    cfg = ap.parse_args()

    if cfg.motor != 'edge':
        sys.exit(f'motor no soportado: {cfg.motor}')

    todas = asyncio.run(listar())
    pedidos = None if cfg.idiomas == 'todos' else [c.strip() for c in cfg.idiomas.split(',') if c.strip()]

    if pedidos:
        desconocidos = [c for c in pedidos if not any(v['Locale'].startswith(c + '-') for v in todas)]
        for c in desconocidos:
            print(f'aviso: no hay voces para el idioma "{c}"')

    por_idioma = collections.defaultdict(list)
    for v in todas:
        codigo = v['Locale'].split('-')[0]
        if pedidos and codigo not in pedidos:
            continue
        genero = GENEROS.get(v['Gender'], v['Gender'])
        if cfg.genero and genero != cfg.genero:
            continue
        por_idioma[codigo].append(v)

    lineas = ['# Catálogo de voces', '',
              'Voces disponibles para repartir personajes. La columna «voz» es el nombre',
              'que se pasa al motor (`--voice` en edge-tts) o al campo `voz` de un reparto.', '']
    total = 0
    for codigo in sorted(por_idioma):
        voces = sorted(por_idioma[codigo], key=lambda v: (v['Locale'], v['Gender'], v['ShortName']))
        lineas += [f'## {NOMBRES.get(codigo, codigo)} ({codigo}) — {len(voces)} voces', '',
                   '| Voz | Género | País |', '|---|---|---|']
        for v in voces:
            locale = v['Locale']
            pais = PAISES.get(locale.split('-')[1] if '-' in locale else '', locale)
            lineas.append(f"| `{v['ShortName']}` | {GENEROS.get(v['Gender'], v['Gender'])} | {pais} ({locale}) |")
        lineas.append('')
        total += len(voces)
        print(f'{NOMBRES.get(codigo, codigo)}: {len(voces)} voces')

    lineas += ['---', '', f'Total: {total} voces.']
    texto = '\n'.join(lineas) + '\n'
    if cfg.out:
        cfg.out.write_text(texto, encoding='utf-8')
        print('')
        print(f'catalogo escrito en {cfg.out} ({total} voces)')
    else:
        print('')
        print(texto)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
