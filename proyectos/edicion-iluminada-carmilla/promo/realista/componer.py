#!/usr/bin/env python3
"""Foto realista del libro de coleccionista con el diseño EXACTO de la cubierta.

1. frente_real: cubierta real (400 ppp) + engaste y esquineros fotografiados (P1, P2, generados aislados) a su tamaño
   real (engaste: hueco de 30 × 40 mm centrado en el camafeo; esquineros: patas de 22 mm en las esquinas exteriores).
2. Se localiza la tapa en la foto fotorrealista de la IA (F1) por correspondencia de rasgos (SIFT + RANSAC) y se
   sustituye por frente_real, conservando la luz de la escena.
"""
import sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageFilter

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parents[1]
P = 400
V, TAPA, BIS = 0.709, 7.0785, 0.394
LOMO = 0.189 + 0.00235 * 270
CUB = Image.open(PROY / "cubierta/cubierta_B_negro_300ppp.png").convert("RGB")
XF = V + TAPA + LOMO; WC = 2 * V + 2 * TAPA + LOMO
FRENTE = CUB.crop((int(XF * P), int(V * P), int((WC - V) * P), int((V + 10) * P)))
K = FRENTE.width / (TAPA * 25.4)                    # px por mm en la tapa

def recorta_alfa(img, umbral):
    a = np.asarray(img.convert("RGB")).astype(float)
    m = np.clip((a.max(-1) - umbral) / 25, 0, 1)
    rgba = np.dstack([a, m * 255]).astype("uint8")
    return Image.fromarray(rgba, "RGBA")

def frente_real():
    f = FRENTE.convert("RGBA")
    cx, cy = f.width - 85 * K, 127 * K
    # engaste: el hueco del cabujón (30 × 40 mm) mide en la foto ≈ 0,41 × 0,53 de su ancho/alto
    e = recorta_alfa(Image.open(AQUI / "P1_engaste.png"), 28)
    bb = e.getbbox(); e = e.crop(bb)
    ventana_px = 0.53 * 1024 * 40 / 40          # alto del hueco en px de la foto (≈ 543 px para 40 mm)
    esc = (40 * K) / ventana_px
    e = e.resize((int(e.width * esc), int(e.height * esc)), Image.LANCZOS)
    ox = int(cx - (518 - bb[0]) * esc); oy = int(cy - (475 - bb[1]) * esc)
    capa = Image.new("RGBA", f.size, (0, 0, 0, 0)); capa.paste(e, (ox, oy), e)
    # esquinero: se aísla el metal (bronce: rojo > azul) y se coloca con su vértice en las esquinas exteriores
    q = np.asarray(Image.open(AQUI / "P2_esquinero.png").convert("RGB")).astype(float)
    metal = ((q[..., 0] - q[..., 2]) > 22) & (q.max(-1) > 55)
    ys, xs = np.where(metal); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    from scipy import ndimage
    solido = ndimage.binary_fill_holes(ndimage.binary_closing(metal, iterations=6))
    solido = ndimage.binary_opening(solido, iterations=2)
    m = np.asarray(Image.fromarray((solido * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))).astype(float) / 255
    pieza = Image.fromarray(np.dstack([q, m * 255]).astype("uint8"), "RGBA").crop((x0, y0, x1 + 1, y1 + 1))
    esc = (22 * K) / pieza.width
    pieza = pieza.resize((int(pieza.width * esc), int(pieza.height * esc)), Image.LANCZOS)
    capa.paste(pieza, (f.width - pieza.width, 0), pieza)
    abajo = pieza.transpose(Image.FLIP_TOP_BOTTOM)
    capa.paste(abajo, (f.width - abajo.width, f.height - abajo.height), abajo)
    # sombra propia de las piezas
    s = capa.split()[3].filter(ImageFilter.GaussianBlur(1.6 * K)).point(lambda v: int(v * 0.7))
    sh = Image.new("RGBA", f.size, (0, 0, 0, 0)); sh.putalpha(s)
    base = Image.new("RGBA", f.size, (0, 0, 0, 0)); base.paste(sh, (int(1.2 * K), int(1.6 * K)), sh)
    f = Image.alpha_composite(f, base)
    return Image.alpha_composite(f, capa).convert("RGB")

def incrusta(foto_ia, salida, escala=2, objeto=None, real=None, red=3, guardar=True):
    """Sustituye en la foto el objeto plano `objeto` (por defecto, la tapa) por su versión exacta `real`."""
    foto = Image.open(AQUI / foto_ia).convert("RGB") if isinstance(foto_ia, str) else foto_ia
    if escala != 1: foto = foto.resize((foto.width * escala, foto.height * escala), Image.LANCZOS)
    objeto = FRENTE if objeto is None else objeto
    plano = objeto.resize((objeto.width // red, objeto.height // red), Image.LANCZOS)
    g1 = cv2.cvtColor(np.asarray(plano), cv2.COLOR_RGB2GRAY); g2 = cv2.cvtColor(np.asarray(foto), cv2.COLOR_RGB2GRAY)
    sift = cv2.SIFT_create(6000)
    k1, d1 = sift.detectAndCompute(g1, None); k2, d2 = sift.detectAndCompute(g2, None)
    pares = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    buenos = [a for a, b in pares if a.distance < 0.78 * b.distance]
    src = np.float32([k1[m.queryIdx].pt for m in buenos]) * red; dst = np.float32([k2[m.trainIdx].pt for m in buenos])
    Hm, inl = cv2.findHomography(src, dst, cv2.RANSAC, 6.0)
    print(foto_ia, "correspondencias", len(buenos), "inliers", int(inl.sum()))
    fr = np.asarray(frente_real() if real is None else real)
    w, h = foto.size
    warp = cv2.warpPerspective(fr, Hm, (w, h), flags=cv2.INTER_AREA)
    masc = cv2.warpPerspective(np.full(fr.shape[:2], 255, np.uint8), Hm, (w, h), flags=cv2.INTER_LINEAR)
    masc = cv2.erode(masc, np.ones((3, 3), np.uint8))
    # luz de la escena: luminancia de la foto sobre la tapa, muy suavizada, relativa a su mediana
    lum = cv2.GaussianBlur(np.asarray(foto).astype(np.float32).mean(-1), (0, 0), 45)
    sel = masc > 200
    luz = np.clip(lum / max(np.median(lum[sel]), 1), 0.75, 1.3)
    out = np.asarray(foto).astype(np.float32)
    nuevo = warp.astype(np.float32) * luz[..., None]
    a = (cv2.GaussianBlur(masc, (0, 0), 1.0).astype(np.float32) / 255)[..., None]
    out = out * (1 - a) + nuevo * a
    res = Image.fromarray(np.clip(out, 0, 255).astype("uint8"))
    if guardar: res.save(AQUI / salida, quality=93)
    esq = np.float32([[0, 0], [fr.shape[1], 0], [fr.shape[1], fr.shape[0]], [0, fr.shape[0]]]).reshape(-1, 1, 2)
    print("esquinas en la foto:", cv2.perspectiveTransform(esq, Hm).reshape(-1, 2).round().tolist())
    return res

def papel_en_foto(foto, papel, vertical):
    """Localiza en la foto la hoja clara más grande con la orientación pedida y la sustituye por la versión exacta,
    conservando la luz y el relieve (curvatura) de la foto."""
    a = np.asarray(foto).astype(np.float32); L = a.mean(-1)
    hsv = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2HSV)
    m = ((L > 105) & (hsv[..., 1] < 140)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    cand = []
    for i in range(1, n):
        cnt, _ = cv2.findContours((lab == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        (cx, cy), (w, h), ang = cv2.minAreaRect(cnt[0])
        if w * h < 40000: continue
        alto = max(w, h) == h if abs(ang) < 45 else max(w, h) == w
        cand.append((w * h, cnt[0], (cx, cy), (w, h), ang))
    cand.sort(key=lambda c: -c[0])
    for area, cnt, c, (w, h), ang in cand:
        box = cv2.boxPoints(((c[0], c[1]), (w, h), ang))
        # orden: arriba-izq, arriba-der, abajo-der, abajo-izq, con el lado largo en vertical u horizontal según el papel
        e = sorted(box.tolist(), key=lambda p: p[1]); arriba = sorted(e[:2]); abajo = sorted(e[2:])
        q = np.float32([arriba[0], arriba[1], abajo[1], abajo[0]])
        ancho = np.linalg.norm(q[1] - q[0]); alto = np.linalg.norm(q[3] - q[0])
        if (alto > ancho) == vertical: break
    else:
        print("papel no encontrado"); return foto
    pw, ph = papel.size
    H = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), q)
    W, Hh = foto.size
    nuevo = cv2.warpPerspective(np.asarray(papel), H, (W, Hh), flags=cv2.INTER_AREA).astype(np.float32)
    masc = cv2.warpPerspective(np.full((ph, pw), 255, np.uint8), H, (W, Hh))
    masc = cv2.erode(masc, np.ones((5, 5), np.uint8))
    lum = cv2.GaussianBlur(L, (0, 0), 18); sel = masc > 200
    luz = np.clip(lum / max(np.median(lum[sel]), 1), 0.7, 1.25)
    al = (cv2.GaussianBlur(masc, (0, 0), 1.2).astype(np.float32) / 255)[..., None]
    out = a * (1 - al) + nuevo * luz[..., None] * al
    print("papel", "vertical" if vertical else "horizontal", q.round().tolist())
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))

def pack(foto_ia="F2_pack_real.png", salida="R2_pack_real.jpg"):
    sys.path.insert(0, str(AQUI.parent)); import promo
    k = 3.7 * 2 * 1024 / 2400                           # px por mm de la composición original, a la escala de salida
    carta = promo.impreso_en_papel(PROY / "coleccionista/carta_general_20x14.typ", int(145 * 8), 3)
    amu = promo.impreso_en_papel(PROY / "coleccionista/amuleto_20x14.typ", int(200 * 8), 7,
                                 recorte=(int(10 / 25.4 * 200), int(8 / 25.4 * 200), int(190 / 25.4 * 200), int(68 / 25.4 * 200)))
    r = incrusta(foto_ia, None, escala=2, guardar=False)
    r = papel_en_foto(r, carta, vertical=True)
    r = papel_en_foto(r, amu, vertical=False)
    r.save(AQUI / salida, quality=93)

def pack2(foto_ia="F2_pack_real.png", salida="R2_pack_real.jpg"):
    """Fondo, caja, vela y pétalos de la foto de la IA; libro, carta, amuleto y sello exactos encima."""
    sys.path.insert(0, str(AQUI.parent)); import promo
    S = 2048; f = Image.open(AQUI / foto_ia).convert("RGB").resize((S, S), Image.LANCZOS).convert("RGBA")
    luz_esc = cv2.GaussianBlur(np.asarray(f.convert("L")).astype(np.float32), (0, 0), 120)
    def ilumina(img, xy):
        # luz cálida de la escena (más luz arriba a la izquierda, junto a la vela)
        a = np.asarray(img).astype(np.float32); h, w = a.shape[:2]; x, y = xy
        yy, xx = np.mgrid[0:h, 0:w]; d = np.sqrt(((xx + x) / S) ** 2 + ((yy + y) / S) ** 2)
        g = 1.08 - 0.28 * np.clip(d, 0, 1.4) / 1.4
        a[..., :3] *= g[..., None] * np.array([1.03, 1.0, 0.94])
        return Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
    def coloca(lienzo, img, centro, ang, alto_px, grosor=0):
        img = img.convert("RGBA"); e = alto_px / img.height
        img = img.resize((int(img.width * e), alto_px), Image.LANCZOS)
        if grosor:   # canto del libro: el bloque se ve por abajo y por la derecha
            g = Image.new("RGBA", (img.width + grosor, img.height + grosor), (0, 0, 0, 0))
            dd = ImageDraw.Draw(g); dd.rectangle((grosor, grosor, img.width + grosor - 1, img.height + grosor - 1), fill=(22, 19, 20, 255))
            dd.rectangle((grosor, img.height - 2, img.width + grosor - 3, img.height + grosor - 3), fill=(92, 22, 32, 255))
            g.alpha_composite(img, (0, 0)); img = g
        img = img.rotate(ang, expand=True, resample=Image.BICUBIC)
        xy = (int(centro[0] - img.width / 2), int(centro[1] - img.height / 2))
        img = ilumina(img, xy)
        return promo.pega(lienzo, img, xy, sombra_r=int(alto_px * 0.03), desp=(int(alto_px * 0.025), int(alto_px * 0.035)), fuerza=0.72)
    from PIL import ImageDraw
    carta = promo.impreso_en_papel(PROY / "coleccionista/carta_general_20x14.typ", 1200, 3)
    amu = promo.impreso_en_papel(PROY / "coleccionista/amuleto_20x14.typ", 1600, 7,
                                 recorte=(int(10 / 25.4 * 200), int(8 / 25.4 * 200), int(190 / 25.4 * 200), int(68 / 25.4 * 200)))
    k = 3.28                                             # px por mm en esta foto (la caja de 330 mm mide ≈ 1080 px)
    f = coloca(f, carta, (468, 1346), -5, 850)
    f = coloca(f, amu, (1085, 1712), 12, 340)
    sello = promo.lacre(int(36 * k)); f = promo.pega(f, sello, (629 - sello.width // 2, 1756 - sello.height // 2), sombra_r=8, desp=(6, 8))
    f = coloca(f, frente_real(), (1428, 892), -5, int(254 * k * 1.085), grosor=int(9 * k))
    # sello de la caja: la pegatina dorada real sobre la tapa de la caja
    st = Image.open(PROY.parents[1] / "colecciones/recursos/sello-casa/sello_casa_pegatina_60mm_transparente.png").convert("RGBA")
    d = int(60 * k * 0.92); st = st.resize((d, d), Image.LANCZOS); al = st.split()[3]
    gr = Image.linear_gradient("L").resize((d, d)).rotate(40)
    oro = Image.merge("RGB", [gr.point(lambda v: int(196 + 45 * v / 255)), gr.point(lambda v: int(156 + 42 * v / 255)), gr.point(lambda v: int(76 + 40 * v / 255))]).convert("RGBA")
    oro.putalpha(al); oro = oro.rotate(5, resample=Image.BICUBIC)
    # tapa la pegatina de la IA con el negro de la caja antes de poner la real
    tapa = Image.new("RGBA", (d + 30, d + 30), (24, 23, 24, 255)); m = Image.new("L", tapa.size, 0); ImageDraw.Draw(m).ellipse((0, 0, d + 29, d + 29), fill=255)
    tapa.putalpha(m.filter(ImageFilter.GaussianBlur(6)))
    cx, cy = 608, 477
    f.alpha_composite(tapa, (cx - (d + 30) // 2, cy - (d + 30) // 2)); f.alpha_composite(oro, (cx - oro.width // 2, cy - oro.height // 2))
    f.convert("RGB").save(AQUI / salida, quality=93); print("pack", salida)


if __name__ == "__main__":
    frente_real().save(AQUI / "frente_real.jpg", quality=92)
    if len(sys.argv) > 1 and sys.argv[1] == "pack": pack2()
    else: incrusta(sys.argv[1] if len(sys.argv) > 1 else "F1_libro_real.png", sys.argv[2] if len(sys.argv) > 2 else "R1_libro_real.jpg")

