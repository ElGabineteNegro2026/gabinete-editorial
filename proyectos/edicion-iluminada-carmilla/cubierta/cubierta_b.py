#!/usr/bin/env python3
"""Cubierta B (tela granza con dorados), Carmilla edición iluminada · tapa dura KDP 7 × 10 in.

Tres capas a 300 ppp: tela (procedural) + base (Typst: tejuelos, nervios, camafeo impreso) + dorado (Typst: máscara
blanca de todos los elementos dorados, tratada aquí como una estampación en oro viejo: una sola luz suave en toda la
cubierta, tres tonos muy próximos, el grano de la tela visible a través del oro, un leve hundido en el borde superior de
cada trazo y pequeñas faltas de oro). Criterios: informe de encuadernación de lujo (12-12-2026).

Uso: python3 cubierta_b.py [páginas]   → carmilla_iluminada_cubierta_B_tela_PROVISIONAL.pdf
"""
import io, sys
from pathlib import Path
import numpy as np
from PIL import Image
import typst

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from cubierta_archivo_arcano import bucaran

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
PAG = int(ARGS[0]) if ARGS else 290
NEGRO = "--negro" in sys.argv          # variante en tela negra
PPI = 400                             # 400 ppp: dorados y textos pequeños del lomo más limpios
LOMO = 0.823 if PAG == 270 else round(0.189 + 0.00235 * PAG, 3)   # 270 págs.: plantilla de KDP (0,823); resto: fórmula que la reproduce exacta
V, TAPA, BIS = 0.7085, 7.0785, 0.394     # plantilla de KDP: 16,397 × 11,417 in
W, H = 2 * V + 2 * TAPA + LOMO, 10 + 2 * V
XL = V + TAPA                         # comienzo del lomo
XF = XL + LOMO                        # borde del lomo en la tapa delantera
CARA_F = XF + BIS                     # cara visible delantera (sin bisagra)
CARA_W = TAPA - BIS
CX = W - V - 85 / 25.4                # centro del camafeo: 85 mm del canto…
CY = V + 127 / 25.4                   # …y 127 mm de la cabeza
TELA = np.array([30, 27, 29.]) if NEGRO else np.array([80, 22, 28.])   # negro / granza oscura, poco saturada

GEO = f"""
#let W = {W}in
#let H = {H}in
#let V = {V}in
#let XL = {XL}in
#let LOMO = {LOMO}in
#let XF = {XF}in
#let CF = {CARA_F}in
#let CW = {CARA_W}in
#let CX = {CX}in
#let CY = {CY}in
#let BIS = {BIS}in
#let mm = 1mm
"""

# ── capa base: lo que no es dorado ──
BASE = GEO + r"""
#set page(width: W, height: H, margin: 0pt, fill: none)
// nervios del lomo: sombra suave, sin bisel
#let nervios = (0.95in, 2.35in, 4.2in, 6.05in, 7.9in)
#for y in nervios {
  place(top + left, dx: XL, dy: V + y, rect(width: LOMO, height: 3.2mm,
    fill: gradient.linear(rgb(0, 0, 0, 90), rgb(255, 230, 220, 28), rgb(0, 0, 0, 110), angle: 90deg)))
}
// tejuelos de piel negra (título) y granza oscura (autor)
#let tejuelo(y, h, c) = place(top + left, dx: XL + 0.06in, dy: V + y, rect(width: LOMO - 0.12in, height: h, fill: c, radius: 0.4mm))
#tejuelo(1.12in, 1.05in, rgb(20, 14, 15))
#tejuelo(4.37in, 1.5in, rgb(46, 12, 17))
// camafeo impreso: fondo oscuro y retrato (el marco es dorado)
#place(top + left, dx: CX - 23mm, dy: CY - 29mm, ellipse(width: 46mm, height: 58mm, fill: rgb(32, 9, 12)))
// código de barras propio (ISBN 9798152362671) en una etiqueta de papel dentro del marco de la contracubierta.
// En KDP hay que marcar que la cubierta ya incluye el código de barras, para que no añada el suyo abajo a la derecha.
#let BX = V + (CW - 2.05in) / 2
#let BY = V + 7.55in
#place(top + left, dx: BX, dy: BY, rect(width: 2.05in, height: 1.0in, fill: rgb("#FBF8F1"), radius: 0.6mm))
#place(top + left, dx: BX, dy: BY + 0.09in, box(width: 2.05in, align(center, text(font: "Libertinus Serif", size: 7.5pt, tracking: 0.08em, fill: black)[ISBN 9798152362671])))
#place(top + left, dx: BX + (2.05in - 1.72in) / 2, dy: BY + 0.27in, image("isbn_ean13.svg", width: 1.72in))
#let dig(x, t) = place(top + left, dx: BX + (2.05in - 1.72in) / 2 + x * 1.72in / 117 - 0.5in, dy: BY + 0.27in + 41 * 1.72in / 117, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 8.5pt, tracking: 0.1em, fill: black, t))))
#dig(6, [9])
#dig(11 + 3 + 21, [798152])
#dig(11 + 50 + 21, [362671])
#place(top + left, dx: CX - 15.5mm, dy: CY - 20.5mm, image("../coleccionista/camafeo_mircalla_30x40.png", width: 31mm, height: 41mm))
"""

# ── capa de oro: todo en blanco sobre negro (máscara) ──
ORO = GEO + r"""
#set page(width: W, height: H, margin: 0pt, fill: black)
#let b = white
#set text(fill: b)
#let rombo(s) = box(baseline: -0.5pt, polygon(fill: b, (0pt, s/2), (s/2, 0pt), (s, s/2), (s/2, s)))
#let D = "dorados/"
// marco de una tapa: filete grueso y fino, orla de encaje en cabeza y pie, filete interior, esquinas en abanico
#let marco(x0, w) = {
  let y0 = V
  let m = 0.36in
  place(top + left, dx: x0 + m, dy: y0 + m, rect(width: w - 2 * m, height: 10in - 2 * m, stroke: 2.2pt + b))
  place(top + left, dx: x0 + m + 2.4mm, dy: y0 + m + 2.4mm, rect(width: w - 2 * m - 4.8mm, height: 10in - 2 * m - 4.8mm, stroke: 0.8pt + b))
  // encaje (rueda) en cabeza y pie, entre filetes
  let ew = w - 2 * m - 26mm
  for yy in (y0 + m + 4.6mm, y0 + 10in - m - 4.6mm - 3.6mm) {
    place(top + left, dx: x0 + m + 13mm, dy: yy, box(width: ew, height: 3.6mm, clip: true,
      stack(dir: ltr, ..range(14).map(_ => image(D + "m_encaje.png", height: 3.6mm)))))
  }
  let mi = m + 9.5mm
  place(top + left, dx: x0 + mi, dy: y0 + mi, rect(width: w - 2 * mi, height: 10in - 2 * mi, stroke: 0.8pt + b))
  // esquinas en abanico (quedan bajo los esquineros metálicos en la edición de coleccionista)
  let e = 17mm
  for (dx, dy, r) in ((0mm, 0mm, 0deg), (w - 2 * m - e, 0mm, 90deg), (w - 2 * m - e, 10in - 2 * m - e, 180deg), (0mm, 10in - 2 * m - e, 270deg)) {
    place(top + left, dx: x0 + m + 2.4mm + dx, dy: y0 + m + 2.4mm + dy, rotate(r, image(D + "m_esquina.png", width: e - 4.8mm)))
  }
}
#marco(CF, CW)
#marco(V, CW)

// ── TAPA DELANTERA ──
#let fila(y, cuerpo) = place(top + left, dx: CF, dy: V + y, box(width: CW, align(center, cuerpo)))
#fila(1.06in, text(font: "Cinzel", size: 10pt, tracking: 0.36em)[J. SHERIDAN LE FANU])
#fila(1.32in, text(font: "Cinzel", weight: "bold", size: 40pt, tracking: 0.12em)[CARMILLA])
#fila(1.98in, text(font: "Cormorant Garamond", style: "italic", size: 15pt, tracking: 0.02em)[y los casos del doctor Hesselius])
#fila(2.27in, box(grid(columns: 5, column-gutter: 4pt, align: horizon,
  line(length: 15mm, stroke: 0.8pt + b), rombo(4pt), image(D + "m_rosa.png", height: 4.2mm), rombo(4pt), line(length: 15mm, stroke: 0.8pt + b))))
// plancha central alrededor del camafeo y filete oval del retrato
#place(top + left, dx: CX - 43mm, dy: CY - 62mm, image(D + "m_centro.png", width: 86mm, height: 124mm))
#place(top + left, dx: CX - 25mm, dy: CY - 31mm, ellipse(width: 50mm, height: 62mm, stroke: 1.4pt + b))
#place(top + left, dx: CX - 21mm, dy: CY - 27mm, ellipse(width: 42mm, height: 54mm, stroke: 0.8pt + b))
#fila(8.72in, text(font: "Cinzel", size: 8pt, tracking: 0.42em)[BIBLIOTHECA ARCANA · I])

// ── LOMO ──
#let nervios = (0.95in, 2.35in, 4.2in, 6.05in, 7.9in)
#for y in nervios {
  // filetes dentro de la zona segura del lomo de KDP (0,065 in a cada lado del pliegue)
  place(top + left, dx: XL + 0.07in, dy: V + y - 1.1mm, line(length: LOMO - 0.14in, stroke: 0.7pt + b))
  place(top + left, dx: XL + 0.07in, dy: V + y + 4.3mm, line(length: LOMO - 0.14in, stroke: 0.7pt + b))
}
#let centro-lomo(y, cuerpo) = place(top + left, dx: XL, dy: V + y, box(width: LOMO, align(center, cuerpo)))
#let lx = 0.06in
#for (y, h) in ((1.12in, 1.05in), (4.37in, 1.5in)) {
  place(top + left, dx: XL + lx + 0.8mm, dy: V + y + 0.8mm, rect(width: LOMO - 2 * lx - 1.6mm, height: h - 1.6mm, stroke: 0.8pt + b))
}
#centro-lomo(1.48in, text(font: "Cinzel", weight: "bold", size: 7.4pt, tracking: 0.03em)[CARMILLA])
#centro-lomo(1.74in, rombo(3.5pt))
#centro-lomo(4.6in, text(font: "Cinzel", size: 7pt, tracking: 0.05em)[J. S.])
#centro-lomo(4.85in, text(font: "Cinzel", size: 7.4pt, tracking: 0.06em)[LE FANU])
#centro-lomo(5.2in, text(font: "Cormorant Garamond", style: "italic", size: 8pt)[Hesselius])
#for (y, t) in ((0.25in, "m_luna.png"), (2.88in, "m_llave.png"), (6.55in, "m_polilla.png")) {
  centro-lomo(y, image(D + t, width: LOMO * 0.62))
}
#centro-lomo(8.32in, text(font: "Cinzel", size: 7pt, tracking: 0.12em)[1872])
#centro-lomo(8.62in, image(D + "m_rosa.png", width: LOMO * 0.34))
#centro-lomo(9.12in, text(font: "Cinzel", size: 7pt, tracking: 0.01em)[EL GABINETE\ NEGRO])

// ── CONTRACUBIERTA: solo ornamento (la sinopsis va en la ficha del producto) ──
#let cxb = V + CW / 2
#place(top + left, dx: V + (CW - 2.05in) / 2 - 1.2mm, dy: V + 7.55in - 1.2mm, rect(width: 2.05in + 2.4mm, height: 1.0in + 2.4mm, stroke: 0.8pt + b, radius: 1mm))
#place(top + left, dx: V, dy: V + 7.15in, box(width: CW, align(center, text(font: "Cormorant Garamond", style: "italic", size: 13pt)[Hay libros que merecen ser custodiados])))
#place(top + left, dx: cxb - 0.85in, dy: V + 5in - 0.85in, image("../../../colecciones/recursos/sello-casa/sello_casa_vector.svg", width: 1.7in))
#place(top + left, dx: V, dy: V + 3.25in, box(width: CW, align(center, box(grid(columns: 5, column-gutter: 4pt, align: horizon,
  line(length: 12mm, stroke: 0.8pt + b), rombo(4pt), image(D + "m_luna.png", height: 5mm), rombo(4pt), line(length: 12mm, stroke: 0.8pt + b))))))
"""

def render(src, nombre):
    p = AQUI / nombre
    p.write_text(src, encoding="utf-8")
    png = typst.compile(str(p), root=str(RAIZ), font_paths=[str(RAIZ / "fuentes")], format="png", ppi=PPI)
    return Image.open(io.BytesIO(png))

def main():
    w, h = round(W * PPI), round(H * PPI)
    # tela
    t = np.asarray(bucaran(w, h, oscuro=1.0, semilla=11).convert("L")).astype(float)
    L = t / np.median(t); L = 1 + (L - 1) * 0.55
    tela = L[..., None] * TELA
    # base
    base = render(BASE.replace("rgb(20, 14, 15)", "rgb(96, 20, 30)" if NEGRO else "rgb(20, 14, 15)")
                      .replace("rgb(46, 12, 17)", "rgb(14, 12, 13)" if NEGRO else "rgb(46, 12, 17)"), "_capa_base.typ").convert("RGBA").resize((w, h))
    b = np.asarray(base).astype(float); a = b[..., 3:4] / 255
    img = tela * (1 - a) + b[..., :3] * a
    # grano de piel en los tejuelos (la textura de la tela se deja ver un poco)
    # oro
    m = np.asarray(render(ORO.replace('image("../../../colecciones/recursos/sello-casa/sello_casa_vector.svg"',
                                      'image("../../../colecciones/recursos/sello-casa/sello_casa_blanco.svg"'),
                          "_capa_oro.typ").convert("L").resize((w, h))).astype(float) / 255
    rng = np.random.default_rng(3)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    luz = 0.5 + 0.5 * np.cos((xx / w - 0.62) * 2.2 + (yy / h - 0.3) * 1.4)      # una sola luz suave y grande
    def ruido(e):
        return np.asarray(Image.fromarray((rng.random((max(2, h // e), max(2, w // e))) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(float) / 255
    tono = luz * 0.75 + ruido(180) * 0.25
    c1, c2, c3 = np.array([118, 88, 44.]), np.array([168, 132, 70.]), np.array([204, 172, 104.])   # oro viejo, 3 tonos
    oro = np.where(tono[..., None] < 0.5, c1 + (c2 - c1) * (tono[..., None] / 0.5), c2 + (c3 - c2) * ((tono[..., None] - 0.5) / 0.5))
    oro = oro * (0.82 + 0.18 * np.clip(L, 0.6, 1.4)[..., None] / 1.4) * 1.08            # grano de la tela a través del oro
    arriba = np.roll(m, max(2, PPI // 150), axis=0); borde = np.clip(m - arriba, 0, 1)                    # hundido: borde superior más oscuro
    oro = oro * (1 - 0.32 * borde[..., None])
    faltas = (ruido(2) > 0.95) & (ruido(9) > 0.66)                                        # pequeñas faltas de oro
    ma = m * np.where(faltas, 0.6, 1.0)
    img = img * (1 - ma[..., None]) + oro * ma[..., None]
    out = Image.fromarray(np.clip(img, 0, 255).astype("uint8"))
    SUF = "_negro" if NEGRO else "_granza"
    out.save(AQUI / f"cubierta_B{SUF}_300ppp.png", dpi=(PPI, PPI))
    pdf = typst.compile(str(_envoltorio(f"cubierta_B{SUF}_300ppp.png")), root=str(AQUI))
    (AQUI / ("carmilla_iluminada_cubierta_tapa_dura_KDP.pdf" if NEGRO else f"carmilla_iluminada_cubierta_B{SUF}_PROVISIONAL.pdf")).write_bytes(pdf)
    print(f"{W:.3f} × {H:.3f} in · lomo {LOMO:.3f} in ({PAG} págs.)")

def _envoltorio(png):
    p = AQUI / "_envoltorio.typ"
    p.write_text(f'#set page(width: {W}in, height: {H}in, margin: 0pt)\n#image("{png}", width: 100%)\n')
    return p

if __name__ == "__main__":
    main()
