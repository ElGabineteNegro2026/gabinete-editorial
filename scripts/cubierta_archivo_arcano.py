#!/usr/bin/env python3
"""Plantilla maestra de cubierta de Archivo Arcano (tapa dura KDP), aprobada como propuesta el 9-12-2026 (EJ-29).

Uso:  python3 scripts/cubierta_archivo_arcano.py proyectos/<slug> [--salida nombre]

Lee la sección [cubierta_maestra] de proyectos/<slug>/libro.toml:
  paginas          número de páginas del interior (lomo = 0,189 + 0,0025·páginas in; ancho = 13,575 + lomo)
  volumen          «VII»
  autores          línea de autores de la portada (se separan con «|» si van en dos líneas)
  titulo           líneas del título, separadas con «|»; una línea que empiece por «~» va en pequeño y en minúsculas
  subtitulo        subtítulo descriptivo (rojo), «|» para partirlo
  lomo             texto del lomo; lo que vaya tras «|» va en versales («El libro de los|LICÁNTROPOS»)
  grabado          ruta (relativa al proyecto) de un grabado o ilustración de dominio público
  recorte          [x0, y0, x1, y1] en fracciones de la imagen (opcional)
  invertir         true si el grabado es de líneas oscuras sobre papel claro (se pasa a líneas doradas sobre negro)
  gancho           frase de cabecera de la contracubierta (versales)
  sinopsis         párrafos separados por «\\n\\n» (admite *cursiva*)
  relatos_de       lista de autores para la contracubierta (opcional)
  pie_contra       línea en cursiva al pie de la contracubierta (opcional)

Recursos fijos de la colección: colecciones/recursos/archivo-arcano/ (marco de portada y de contracubierta, adornos del lomo).
Genera cubierta/<slug>_cubierta_tapa_dura<salida>.pdf (+ .jpg de vista) y la portada de ebook (1600 × 2560).
"""
import sys, re, tomllib, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps

Image.MAX_IMAGE_PIXELS = None
RAIZ = Path(__file__).resolve().parent.parent
REC = RAIZ / "colecciones" / "recursos" / "archivo-arcano"
P = 300                      # ppp
FONDO = (12, 12, 12); FONDO_LOMO = (9, 9, 9)
ORO = "#C9A24B"; CREMA = "#DCCDA6"; ROJO = "#B3262B"; MARFIL = "#E9DDC2"   # colores de la cubierta de Drácula (9-12-2026)
MARCO_PT = (402.0, 655.0)    # medida natural del marco (pt)

def zonas(lomo):
    """Zonas seguras de la plantilla de KDP (tapa dura 6 × 9, medidas sobre la plantilla de 448 págs.), en pulgadas."""
    W = round(13.575 + lomo, 3)
    l0 = 6.787; l1 = l0 + lomo
    return W, {"contra": (0.714, 6.384), "lomo": (l0 + 0.051, l1 - 0.060), "portada": (l1 + 0.394, W - 0.725)}, (0.714, 9.70), (l0, l1)

def tiñe(img, invertir, recorte=None):
    g = img.convert("L")
    if recorte:
        w, h = g.size; g = g.crop((int(recorte[0] * w), int(recorte[1] * h), int(recorte[2] * w), int(recorte[3] * h)))
    if invertir: g = ImageOps.invert(g)
    g = ImageOps.autocontrast(g, cutoff=1)
    a = np.asarray(g).astype(float) / 255.0
    a = np.clip((a - 0.10) / 0.90, 0, 1) ** 1.15            # negro profundo, luces doradas
    oro = np.array([226, 200, 150], float)
    rgb = (a[..., None] * oro).clip(0, 255).astype("uint8")
    return Image.fromarray(rgb)

def bucaran(w, h, oscuro=1.0, semilla=7):
    """Textura de tela bucarán negra (como la cubierta de Casas encantadas): trama y urdimbre finas, irregularidad y motas."""
    rng = np.random.default_rng(semilla)
    def ruido(escala):
        sw, sh = max(2, w // escala), max(2, h // escala)
        return np.asarray(Image.fromarray((rng.random((sh, sw)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(float) / 255
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    per = 5.2                                                     # ≈ 58 hilos por pulgada a 300 ppp
    jit = (ruido(40) - 0.5) * 2.2
    trama = 0.5 + 0.5 * np.sin(2 * np.pi * (y + jit) / per)
    urdimbre = 0.5 + 0.5 * np.sin(2 * np.pi * (x + jit * 0.8) / per)
    tejido = np.where(((x // per).astype(int) + (y // per).astype(int)) % 2 == 0, trama, urdimbre)
    hilo = 0.6 + 0.4 * ruido(3)                                   # grosor irregular de los hilos
    nubes = 0.75 + 0.5 * ruido(220) * 0.6 + 0.25 * ruido(60)      # desgaste suave
    v = (13 + 9 * tejido * hilo) * nubes * oscuro
    motas = rng.random((h, w)) > 0.9985
    v = np.where(motas, v + 18, v)
    rgb = np.stack([v * 1.06, v * 1.0, v * 0.9], -1)
    return Image.fromarray(np.clip(rgb, 0, 255).astype("uint8"))

def piel(w, h, oscuro=1.0, semilla=7):
    """Imitación de piel negra (decisión del responsable, 9-12-2026): grano de cuero en relieve, pliegues finos,
    brillo suave e irregular; muy oscura, como la encuadernación en piel."""
    from scipy import ndimage
    rng = np.random.default_rng(semilla)
    def ruido(escala):
        sw, sh = max(2, w // escala), max(2, h // escala)
        return np.asarray(Image.fromarray((rng.random((sh, sw)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    # grano: celdas irregulares (distancia a semillas aleatorias), ≈ 1 mm
    semillas = rng.random((h, w)) > 0.985
    dist = ndimage.distance_transform_edt(~semillas).astype(np.float32)
    grano = 1 - np.clip(dist / 6.0, 0, 1)                         # cúpulas del grano
    grano = ndimage.gaussian_filter(grano, 1.2)
    # pliegues: líneas finas y sinuosas
    pl = ndimage.gaussian_filter(rng.random((h, w)).astype(np.float32), 6)
    pl = np.abs(pl - pl.mean()) < 0.0025
    pliegue = ndimage.gaussian_filter(pl.astype(np.float32), 0.8)
    relieve = grano - 0.8 * pliegue
    # luz rasante (relieve)
    gy, gx = np.gradient(ndimage.gaussian_filter(relieve, 1.0))
    luz = np.clip(0.5 + 2.2 * (-gx - gy), 0, 1)
    brillo = 0.75 + 0.5 * ruido(260) * 0.6 + 0.2 * ruido(80)      # brillo irregular de la piel
    v = (9 + 10 * luz + 4 * grano) * brillo * oscuro
    rgb = np.stack([v * 1.04, v * 1.0, v * 0.95], -1)
    return Image.fromarray(np.clip(rgb, 0, 255).astype("uint8"))

def aclarar(base, capa, x, y):
    """Pega «capa» sobre «base» en modo aclarar (el negro de la capa deja ver la tela)."""
    b = np.asarray(base).copy(); c = np.asarray(capa)
    b[y:y + c.shape[0], x:x + c.shape[1]] = np.maximum(b[y:y + c.shape[0], x:x + c.shape[1]], c)
    return Image.fromarray(b)

def desgaste_suave(t, marfil, rng, nz):
    """Desgaste del marfil como en Drácula: manchas suaves más oscuras y pocas motas, sin rasgar la letra."""
    th, tw = t.shape[:2]
    manchas = nz(14) * 0.55 + nz(5) * 0.45
    sombra = 0.70 + 0.30 * np.clip((manchas - 0.25) / 0.6, 0, 1)          # 70-100 % de luz
    motas = np.clip((nz(2) - 0.80) * 8, 0, 1) * 0.45 + (rng.random((th, tw)) > 0.997) * 0.5
    for ch in range(3): t[..., ch] = np.where(marfil, t[..., ch] * sombra, t[..., ch])
    t[..., 3] = np.where(marfil, t[..., 3] * (1 - np.clip(motas, 0, 0.6)), t[..., 3])
    return t

def portada_raster(cfg, dir_proy):
    marco = Image.open(REC / "marco_portada.png").convert("RGB"); W, H = marco.size
    k = W / MARCO_PT[0]
    xl = np.load(REC / "arco_xl.npy"); xr = np.load(REC / "arco_xr.npy")
    # ventana del grabado (pt del marco): bajo el título, hasta el pie
    v0, v1 = cfg.get("ventana", [262.0, 640.0])
    if cfg.get("ilustracion"):   # ilustración generada con la API de OpenAI (decisión del responsable, 9-12-2026): sin teñir
        ilu = Image.open(dir_proy / cfg["ilustracion"]).convert("RGB")
        if cfg.get("recorte"):
            w, h = ilu.size; r = cfg["recorte"]; ilu = ilu.crop((int(r[0]*w), int(r[1]*h), int(r[2]*w), int(r[3]*h)))
    else:
        ilu = tiñe(Image.open(dir_proy / cfg["grabado"]), cfg.get("invertir", False), cfg.get("recorte"))
    alto = int((v1 - v0) * k); ancho_max = int(372 * k)
    f = min(alto / ilu.height, ancho_max / ilu.width)
    ilu = ilu.resize((int(ilu.width * f), int(ilu.height * f)), Image.LANCZOS)
    capa = Image.new("RGB", (W, H), (0, 0, 0))
    capa.paste(ilu, ((W - ilu.width) // 2, int(v0 * k) + (alto - ilu.height) // 2))
    # máscara: interior del arco con margen y bordes difuminados (también arriba y abajo de la ventana)
    M = np.zeros((H, W), np.uint8); g = int(0.05 * P)
    for y in range(int(v0 * k), min(H, int(v1 * k))):
        a0 = int(xl[y]) + g; a1 = int(xr[y]) - g
        if a1 > a0: M[y, a0:a1] = 255
    Mi = Image.fromarray(M).filter(ImageFilter.GaussianBlur(int(0.09 * P)))
    capa = Image.composite(capa, Image.new("RGB", (W, H), (0, 0, 0)), Mi)
    return Image.fromarray(np.maximum(np.asarray(marco), np.asarray(capa)))   # «aclarar»: el marco nunca queda tapado

def esc(t):
    return t.replace("\\", "\\\\").replace("#", "\\#").replace("[", "\\[").replace("]", "\\]").replace("$", "\\$").replace("@", "\\@").replace("<", "\\<").replace(">", "\\>").replace("_", "\\_")

def md(t):   # *cursiva* → typst
    return re.sub(r"\*([^*]+)\*", lambda m: "#emph[" + m.group(1) + "]", esc(t).replace("\\*", "*")) if "*" in t else esc(t)

def main():
    dir_proy = (Path.cwd() / sys.argv[1]).resolve(); slug = dir_proy.name
    sal = sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else ""
    cfg = tomllib.loads((dir_proy / "libro.toml").read_text(encoding="utf-8"))["cubierta_maestra"]
    lomo = round(0.189 + 0.0025 * int(cfg["paginas"]), 3)
    W, Z, (Y0, Y1), (l0, l1) = zonas(lomo)
    M = 0.06
    # tamaño común de los marcos (el mismo en portada y contracubierta)
    s = min((Z["portada"][1] - Z["portada"][0] - 2 * M) / (MARCO_PT[0] / 72), (Y1 - Y0 - 2 * M) / (MARCO_PT[1] / 72))
    fw, fh = MARCO_PT[0] / 72 * s, MARCO_PT[1] / 72 * s
    fy = (Y0 + Y1) / 2 - fh / 2
    fx_c = (Z["contra"][0] + Z["contra"][1]) / 2 - fw / 2
    fx_p = (Z["portada"][0] + Z["portada"][1]) / 2 - fw / 2
    WP, HP = round(W * P), round(10.417 * P)
    lienzo = bucaran(WP, HP)
    lienzo.paste(bucaran(round(l1 * P) - round(l0 * P), HP, oscuro=0.85, semilla=11), (round(l0 * P), 0))   # lomo, algo más oscuro
    def pega(im, x, y):
        global_ = im.resize((round(fw * P), round(fh * P)), Image.LANCZOS)
        a = np.asarray(global_).astype(int); a[a.max(2) < 16] = 0     # el negro liso del marco deja ver la tela
        return aclarar(lienzo, Image.fromarray(a.astype("uint8")), round(x * P), round(y * P))
    lienzo = pega(Image.open(REC / "marco_contracubierta.png").convert("RGB"), fx_c, fy)
    lienzo = pega(portada_raster(cfg, dir_proy), fx_p, fy)
    # lomo: adornos limpios centrados (con «aclarar»)
    lc = (l0 + l1) / 2; A = np.asarray(lienzo).astype(int)
    ancho_ad = min(0.847, lomo - 0.38)      # en lomos estrechos, los adornos no pueden pisar los filetes
    for nombre, ancho_in, y_in in (("lomo_simbolos.png", ancho_ad, Y0 + 0.30), ("lomo_adorno.png", ancho_ad, Y1 - 0.62)):
        im = Image.open(REC / nombre).convert("RGB"); h = round(ancho_in * im.height / im.width * P)
        im = np.asarray(im.resize((round(ancho_in * P), h), Image.LANCZOS)).astype(int)
        im = np.clip((im - 12) * 255 / 243, 0, 255)
        x0 = round((lc - ancho_in / 2) * P); y0 = round(y_in * P)
        A[y0:y0 + im.shape[0], x0:x0 + im.shape[1]] = np.maximum(A[y0:y0 + im.shape[0], x0:x0 + im.shape[1]], im)
    lienzo = Image.fromarray(A.astype("uint8"))
    out = dir_proy / "cubierta"; out.mkdir(exist_ok=True)
    base = out / f"_base{sal}.png"; lienzo.save(base)

    # ---------- textos (Typst, vectorial) ----------
    def pt(local_pt): return local_pt / MARCO_PT[0] * fw      # pt del marco → pulgadas de cubierta
    tit = []
    for linea in cfg["titulo"].split("|"):
        if linea.startswith("~"):   # línea pequeña («El libro de los»), con aire debajo para no tocar las tildes de las versales
            tit.append(f'block(below: {pt(6)}in, text(font: "Cinzel", weight: "bold", size: {pt(19)*72:.2f}pt, fill: rgb("{MARFIL}"), tracking: 0.04em)[{esc(linea[1:].upper())}])')
        else:                       # versales: el cuerpo se ajusta para que cada línea quepa en el ancho de la caja
            t = linea.upper(); tam = min(48.0, 300.0 / (0.74 * max(len(w) for w in t.split())))   # la palabra más larga cabe
            tit.append(f'block(above: 0pt, below: {pt(3)}in, text(font: "Cinzel", weight: "bold", size: {pt(tam)*72:.2f}pt, fill: rgb("{MARFIL}"))[{esc(t)}])')
    sub = " \\ ".join(esc(x.upper()) for x in cfg.get("subtitulo", "").split("|")) if cfg.get("subtitulo") else ""
    aut = " \\ ".join(esc(x.upper()) for x in cfg["autores"].split("|"))
    sinop = "\n\n".join(md(p) for p in cfg["sinopsis"].split("\n\n"))
    rel = " \\ ".join(esc(x.upper()) for x in cfg.get("relatos_de", []))
    lomo_t = cfg["lomo"].split("|")
    lomo_txt = esc(lomo_t[0]) + (" " + esc(lomo_t[1].upper()) if len(lomo_t) > 1 else "")
    bw = pt(300)   # ancho de la caja de texto de portada
    tam_aut = min(10.5, 300.0 / (0.86 * max(len(x) for x in cfg["autores"].split("|"))))
    # Bloque de título de portada (autores, filete, título, subtítulo): se compone aparte, con fondo transparente,
    # y se «envejece» el marfil del título como en la cubierta de Drácula (desgaste y luz irregular).
    tit_typ = f'''#set page(width: {bw}in, height: auto, margin: 0pt, fill: none)
#set text(font: "Libertinus Serif", lang: "es", hyphenate: false)
#set par(justify: false)
#align(center, {{
  set par(leading: 0.42em)
  text(font: "Cinzel", weight: "semibold", size: {pt(tam_aut)*72:.2f}pt, fill: rgb("{ORO}"), tracking: 0.12em)[{aut}]
  v({pt(6)}in)
  line(length: {pt(150)}in, stroke: 0.4pt + rgb("{ORO}"))
  v({pt(8)}in)
  set par(leading: 0.18em)
  {" ; ".join(tit)}
  {"v(" + str(pt(8)) + "in) ; set par(leading: 0.35em) ; text(size: " + f"{pt(11.5)*72:.2f}" + 'pt, font: "Cinzel", weight: "semibold", fill: rgb("' + ROJO + '"), tracking: 0.04em)[' + sub + "]" if sub else ""}
}})
'''
    (out / f"_titulo{sal}.typ").write_text(tit_typ, encoding="utf-8")
    import typst as _ty
    from io import BytesIO as _B
    t = np.asarray(Image.open(_B(_ty.compile(str(out / f"_titulo{sal}.typ"), format="png", ppi=300, font_paths=[str(RAIZ / "fuentes")]))).convert("RGBA")).astype(float)
    th, tw = t.shape[:2]; rng = np.random.default_rng(5)
    def nz(e): return np.asarray(Image.fromarray((rng.random((max(2, th // e), max(2, tw // e))) * 255).astype("uint8")).resize((tw, th), Image.BICUBIC)).astype(float) / 255
    marfil = (t[..., 0] > 170) & (t[..., 2] > 130)                     # solo las letras marfil del título
    t = desgaste_suave(t, marfil, rng, nz)
    Image.fromarray(np.clip(t, 0, 255).astype("uint8"), "RGBA").save(out / f"_titulo{sal}.png")
    typ = f'''#set page(width: {W}in, height: 10.417in, margin: 0pt)
#set text(font: "Libertinus Serif", lang: "es", hyphenate: false)
#set par(justify: false)
#place(top + left, image("{base.name}", width: {W}in, height: 10.417in))
// ---- portada ----
#place(top + left, dx: {fx_p + fw/2 - bw/2}in, dy: {fy + pt(108)}in, image("_titulo{sal}.png", width: {bw}in))
#place(top + left, dx: {fx_p}in, dy: {fy + pt(626)}in, box(width: {fw}in, align(center,
  text(font: "Cinzel", weight: "semibold", size: {pt(9.5)*72:.2f}pt, fill: rgb("{ORO}"), tracking: 0.16em)[ARCHIVO ARCANO · {esc(cfg["volumen"])}])))
// ---- contracubierta ----
#place(top + left, dx: {fx_c + fw/2 - pt(285)/2}in, dy: {fy + pt(112)}in, box(width: {pt(285)}in, align(center, {{
  set par(leading: 0.42em, spacing: 0.8em)
  text(size: {pt(12)*72:.2f}pt, fill: rgb("{ORO}"), tracking: 0.08em)[{esc(cfg["gancho"].upper())}]
  v({pt(10)}in)
  set text(size: {pt(9.6)*72:.2f}pt, fill: rgb("{CREMA}"))
  [{sinop}]
  {"v(" + str(pt(10)) + "in) ; line(length: " + str(pt(110)) + 'in, stroke: 0.4pt + rgb("' + ORO + '")) ; v(' + str(pt(6)) + "in) ; text(style: \"italic\", size: " + f"{pt(10)*72:.2f}" + 'pt, fill: rgb("' + ORO + '"))[Relatos de] ; v(' + str(pt(3)) + "in) ; set par(leading: 0.3em) ; text(size: " + f"{pt(8.6)*72:.2f}" + 'pt, fill: rgb("' + ORO + '"), tracking: 0.05em)[' + rel + "]" if rel else ""}
}})))
#place(top + left, dx: {fx_c}in, dy: {fy + pt(520)}in, box(width: {fw}in, align(center, {{
  {"text(style: \"italic\", size: " + f"{pt(9.5)*72:.2f}" + 'pt, fill: rgb("' + ORO + '"))[' + esc(cfg.get("pie_contra", "")) + "] ; v(" + str(pt(5)) + "in) ;" if cfg.get("pie_contra") else ""}
  text(size: {pt(8.5)*72:.2f}pt, fill: rgb("{ORO}"), tracking: 0.2em)[EL GABINETE NEGRO]
}})))
// ---- lomo ----
#place(top + left, dx: {l0 + 0.10}in, dy: {Y0 + 0.08}in, rect(width: {lomo - 0.20}in, height: {Y1 - Y0 - 0.16}in, stroke: 0.6pt + rgb("{ORO}")))
#place(top + left, dx: {l0 + 0.15}in, dy: {Y0 + 0.13}in, rect(width: {lomo - 0.30}in, height: {Y1 - Y0 - 0.26}in, stroke: 0.4pt + rgb("{ORO}")))
#place(top + left, dx: {(l0+l1)/2}in, dy: {(Y0 + Y1)/2 + 0.35}in, place(center + horizon, rotate(90deg, reflow: false,
  text(font: "Cinzel", weight: "bold", size: {min(21, lomo*72*0.34):.1f}pt, fill: rgb("{MARFIL}"))[{lomo_txt.upper()}])))
#place(top + left, dx: {l0}in, dy: {Y1 - 1.42}in, box(width: {lomo}in, align(center, {{
  set par(leading: 0.3em)
  text(font: "Cinzel", weight: "semibold", size: {min(8.5, lomo*72*0.115):.1f}pt, fill: rgb("{ORO}"), tracking: 0.06em)[ARCHIVO \\ ARCANO]
  v(0.06in)
  text(font: "Cinzel", weight: "bold", size: {min(15, lomo*72*0.19):.1f}pt, fill: rgb("{MARFIL}"))[{esc(cfg["volumen"])}]
}})))
'''
    src = out / f"_cubierta_maestra{sal}.typ"; src.write_text(typ, encoding="utf-8")
    import typst
    pdf = out / f"{slug}_cubierta_tapa_dura{sal}.pdf"
    typst.compile(str(src), output=str(pdf), root=str(out), font_paths=[str(RAIZ / "fuentes")])
    png = typst.compile(str(src), format="png", ppi=150, root=str(out), font_paths=[str(RAIZ / "fuentes")])
    vista = out / f"{slug}_cubierta_tapa_dura{sal}.jpg"
    from io import BytesIO
    Image.open(BytesIO(png)).convert("RGB").save(vista, quality=90)
    # portada de ebook (1600 × 2560) recortada de la portada
    full = Image.open(BytesIO(typst.compile(str(src), format="png", ppi=300, root=str(out), font_paths=[str(RAIZ / "fuentes")]))).convert("RGB")
    c = full.crop((round((fx_p - 0.08) * P), round((fy - 0.08) * P), round((fx_p + fw + 0.08) * P), round((fy + fh + 0.08) * P)))
    hh = round(c.width * 1.6); bg = Image.new("RGB", (c.width, hh), FONDO); bg.paste(c, (0, (hh - c.height) // 2))
    bg.resize((1600, 2560), Image.LANCZOS).save(out / f"{slug}_portada_ebook{sal}.jpg", quality=92)
    print(f"Cubierta Archivo Arcano: {cfg['paginas']} págs., lomo {lomo} in, total {W} × 10,417 in → {pdf.relative_to(RAIZ)}")

if __name__ == "__main__":
    main()
