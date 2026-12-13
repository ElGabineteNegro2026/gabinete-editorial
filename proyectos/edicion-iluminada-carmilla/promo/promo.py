#!/usr/bin/env python3
"""Imágenes de preventa de *Carmilla* (edición iluminada y pack de coleccionista).

Todo lo que aparece del producto sale de los archivos reales del diseño (cubierta, canto impreso, carta, amuleto,
sello de la caja); la IA solo ha generado los fondos (fondos/). El engaste y los esquineros se dibujan de forma
aproximada: las imágenes llevan la nota «Prototipo digital».
Uso: python3 promo.py   → promo/salida/*.jpg
"""
import io, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import typst

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
RAIZ = PROY.parents[1]
FUENTES = RAIZ / "fuentes"
OUT = AQUI / "salida"; OUT.mkdir(exist_ok=True)
CINZEL = str(FUENTES / "Cinzel.ttf"); CORM = str(FUENTES / "CormorantGaramond-Italic.ttf")
ORO = (201, 166, 98); CREMA = (238, 228, 205)

# ── cubierta real (400 ppp) ──
P = 400
V, TAPA, BIS = 0.709, 7.0785, 0.394
LOMO = 0.189 + 0.00235 * 270
CUB = Image.open(PROY / "cubierta/cubierta_B_negro_300ppp.png").convert("RGB")
XL = V + TAPA; XF = XL + LOMO; WCUB = 2 * V + 2 * TAPA + LOMO
FRENTE = CUB.crop((int(XF * P), int(V * P), int((WCUB - V) * P), int((V + 10) * P)))   # cara delantera (con bisagra)
LOMO_IMG = CUB.crop((int(XL * P), int(V * P), int(XF * P), int((V + 10) * P)))

def mm(px_por_mm, v): return int(round(v * px_por_mm))

def coleccionista(frente):
    """Engaste de bronce con cabujón sobre el camafeo y esquineros metálicos (aproximación)."""
    f = frente.convert("RGBA"); w, h = f.size; k = w / (TAPA * 25.4)          # px por mm
    cx = w - 85 * k; cy = 127 * k
    capa = Image.new("RGBA", f.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    def bronce(t): return (int(104 + 64 * t), int(76 + 50 * t), int(40 + 30 * t), 255)   # bronce envejecido
    # engaste: aro con perlado y cuatro remates
    for i in range(10):
        t = i / 9; ex, ey = 22.5 * k - i * 0.22 * k, 28 * k - i * 0.22 * k
        d.ellipse((cx - ex, cy - ey, cx + ex, cy + ey), outline=bronce(0.4 + 0.6 * math.sin(t * math.pi)), width=max(1, int(0.25 * k)))
    for a in range(0, 360, 9):
        r = math.radians(a); px, py = cx + 19.6 * k * math.cos(r), cy + 24.9 * k * math.sin(r)
        d.ellipse((px - 0.7 * k, py - 0.7 * k, px + 0.7 * k, py + 0.7 * k), fill=bronce(0.8))
    for ang in (90, 270, 0, 180):
        r = math.radians(ang); px, py = cx + 23.5 * k * math.cos(r), cy + 29 * k * math.sin(r)
        d.regular_polygon((px, py, 2.6 * k), 4, fill=bronce(0.7), outline=bronce(0.3))
    # cabujón: reflejo del cristal
    brillo = Image.new("L", f.size, 0); db = ImageDraw.Draw(brillo)
    db.ellipse((cx - 11 * k, cy - 18 * k, cx + 2 * k, cy - 6 * k), fill=70)
    brillo = brillo.filter(ImageFilter.GaussianBlur(3 * k))
    capa = Image.alpha_composite(capa, Image.merge("RGBA", (Image.new("L", f.size, 255),) * 3 + (brillo,)))
    # esquineros (22 mm de pata), con borde festoneado
    for (sx, sy) in ((-1, 1), (-1, -1)):          # solo las esquinas exteriores (canto delantero)
        ox = 0 if sx > 0 else w; oy = 0 if sy > 0 else h
        pts = [(ox, oy), (ox + sx * 22 * k, oy), (ox + sx * 15 * k, oy + sy * 7 * k), (ox + sx * 7 * k, oy + sy * 15 * k), (ox, oy + sy * 22 * k)]
        d2 = ImageDraw.Draw(capa)
        d2.polygon(pts, fill=bronce(0.55)); d2.line(pts[1:4] + [pts[4]], fill=bronce(1.0), width=max(1, int(0.5 * k)))
    sombra = capa.split()[3].filter(ImageFilter.GaussianBlur(1.2 * k)).point(lambda v: v * 0.6)
    base = Image.alpha_composite(f, Image.merge("RGBA", (Image.new("L", f.size, 0),) * 3 + (sombra,)).transform(f.size, Image.AFFINE, (1, 0, -0.8 * k, 0, 1, -1.0 * k)))
    return Image.alpha_composite(base, capa).convert("RGB")

def coefs(src, dst):
    """Coeficientes de transformación de perspectiva de PIL (dst → src)."""
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

def warp(img, quad, size):
    w, h = img.size
    out = img.convert("RGBA").transform(size, Image.PERSPECTIVE, coefs([(0, 0), (w, 0), (w, h), (0, h)], quad), Image.BICUBIC)
    return out

def canto(alto_px, ancho_px):
    """Canto delantero real: color de borde de cada hoja del interior (banda granza y pestañas de cada relato)."""
    pdf = PROY / "interior/edicion-iluminada-carmilla_iluminada_7x10.pdf"
    import pypdfium2  # noqa (no siempre disponible)
    raise RuntimeError

def canto_desde_pngs(alto_px, ancho_px):
    import subprocess, tempfile, glob
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["pdftoppm", "-r", "30", "-png", str(PROY / "interior/edicion-iluminada-carmilla_iluminada_7x10.pdf"), str(tmp / "p")], check=True)
    f = sorted(glob.glob(str(tmp / "p-*.png"))); cols = []
    b = round(0.125 * 30); rng = np.random.default_rng(2)
    for i in range(0, len(f) - 1, 2):
        a1 = np.asarray(Image.open(f[i]).convert("RGB")).astype(float); a2 = np.asarray(Image.open(f[i + 1]).convert("RGB")).astype(float)
        h, w, _ = a1.shape; d = int(rng.uniform(-2, 2))
        col = (a1[b:h - b, w - b - 2 + d] + a2[b:h - b, b + 1 + d]) / 2 * 0.86 + 235 * 0.14
        cols.append(col)
    e = np.stack(cols, axis=1)
    img = Image.fromarray(e.clip(0, 255).astype("uint8")).resize((ancho_px, alto_px), Image.BILINEAR)
    # líneas de las hojas
    a = np.asarray(img).astype(float); x = np.arange(ancho_px)
    a *= (0.9 + 0.1 * np.sin(x * 2.1))[None, :, None]
    return Image.fromarray(a.clip(0, 255).astype("uint8"))

def sombra(lienzo, mascara, desp=(18, 22), radio=22, fuerza=0.65):
    s = mascara.filter(ImageFilter.GaussianBlur(radio)).point(lambda v: int(v * fuerza))
    negro = Image.new("RGBA", lienzo.size, (0, 0, 0, 0)); negro.putalpha(s)
    capa = Image.new("RGBA", lienzo.size, (0, 0, 0, 0)); capa.paste(negro, desp, negro)
    return Image.alpha_composite(lienzo, capa)

def libro_3d(fondo, alto, x0, y0, coleccion=True, giro=0.16):
    """Libro de pie, de tres cuartos: tapa delantera + canto delantero (con su color)."""
    frente = coleccionista(FRENTE) if coleccion else FRENTE
    fw = int(alto * frente.width / frente.height); fondo = fondo.convert("RGBA")
    prof = int(fw * giro)                                     # escorzo
    grosor = int(alto * (LOMO / 10) * 0.9)                    # canto visible
    # el borde izquierdo queda lejos (más bajo) y el derecho cerca: se ve el canto delantero a la derecha
    tl = (x0 + prof, y0 + int(alto * 0.035)); tr = (x0 + fw, y0); br = (x0 + fw, y0 + alto); bl = (x0 + prof, y0 + alto - int(alto * 0.02))
    cara = warp(frente, [tl, tr, br, bl], fondo.size)
    c = canto_desde_pngs(alto, max(8, grosor * 2))
    c2 = warp(c, [tr, (tr[0] + grosor, tr[1] + int(alto * 0.022)), (br[0] + grosor, br[1] - int(alto * 0.016)), br], fondo.size)
    # tapa: grosor del cartón en el canto (borde oscuro)
    borde = Image.new("RGBA", fondo.size, (0, 0, 0, 0)); d = ImageDraw.Draw(borde)
    d.line([tr, br], fill=(18, 16, 17, 255), width=max(2, int(alto * 0.006)))
    masc = Image.new("L", fondo.size, 0); ImageDraw.Draw(masc).polygon([tl, tr, (tr[0] + grosor, tr[1] + int(alto * 0.022)), (br[0] + grosor, br[1] - int(alto * 0.016)), br, bl], fill=255)
    fondo = sombra(fondo, masc, desp=(int(alto * 0.03), int(alto * 0.012)), radio=int(alto * 0.03))
    # sombra de contacto
    cont = Image.new("L", fondo.size, 0); ImageDraw.Draw(cont).ellipse((x0 + prof - 20, y0 + alto - 22, x0 + fw + grosor + 10, y0 + alto + 22), fill=170)
    fondo = sombra(fondo, cont, desp=(0, 0), radio=14, fuerza=0.9)
    for capa in (c2, cara, borde): fondo = Image.alpha_composite(fondo, capa)
    # el canto queda algo en sombra respecto a la tapa
    vel = Image.new("RGBA", fondo.size, (0, 0, 0, 0)); ImageDraw.Draw(vel).polygon([tr, (tr[0] + grosor, tr[1] + int(alto * 0.022)), (br[0] + grosor, br[1] - int(alto * 0.016)), br], fill=(0, 0, 0, 70))
    fondo = Image.alpha_composite(fondo, vel)
    # luz cálida desde la vela (izquierda) sobre la tapa
    return fondo

# ── mockup 3D del responsable (generado en la web de mockups): se conserva su volumen, sombra y luz, y se sustituye
#    la tapa por la cubierta real a 400 ppp y el canto blanco por el canto impreso del interior ──
BASE3D = AQUI / "base/mockup_responsable.webp"
Q_TAPA = [(432, 182.5), (984, 136), (984, 1207), (436, 1131)]
Q_CANTO = [(987, 150), (1045, 160), (1045, 1171), (987, 1192)]

def libro_mockup(coleccion=True):
    base = Image.open(BASE3D).convert("RGBA"); size = base.size
    b = np.asarray(base).astype(float)
    # luz de la imagen original sobre la tapa (muy suavizada) para conservar el modelado
    lum = Image.fromarray(np.clip(b[..., :3].mean(-1), 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(60))
    frente = coleccionista(FRENTE) if coleccion else FRENTE
    # se reduce antes de deformar para evitar el moiré de la trama de la tela y el dentado de los textos
    alto_q = int(max(Q_TAPA[2][1] - Q_TAPA[1][1], Q_TAPA[3][1] - Q_TAPA[0][1]) * 1.15)
    frente = frente.resize((int(frente.width * alto_q / frente.height), alto_q), Image.LANCZOS)
    cara = warp(frente, Q_TAPA, size)
    masc_t = Image.new("L", size, 0); ImageDraw.Draw(masc_t).polygon(Q_TAPA, fill=255)
    l = np.asarray(lum).astype(float); m = np.asarray(masc_t) > 0
    ref = np.median(l[m]); luz = np.clip(l / max(ref, 1), 0.82, 1.18)
    c = np.asarray(cara).astype(float); c[..., :3] *= luz[..., None]
    cara = Image.fromarray(np.clip(c, 0, 255).astype("uint8"))
    out = base.copy(); out.paste(cara, (0, 0), masc_t)
    # canto: el color del interior multiplicado sobre las hojas del mockup (conserva sus líneas)
    alto = int(Q_CANTO[3][1] - Q_CANTO[0][1]); can = canto_desde_pngs(alto, 120)
    cw = np.asarray(warp(can, Q_CANTO, size)).astype(float)
    masc_c = Image.new("L", size, 0); ImageDraw.Draw(masc_c).polygon(Q_CANTO, fill=255); mc = np.asarray(masc_c) > 0
    o = np.asarray(out).astype(float)
    hojas = o[..., :3] / 255
    o[mc, :3] = np.clip(cw[mc, :3] * (0.55 + 0.45 * hojas[mc]), 0, 255)
    return Image.fromarray(o.astype("uint8"))

def sobre_fondo(fondo, libro, alto, cx, y_base):
    """Coloca el mockup (RGBA) sobre un fondo, con sombra de contacto."""
    bb = libro.getbbox(); lib = libro.crop(bb)
    esc = alto / lib.height; lib = lib.resize((int(lib.width * esc), alto), Image.LANCZOS)
    x = int(cx - lib.width / 2); y = int(y_base - alto)
    fondo = fondo.convert("RGBA")
    cont = Image.new("L", fondo.size, 0); ImageDraw.Draw(cont).ellipse((x + lib.width * 0.02, y_base - alto * 0.02, x + lib.width * 1.02, y_base + alto * 0.035), fill=200)
    fondo = sombra(fondo, cont, desp=(int(alto * 0.03), 0), radio=int(alto * 0.03), fuerza=0.9)
    capa = Image.new("RGBA", fondo.size, (0, 0, 0, 0)); capa.paste(lib, (x, y), lib)
    fondo = sombra(fondo, capa.split()[3], desp=(int(alto * 0.05), int(alto * 0.01)), radio=int(alto * 0.04), fuerza=0.55)
    return Image.alpha_composite(fondo, capa)

def texto(lienzo, xy, t, fuente, tam, color, anchor="mm", tracking=0):
    d = ImageDraw.Draw(lienzo); f = ImageFont.truetype(fuente, tam)
    if tracking:
        t = (" " * 0).join(t)
        ancho = sum(d.textlength(ch, font=f) for ch in t) + tracking * (len(t) - 1)
        x = xy[0] - ancho / 2; y = xy[1]
        for ch in t:
            d.text((x, y), ch, font=f, fill=color, anchor="lm"); x += d.textlength(ch, font=f) + tracking
    else:
        d.text(xy, t, font=f, fill=color, anchor=anchor)

def nota(lienzo):
    texto(lienzo, (lienzo.width - 24, lienzo.height - 20), "Prototipo digital: el producto final puede variar ligeramente.", CORM, max(14, lienzo.width // 70), (180, 170, 150), anchor="rd")

def papel_envejecido(w, h, semilla=1):
    rng = np.random.default_rng(semilla)
    base = np.ones((h, w, 3)) * np.array([226, 205, 160.])
    n = np.asarray(Image.fromarray((rng.random((h // 6 + 1, w // 6 + 1)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(float) / 255
    yy, xx = np.mgrid[0:h, 0:w]; r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    base *= (0.92 + 0.08 * n)[..., None] * (1 - 0.22 * np.clip(r - 0.55, 0, 1))[..., None]
    return Image.fromarray(base.clip(0, 255).astype("uint8"))

def impreso_en_papel(pdf_typ, w_px, semilla, recorte=None):
    png = typst.compile(str(pdf_typ), root=str(PROY), font_paths=[str(FUENTES)], format="png", ppi=200)
    tinta = Image.open(io.BytesIO(png)).convert("L")
    if recorte: tinta = tinta.crop(recorte)
    tinta = tinta.resize((w_px, int(w_px * tinta.height / tinta.width)))
    papel = papel_envejecido(tinta.width, tinta.height, semilla)
    t = np.asarray(tinta).astype(float) / 255
    out = np.asarray(papel).astype(float) * (0.25 + 0.75 * t)[..., None]
    return Image.fromarray(out.clip(0, 255).astype("uint8"))

def lacre(d_px):
    im = Image.new("RGBA", (d_px, d_px), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    rng = np.random.default_rng(5); pts = []
    for a in range(0, 360, 6):
        r = d_px / 2 * (0.9 + 0.08 * rng.random()); pts.append((d_px / 2 + r * math.cos(math.radians(a)), d_px / 2 + r * math.sin(math.radians(a))))
    dr.polygon(pts, fill=(120, 18, 28, 255))
    dr.ellipse((d_px * 0.2, d_px * 0.2, d_px * 0.8, d_px * 0.8), fill=(98, 12, 22, 255), outline=(150, 40, 48, 255), width=max(2, d_px // 60))
    f = ImageFont.truetype(CINZEL, int(d_px * 0.38)); dr.text((d_px / 2 + 2, d_px / 2 + 2), "K", font=f, fill=(70, 6, 14, 255), anchor="mm")
    dr.text((d_px / 2, d_px / 2), "K", font=f, fill=(160, 48, 56, 255), anchor="mm")
    return im

def rot(img, ang):
    return img.convert("RGBA").rotate(ang, expand=True, resample=Image.BICUBIC)

def pega(lienzo, img, xy, sombra_r=16, desp=(14, 18), fuerza=0.6):
    capa = Image.new("RGBA", lienzo.size, (0, 0, 0, 0)); capa.paste(img, xy, img)
    lienzo = sombra(lienzo, capa.split()[3], desp=desp, radio=sombra_r, fuerza=fuerza)
    return Image.alpha_composite(lienzo, capa)

def caja_cerrada(w_px):
    h_px = int(w_px * 230 / 330); k = w_px / 330
    rng = np.random.default_rng(9)
    n = np.asarray(Image.fromarray((rng.random((h_px // 3 + 1, w_px // 3 + 1)) * 255).astype("uint8")).resize((w_px, h_px), Image.BICUBIC)).astype(float) / 255
    a = np.ones((h_px, w_px, 3)) * 24 * (0.92 + 0.08 * n)[..., None]
    im = Image.fromarray(a.clip(0, 255).astype("uint8")).convert("RGBA"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w_px - 1, h_px - 1), outline=(46, 44, 45, 255), width=max(2, int(k * 1.2)))
    # pegatina dorada del sello de la casa (60 mm), real
    sello = Image.open(RAIZ / "colecciones/recursos/sello-casa/sello_casa_pegatina_60mm_transparente.png").convert("RGBA")
    s = int(60 * k); sello = sello.resize((s, s), Image.LANCZOS)
    al = sello.split()[3]
    oro = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    grad = Image.linear_gradient("L").resize((s, s)).rotate(35)
    o = Image.merge("RGB", [grad.point(lambda v: int(205 + 40 * v / 255)), grad.point(lambda v: int(165 + 40 * v / 255)), grad.point(lambda v: int(80 + 40 * v / 255))])
    oro.paste(o, (0, 0), al)
    im.alpha_composite(oro, (w_px // 2 - s // 2, h_px // 2 - s // 2))
    return im

def main():
    # 1 · libro de pie sobre la mesa de biblioteca (con engaste y esquineros)
    fondo = Image.open(AQUI / "fondos/mesa_lateral.png").convert("RGB").resize((2400, 1600), Image.LANCZOS)
    fondo = ImageEnhance.Brightness(fondo).enhance(1.05)
    M_COL = libro_mockup(True); M_AMZ = libro_mockup(False)
    a = sobre_fondo(fondo, M_COL, 1250, 1200, 1480).crop((400, 0, 2000, 1600)); nota(a)
    a.convert("RGB").save(OUT / "01_libro_coleccionista_mesa.jpg", quality=92)
    b = sobre_fondo(fondo, M_AMZ, 1250, 1200, 1480).crop((400, 0, 2000, 1600)); nota(b)
    b.convert("RGB").save(OUT / "02_libro_edicion_amazon_mesa.jpg", quality=92)
    # fondo blanco, para la tienda (como el original del responsable, pero con la cubierta nítida)
    for nombre, mk in (("09_libro_coleccionista_blanco.jpg", M_COL), ("10_libro_amazon_blanco.jpg", M_AMZ)):
        w = Image.new("RGBA", (2000, 2000), (255, 255, 255, 255))
        lib = mk.crop(mk.getbbox()); e = 1650 / lib.height; lib = lib.resize((int(lib.width * e), 1650), Image.LANCZOS)
        w = sombra(w, Image.new("L", w.size, 0), desp=(0, 0))
        cont = Image.new("L", w.size, 0); ImageDraw.Draw(cont).ellipse((1000 - lib.width * 0.55, 1825 - 40, 1000 + lib.width * 0.55, 1825 + 50), fill=110)
        w = sombra(w, cont, desp=(40, 0), radio=40, fuerza=0.5)
        w.alpha_composite(lib, (1000 - lib.width // 2, 1825 - 1650)); w.convert("RGB").save(OUT / nombre, quality=93)

    # 2 · pack de coleccionista desde arriba
    L = Image.open(AQUI / "fondos/mesa_cenital.png").convert("RGB").resize((2400, 2400), Image.LANCZOS).convert("RGBA")
    k = 3.7                                                                                   # px por mm
    caja = rot(caja_cerrada(int(330 * k)), 7)
    L = pega(L, caja, (-40, 40), sombra_r=24, desp=(20, 26))
    carta = impreso_en_papel(PROY / "coleccionista/carta_general_20x14.typ", int(145 * k), 3)
    L = pega(L, rot(carta, -10), (150, 1250))
    amu = impreso_en_papel(PROY / "coleccionista/amuleto_20x14.typ", int(200 * k), 7, recorte=(int(10 / 25.4 * 200), int(8 / 25.4 * 200), int(190 / 25.4 * 200), int(68 / 25.4 * 200)))
    L = pega(L, rot(amu, 17), (640, 1880))
    sello = lacre(int(36 * k)); L = pega(L, sello, (540, 2000), sombra_r=8, desp=(6, 8))
    libro = coleccionista(FRENTE).resize((int(180 * k), int(254 * k)), Image.LANCZOS)
    L = pega(L, rot(libro, -5), (1180, 560), sombra_r=28, desp=(24, 32), fuerza=0.78)
    nota(L)
    L.convert("RGB").save(OUT / "03_pack_coleccionista_cenital.jpg", quality=92)

    # 3 · piezas con texto de preventa (4:5 y 9:16)
    def cartel(src, w, h, recorte, titulo_y):
        im = Image.open(src).convert("RGBA")
        im = im.crop(recorte).resize((w, h), Image.LANCZOS)
        velo = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dv = ImageDraw.Draw(velo)
        for i in range(int(h * 0.26)): dv.line([(0, i), (w, i)], fill=(8, 6, 7, int(220 * (1 - i / (h * 0.26)))))
        im = Image.alpha_composite(im, velo)
        texto(im, (w / 2, titulo_y), "PREVENTA", CINZEL, int(w * 0.052), ORO, tracking=int(w * 0.012))
        texto(im, (w / 2, titulo_y + w * 0.085), "Carmilla y los casos del doctor Hesselius", CORM, int(w * 0.05), CREMA)
        texto(im, (w / 2, titulo_y + w * 0.15), "EDICIÓN ILUMINADA · J. SHERIDAN LE FANU", CINZEL, int(w * 0.022), ORO, tracking=int(w * 0.004))
        pie = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dp = ImageDraw.Draw(pie)
        for i in range(int(h * 0.14)): dp.line([(0, h - i), (w, h - i)], fill=(8, 6, 7, int(200 * (1 - i / (h * 0.14)))))
        im = Image.alpha_composite(im, pie)
        texto(im, (w / 2, h - h * 0.045), "elgabinetenegro.com", CINZEL, int(w * 0.026), ORO, tracking=int(w * 0.005))
        return im
    def escena(w, h, alto, cx, y0):
        f = Image.open(AQUI / "fondos/mesa_lateral.png").convert("RGB")
        esc = max(w / f.width, h / f.height) * 1.0; f = f.resize((int(f.width * esc), int(f.height * esc)), Image.LANCZOS)
        x = (f.width - w) // 2; f = f.crop((x, f.height - h, x + w, f.height))
        im = sobre_fondo(f, M_COL, alto, cx, y0 + alto); nota(im); return im
    escena(1600, 2000, 1250, 800, 560).convert("RGB").save(OUT / "_escena_4x5.jpg", quality=95)
    escena(1440, 2560, 1500, 720, 900).convert("RGB").save(OUT / "_escena_9x16.jpg", quality=95)
    cartel(OUT / "_escena_4x5.jpg", 1080, 1350, (0, 0, 1600, 2000), 70).convert("RGB").save(OUT / "04_preventa_libro_4x5.jpg", quality=92)
    cartel(OUT / "03_pack_coleccionista_cenital.jpg", 1080, 1350, (60, 0, 2340, 2400 - 0), 70).convert("RGB").save(OUT / "05_preventa_pack_4x5.jpg", quality=92)
    cartel(OUT / "_escena_9x16.jpg", 1080, 1920, (0, 0, 1440, 2560), 150).convert("RGB").save(OUT / "06_preventa_story_9x16.jpg", quality=92)
    for t in OUT.glob("_escena_*.jpg"): t.unlink()
    # 4 · libro abierto: la doble página de la bestia y el frontispicio con la portada ilustrada
    import subprocess, tempfile, glob
    def abierto(nizq, salida):
        tmp = Path(tempfile.mkdtemp()); pdf = PROY / "interior/edicion-iluminada-carmilla_iluminada_7x10.pdf"
        paginas = {}
        for n in (nizq, nizq + 1):
            subprocess.run(["pdftoppm", "-r", "110", "-f", str(n), "-l", str(n), "-png", str(pdf), str(tmp / f"q{n}")], check=True)
            im = Image.open(glob.glob(str(tmp / f"q{n}*.png"))[0]).convert("RGB"); b_ = round(0.125 * 110)
            paginas[n] = im.crop((b_ if n % 2 == 0 else 0, b_, im.width - (0 if n % 2 == 0 else b_), im.height - b_))
        iz, de = paginas[nizq], paginas[nizq + 1]; w, h = iz.width, iz.height
        pl = Image.new("RGB", (2 * w, h)); pl.paste(iz, (0, 0)); pl.paste(de, (w, 0))
        a_ = np.asarray(pl).astype(float); x = np.arange(2 * w)
        curva = 1 - 0.38 * np.exp(-((x - w) / (w * 0.07)) ** 2) - 0.08 * np.exp(-((x - w) / (w * 0.25)) ** 2)
        a_ *= curva[None, :, None]
        pl = Image.fromarray(a_.clip(0, 255).astype("uint8")).convert("RGBA")
        tapa = Image.new("RGBA", (2 * w + 24, h + 24), (24, 21, 22, 255)); tapa.alpha_composite(pl, (12, 12))
        L = Image.open(AQUI / "fondos/mesa_cenital.png").convert("RGB").resize((2400, 2400), Image.LANCZOS).convert("RGBA")
        lib = rot(tapa.resize((int(tapa.width * 1.45), int(tapa.height * 1.45)), Image.LANCZOS), 4)
        L = pega(L, lib, ((2400 - lib.width) // 2, (2400 - lib.height) // 2 + 60), sombra_r=30, desp=(26, 34), fuerza=0.8)
        nota(L)
        L.crop((0, 300, 2400, 2100)).convert("RGB").save(OUT / salida, quality=92)
    abierto(206, "07_interior_doble_pagina.jpg")
    abierto(4, "08_interior_portada_ilustrada.jpg")
    print("ok")

if __name__ == "__main__":
    main()
