#!/usr/bin/env python3
"""Cubierta C · ilustrada a todo color de lado a lado (decisión del responsable, 17-12-2026).

Tapas de papel color marfil con un panel ilustrado en cada cara (estilo «boj iluminado» de la casa, generado con la API
de OpenAI: ilustraciones/cubierta_c/), lomo compuesto con los hierros de la casa en granza y el gato negro de la orla.
Todo el texto es tipográfico (Typst) y vectorial: título en la cartela vacía de la ilustración, el camafeo de Mircalla
en el lugar de la luna (donde se pega el engaste de bronce), sinopsis y código de barras propio en el panel de la
contracubierta.

Uso: python3 cubierta_c.py [páginas]   → carmilla_iluminada_cubierta_tapa_dura_KDP.pdf (+ vista JPG)
"""
import io, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
import typst

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
RAIZ = PROY.parents[1]
PAG = int(sys.argv[1]) if len(sys.argv) > 1 else 290
LOMO = round(0.189 + 0.00235 * PAG, 3)          # fórmula que reproduce exacta la plantilla de KDP (270 págs. → 0,823)
V, TAPA, BIS = 0.7085, 7.0785, 0.394
W, H = 2 * V + 2 * TAPA + LOMO, 10 + 2 * V
XL = V + TAPA; XF = XL + LOMO
CW = TAPA - BIS                                  # cara visible de cada tapa (sin bisagra)
MARGEN = 0.25                                    # el panel queda a 0,25 in de pliegues y bisagra
PW = CW - 2 * MARGEN; PH = PW * 1536 / 1024; PY = V + (10 - PH) / 2
PX_C = V + MARGEN                                # panel de la contracubierta
PX_P = XF + BIS + MARGEN                         # panel de la portada
S = PW / 1024                                    # pulgadas por píxel de la ilustración original
PAPEL = (241, 220, 189)
GRANZA = (142, 27, 36)
TMP = AQUI / "_c"; TMP.mkdir(exist_ok=True)

def fondo():
    """Papel marfil con grano suave para tapas, lomo, bisagras y vueltas (150 ppp basta: es casi liso)."""
    p = 150; w, h = int(W * p), int(H * p); rng = np.random.default_rng(4)
    def ruido(e): return np.asarray(Image.fromarray((rng.random((h // e + 1, w // e + 1)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(float) / 255
    n = 0.94 + 0.04 * ruido(40) + 0.02 * ruido(3)
    a = np.array(PAPEL, float)[None, None, :] * n[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype("uint8")).save(TMP / "papel.jpg", quality=92)

def panel(nombre):
    """Ilustración ampliada ×2,6 (≈ 430 ppp en el panel) con los bordes fundidos en el papel."""
    im = Image.open(PROY / f"ilustraciones/cubierta_c/{nombre}.png").convert("RGB")
    im = im.resize((im.width * 26 // 10, im.height * 26 // 10), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 60, 2))
    a = np.asarray(im).astype(float)
    borde = np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3), a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)]), axis=0)
    a = a * (np.array(PAPEL) / borde)[None, None, :]             # mismo tono de papel que las tapas
    h, w = a.shape[:2]; f = 40
    yy, xx = np.mgrid[0:h, 0:w]; d = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]).astype(float)
    al = np.clip(d / f, 0, 1)
    rgba = np.dstack([np.clip(a, 0, 255), al * 255]).astype("uint8")
    Image.fromarray(rgba, "RGBA").save(TMP / f"{nombre}.png")

def hierros():
    """Hierros de la casa (máscaras blancas) teñidos en granza para el lomo; gato de la orla; sello en granza."""
    D = AQUI / "dorados"
    for n in ("m_luna", "m_llave", "m_rosa", "m_polilla"):
        m = Image.open(D / f"{n}.png").convert("RGBA"); al = m.split()[3]
        c = Image.new("RGBA", m.size, GRANZA + (0,)); c.putalpha(al); c.save(TMP / f"{n}_granza.png")
    g = Image.open(AQUI / "orla_2048.jpg").convert("RGB").crop((40, 2420, 640, 3010))
    a = np.asarray(g).astype(float); a = a * (np.array(PAPEL) / np.median(a[:8].reshape(-1, 3), axis=0))[None, None, :]
    g = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    m = Image.new("L", g.size, 0); ImageDraw.Draw(m).ellipse((10, 10, g.width - 10, g.height - 10), fill=255)
    g.putalpha(m.filter(ImageFilter.GaussianBlur(18))); g.save(TMP / "gato.png")
    svg = (RAIZ / "colecciones/recursos/sello-casa/sello_casa_vector.svg").read_text().replace('fill="#000"', 'fill="#8E1B24"')
    (TMP / "sello_granza.svg").write_text(svg)

TYP = r"""
#let W = {W}in
#let H = {H}in
#set page(width: W, height: H, margin: 0pt, background: image("_c/papel.jpg", width: W, height: H))
#set text(lang: "es")
#let granza = rgb("#8E1B24")
#let tinta = rgb("#1E1416")
#let sepia = rgb("#5B4636")
#let s = {S}in
// ── paneles ilustrados ──
#place(top + left, dx: {PX_C}in, dy: {PY}in, image("_c/C_contra.png", width: {PW}in))
#place(top + left, dx: {PX_P}in, dy: {PY}in, image("_c/C_portada.png", width: {PW}in))

// ── PORTADA: título en la cartela (interior ≈ 270-730 × 140-265 px; centro 500, 203) ──
#let cx = {PX_P}in + 500 * s
#let cy = {PY}in + 214 * s
#place(top + left, dx: cx - 1.6in, dy: cy - 0.33in, box(width: 3.2in, height: 0.66in, align(center + horizon, {
  text(font: "Cinzel", size: 7pt, tracking: 0.3em, fill: sepia)[J. SHERIDAN LE FANU]
  v(-1.2mm)
  box({
    set text(font: "Cormorant Garamond", weight: "bold", top-edge: "cap-height", bottom-edge: "baseline")
    let r = [#text(size: 42pt)[C]#text(size: 32pt, tracking: 0.02em)[armilla]]
    place(move(dx: 1.1pt, dy: 1.1pt, text(fill: rgb("#C99A3A"), r)))
    text(fill: granza, stroke: 0.3pt + tinta, r)
  })
  v(-0.8mm)
  text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: tinta)[y los casos del doctor Hesselius]
})))

// ── PORTADA: camafeo en el lugar de la luna (centro 512, 574 px) ──
#let mx = {PX_P}in + 512 * s
#let my = {PY}in + 574 * s
#place(top + left, dx: mx - 24mm, dy: my - 30mm, ellipse(width: 48mm, height: 60mm, fill: rgb(40, 14, 18), stroke: 1.2pt + rgb("#A8823A")))
#place(top + left, dx: mx - 21.5mm, dy: my - 27mm, ellipse(width: 43mm, height: 54mm, stroke: 0.8pt + rgb("#A8823A")))
#place(top + left, dx: mx - 15.5mm, dy: my - 20.5mm, image("_c/camafeo.png", width: 31mm, height: 41mm))

// ── CONTRACUBIERTA: panel vacío (interior seguro ≈ 165-845 × 1118-1392 px) ──
#let bx = {PX_C}in + 172 * s
#let by = {PY}in + 1122 * s
#let bw = 666 * s
#let bh = 266 * s
#place(top + left, dx: bx, dy: by, box(width: bw, {
  set par(justify: true, leading: 0.48em, spacing: 0.55em, first-line-indent: 0pt)
  set text(font: "Libertinus Serif", size: 8.8pt, fill: tinta, hyphenate: true)
  align(center, text(font: "Cinzel", size: 7.2pt, tracking: 0.14em, fill: granza)[UNA INVITADA LLEGA AL SCHLOSS UNA NOCHE DE LUNA])
  [En un castillo de Estiria, una muchacha recibe a una invitada que llega tras un accidente de carruaje: bella, lánguida,
  imprevisible… y demasiado parecida a un retrato pintado en 1698. _Carmilla_ (1872), veinticinco años antes que
  _Drácula_, junto a los casos del doctor Hesselius. Ilustraciones de Kazimir Vóronov.]
}))
#place(top + left, dx: bx, dy: by + bh - 0.42in, box(width: bw - 1.55in, {
  set par(first-line-indent: 0pt, leading: 0.5em)
  text(font: "Cormorant Garamond", style: "italic", size: 10.5pt, fill: granza)[Hay libros que merecen ser custodiados.]
  linebreak()
  text(font: "Cinzel", size: 6.8pt, tracking: 0.12em, fill: sepia)[BIBLIOTHECA ARCANA · I]
}))
// código de barras propio (EAN-13 del ISBN) en una etiqueta clara, abajo a la derecha del panel
#let lw2 = 1.45in
#let lh2 = 0.78in
#let ex = bx + bw - lw2
#let ey = by + bh - lh2
#place(top + left, dx: ex, dy: ey, rect(width: lw2, height: lh2, fill: rgb("#FBF8F1"), stroke: 0.6pt + sepia, radius: 0.6mm))
#place(top + left, dx: ex, dy: ey + 0.05in, box(width: lw2, align(center, text(font: "Libertinus Serif", size: 7pt, fill: black)[ISBN 9798152362671])))
#let bcw = 1.25in
#place(top + left, dx: ex + (lw2 - bcw) / 2, dy: ey + 0.17in, image("isbn_ean13.svg", width: bcw))
#let dig(x, t) = place(top + left, dx: ex + (lw2 - bcw) / 2 + x * bcw / 117 - 0.5in, dy: ey + 0.17in + 41 * bcw / 117, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 7pt, tracking: 0.06em, fill: black, t))))
#dig(6, [9])
#dig(35, [798152])
#dig(72, [362671])

// ── LOMO ──
#let xl = {XL}in
#let lw = {LOMO}in
#let V = {V}in
#let c(y, cuerpo) = place(top + left, dx: xl, dy: V + y, box(width: lw, align(center, cuerpo)))
#for y in (0.28in, 9.72in) {
  place(top + left, dx: xl + 0.07in, dy: V + y, line(length: lw - 0.14in, stroke: 1.2pt + granza))
  place(top + left, dx: xl + 0.07in, dy: V + y + 1.6mm, line(length: lw - 0.14in, stroke: 0.6pt + granza))
}
#c(0.45in, image("_c/m_luna_granza.png", width: lw * 0.5))
#place(top + left, dx: xl + 0.12in, dy: V + 1.2in, rect(width: lw - 0.24in, height: 4.6in, stroke: 0.9pt + granza))
#place(top + left, dx: xl + 0.155in, dy: V + 1.235in, rect(width: lw - 0.31in, height: 4.53in, stroke: 0.5pt + granza))
#place(top + left, dx: xl, dy: V + 1.2in, box(width: lw, height: 4.6in, align(center + horizon,
  rotate(90deg, reflow: true, {
    text(font: "Cinzel", weight: "bold", size: 17pt, tracking: 0.12em, fill: granza)[CARMILLA]
    h(10pt); text(size: 9pt, fill: sepia)[·]; h(10pt)
    text(font: "Cinzel", size: 9pt, tracking: 0.1em, fill: tinta)[J. S. LE FANU]
  }))))
#c(6.05in, image("_c/m_llave_granza.png", width: lw * 0.36))
#c(6.75in, image("_c/m_polilla_granza.png", width: lw * 0.5))
#c(7.85in, text(font: "Cinzel", size: 7pt, tracking: 0.05em, fill: granza)[BIBLIOTHECA\ ARCANA])
#c(8.2in, text(font: "Cinzel", weight: "bold", size: 12pt, fill: granza)[I])
#c(8.62in, image("_c/sello_granza.svg", width: lw * 0.72))
"""

def main():
    fondo(); panel("C_portada"); panel("C_contra"); hierros()
    import shutil; shutil.copy(PROY / "coleccionista/camafeo_mircalla_30x40.png", TMP / "camafeo.png")
    src = TYP
    for k, v in dict(W=W, H=H, S=S, PX_C=PX_C, PX_P=PX_P, PY=PY, PW=PW, XL=XL, LOMO=LOMO, V=V).items():
        src = src.replace("{" + k + "}", f"{v:.5f}")
    p = AQUI / "cubierta_c.typ"; p.write_text(src, encoding="utf-8")
    F = [str(RAIZ / "fuentes")]
    (AQUI / "carmilla_iluminada_cubierta_tapa_dura_KDP.pdf").write_bytes(typst.compile(str(p), root=str(AQUI), font_paths=F))
    png = typst.compile(str(p), root=str(AQUI), font_paths=F, format="png", ppi=60)
    Image.open(io.BytesIO(png)).convert("RGB").save(RAIZ / "informes/2026-12-07_vistas/carmilla_cubierta_C.jpg", quality=88)
    print(f"{W:.3f} × {H:.3f} in · lomo {LOMO:.3f} in ({PAG} págs.) · camafeo: {(W - V) - (PX_P + 512 * S):.3f} in del canto, "
          f"{(PY + 574 * S) - V:.3f} in de la cabeza")

if __name__ == "__main__":
    main()
