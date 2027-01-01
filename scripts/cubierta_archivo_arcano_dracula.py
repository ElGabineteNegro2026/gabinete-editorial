#!/usr/bin/env python3
"""Propuesta B de cubierta de Archivo Arcano: estilo de la cubierta de «Drácula» (9-12-2026).

Uso:  python3 scripts/cubierta_archivo_arcano_dracula.py proyectos/<slug> [--salida _dracula]

Usa la misma sección [cubierta_maestra] de libro.toml que scripts/cubierta_archivo_arcano.py, más (opcional):
  autor_lomo   autor en el lomo («BRAM|STOKER»; «|» = salto de línea). Por defecto, nada.
  aire_subtitulo      espacio entre título y subtítulo, en pulgadas (0.05; con títulos de una sola línea, 0.20)
  aire_titulo         espacio entre el filete superior y el título, en pulgadas (0.10; más si la primera línea lleva tilde)
  titulo_imagen, ancho_titulo_imagen   PNG con el rótulo del título en lugar de Cinzel, y su ancho en pulgadas
  margen_titulo, cuerpo_menor, cuerpos_titulo, aire_lineas   título grande, legible en miniatura (30-12-2026; ver Cultos
                      prohibidos): margen lateral total (1.5 in), cuerpo de la línea «~» (24 pt), cuerpos de las demás, aire (0.04 in)
  cuerpo_subtitulo    cuerpo máximo del subtítulo en puntos (14)
  escala_ilustracion, fundido_arriba   ilustración más estrecha para que se vea más alta (1.0; 0.22)
  ilustracion_contra  imagen para el eco de la contracubierta (por defecto, el pie de `ilustracion`)
Diseño: marco dorado de filigrana (colecciones/recursos/archivo-arcano/marco_dracula_ia.png, generado con la API de OpenAI)
recompuesto por tramos para cada tamaño; fondo de bucarán; autores en oro, título en marfil con desgaste suave, subtítulo en
rojo; separadores dorados; ilustración grande en la mitad inferior, fundida con el fondo; contracubierta con el mismo marco.
"""
import sys, tomllib
from pathlib import Path
from io import BytesIO
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cubierta_archivo_arcano import bucaran, piel, aclarar, esc, md, zonas, desgaste_suave, REC, RAIZ, P, ORO, ROJO, MARFIL, CREMA

Image.MAX_IMAGE_PIXELS = None
ORO_D = "#B48D5C"          # bronce dorado envejecido (textos y filetes), a juego con el marco de bronce (9-12-2026)

# Marco de bronce envejecido, sobrio (decisión del responsable, 9-12-2026): esquinas pequeñas y un florón arriba y abajo
MARCO = {"archivo": "marco_bronce_ia.png", "X": [0, 115, 468, 556, 909, 1024], "Y": [0, 115, 1421, 1536], "tono": False}

def marco_dracula(wpx, hpx):
    """Marco dorado a medida (wpx × hpx) por 9 tramos: esquinas y florones sin deformar; solo se estiran los filetes."""
    src = Image.open(REC / MARCO["archivo"]).convert("RGB")
    s = wpx / 1024.0
    up = src.resize((round(1024 * s), round(1536 * s)), Image.LANCZOS)
    up = up.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    a = np.asarray(up)
    X = list(MARCO["X"]); Y = list(MARCO["Y"])
    X = [round(x * s) for x in X]; Y = [round(y * s) for y in Y]
    fijo_x = (X[1] - X[0]) + (X[3] - X[2]) + (X[5] - X[4]); resto_x = wpx - fijo_x
    anchos = [X[1] - X[0], resto_x // 2, X[3] - X[2], resto_x - resto_x // 2, X[5] - X[4]]
    altos = [Y[1] - Y[0], hpx - (Y[1] - Y[0]) - (Y[3] - Y[2]), Y[3] - Y[2]]
    out = np.zeros((hpx, wpx, 3), np.uint8); yy = 0
    for j in range(3):
        xx = 0
        for i in range(5):
            pieza = Image.fromarray(a[Y[j]:Y[j + 1], X[i]:X[i + 1]])
            pieza = pieza.resize((anchos[i], altos[j]), Image.LANCZOS) if pieza.size != (anchos[i], altos[j]) else pieza
            out[yy:yy + altos[j], xx:xx + anchos[i]] = np.asarray(pieza); xx += anchos[i]
        yy += altos[j]
    if not MARCO["tono"]:
        o = out.astype(float); o[o.max(2) < 30] = 0
        return Image.fromarray(np.clip(o * 0.92, 0, 255).astype("uint8"))   # bronce del propio marco, algo apagado
    L = out.astype(float).max(2) / 255.0
    oscuro = np.array([120, 84, 34.0]); claro = np.array([236, 204, 140.0])
    t = np.clip((L - 0.15) / 0.85, 0, 1)[..., None]
    col = (oscuro + (claro - oscuro) * t) * np.clip(L * 1.6, 0, 1)[..., None]
    col[L < 0.12] = 0
    return Image.fromarray(np.clip(col, 0, 255).astype("uint8"))

def ilustracion_fundida(ruta, wpx, hpx, arriba=0.30, lados=0.10, abajo=0.10, opacidad=1.0, ancla="abajo"):
    """La ilustración cubre la ventana (recorte centrado, anclado abajo) y se funde con el fondo por los bordes."""
    im = Image.open(ruta).convert("RGB")
    f = max(wpx / im.width, hpx / im.height)
    im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    x0 = (im.width - wpx) // 2; y0 = im.height - hpx if ancla == "abajo" else round((im.height - hpx) * (ancla if isinstance(ancla, float) else 0.5))
    im = np.asarray(im.crop((x0, y0, x0 + wpx, y0 + hpx))).astype(float)
    y = np.linspace(0, 1, hpx)[:, None]; x = np.linspace(0, 1, wpx)[None, :]
    def rampa(v, a): return np.clip(v / a, 0, 1) if a > 0 else np.ones_like(v)
    m = rampa(y, arriba) * rampa(1 - y, abajo) * rampa(x, lados) * rampa(1 - x, lados)
    m = m ** 1.3 * opacidad
    return Image.fromarray(np.clip(im * m[..., None], 0, 255).astype("uint8"))

def separador(ancho_in):
    """Filete con rombo central, simétrico: línea · rombo · línea en una sola fila centrada (Typst)."""
    l = max(0.05, ancho_in / 2 - 0.09)
    return (f'box(stack(dir: ltr, spacing: 0.04in, '
            f'box(height: 0.10in, align(horizon, line(length: {l:.3f}in, stroke: 0.7pt + rgb("{ORO_D}")))), '
            f'box(height: 0.10in, align(horizon, polygon(fill: rgb("{ORO_D}"), (0in, 0.05in), (0.05in, 0in), (0.10in, 0.05in), (0.05in, 0.10in)))), '
            f'box(height: 0.10in, align(horizon, line(length: {l:.3f}in, stroke: 0.7pt + rgb("{ORO_D}"))))))')

def marco_lomo(wpx, hpx):
    """Doble filete del lomo hecho con un tramo limpio del filete del marco de bronce (misma textura mate);
    esquinas a inglete, sin florones ni adornos de esquina."""
    src = np.asarray(Image.open(REC / MARCO["archivo"]).convert("RGB")).astype(float)
    s = 0.75                                                      # filete más fino que en las tapas: el lomo es estrecho
    v = src[160:1380, 12:52]                                      # tramo vertical liso (doble filete)
    h = np.transpose(v, (1, 0, 2))[::-1]                          # el mismo tramo, girado: idéntico en los cuatro lados
    a = round(v.shape[1] * s)
    tv = np.asarray(Image.fromarray(v.astype("uint8")).resize((a, hpx), Image.LANCZOS)).astype(float)
    th = np.asarray(Image.fromarray(h.astype("uint8")).resize((wpx, a), Image.LANCZOS)).astype(float)
    out = np.zeros((hpx, wpx, 3))
    out[:, :a] = tv; out[:, wpx - a:] = tv[:, ::-1]
    yy, xx = np.mgrid[0:a, 0:a]
    for y0, x0, fy, fx in ((0, 0, False, False), (0, wpx - a, False, True), (hpx - a, 0, True, False), (hpx - a, wpx - a, True, True)):
        bloque_h = th[:a, x0:x0 + a] if not fy else th[::-1][:a, x0:x0 + a]
        yr = (a - 1 - yy) if fy else yy; xr = (a - 1 - xx) if fx else xx
        usa_h = yr <= xr                                          # inglete a 45°
        reg = out[y0:y0 + a, x0:x0 + a]; reg[usa_h] = bloque_h[usa_h]; out[y0:y0 + a, x0:x0 + a] = reg
    out[:a, a:wpx - a] = th[:, a:wpx - a]; out[hpx - a:, a:wpx - a] = th[::-1][:, a:wpx - a]
    out[out.max(2) < 30] = 0
    return Image.fromarray(np.clip(out * 0.92, 0, 255).astype("uint8")), a / P      # imagen y grosor (in)

def main():
    dir_proy = (Path.cwd() / sys.argv[1]).resolve(); slug = dir_proy.name
    sal = sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else "_dracula"
    cfg = tomllib.loads((dir_proy / "libro.toml").read_text(encoding="utf-8"))["cubierta_maestra"]
    lomo = round(0.189 + 0.0025 * int(cfg["paginas"]), 3)
    W, Z, (Y0, Y1), (l0, l1) = zonas(lomo)
    M = 0.05
    Y_TIT = 0.72          # el bloque de título empieza bajo el florón superior
    fw = Z["portada"][1] - Z["portada"][0] - 2 * M; fh = Y1 - Y0 - 2 * M
    fy = Y0 + M; fx_p = Z["portada"][0] + M; fx_c = Z["contra"][0] + (Z["contra"][1] - Z["contra"][0] - fw) / 2
    WP, HP = round(W * P), round(10.417 * P)
    out = dir_proy / "cubierta"; out.mkdir(exist_ok=True)
    lienzo = piel(WP, HP)
    lienzo.paste(piel(round(l1 * P) - round(l0 * P), HP, oscuro=0.85, semilla=11), (round(l0 * P), 0))

    # ---------- bloque de título de portada (aparte, con desgaste suave del marfil) ----------
    bw = fw - float(cfg.get("margen_titulo", 1.5))
    tam_aut = min(14.0, bw * 72 / (0.82 * max(len(x) for x in cfg["autores"].split("|"))))
    aut = " \\ ".join(esc(x.upper()) for x in cfg["autores"].split("|"))
    tit = []
    grandes = [l.upper() for l in cfg["titulo"].split("|") if not l.startswith("~")]
    tam_tit = min(54.0, min(bw * 72 / (0.68 * len(l)) for l in grandes))   # todas las líneas al mismo cuerpo
    for linea in cfg["titulo"].split("|"):
        if linea.startswith("~"):
            tit.append(f'block(below: {float(cfg.get("aire_lineas", 0.04)) + 0.02:.2f}in, text(font: "Cinzel", weight: "bold", size: {float(cfg.get("cuerpo_menor", 24))}pt, fill: rgb("{MARFIL}"), tracking: 0.03em)[{esc(linea[1:].upper())}])')
        else:
            t = linea.upper(); tam = (cfg["cuerpos_titulo"][grandes.index(t)] if cfg.get("cuerpos_titulo") else tam_tit)
            # Con el interlineado justo, la línea anterior tapaba la tilde de las mayúsculas (ÓPERA, 17-12-2026):
            # en las líneas con mayúscula acentuada, el borde superior se mide por el contorno real del glifo.
            borde = ', top-edge: "bounds"' if any(c in t for c in "ÁÉÍÓÚÜÑ") and linea != cfg["titulo"].split("|")[0] else ""
            tit.append(f'block(above: 0pt, below: {float(cfg.get("aire_lineas", 0.04)):.2f}in, text(font: "Cinzel", weight: "bold", size: {tam:.1f}pt, fill: rgb("{MARFIL}"){borde})[{esc(t)}])')
    if cfg.get("titulo_imagen"):                                    # rótulo propio (PNG con transparencia) en lugar de Cinzel
        import shutil; shutil.copy(dir_proy / cfg["titulo_imagen"], out / f"_rotulo{sal}.png")
        tit = [f'block(above: 0pt, below: 0.04in, image("_rotulo{sal}.png", width: {float(cfg.get("ancho_titulo_imagen", bw))}in))']
    sub = " \\ ".join(esc(x.upper()) for x in cfg.get("subtitulo", "").split("|")) if cfg.get("subtitulo") else ""
    lineas_sub = cfg.get("subtitulo", "x").split("|")
    tam_sub = min(float(cfg.get('cuerpo_subtitulo', 14.0)), bw * 72 / (0.74 * max(len(x) for x in lineas_sub)))   # cada línea del subtítulo cabe entera
    # margen superior de 0,06 in: sin él, las tildes de la primera línea (MÉRIMÉE) se cortaban (15-12-2026)
    tit_typ = f'''#set page(width: {bw}in, height: auto, margin: (top: 0.06in, rest: 0pt), fill: none)
#set text(lang: "es", hyphenate: false)
#set par(justify: false)
#align(center, {{
  set par(leading: 0.45em)
  text(font: "Cinzel", weight: "bold", size: {tam_aut:.1f}pt, fill: rgb("{ORO_D}"), tracking: 0.10em)[{aut}]
  v(0.10in)
  {separador(bw * 0.82)}
  v({float(cfg.get('aire_titulo', 0.10))}in)
  set par(leading: 0.15em)
  {" ; ".join(tit)}
  {f"v({float(cfg.get('aire_subtitulo', 0.05))}in) ; set par(leading: 0.30em) ; text(font: \"Cinzel\", weight: \"bold\", size: " + f"{tam_sub:.1f}" + "pt, fill: rgb(\"" + ROJO + "\"), tracking: 0.02em)[" + sub + "]" if sub else ""}
  v(0.12in)
  {separador(bw * 0.82)}
}})
'''
    (out / f"_titulo{sal}.typ").write_text(tit_typ, encoding="utf-8")
    import typst
    t = np.asarray(Image.open(BytesIO(typst.compile(str(out / f"_titulo{sal}.typ"), format="png", ppi=300, root=str(out),
                                                     font_paths=[str(RAIZ / "fuentes")]))).convert("RGBA")).astype(float)
    th, tw = t.shape[:2]; rng = np.random.default_rng(5)
    def nz(e): return np.asarray(Image.fromarray((rng.random((max(2, th // e), max(2, tw // e))) * 255).astype("uint8")).resize((tw, th), Image.BICUBIC)).astype(float) / 255
    if not cfg.get("titulo_imagen"): t = desgaste_suave(t, (t[..., 0] > 170) & (t[..., 2] > 130), rng, nz)
    Image.fromarray(np.clip(t, 0, 255).astype("uint8"), "RGBA").save(out / f"_titulo{sal}.png")

    # ilustraciones (debajo del marco)
    ilu = dir_proy / cfg["ilustracion"]
    iw = fw - 0.30
    tit_fin = fy + Y_TIT + th / P                                   # fin del bloque de título (in)
    v0 = tit_fin - 0.25; v1 = fy + fh - 0.72; ih_top = v1 - v0      # la ilustración ocupa todo lo que queda
    ip = iw * float(cfg.get("escala_ilustracion", 1.0))             # < 1: ventana más estrecha, se ve más alto de la ilustración
    lienzo = aclarar(lienzo, ilustracion_fundida(ilu, round(ip * P), round(ih_top * P), arriba=float(cfg.get("fundido_arriba", 0.22)), lados=0.08, abajo=0.08, ancla=float(cfg.get("ancla_ilustracion", 0.15))),
                     round((fx_p + 0.15 + (iw - ip) / 2) * P), round(v0 * P))
    y_pie_c = min(fy + fh - 0.66, 0.709 + 9 - 0.25 - 1.2 - 0.30)   # «EL GABINETE NEGRO», por encima del código de barras
    ch = 2.6                                                        # contracubierta: eco de la ilustración al pie
    lienzo = aclarar(lienzo, ilustracion_fundida(dir_proy / cfg.get("ilustracion_contra", cfg["ilustracion"]), round(iw * P), round(ch * P), arriba=0.50, lados=0.15, abajo=0.12, opacidad=0.8),
                     round((fx_c + 0.15) * P), round((y_pie_c - 0.12 - ch) * P))   # termina sobre «EL GABINETE NEGRO»
    # marcos
    marco = marco_dracula(round(fw * P), round(fh * P))
    lienzo = aclarar(lienzo, marco, round(fx_p * P), round(fy * P))
    lienzo = aclarar(lienzo, marco, round(fx_c * P), round(fy * P))
    mlomo, grosor = marco_lomo(round((lomo - 0.12) * P), round((Y1 - Y0 - 0.12) * P))
    lienzo = aclarar(lienzo, mlomo, round((l0 + 0.06) * P), round((Y0 + 0.06) * P))
    interior = lomo - 0.12 - 2 * grosor                                # hueco libre dentro del marco del lomo (in)
    base = out / f"_base{sal}.png"; lienzo.save(base)
    # ---------- composición final (Typst) ----------
    sinop = "\n\n".join(md(p) for p in cfg["sinopsis"].split("\n\n"))
    rel = " · ".join(esc(x) for x in cfg.get("relatos_de", []))
    cw = fw - 1.5
    lomo_tit = esc(cfg["lomo"].replace("|", " ").upper())
    autor_lomo = " \\ ".join(esc(x.upper()) for x in cfg.get("autor_lomo", "").split("|")) if cfg.get("autor_lomo") else ""
    # «ARCHIVO ARCANO» del lomo: «ARCHIVO» (la línea más ancha, ≈ 5,5 em en Cinzel) cabe con 0,06 in de aire por lado
    tam_aa = min(8.5, (interior - 0.08) * 72 / 5.4)
    tam_aut_lomo = min(10.0, (interior - 0.08) * 72 / (0.80 * max([len(x) for x in cfg.get("autor_lomo", "x").split("|")])))
    # Título del lomo: centrado en el lomo; si es tan largo que pisaría los bloques de arriba o abajo (15-12-2026,
    # «El libro de los objetos malditos»), se centra en el hueco libre entre ambos y se reduce lo necesario.
    tam_tit_lomo = min(20, lomo * 72 * 0.30); centro_tit = (Y0 + Y1) / 2 + 0.05
    sup = Y0 + 0.30 + 0.16 + (0.55 if autor_lomo else 0)          # fin del bloque superior (separador, autor)
    inf = Y1 - 0.06 - grosor - 0.14 - 1.05                         # comienzo del bloque inferior (ARCHIVO ARCANO, n.º)
    largo = len(lomo_tit) * 0.74 * tam_tit_lomo / 72               # longitud estimada en Cinzel Bold (in)
    if centro_tit - largo / 2 < sup + 0.12 or centro_tit + largo / 2 > inf - 0.12:
        centro_tit = (sup + inf) / 2
        tam_tit_lomo = min(tam_tit_lomo, (inf - sup - 0.30) * 72 / (0.74 * len(lomo_tit)))
    typ = f'''#set page(width: {W}in, height: 10.417in, margin: 0pt)
#set text(font: "Libertinus Serif", lang: "es", hyphenate: false)
#set par(justify: false)
#place(top + left, image("{base.name}", width: {W}in, height: 10.417in))
// ---- portada ----
#place(top + left, dx: {fx_p + (fw - bw)/2}in, dy: {fy + Y_TIT - 0.06}in, image("_titulo{sal}.png", width: {bw}in))
#place(top + left, dx: {fx_p}in, dy: {fy + fh - 0.66}in, box(width: {fw}in, align(center,
  text(font: "Cinzel", weight: "bold", size: 10pt, fill: rgb("{ORO_D}"), tracking: 0.12em)[ARCHIVO ARCANO · {esc(cfg["volumen"])}])))
// ---- contracubierta ----
#place(top + left, dx: {fx_c + (fw - cw)/2}in, dy: {fy + 0.80}in, box(width: {cw}in, align(center, {{
  set par(leading: 0.5em, spacing: 0.9em)
  text(font: "Cinzel", weight: "bold", size: 13pt, fill: rgb("{ORO_D}"), tracking: 0.05em)[{esc(cfg["gancho"].upper())}]
  v(0.06in)
  {separador(cw * 0.6)}
  v(0.10in)
  set text(size: 10.8pt, fill: rgb("{CREMA}"))
  [{sinop}]
  {("v(0.06in) ; " + separador(cw * 0.45) + " ; v(0.05in) ; text(style: \"italic\", size: 10pt, fill: rgb(\"" + ORO_D + "\"))[Relatos de " + rel + "]") if rel else ""}
}})))
// Zona del código de barras de KDP (2 × 1,2 in, abajo a la derecha de la contracubierta, a 0,25 in del corte): nada encima.
// «EL GABINETE NEGRO» va centrado por encima de ella.
#place(top + left, dx: {fx_c}in, dy: {y_pie_c}in, box(width: {fw}in, align(center,
  text(font: "Cinzel", weight: "bold", size: 9pt, fill: rgb("{ORO_D}"), tracking: 0.18em)[EL GABINETE NEGRO])))
// ---- lomo ----
#place(top + left, dx: {l0}in, dy: {Y0 + 0.30}in, box(width: {lomo}in, align(center, {{
  set par(leading: 0.3em)
  {"text(font: \"Cinzel\", weight: \"bold\", size: " + f"{tam_aut_lomo:.1f}" + "pt, fill: rgb(\"" + ORO_D + "\"))[" + autor_lomo + "] ; v(0.08in) ; " if autor_lomo else ""}
  {separador(min(0.46, interior - 0.08))}
}})))
#place(top + left, dx: {(l0+l1)/2}in, dy: {centro_tit:.3f}in, place(center + horizon, rotate(90deg, reflow: false,
  text(font: "Cinzel", weight: "bold", size: {tam_tit_lomo:.1f}pt, fill: rgb("{ORO_D}"), tracking: 0.02em)[{lomo_tit}])))
#place(bottom + left, dx: {l0}in, dy: -{10.417 - (Y1 - 0.06 - grosor - 0.14):.3f}in, box(width: {lomo}in, align(center, {{   // anclado abajo, dentro del marco
  set par(leading: 0.3em)
  {separador(min(0.46, interior - 0.08))}
  v(0.08in)
  text(font: "Cinzel", weight: "bold", size: {tam_aa:.1f}pt, fill: rgb("{ORO_D}"))[ARCHIVO \\ ARCANO]
  v(0.05in)
  text(font: "Cinzel", weight: "bold", size: {min(15, lomo*72*0.19):.1f}pt, fill: rgb("{MARFIL}"))[{esc(cfg["volumen"])}]
  v(0.08in)
  {separador(min(0.46, interior - 0.08))}
}})))
'''
    src = out / f"_cubierta{sal}.typ"; src.write_text(typ, encoding="utf-8")
    pdf = out / f"{slug}_cubierta_tapa_dura{sal}.pdf"
    typst.compile(str(src), output=str(pdf), root=str(out), font_paths=[str(RAIZ / "fuentes")])
    full = Image.open(BytesIO(typst.compile(str(src), format="png", ppi=300, root=str(out), font_paths=[str(RAIZ / "fuentes")]))).convert("RGB")
    full.resize((full.width // 2, full.height // 2), Image.LANCZOS).save(out / f"{slug}_cubierta_tapa_dura{sal}.jpg", quality=90)
    c = full.crop((round((fx_p - 0.06) * P), round((fy - 0.06) * P), round((fx_p + fw + 0.06) * P), round((fy + fh + 0.06) * P)))
    hh = round(c.width * 1.6); bg = Image.new("RGB", (c.width, hh), (12, 12, 12)); bg.paste(c, (0, (hh - c.height) // 2))
    bg.resize((1600, 2560), Image.LANCZOS).save(out / f"{slug}_portada_ebook{sal}.jpg", quality=92)
    print(f"Cubierta Archivo Arcano (estilo Drácula): {cfg['paginas']} págs., lomo {lomo} in, total {W} × 10,417 in → {pdf.relative_to(RAIZ)}")

if __name__ == "__main__":
    main()
