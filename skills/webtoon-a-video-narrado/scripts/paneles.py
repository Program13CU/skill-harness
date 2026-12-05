#!/usr/bin/env python3
"""Extrae las paginas de un PDF (o lee PNG ya renderizados) y segmenta las
vinietas de un webtoon, manga, manhwa o comic.

Escribe:
  <out>/paginas/pagina_001.png      las paginas completas, para revisar
  <out>/paneles/p001_v01.png        cada vinieta recortada
  <out>/paneles/manifest.json       orden de lectura, caja y tamano de cada vinieta
  <out>/paneles/contacto.jpg        hoja de contacto numerada, para revisar el orden

Ejemplos:
  python paneles.py --pdf capitulo.pdf --out trabajo --dpi 170 --modo manga
  python paneles.py --paginas-dir paginas --out trabajo --modo webtoon
  python paneles.py --pdf capitulo.pdf --out trabajo --solo-paginas

Dependencias: numpy, pillow y, solo si se lee un PDF, pymupdf.
  python -m pip install numpy pillow pymupdf
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import numpy as np
except ImportError:  # pragma: no cover
    sys.exit("Falta numpy. Instalalo con: python -m pip install numpy pillow pymupdf")

try:
    from PIL import Image, ImageDraw
except ImportError:  # pragma: no cover
    sys.exit("Falta pillow. Instalalo con: python -m pip install numpy pillow pymupdf")


# ── Deteccion de calles ──────────────────────────────────────────────────────
#
# Una calle es una franja uniforme (sin textura ni trazo) y fina. No se usa el
# color de fondo global: en una pagina llena de vinietas oscuras, la mediana es
# el color de la vinieta y no el del papel. Se mira la uniformidad local y el
# grosor de la franja.

def lineas_uniformes(gray: "np.ndarray", por_fila: bool, umbral_var: float, umbral_rango: float) -> "np.ndarray":
    """Marca las filas (o columnas) sin textura: desviacion baja y rango corto."""
    v = gray.astype(np.float32)
    eje = 1 if por_fila else 0
    std = v.std(axis=eje)
    rango = v.max(axis=eje) - v.min(axis=eje)
    return (std < umbral_var) & (rango <= umbral_rango)


def huecos_validos(mask: "np.ndarray", minimo: int, hueco_min: int, hueco_max: int) -> list[int]:
    """Centros de franja uniforme que sirven como corte.

    Se descartan las franjas pegadas al borde (no partirian nada util) y las
    demasiado gruesas (un panel de color plano entero, no una calle).
    """
    n = len(mask)
    cortes: list[int] = []
    ini = None
    for i in range(n + 1):
        dentro = i < n and bool(mask[i])
        if dentro:
            if ini is None:
                ini = i
        elif ini is not None:
            grosor = i - ini
            centro = (ini + i) // 2
            if hueco_min <= grosor <= hueco_max and minimo <= centro <= n - minimo:
                cortes.append(centro)
            ini = None
    return cortes


def segmentos(n: int, cortes: list[int], minimo: int) -> list[tuple[int, int]]:
    """Trocea [0, n) por los cortes y fusiona los trozos demasiado pequenos."""
    puntos = [0] + sorted(set(cortes)) + [n]
    crudos = [(puntos[i], puntos[i + 1]) for i in range(len(puntos) - 1) if puntos[i + 1] > puntos[i]]
    salida: list[list[int]] = []
    for a, b in crudos:
        if salida and (b - a) < minimo:
            salida[-1][1] = b
        else:
            salida.append([a, b])
    return [(a, b) for a, b in salida if (b - a) > 0]


# ── Segmentacion de una pagina ───────────────────────────────────────────────

def _ajustar(gray: "np.ndarray", caja: tuple[int, int, int, int], cfg: argparse.Namespace, tope: int) -> tuple[int, int, int, int]:
    """Recorta el margen uniforme de una vinieta, como mucho `tope` lineas por lado."""
    x0, y0, x1, y1 = caja
    if not cfg.recortar_bordes or tope <= 0:
        return caja
    recorte = gray[y0:y1, x0:x1]
    filas = lineas_uniformes(recorte, True, cfg.var, cfg.rango)
    cols = lineas_uniformes(recorte, False, cfg.var, cfg.rango)
    arriba = 0
    while arriba < min(tope, len(filas) - 1) and filas[arriba]:
        arriba += 1
    abajo = 0
    while abajo < min(tope, len(filas) - 1) and filas[len(filas) - 1 - abajo]:
        abajo += 1
    izquierda = 0
    while izquierda < min(tope, len(cols) - 1) and cols[izquierda]:
        izquierda += 1
    derecha = 0
    while derecha < min(tope, len(cols) - 1) and cols[len(cols) - 1 - derecha]:
        derecha += 1
    return (x0 + izquierda, y0 + arriba, x1 - derecha, y1 - abajo)


def _cajas_de_pagina(gray: "np.ndarray", modo: str, cfg: argparse.Namespace, escala: float) -> list[tuple[int, int, int, int]]:
    """Trocea la pagina en vinietas con los umbrales dados (escala los relaja)."""
    alto, ancho = gray.shape
    min_alto = max(48, int(cfg.min_lado * alto))
    min_ancho = max(48, int(cfg.min_lado * ancho))
    hueco_y_min = max(4, int(cfg.hueco * alto))
    hueco_x_min = max(4, int(cfg.hueco * ancho))
    hueco_y_max = max(hueco_y_min + 2, int(cfg.hueco_max * alto))
    hueco_x_max = max(hueco_x_min + 2, int(cfg.hueco_max * ancho))
    var = cfg.var * escala
    rango = cfg.rango * escala

    cortes_y = huecos_validos(lineas_uniformes(gray, True, var, rango), min_alto, hueco_y_min, hueco_y_max)
    cajas: list[tuple[int, int, int, int]] = []
    for y0, y1 in segmentos(alto, cortes_y, min_alto):
        if modo == "webtoon" or (y1 - y0) < min_alto:
            cajas.append((0, y0, ancho, y1))
            continue
        cortes_x = huecos_validos(
            lineas_uniformes(gray[y0:y1, :], False, var, rango), min_ancho, hueco_x_min, hueco_x_max
        )
        for x0, x1 in segmentos(ancho, cortes_x, min_ancho):
            cajas.append((x0, y0, x1, y1))
    return cajas


def segmentar_pagina(gray: "np.ndarray", modo: str, cfg: argparse.Namespace) -> tuple[list[tuple[int, int, int, int]], bool, str, str]:
    alto, ancho = gray.shape
    if modo == "auto":
        # Una tira muy alargada es un webtoon: una sola columna.
        modo = "webtoon" if alto / max(ancho, 1) >= 3.0 else "comic"

    cajas = _cajas_de_pagina(gray, modo, cfg, 1.0)
    nota = ""
    if len(cajas) <= 1:
        # Ninguna calle con umbrales estrictos: puede ser una pagina escaneada
        # con grano. Se reintenta la pagina entera, y solo si mejora.
        laxas = _cajas_de_pagina(gray, modo, cfg, 3.0)
        if len(laxas) > len(cajas):
            cajas = laxas
            nota = "calles detectadas con umbrales laxos (pagina con grano)"

    tope = max(4, int(cfg.hueco_max * alto))
    area_pagina = float(alto * ancho)
    utiles = []
    for caja in cajas:
        x0, y0, x1, y1 = _ajustar(gray, caja, cfg, tope)
        if (x1 - x0) < 48 or (y1 - y0) < 48:
            continue
        if ((x1 - x0) * (y1 - y0)) / area_pagina < cfg.min_area:
            continue
        utiles.append((x0, y0, x1, y1))

    sangrado = not utiles
    if sangrado:
        # Pagina a sangre o sin calles: se toma entera y se avisa.
        utiles = [(0, 0, ancho, alto)]
    return utiles, sangrado, modo, nota


def ordenar(cajas: list[tuple[int, int, int, int]], modo: str) -> list[tuple[int, int, int, int]]:
    """Orden de lectura. manga: derecha a izquierda. comic/webtoon: izquierda a derecha."""
    derecha_izquierda = modo == "manga"
    return sorted(cajas, key=lambda c: (c[1], -c[0] if derecha_izquierda else c[0]))


# ── Entrada y salida ─────────────────────────────────────────────────────────

def paginas_del_pdf(pdf: Path, dpi: int, rango: str | None) -> list["np.ndarray"]:
    try:
        import fitz  # pymupdf
    except ImportError:
        sys.exit("Falta pymupdf para leer PDF. Instalalo con: python -m pip install pymupdf")
    doc = fitz.open(pdf)
    indices = _rango(rango, doc.page_count) if rango else list(range(doc.page_count))
    zoom = dpi / 72.0
    salida = []
    for i in indices:
        pix = doc[i].get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
        salida.append(np.asarray(Image.frombytes("RGB", (pix.width, pix.height), pix.samples)))
    doc.close()
    return salida


def _rango(texto: str, total: int) -> list[int]:
    """'1-3,7' -> [0, 1, 2, 6]"""
    indices: list[int] = []
    for trozo in texto.split(","):
        trozo = trozo.strip()
        if "-" in trozo:
            a, b = trozo.split("-", 1)
            indices.extend(range(int(a) - 1, int(b)))
        elif trozo:
            indices.append(int(trozo) - 1)
    return [i for i in indices if 0 <= i < total]


def paginas_del_directorio(carpeta: Path) -> list[tuple[str, "np.ndarray"]]:
    archivos = sorted(
        [p for p in carpeta.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}],
        key=lambda p: p.name,
    )
    if not archivos:
        sys.exit(f"No hay imagenes en {carpeta}")
    return [(p.stem, np.asarray(Image.open(p).convert("RGB"))) for p in archivos]


def hoja_de_contacto(recortes: list[tuple[str, "Image.Image"]], destino: Path, columnas: int = 5) -> None:
    if not recortes:
        return
    ancho_celda, alto_celda = 260, 340
    filas = (len(recortes) + columnas - 1) // columnas
    hoja = Image.new("RGB", (columnas * ancho_celda, filas * alto_celda), (24, 24, 28))
    dibujo = ImageDraw.Draw(hoja)
    for i, (etiqueta, img) in enumerate(recortes):
        copia = img.copy()
        copia.thumbnail((ancho_celda - 16, alto_celda - 40))
        x = (i % columnas) * ancho_celda + (ancho_celda - copia.width) // 2
        y = (i // columnas) * alto_celda + 8
        hoja.paste(copia, (x, y))
        dibujo.text(((i % columnas) * ancho_celda + 8, y + copia.height + 6), f"{i + 1}. {etiqueta}", fill=(235, 235, 235))
    hoja.save(destino, quality=88)


def main() -> int:
    ap = argparse.ArgumentParser(description="Segmenta las vinietas de un comic en PDF o en PNG.")
    fuente = ap.add_mutually_exclusive_group(required=True)
    fuente.add_argument("--pdf", type=Path, help="PDF de entrada")
    fuente.add_argument("--paginas-dir", type=Path, help="carpeta con las paginas ya renderizadas")
    ap.add_argument("--out", type=Path, required=True, help="carpeta de trabajo")
    ap.add_argument("--dpi", type=int, default=170, help="resolucion de rasterizado (150-220)")
    ap.add_argument("--modo", choices=["auto", "webtoon", "manga", "comic"], default="auto")
    ap.add_argument("--paginas", help="rango de paginas, por ejemplo 1-20")
    ap.add_argument("--min-lado", type=float, default=0.045, help="lado minimo de una vinieta, relativo a la pagina")
    ap.add_argument("--min-area", type=float, default=0.002, help="area minima de una vinieta, relativa a la pagina")
    ap.add_argument("--hueco", type=float, default=0.005, help="grosor minimo de la calle, relativo a la pagina")
    ap.add_argument("--hueco-max", type=float, default=0.08, help="grosor maximo de la calle (mas grueso = panel plano)")
    ap.add_argument("--var", type=float, default=12.0, help="desviacion maxima de una linea de calle")
    ap.add_argument("--rango", type=float, default=48.0, help="rango maximo de intensidad en una linea de calle")
    ap.add_argument("--sin-recorte-bordes", action="store_true", help="no recorta el margen uniforme de cada vinieta")
    ap.add_argument("--solo-paginas", action="store_true", help="solo rasteriza, no segmenta")
    ap.add_argument("--sin-contacto", action="store_true", help="no genera la hoja de contacto")
    cfg = ap.parse_args()
    cfg.recortar_bordes = not cfg.sin_recorte_bordes

    dir_paginas = cfg.out / "paginas"
    dir_paneles = cfg.out / "paneles"
    dir_paginas.mkdir(parents=True, exist_ok=True)
    dir_paneles.mkdir(parents=True, exist_ok=True)

    # 1. Paginas
    nombres: list[str] = []
    if cfg.pdf:
        if not cfg.pdf.exists():
            sys.exit(f"No existe el PDF: {cfg.pdf}")
        for i, arr in enumerate(paginas_del_pdf(cfg.pdf, cfg.dpi, cfg.paginas), start=1):
            nombre = f"pagina_{i:03d}"
            Image.fromarray(arr).save(dir_paginas / f"{nombre}.png")
            nombres.append(nombre)
    else:
        for nombre, arr in paginas_del_directorio(cfg.paginas_dir):
            Image.fromarray(arr).save(dir_paginas / f"{nombre}.png")
            nombres.append(nombre)
    print(f"paginas: {len(nombres)} en {dir_paginas}")

    if cfg.solo_paginas:
        return 0

    # 2. Vinietas
    manifiesto = {
        "origen": str(cfg.pdf or cfg.paginas_dir),
        "modo": cfg.modo,
        "dpi": cfg.dpi if cfg.pdf else None,
        "paginas": len(nombres),
        "paneles": [],
    }
    recortes: list[tuple[str, "Image.Image"]] = []
    orden = 0
    for pagina, nombre in enumerate(nombres, start=1):
        gris = np.asarray(Image.open(dir_paginas / f"{nombre}.png").convert("L"))
        rgb = np.asarray(Image.open(dir_paginas / f"{nombre}.png").convert("RGB"))
        cajas, sangrado, modo_efectivo, nota = segmentar_pagina(gris, cfg.modo, cfg)
        cajas = ordenar(cajas, modo_efectivo)
        if nota:
            print(f"  pagina {pagina}: {nota}")
        alto, ancho = gris.shape
        for v, (x0, y0, x1, y1) in enumerate(cajas, start=1):
            orden += 1
            ident = f"p{pagina:03d}_v{v:02d}"
            recorte = Image.fromarray(rgb[y0:y1, x0:x1])
            recorte.save(dir_paneles / f"{ident}.png")
            recortes.append((ident, recorte))
            manifiesto["paneles"].append({
                "id": ident,
                "pagina": pagina,
                "orden": orden,
                "archivo": f"paneles/{ident}.png",
                "x": int(x0), "y": int(y0),
                "ancho": int(x1 - x0), "alto": int(y1 - y0),
                "area_rel": round(((x1 - x0) * (y1 - y0)) / float(alto * ancho), 4),
                "sangrado": bool(sangrado),
            })

    (dir_paneles / "manifest.json").write_text(
        json.dumps(manifiesto, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    if not cfg.sin_contacto:
        hoja_de_contacto(recortes, dir_paneles / "contacto.jpg")

    sangradas = sum(1 for p in manifiesto["paneles"] if p["sangrado"])
    print(f"vinietas: {len(manifiesto['paneles'])} en {dir_paneles}")
    print(f"manifest: {dir_paneles / 'manifest.json'}")
    if sangradas:
        print(f"AVISO: {sangradas} vinieta(s) sin calles claras (sangrado); revisa el orden y recorta a mano si hace falta.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
