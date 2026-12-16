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

// ── PORTADA: el cielo bajo la cartela queda libre; en la edición de coleccionista allí se pega el camafeo ──

// ── LOMO: rótulos discretos, sin cajas opacas (la ilustración se ve entera) ──
#let xl = {XL}in
#let lw = {LOMO}in
#let V = {V}in
#let velo(y, h) = place(top + left, dx: xl + 0.1in, dy: V + y, rect(width: lw - 0.2in, height: h, fill: rgb(30, 26, 28, 95), radius: 1.5mm))
#velo(0.5in, 3.6in)
#place(top + left, dx: xl, dy: V + 0.5in, box(width: lw, height: 3.6in, align(center + horizon,
  rotate(90deg, reflow: true, {
    text(font: "Cinzel", weight: "bold", size: 15pt, tracking: 0.14em, fill: papel)[CARMILLA]
    h(9pt); text(size: 8pt, fill: rgb("#D9B26A"))[◆]; h(9pt)
    text(font: "Cinzel", size: 8pt, tracking: 0.12em, fill: papel)[J. S. LE FANU]
  }))))
#velo(8.75in, 0.85in)
#place(top + left, dx: xl, dy: V + 8.75in, box(width: lw, height: 0.85in, align(center + horizon, {
  set par(leading: 0.3em)
  text(font: "Cinzel", size: 6.3pt, tracking: 0.04em, fill: rgb("#D9B26A"))[BIBLIOTHECA\ ARCANA]
  linebreak()
  text(font: "Cinzel", weight: "bold", size: 11pt, fill: papel)[I]
})))

// ── CONTRACUBIERTA: limpia; solo editorial, colección, lema y código de barras, abajo sobre el agua ──
#let bx = {BX}in
#let by = {BY}in
#place(top + left, dx: bx - 0.12in, dy: by + 0.12in, rect(width: 3.15in, height: 0.78in, fill: rgb(30, 26, 28, 90), radius: 1.5mm))
#place(top + left, dx: bx, dy: by + 0.22in, box(width: 3.2in, {
  set par(first-line-indent: 0pt, leading: 0.55em)
  text(font: "Cormorant Garamond", style: "italic", size: 13pt, fill: papel)[Hay libros que merecen ser custodiados.]
  linebreak()
  text(font: "Cinzel", size: 7.2pt, tracking: 0.16em, fill: rgb("#D9B26A"))[BIBLIOTHECA ARCANA · I]
  linebreak()
  text(font: "Cinzel", size: 7.2pt, tracking: 0.16em, fill: papel)[EL GABINETE NEGRO]
}))
// Código de barras según KDP: 100 % negro (K), fondo blanco sólido, 2 × 1,2 in (tamaño sugerido), horizontal,
// ≥ 0,25 in de bordes y lomo. Barras dibujadas como rectángulos vectoriales en negro K puro.
#let K = cmyk(0%, 0%, 0%, 100%)
#let lw2 = 2in
#let lh2 = 1.2in
#let ex = {CX2}in - lw2
#let ey = {CY2}in - lh2
#place(top + left, dx: ex, dy: ey, rect(width: lw2, height: lh2, fill: cmyk(0%, 0%, 0%, 0%)))
#place(top + left, dx: ex, dy: ey + 0.06in, box(width: lw2, align(center, text(font: "Libertinus Serif", size: 8pt, fill: K)[ISBN 979-8-15236-267-1])))
#let mod = 1.6in / 95
#let bx0 = ex + (lw2 - 95 * mod) / 2
#let by0 = ey + 0.24in
#let barras = "{BARRAS}"
#for (i, c) in barras.clusters().enumerate() {
  if c == "1" {
    let largo = if i < 3 or (i >= 45 and i < 50) or i >= 92 { 0.78in } else { 0.7in }
    place(top + left, dx: bx0 + i * mod, dy: by0, rect(width: mod + 0.05pt, height: largo, fill: K))
  }
}
#let dig(x, t) = place(top + left, dx: bx0 + x * mod - 0.5in, dy: by0 + 0.71in, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 9pt, tracking: 0.08em, fill: K, t))))
#place(top + left, dx: bx0 - 0.13in, dy: by0 + 0.71in, text(font: "Libertinus Serif", size: 9pt, fill: K)[9])
#dig(24, [798152])
#dig(71, [362671])
"""

def main():
    ancho_pan = panorama()                       # en píxeles del panorama original reajustado
    desp = ancho_pan - 2211                      # cambio del hueco del lomo respecto al panorama original
    k = W / ancho_pan                            # pulgadas por píxel del panorama reajustado (≈ 1 / PPI_PAN)
    valores = dict(W=W, H=H, XL=XL, LOMO=LOMO, V=V,
                   TX=(1667 + desp) * k, TY=288 * k,               # centro de la cartela (bajada 85 px y centrada en la cara)
                   BX=V + 0.5, BY=V + 7.2,                        # lema y sellos, abajo a la izquierda, sobre el agua
                   CX2=V + 0.5 + 2.0, CY2=V + 10 - 0.4)            # código de barras, abajo a la izquierda (el gato ocupa la derecha)
    import subprocess
    L=['0001101','0011001','0010011','0111101','0100011','0110001','0101111','0111011','0110111','0001011']
    G=['0100111','0110011','0011011','0100001','0011101','0111001','0000101','0010001','0001001','0010111']
    R=['1110010','1100110','1101100','1000010','1011100','1001110','1010000','1000100','1001000','1110100']
    PAR=['LLLLLL','LLGLGG','LLGGLG','LLGGGL','LGLLGG','LGGLLG','LGGGLL','LGLGLG','LGLGGL','LGGLGL']
    cod='9798152362671'; bar='101'+''.join((L if p=='L' else G)[int(c)] for c,p in zip(cod[1:7],PAR[int(cod[0])]))+'01010'+''.join(R[int(c)] for c in cod[7:])+'101'
    src = TYP.replace('{BARRAS}', bar)
    for c, v in valores.items(): src = src.replace("{" + c + "}", f"{v:.5f}")
    p = AQUI / "cubierta_d.typ"; p.write_text(src, encoding="utf-8")
    F = [str(RAIZ / "fuentes")]
    (AQUI / "carmilla_iluminada_cubierta_tapa_dura_KDP.pdf").write_bytes(typst.compile(str(p), root=str(AQUI), font_paths=F))
    png = typst.compile(str(p), root=str(AQUI), font_paths=F, format="png", ppi=60)
    Image.open(io.BytesIO(png)).convert("RGB").save(RAIZ / "informes/2026-12-07_vistas/carmilla_cubierta_D.jpg", quality=88)
    print(f"{W:.3f} × {H:.3f} in · lomo {LOMO:.3f} in ({PAG} págs.) · cartela: título a {valores['TY'] - 0.36 - V:.3f} in de la cabeza")

if __name__ == "__main__":
    main()
