#!/usr/bin/env python3
"""Ajusta la cubierta de tapa dura de *El libro de las casas encantadas* (diseño del responsable, Canva) a la norma de
KDP y de la casa (3-12-2026):
- mete el arte de portada y contracubierta dentro del corte y fuera de las bisagras (escala k, centrado);
- rehace el lomo al ancho nuevo (páginas de la reedición);
- deja la zona del código de barras sin texto (el recuadro de KDP tapa solo la esquina del marco);
- quita el logotipo de la portada y pone «EL GABINETE NEGRO» en la contracubierta (responsable, 4-12-2026).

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
Y_EDITORIAL = 7.55     # in, desde el borde superior del fichero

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

def borrar_logo(src, front_x0_in):
    """Borra el logotipo blanco de la portada (decisión del responsable, 4-12-2026): lo tapa con un trozo de la misma
    vegetación tomado a ambos lados, fundido con una máscara difuminada."""
    caja = (px(front_x0_in + 1.6), px(VUELTA + 7.8), px(front_x0_in + 4.4), px(VUELTA + 8.65))
    zona = src.crop(caja); a = np.asarray(zona).astype(int)
    blanco = (a.min(axis=2) > 150) & ((a.max(axis=2) - a.min(axis=2)) < 45)
    ys, xs = np.where(blanco)
    if len(xs) < 50: return src
    x0, x1, y0, y1 = caja[0] + xs.min(), caja[0] + xs.max(), caja[1] + ys.min(), caja[1] + ys.max()
    m = px(0.06); x0, x1, y0, y1 = x0 - m, x1 + m, y0 - m, y1 + m
    h = y1 - y0
    # donante: misma franja de altura, a la izquierda del logotipo (follaje del jardín a la misma distancia del camino)
    w2 = (x1 - x0) // 2; dx = w2 + m
    donante = Image.new("RGB", (x1 - x0, y1 - y0))
    donante.paste(src.crop((x0 - dx, y0, x0 + w2 - dx, y1)), (0, 0))          # mitad izquierda: follaje de la izquierda
    donante.paste(src.crop((x0 + w2 + dx, y0, x1 + dx, y1)), (w2, 0))         # mitad derecha: follaje de la derecha
    mask = Image.new("L", donante.size, 0); ImageDraw.Draw(mask).rounded_rectangle((m // 2, m // 2, donante.size[0] - m // 2, donante.size[1] - m // 2), m, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(m / 3))
    src.paste(donante, (x0, y0), mask)
    return src

def nombre_editorial(lienzo, cx_in, y_in):
    """«EL GABINETE NEGRO» en la contracubierta, en el oro de los textos del diseño, con un halo oscuro discreto."""
    from PIL import ImageFont
    f = ImageFont.truetype(str(AQUI.parents[2] / "fuentes" / "Cinzel.ttf"), px(0.20))
    try: f.set_variation_by_name("SemiBold")
    except Exception: pass
    txt = "EL GABINETE NEGRO"; sp = px(0.035)
    anchos = [f.getlength(c) for c in txt]; total = sum(anchos) + sp * (len(txt) - 1)
    halo = Image.new("L", lienzo.size, 0); dh = ImageDraw.Draw(halo)
    dh.rounded_rectangle((px(cx_in) - total / 2 - px(0.25), px(y_in) - px(0.2), px(cx_in) + total / 2 + px(0.25), px(y_in) + px(0.2)), px(0.15), fill=200)
    halo = halo.filter(ImageFilter.GaussianBlur(px(0.08)))
    lienzo = Image.composite(Image.new("RGB", lienzo.size, FONDO), lienzo, halo)
    d = ImageDraw.Draw(lienzo); x = px(cx_in) - total / 2
    for c, w in zip(txt, anchos):
        d.text((x, px(y_in)), c, font=f, fill=(206, 182, 132), anchor="lm"); x += w + sp
    return lienzo

def main():
    src = Image.open(sys.argv[1]).convert("RGB")
    lomo = float(sys.argv[2]); lomo_src = float(sys.argv[3]) if len(sys.argv) > 3 else 1.562
    Ws = src.size[0] / DPI
    back_x0_s = VUELTA; front_x0_s = Ws - VUELTA - PANEL
    src = borrar_logo(src, front_x0_s)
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
    # nombre de la editorial en la contracubierta, bajo el ornamento que cierra la lista de autores
    lienzo = nombre_editorial(lienzo, VUELTA + PANEL / 2, Y_EDITORIAL)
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
