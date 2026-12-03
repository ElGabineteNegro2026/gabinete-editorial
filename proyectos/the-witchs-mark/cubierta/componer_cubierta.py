#!/usr/bin/env python3
"""Cubierta completa KDP de *The Witch’s Mark* (Black Cabinet Classics n.º 3), en el diseño de serie del n.º 1.

Uso: python3 proyectos/the-witchs-mark/cubierta/componer_cubierta.py <ilustración> [sufijo] [encuadre 0-1]
Lee el número de páginas del PDF interior; papel crema (lomo = páginas × 0,0025 in).
Salidas en cubierta/: the-witchs-mark_cubierta_kdp<sufijo>.pdf / .jpg y _portada_ebook<sufijo>.jpg.
"""
import re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

AQUI = Path(__file__).resolve().parent; PROY = AQUI.parent; RAIZ = PROY.parent.parent; F = RAIZ / "fuentes"
DPI = 300
ENCUADRE = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35   # 0 = parte de arriba de la ilustración, 1 = de abajo
HUESO, NEGRO, OXIDO, CLARO = (236, 228, 211), (20, 20, 20), (90, 45, 94), (236, 228, 211)

TITULO = ["THE WITCH’S", "MARK"]
SUBT = "Classic Tales of Witches and Witchcraft"
AUTORES = "BURNS · GOGOL · HAWTHORNE · GASKELL · STEVENSON · M. R. JAMES"
GANCHO = ["THE FIRES WENT OUT.", "THE STORIES DID NOT."]
SINOPSIS = ['A drunken farmer rides home through the storm and sees the witches dancing in Alloway Kirk, with the Devil as their piper. A student from Kiev reads the psalms for three nights over the coffin of a girl who rode him through the night sky. A New England witch makes a gentleman out of a scarecrow and a pipe of tobacco. In Salem, in 1692, an English orphan who sings the old songs of her country is called a witch. A young minister takes into his manse the woman his parish calls a witch. In Suffolk, an ash-tree grows by the window of the squire who sent Mrs Mothersole to the gallows.', 'Nine classic tales and poems of witches and witchcraft, from Robert Burns and Nikolai Gogol to Nathaniel Hawthorne, Elizabeth Gaskell, Robert Louis Stevenson and M. R. James. With an introduction, a note on every piece, a chronology of the witch trials and a glossary of Scots, this annotated edition follows the witch from the courtroom to the fireside, and from the fireside to the page.']

def fuente(nombre, px, var=None):
    f = ImageFont.truetype(str(F / nombre), int(px))
    if var: f.set_variation_by_name(var)
    return f

def ajusta(texto, nombre, var, ancho, px_max):
    px = px_max
    while px > 10 and fuente(nombre, px, var).getlength(texto) > ancho: px -= 2
    return fuente(nombre, px, var)

def espaciado(d, xy, texto, f, color, track, ancla="mm"):
    w = sum(f.getlength(c) for c in texto) + track * (len(texto) - 1)
    x = xy[0] - w / 2 if ancla == "mm" else xy[0]
    for c in texto:
        d.text((x, xy[1]), c, font=f, fill=color, anchor="lm"); x += f.getlength(c) + track

def parrafos(d, x, y, ancho, textos, f, color, interl=1.38, sep=0.7):
    for t in textos:
        linea = ""
        for p in t.split():
            prueba = (linea + " " + p).strip()
            if f.getlength(prueba) > ancho:
                d.text((x, y), linea, font=f, fill=color); y += f.size * interl; linea = p
            else: linea = prueba
        d.text((x, y), linea, font=f, fill=color); y += f.size * (interl + sep)
    return y

def grano(im):
    a = np.asarray(im).astype(np.int16)
    ruido = np.random.default_rng(7).normal(0, 3.2, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + ruido, 0, 255).astype(np.uint8))

def portada(ilu, w, h):
    """Portada (sin sangrado) de w × h px."""
    im = Image.new("RGB", (w, h), HUESO); d = ImageDraw.Draw(im)
    m = int(w * 0.075); ancho = w - 2 * m
    # banda superior
    y = int(h * 0.045); bh = int(h * 0.04)
    d.rectangle([m, y, w - m, y + bh], fill=OXIDO)
    espaciado(d, (w / 2, y + bh / 2), "BLACK CABINET CLASSICS · 3", fuente("Oswald.ttf", bh * 0.55, "SemiBold"), CLARO, bh * 0.22)
    y += bh + int(h * 0.03)
    fa = ajusta(AUTORES, "Oswald.ttf", "SemiBold", ancho * 0.97, h * 0.03)
    d.text((w / 2, y), AUTORES, font=fa, fill=NEGRO, anchor="mt"); y += fa.size * 1.35
    ft = min((ajusta(t, "Oswald.ttf", "Bold", ancho, h * 0.2) for t in TITULO), key=lambda f: f.size)
    for t in TITULO:
        d.text((w / 2, y), t, font=ft, fill=NEGRO, anchor="mt"); y += ft.size * 1.02
    fs = ajusta(SUBT, "CormorantGaramond-Italic.ttf", "Bold Italic", ancho, h * 0.032)
    y += h * 0.008
    d.text((w / 2, y), SUBT, font=fs, fill=OXIDO, anchor="mt"); y += fs.size * 1.5
    # ilustración: recuadro hasta el pie
    pie = int(h * 0.055); y1 = h - pie - int(h * 0.02)
    caja = (ancho, int(y1 - y))
    r = max(caja[0] / ilu.width, caja[1] / ilu.height)
    il = ilu.resize((int(ilu.width * r + 1), int(ilu.height * r + 1)), Image.LANCZOS)
    cx, cy = (il.width - caja[0]) // 2, int((il.height - caja[1]) * ENCUADRE)
    im.paste(il.crop((cx, cy, cx + caja[0], cy + caja[1])), (m, int(y)))
    fp = fuente("Oswald.ttf", pie * 0.42, "SemiBold"); yp = h - pie * 0.95
    espaciado(d, (m, yp), "ANNOTATED EDITION", fp, NEGRO, pie * 0.08, ancla="lm")
    t2 = "EL GABINETE NEGRO"; w2 = sum(fp.getlength(c) for c in t2) + pie * 0.08 * (len(t2) - 1)
    espaciado(d, (w - m - w2, yp), t2, fp, NEGRO, pie * 0.08, ancla="lm")
    return im

def main():
    ilu = Image.open(sys.argv[1]).convert("RGB"); suf = sys.argv[2] if len(sys.argv) > 2 else ""
    pdf = PROY / "interior" / "the-witchs-mark_interior_6x9.pdf"
    pags = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
    lomo_in = pags * 0.0025; W_in = 2 * 6 + lomo_in + 0.25; H_in = 9.25
    W, H = round(W_in * DPI), round(H_in * DPI); s = round(0.125 * DPI)
    pw, lw = 6 * DPI, round(lomo_in * DPI); xl = s + pw; xp = xl + lw
    lienzo = Image.new("RGB", (W, H), HUESO); d = ImageDraw.Draw(lienzo)
    # portada (con sangrado hacia arriba, abajo y derecha: se extiende el fondo)
    lienzo.paste(portada(ilu, pw, round(9 * DPI)), (xp, s))
    # contracubierta
    m = s + round(0.55 * DPI); ancho = pw - 2 * round(0.55 * DPI); y = s + round(0.6 * DPI)
    fg = fuente("Oswald.ttf", 0.4 * DPI, "Bold")
    for t in GANCHO:
        d.text((m, y), t, font=fg, fill=OXIDO); y += fg.size * 1.08
    y += 0.35 * DPI
    fb = fuente("CormorantGaramond.ttf", 0.19 * DPI, "Medium")
    y = parrafos(d, m, y, ancho, SINOPSIS, fb, NEGRO)
    # filete y rombo como viñeta
    yv = y + 0.35 * DPI; cxv = s + pw / 2
    d.line([(cxv - 0.9 * DPI, yv), (cxv - 0.12 * DPI, yv)], fill=OXIDO, width=5)
    d.line([(cxv + 0.12 * DPI, yv), (cxv + 0.9 * DPI, yv)], fill=OXIDO, width=5)
    r = 0.07 * DPI; d.polygon([(cxv, yv - r), (cxv + r, yv), (cxv, yv + r), (cxv - r, yv)], fill=OXIDO)
    fc = fuente("Oswald.ttf", 0.11 * DPI, "SemiBold"); fw = fuente("CormorantGaramond.ttf", 0.13 * DPI, "Medium")
    yb = H - s - round(0.75 * DPI)
    d.text((m, yb), "BLACK CABINET CLASSICS", font=fc, fill=NEGRO); d.text((m, yb + 0.2 * DPI), "elgabinetenegro.com", font=fw, fill=NEGRO)
    # (hueco del código de barras: abajo a la derecha de la contra, libre, sin recuadro)
    # lomo
    q = round(lw * 0.5); y0 = s + round(0.35 * DPI)
    d.rectangle([xl + (lw - q) / 2, y0, xl + (lw + q) / 2, y0 + q], fill=OXIDO)
    d.text((xl + lw / 2, y0 + q / 2), "3", font=fuente("Oswald.ttf", q * 0.7, "SemiBold"), fill=CLARO, anchor="mm")
    capa = Image.new("RGBA", (H, lw), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    t1, t2, t3 = "THE WITCH’S MARK", "CLASSIC TALES OF WITCHCRAFT", "EL GABINETE NEGRO"
    x0 = s + 0.35 * DPI + q + 0.4 * DPI; x1 = H - s - 0.35 * DPI; hueco = 0.3 * DPI
    k = 0.5
    while True:
        f1 = fuente("Oswald.ttf", lw * k, "Bold"); f2 = fuente("Oswald.ttf", lw * k * 0.55, "SemiBold")
        f3 = fuente("Oswald.ttf", lw * 0.24, "SemiBold")
        if x0 + f1.getlength(t1) + hueco + f2.getlength(t2) + hueco * 1.5 + f3.getlength(t3) <= x1 or k < 0.2: break
        k -= 0.01
    dc.text((x0, lw / 2), t1, font=f1, fill=NEGRO, anchor="lm")
    dc.text((x0 + f1.getlength(t1) + hueco, lw / 2), t2, font=f2, fill=OXIDO, anchor="lm")
    dc.text((x1 - f3.getlength(t3), lw / 2), t3, font=f3, fill=NEGRO, anchor="lm")
    capa = capa.rotate(-90, expand=True)
    lienzo.paste(capa, (xl, 0), capa)
    lienzo = grano(lienzo)
    out = AQUI / f"the-witchs-mark_cubierta_kdp{suf}.pdf"
    lienzo.save(out, dpi=(W / W_in, H / H_in))
    g = lienzo.copy(); g.thumbnail((2400, 2400)); g.save(AQUI / f"the-witchs-mark_cubierta_kdp{suf}.jpg", quality=88)
    pe = lienzo.crop((xp, s, xp + pw, s + 9 * DPI)).resize((1600, 2400), Image.LANCZOS)
    eb = Image.new("RGB", (1600, 2560), HUESO); eb.paste(portada(ilu, 1600, 2560))
    eb.save(AQUI / f"the-witchs-mark_portada_ebook{suf}.jpg", quality=92)
    print(f"{pags} páginas · lomo {lomo_in:.3f} in ({lomo_in*25.4:.2f} mm) · {W_in:.3f} × {H_in:.3f} in · {out.name}")

if __name__ == "__main__":
    main()
