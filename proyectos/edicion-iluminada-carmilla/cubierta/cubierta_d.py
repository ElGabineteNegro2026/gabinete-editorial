#!/usr/bin/env python3
"""Cubierta D · una sola escena continua de contracubierta a portada (decisión del responsable, 17-12-2026).

Panorama en estilo «boj iluminado» (ilustraciones/cubierta_d/panorama.png, 2211 × 1536 px = toda la cubierta con
vueltas): a la izquierda el schloss con Laura en la ventana; en el lomo, el gato negro cruzando sobre un muro; a la
derecha Carmilla en el bosque, la capilla de los Karnstein y la luna, sustituida por el camafeo de Mircalla.
Se compuso con 2 ilustraciones (portada y contracubierta) y 3 ediciones con máscara (unión del lomo, quitar una segunda
luna, quitar la cresta de la cartela que invadía la vuelta). Todo el texto es tipográfico y vectorial.

Uso: python3 cubierta_d.py [páginas]   → carmilla_iluminada_cubierta_tapa_dura_KDP.pdf + vista
"""
import io, sys, shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
import typst

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
RAIZ = PROY.parents[1]
PAG = int(sys.argv[1]) if len(sys.argv) > 1 else 290
LOMO = round(0.189 + 0.00235 * PAG, 3)
V, TAPA, BIS = 0.7085, 7.0785, 0.394
W, H = 2 * V + 2 * TAPA + LOMO, 10 + 2 * V
XL = V + TAPA; XF = XL + LOMO
PPI_PAN = 1536 / H                               # el panorama ocupa toda la altura con las vueltas
TMP = AQUI / "_d"; TMP.mkdir(exist_ok=True)

def px(x): return x / PPI_PAN                    # píxel del panorama → pulgadas

def panorama():
    """Panorama ampliado ×3 (≈ 400 ppp). El hueco entre tapas del panorama (223 px) se ajusta al real."""
    im = Image.open(PROY / "ilustraciones/cubierta_d/panorama.png").convert("RGB")
    hueco_real = (2 * BIS + LOMO) * PPI_PAN; cara = 994
    izq = im.crop((0, 0, cara, 1536)); der = im.crop((cara + 223, 0, im.width, 1536))
    medio = im.crop((cara, 0, cara + 223, 1536)).resize((round(hueco_real), 1536), Image.LANCZOS)
    pan = Image.new("RGB", (cara * 2 + medio.width, 1536)); pan.paste(izq, (0, 0)); pan.paste(medio, (cara, 0)); pan.paste(der, (cara + medio.width, 0))
    pan = pan.resize((pan.width * 3, pan.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    pan.save(TMP / "panorama.jpg", quality=93)
    return pan.width / 3

TYP = r"""
#set page(width: {W}in, height: {H}in, margin: 0pt)
#set text(lang: "es")
#let granza = rgb("#8E1B24")
#let tinta = rgb("#1E1416")
#let sepia = rgb("#5B4636")
#let papel = rgb("#F3E7CF")
#place(top + left, image("_d/panorama.jpg", width: {W}in, height: {H}in))

// ── PORTADA: título en la cartela (interior en blanco ≈ x 1555-2020, y 140-280 px del panorama) ──
#place(top + left, dx: {TX}in - 1.55in, dy: {TY}in - 0.36in, box(width: 3.1in, height: 0.72in, align(center + horizon, {
  text(font: "Cinzel", size: 7pt, tracking: 0.3em, fill: sepia)[J. SHERIDAN LE FANU]
  v(-1.2mm)
  box({
    set text(font: "Cormorant Garamond", weight: "bold", top-edge: "cap-height", bottom-edge: "baseline")
    let r = [#text(size: 44pt)[C]#text(size: 33pt, tracking: 0.02em)[armilla]]
    place(move(dx: 1.1pt, dy: 1.1pt, text(fill: rgb("#C99A3A"), r)))
    text(fill: granza, stroke: 0.3pt + tinta, r)
  })
  v(-0.8mm)
  text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: tinta)[y los casos del doctor Hesselius]
})))

// ── PORTADA: camafeo en el lugar de la luna ──
#let mx = {MX}in
#let my = {MY}in
#place(top + left, dx: mx - 27.5mm, dy: my - 33mm, ellipse(width: 55mm, height: 66mm, fill: rgb(214, 206, 186), stroke: 0.8pt + rgb("#A8823A")))
#place(top + left, dx: mx - 24mm, dy: my - 30mm, ellipse(width: 48mm, height: 60mm, fill: rgb(40, 14, 18), stroke: 1.2pt + rgb("#A8823A")))
#place(top + left, dx: mx - 21.5mm, dy: my - 27mm, ellipse(width: 43mm, height: 54mm, stroke: 0.8pt + rgb("#A8823A")))
#place(top + left, dx: mx - 15.5mm, dy: my - 20.5mm, image("_d/camafeo.png", width: 31mm, height: 41mm))

// ── LOMO: tejuelos de papel con filete granza (el gato queda a la vista entre ellos) ──
#let xl = {XL}in
#let lw = {LOMO}in
#let V = {V}in
#let tejuelo(y, h, cuerpo) = {
  place(top + left, dx: xl + 0.08in, dy: V + y, rect(width: lw - 0.16in, height: h, fill: papel, stroke: 0.9pt + granza, radius: 0.5mm))
  place(top + left, dx: xl + 0.115in, dy: V + y + 0.035in, rect(width: lw - 0.23in, height: h - 0.07in, stroke: 0.4pt + granza))
  place(top + left, dx: xl, dy: V + y, box(width: lw, height: h, align(center + horizon, cuerpo)))
}
#tejuelo(0.55in, 4.1in, rotate(90deg, reflow: true, {
  text(font: "Cinzel", weight: "bold", size: 16pt, tracking: 0.12em, fill: granza)[CARMILLA]
  h(9pt); text(size: 9pt, fill: sepia)[·]; h(9pt)
  text(font: "Cinzel", size: 8.5pt, tracking: 0.1em, fill: tinta)[J. S. LE FANU]
}))
#tejuelo(8.55in, 0.95in, {
  set par(leading: 0.35em)
  text(font: "Cinzel", size: 6.6pt, tracking: 0.04em, fill: granza)[BIBLIOTHECA\ ARCANA]
  linebreak()
  text(font: "Cinzel", weight: "bold", size: 12pt, fill: granza)[I]
})

// ── CONTRACUBIERTA: etiqueta de papel sobre la pradera, con sinopsis y código de barras ──
#let bx = {BX}in
#let by = {BY}in
#let bw = 4.9in
#let bh = 2.15in
#place(top + left, dx: bx, dy: by, rect(width: bw, height: bh, fill: rgb(243, 231, 207, 235), stroke: 1.1pt + granza, radius: 0.8mm))
#place(top + left, dx: bx + 0.06in, dy: by + 0.06in, rect(width: bw - 0.12in, height: bh - 0.12in, stroke: 0.45pt + granza))
#place(top + left, dx: bx + 0.22in, dy: by + 0.2in, box(width: bw - 0.44in, {
  set par(justify: true, leading: 0.5em, spacing: 0.6em, first-line-indent: 0pt)
  set text(font: "Libertinus Serif", size: 9pt, fill: tinta, hyphenate: true)
  align(center, text(font: "Cinzel", size: 7.4pt, tracking: 0.14em, fill: granza)[UNA INVITADA LLEGA AL SCHLOSS UNA NOCHE DE LUNA])
  [En un castillo de Estiria, una muchacha recibe a una invitada que llega tras un accidente de carruaje: bella, lánguida,
  imprevisible… y demasiado parecida a un retrato pintado en 1698. _Carmilla_ (1872), veinticinco años antes que _Drácula_,
  junto a los casos del doctor Hesselius, en traducción de la casa y con ilustraciones de Kazimir Vóronov.]
}))
#place(top + left, dx: bx + 0.22in, dy: by + bh - 0.6in, box(width: bw - 2.0in, {
  set par(first-line-indent: 0pt, leading: 0.5em)
  text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: granza)[Hay libros que merecen ser custodiados.]
  linebreak()
  text(font: "Cinzel", size: 6.8pt, tracking: 0.12em, fill: sepia)[BIBLIOTHECA ARCANA · I · EL GABINETE NEGRO]
}))
// código de barras propio (EAN-13 del ISBN)
#let lw2 = 1.5in
#let lh2 = 0.8in
#let ex = bx + bw - lw2 - 0.18in
#let ey = by + bh - lh2 - 0.16in
#place(top + left, dx: ex, dy: ey, rect(width: lw2, height: lh2, fill: rgb("#FBF8F1"), stroke: 0.5pt + sepia, radius: 0.5mm))
#place(top + left, dx: ex, dy: ey + 0.05in, box(width: lw2, align(center, text(font: "Libertinus Serif", size: 7pt, fill: black)[ISBN 9798152362671])))
#let bcw = 1.28in
#place(top + left, dx: ex + (lw2 - bcw) / 2, dy: ey + 0.17in, image("isbn_ean13.svg", width: bcw))
#let dig(x, t) = place(top + left, dx: ex + (lw2 - bcw) / 2 + x * bcw / 117 - 0.5in, dy: ey + 0.17in + 41 * bcw / 117, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 7pt, tracking: 0.06em, fill: black, t))))
#dig(6, [9])
#dig(35, [798152])
#dig(72, [362671])
"""

def main():
    ancho_pan = panorama()                       # en píxeles del panorama original reajustado
    desp = ancho_pan - 2211                      # cambio del hueco del lomo respecto al panorama original
    shutil.copy(PROY / "coleccionista/camafeo_mircalla_30x40.png", TMP / "camafeo.png")
    k = W / ancho_pan                            # pulgadas por píxel del panorama reajustado (≈ 1 / PPI_PAN)
    valores = dict(W=W, H=H, XL=XL, LOMO=LOMO, V=V,
                   TX=(1787 + desp) * k, TY=212 * k,               # centro de la cartela
                   MX=(1734 + desp) * k, MY=492 * k,               # centro de la luna
                   BX=V + (TAPA - BIS - 4.9) / 2, BY=V + 7.35)     # etiqueta de la contracubierta
    src = TYP
    for c, v in valores.items(): src = src.replace("{" + c + "}", f"{v:.5f}")
    p = AQUI / "cubierta_d.typ"; p.write_text(src, encoding="utf-8")
    F = [str(RAIZ / "fuentes")]
    (AQUI / "carmilla_iluminada_cubierta_tapa_dura_KDP.pdf").write_bytes(typst.compile(str(p), root=str(AQUI), font_paths=F))
    png = typst.compile(str(p), root=str(AQUI), font_paths=F, format="png", ppi=60)
    Image.open(io.BytesIO(png)).convert("RGB").save(RAIZ / "informes/2026-12-07_vistas/carmilla_cubierta_D.jpg", quality=88)
    print(f"{W:.3f} × {H:.3f} in · lomo {LOMO:.3f} in ({PAG} págs.) · camafeo a {(W - V) - valores['MX']:.3f} in del canto y "
          f"{valores['MY'] - V:.3f} in de la cabeza · cartela a {valores['TY'] - 0.36 - V:.3f} in de la cabeza")

if __name__ == "__main__":
    main()
