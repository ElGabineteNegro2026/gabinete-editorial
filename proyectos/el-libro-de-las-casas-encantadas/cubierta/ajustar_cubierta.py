#!/usr/bin/env python3
"""Ajusta la cubierta de tapa dura de *El libro de las casas encantadas* (diseño del responsable, Canva) a la norma de
KDP y de la casa (3-12-2026):
- mete el arte de portada y contracubierta dentro del corte y fuera de las bisagras (escala k, centrado);
- rehace el lomo al ancho nuevo (páginas de la reedición);
- deja la zona del código de barras sin texto (el recuadro de KDP tapa solo la esquina del marco);
- agranda el logotipo «El Gabinete Negro» de la portada.

Uso: python3 ajustar_cubierta.py <cubierta_original.png (300 ppp)> <lomo_in> [lomo_original_in=1.562]
Medidas de tapa dura KDP: ancho total = lomo + 13,575 in; alto 10,417 in; vuelta 0,709 in; bisagra 0,394 in.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

AQUI = Path(__file__).resolve().parent
DPI = 300
VUELTA, PANEL, HUECO, ALTO = 0.709, 6.0, 0.0785, 10.417
K = 0.88            # escala del arte de cada tapa (deja el marco ≥ 0,32 in dentro del corte y fuera de la bisagra)
FONDO = (11, 11, 11)

def px(v): return int(round(v * DPI))

def recorte_tapa(src, x0_in):
    """Tapa (6 × 9 in) más 0,08 in de margen alrededor, desde x0_in (borde izquierdo del corte)."""
    m = 0.08
    return src.crop((px(x0_in - m), px(VUELTA - m), px(x0_in + PANEL + m), px(VUELTA + 9.0 + m)))

def pega_escalada(lienzo, tapa, x0_in):
    w, h = tapa.size
    t = tapa.resize((int(w * K), int(h * K)), Image.LANCZOS)
    # fundido de los bordes (solo hay textura oscura): 0,12 in
    mask = Image.new("L", t.size, 255); d = ImageDraw.Draw(mask); f = px(0.12)
    for i in range(f):
        d.rectangle((i, i, t.size[0] - 1 - i, t.size[1] - 1 - i), outline=int(255 * i / f))
    cx = px(x0_in + PANEL / 2); cy = px(VUELTA + 4.5)
    lienzo.paste(t, (cx - t.size[0] // 2, cy - t.size[1] // 2), mask)

def logo_mayor(src, front_x0_in, factor=1.7):
    """Agranda el logotipo blanco de la portada (zona inferior central)."""
    caja = (px(front_x0_in + 1.8), px(VUELTA + 7.9), px(front_x0_in + 4.2), px(VUELTA + 8.55))
    zona = src.crop(caja); a = np.asarray(zona).astype(int)
    blanco = (a.min(axis=2) > 175) & ((a.max(axis=2) - a.min(axis=2)) < 40)
    ys, xs = np.where(blanco)
    if len(xs) < 50: return src
    bx0, bx1, by0, by1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
    logo = zona.crop((bx0, by0, bx1, by1)); alfa = Image.fromarray((blanco[by0:by1, bx0:bx1] * 255).astype("uint8"))
    alfa = alfa.filter(ImageFilter.GaussianBlur(0.6))
    cx, cy = caja[0] + (bx0 + bx1) // 2, caja[1] + (by0 + by1) // 2
    # velo oscuro difuminado para tapar el logotipo antiguo y dar contraste al nuevo
    W, H = int(logo.size[0] * factor * 1.25), int(logo.size[1] * factor * 1.9)
    velo = Image.new("L", src.size, 0); dv = ImageDraw.Draw(velo)
    dv.ellipse((cx - W // 2, cy - H // 2, cx + W // 2, cy + H // 2), fill=215)
    velo = velo.filter(ImageFilter.GaussianBlur(px(0.08)))
    src = Image.composite(Image.new("RGB", src.size, FONDO), src, velo)
    nl = logo.resize((int(logo.size[0] * factor), int(logo.size[1] * factor)), Image.LANCZOS)
    na = alfa.resize(nl.size, Image.LANCZOS)
    blanco_puro = Image.new("RGB", nl.size, (236, 229, 214))
    src.paste(blanco_puro, (cx - nl.size[0] // 2, cy - nl.size[1] // 2), na)
    return src

def main():
    src = Image.open(sys.argv[1]).convert("RGB")
    lomo = float(sys.argv[2]); lomo_src = float(sys.argv[3]) if len(sys.argv) > 3 else 1.562
    Ws = src.size[0] / DPI
    back_x0_s = VUELTA; front_x0_s = Ws - VUELTA - PANEL
    src = logo_mayor(src, front_x0_s)
    W = lomo + 13.575
    lienzo = Image.new("RGB", (px(W), px(ALTO)), FONDO)
    front_x0 = W - VUELTA - PANEL
    pega_escalada(lienzo, recorte_tapa(src, back_x0_s), VUELTA)
    pega_escalada(lienzo, recorte_tapa(src, front_x0_s), front_x0)
    # lomo: franja del original (lomo + huecos) reescalada en horizontal al ancho nuevo
    cs = Ws / 2
    franja = src.crop((px(cs - lomo_src / 2 - HUECO), 0, px(cs + lomo_src / 2 + HUECO), src.size[1]))
    franja = franja.resize((px(lomo + 2 * HUECO), px(ALTO)), Image.LANCZOS)
    lienzo.paste(franja, (px(W / 2 - lomo / 2 - HUECO), 0))
    # zona del código de barras (2 × 1,2 in abajo a la derecha de la contracubierta): no se borra nada; con el arte
    # reducido, el recuadro de KDP solo tapa la esquina inferior del marco (filete y medallón), sin texto.
    base = AQUI / "el-libro-de-las-casas-encantadas_cubierta_tapa_dura"
    lienzo.save(str(base) + ".pdf", resolution=DPI)
    prev = lienzo.copy(); prev.thumbnail((2400, 2400)); prev.save(str(base) + ".jpg", quality=88)
    # portada de ebook (1600 × 2560) a partir de la tapa delantera ya ajustada
    fr = lienzo.crop((px(front_x0), px(VUELTA), px(front_x0 + PANEL), px(VUELTA + 9.0)))
    eb = Image.new("RGB", (1600, 2560), FONDO); fr2 = fr.resize((1600, 2400), Image.LANCZOS); eb.paste(fr2, (0, 80))
    eb.save(AQUI / "el-libro-de-las-casas-encantadas_portada_ebook.jpg", quality=92)
    print(f"Tapa dura: lomo {lomo:.3f} in · total {W:.3f} × {ALTO:.3f} in · {base}.pdf")

if __name__ == "__main__":
    main()
