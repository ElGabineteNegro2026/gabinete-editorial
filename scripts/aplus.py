#!/usr/bin/env python3
"""Contenido A+ de KDP con el estilo de la casa, «Las cinco estancias» (guía: plantillas/aplus.md).

Uso:
  python3 scripts/aplus.py proyectos/<slug>

Lee proyectos/<slug>/aplus/aplus.toml y deja en proyectos/<slug>/aplus/ los ficheros listos para subir:
  1_umbral.jpg       1940 x 1200   «Encabezado estándar de imagen con texto»
  2_voz.jpg          1940 x 600    «Superposición estándar de imagen y texto»: imagen SIN texto; la cita va en el cuadro
  3_lamina_1..3.jpg   600 x 600    «Tres imágenes y texto estándar»
  4_pieza.jpg        1940 x 1200   «Encabezado estándar de imagen con texto»
  5_<slug>.jpg        300 x 600    «Tabla comparativa estándar» (una por libro)
  vista_escritorio.jpg y vista_movil.jpg   simulación para revisar (no se suben)

Reglas que comprueba: texto de imagen >= 64 px sobre 1940 (legible en el móvil), ficheros < 2 MB, RGB.
Deja además KDP_PASOS.md: el orden de los módulos en el Administrador de contenido A+, qué imagen va en cada uno y qué
texto se escribe en cada campo (guía: plantillas/aplus.md).
"""
import subprocess, sys, tempfile, tomllib
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "fuentes"
MIN_TEXTO = 64          # px sobre 1940 de ancho: unos 13 px en un móvil de 390
LIMITE = 2_000_000      # la guía de contenido A+ de KDP pide menos de 2 MB

# fondo, medio y luz tiñen las ilustraciones; metal: filetes y rótulos; texto: títulos; acento: solo el rombo
PALETAS = {
    "archivo-arcano": dict(fondo="#0b0a09", medio="#6b4f2c", luz="#ecdcb8", metal="#c9a25a", texto="#efe6d2", acento="#b3262b"),
    "camara-sellada": dict(fondo="#14110e", medio="#6e5430", luz="#ead9b4", metal="#c9a24b", texto="#efe6d2", acento="#c9a24b"),
    "limite-abisal": dict(fondo="#101617", medio="#2f5a60", luz="#d3e6e6", metal="#8fb8bd", texto="#e2efef", acento="#8fb8bd"),
    "archivo-lupin": dict(fondo="#101e27", medio="#38586a", luz="#ead9b4", metal="#c9a24b", texto="#efe6d2", acento="#b3262b"),
    "bibliotheca-arcana": dict(fondo="#12151a", medio="#4a4f5c", luz="#f2e8d5", metal="#b9985a", texto="#f2e8d5", acento="#a3242c"),
}


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def f_titulo(t):
    return ImageFont.truetype(str(FUENTES / "PlayfairDisplay-SemiBold.ttf"), t)


def f_texto(t, cursiva=False, peso=600):
    f = ImageFont.truetype(str(FUENTES / f"CormorantGaramond{'-Italic' if cursiva else ''}.ttf"), t)
    f.set_variation_by_axes([peso])
    return f


def duotono(im, p, gamma=1.0):
    """Tiñe cualquier ilustración con la paleta de la colección: así todas parecen del mismo archivo."""
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1).point(lambda v: int(255 * (v / 255) ** gamma))
    return ImageOps.colorize(g, rgb(p["fondo"]), rgb(p["luz"]), rgb(p["medio"]))


def tenir(im, p, gamma=1.0):
    """Duotono de la colección o, en los libros impresos a todo color (`color = true` en aplus.toml), la lámina tal cual."""
    if p.get("color"):
        return im.convert("RGB").point([int(255 * (v / 255) ** gamma) for v in range(256)] * 3)
    return duotono(im, p, gamma)


def papel_negro(tam, p, semilla=7):
    """Fondo de la casa: casi negro, con grano y una luz muy leve en el centro."""
    w, h = tam
    r = np.random.default_rng(semilla)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot((x - w / 2) / w, (y - h / 2) / h)
    luz = 1 + 1.5 * np.clip(1 - d / 0.6, 0, 1) ** 1.6
    a = np.array(rgb(p["fondo"]), np.float32) * luz[..., None] + r.normal(0, 2.2, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def degradado(tam, puntos, vertical=False):
    """Máscara L con paradas [(posición 0-1, opacidad 0-1), ...]."""
    w, h = tam
    n = h if vertical else w
    v = np.interp(np.linspace(0, 1, n), [a for a, _ in puntos], [b for _, b in puntos]) * 255
    m = np.repeat(v[:, None], w, 1) if vertical else np.repeat(v[None, :], h, 0)
    return Image.fromarray(m.astype(np.uint8))


def encajar(im, tam, foco=(0.5, 0.5)):
    return ImageOps.fit(im, tam, Image.LANCZOS, centering=tuple(foco))


def rombo(d, x, y, r, color):
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=color)


def filete(d, x0, x1, y, p, centro=None):
    """Filete de la casa: línea de metal partida por un rombo del color de acento."""
    c = (x0 + x1) / 2 if centro is None else centro
    m = rgb(p["metal"])
    if c - 26 > x0:
        d.line([(x0, y), (c - 26, y)], fill=m, width=3)
    d.line([(c + 26, y), (x1, y)], fill=m, width=3)
    rombo(d, c, y, 13, rgb(p["acento"]))


def marco(im, p, margen=36):
    d = ImageDraw.Draw(im)
    w, h = im.size
    m = rgb(p["metal"])
    tenue = tuple((a + b) // 2 for a, b in zip(m, rgb(p["fondo"])))
    d.rectangle([margen, margen, w - margen, h - margen], outline=m, width=3)
    d.rectangle([margen + 12, margen + 12, w - margen - 12, h - margen - 12], outline=tenue, width=1)


def lineas(d, x, y, texto, fuente, color, salto=1.14, ancla="la"):
    if fuente.size < MIN_TEXTO:
        sys.exit(f"Texto de {fuente.size} px: el mínimo de la casa es {MIN_TEXTO}: «{texto}»")
    for l in texto.split("|"):
        d.text((x, y), l, font=fuente, fill=color, anchor=ancla)
        if d.textbbox((x, y), l, font=fuente, anchor=ancla)[2] > d.im.size[0] - 60:
            sys.exit(f"Línea demasiado larga: «{l}»")
        y += fuente.size * salto
    return y


def umbral(c, p, base):
    W, H = 1940, 1200
    im = papel_negro((W, H), p)
    ancho = c.get("ancho", 1220)
    il = Image.open(base / c["ilustracion"]).convert("RGB")
    il = il.resize((ancho, round(il.height * ancho / il.width)), Image.LANCZOS)
    top = c.get("desde", 0)
    il = il.crop((0, top, ancho, top + H))
    m = np.minimum(np.asarray(degradado(il.size, [(0, 0), (.28, 1), (1, 1)])),
                   np.asarray(degradado(il.size, [(0, 1), (.86, 1), (1, .25)], True)))
    im.paste(il, (W - ancho, 0), Image.fromarray(m))
    marco(im, p)
    d = ImageDraw.Draw(im)
    x = 130
    lineas(d, x, 215, c["rotulo"], f_texto(68), rgb(p["metal"]))
    y = lineas(d, x, 330, c["gancho"], f_titulo(c.get("cuerpo", 128)), rgb(p["texto"]))
    filete(d, x, x + 560, y + 62, p, centro=x + 13)
    lineas(d, x, y + 110, c["firma"], f_texto(70, True), rgb(p["texto"]), 1.12)
    return im


def voz(c, p, base):
    W, H = 1940, 600
    im = papel_negro((W, H), p)
    il = Image.open(base / c["ilustracion"])
    il = ImageOps.crop(il, round(min(il.size) * c.get("recorte", .03)))     # fuera el borde del escaneo
    ancho = c.get("ancho", 1440)                                 # la ilustración va a la izquierda: KDP pone el cuadro a la derecha
    il = tenir(encajar(il, (ancho, H), c.get("foco", (.5, .5))), p, c.get("gamma", 1.0))
    im.paste(il, (0, 0), degradado((ancho, H), [(0, 1), (.5, .97), (.78, .25), (1, 0)]))
    # Sin texto en la imagen: KDP lo prohíbe en este módulo («No incluya texto a la imagen de fondo; añádalo solo al
    # cuadro superpuesto», 22-12-2026). La cita y el autor se escriben en el cuadro superpuesto (fondo oscuro), que KDP
    # coloca siempre a la derecha, sobre la zona oscura de la imagen (comprobado en el editor, 23-12-2026).
    return im


def lamina(c, p, base):
    il = Image.open(base / c["archivo"])
    w, h = il.size
    if "caja" in c:     # recorte en fracciones: izquierda, arriba, ancho (cuadrado)
        l, t, a = c["caja"]
        il = il.crop((int(l * w), int(t * h), int(l * w + a * w), int(t * h + a * w)))
    il = tenir(encajar(il, (600, 600)), p, c.get("gamma", 1.0 if p.get("color") else 1.1))
    d = ImageDraw.Draw(il)
    d.rectangle([0, 0, 599, 599], outline=rgb(p["fondo"]), width=14)
    d.rectangle([14, 14, 585, 585], outline=rgb(p["metal"]), width=2)
    return il


def pagina(pdf, n, alto):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pdftoppm", "-r", "220", "-f", str(n), "-l", str(n), "-png", "-singlefile", str(pdf), f"{t}/p"], check=True)
        im = Image.open(f"{t}/p.png").convert("RGB")
        return im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)


def libro_abierto(pdf, par, alto, gris=False, blanco=False, sangrado=0):
    """Doble página real del interior sobre papel crema (o blanco), con la curva del medianil.
    sangrado: fracción de la altura del PDF que se corta arriba, abajo y en el borde exterior."""
    alto_pdf = round(alto / (1 - 2 * sangrado))
    s = (alto_pdf - alto) // 2
    a, b = pagina(pdf, par, alto_pdf), pagina(pdf, par + 1, alto_pdf)
    a, b = a.crop((s, s, a.width, s + alto)), b.crop((0, s, b.width - s, s + alto))
    if gris:        # interior en blanco y negro: que la imagen no prometa láminas en color
        a, b = a.convert("L").convert("RGB"), b.convert("L").convert("RGB")
    w = a.width
    pl = Image.new("RGB", (2 * w, alto))
    pl.paste(a, (0, 0)); pl.paste(b, (w, 0))
    x = np.abs(np.arange(2 * w) - w + .5) / w
    sombra = 1 - .5 * np.exp(-x / .035) - .13 * np.exp(-x / .16)
    v = np.asarray(pl).astype(np.float32) / 255 * np.array([250, 248, 243] if blanco else [243, 233, 211], np.float32) * sombra[None, :, None]
    pl = Image.fromarray(np.clip(v, 0, 255).astype(np.uint8))
    g = 10                                        # canto de las páginas de debajo y borde de la tapa
    out = Image.new("RGBA", (2 * w + 4 * g, alto + 3 * g), (24, 21, 18, 255))
    d = ImageDraw.Draw(out)
    for k in range(g, 0, -2):
        d.rectangle([2 * g - k, g, 2 * g + 2 * w + k, g + alto + k // 2], fill=(200 - 6 * k, 188 - 6 * k, 160 - 6 * k, 255))
    out.paste(pl, (2 * g, g))
    return out


def con_sombra(im, obj, xy, fuerza=210):
    s = Image.new("L", im.size, 0)
    s.paste(obj.getchannel("A").point(lambda v: v * fuerza // 255), (xy[0] + 10, xy[1] + 28))
    im.paste((0, 0, 0), (0, 0), s.resize((im.width // 4, im.height // 4)).filter(ImageFilter.GaussianBlur(9)).resize(im.size))
    im.paste(obj, xy, obj)


def pieza(c, p, base):
    W, H = 1940, 1200
    im = papel_negro((W, H), p, 11)
    # luz de lámpara tras el libro, para que la tapa negra no se pierda en el fondo
    halo = Image.new("L", (W // 4, H // 4), 0)
    ImageDraw.Draw(halo).ellipse([30, 90, 460, 330], fill=95)
    im.paste(rgb(p["medio"]), (0, 0), halo.filter(ImageFilter.GaussianBlur(45)).resize((W, H)))
    marco(im, p)
    d = ImageDraw.Draw(im)
    lineas(d, W // 2, 140, c["titulo"], f_titulo(c.get("cuerpo", 92)), rgb(p["texto"]), ancla="mm")
    filete(d, W // 2 - 280, W // 2 + 280, 226, p)
    ab = libro_abierto(base / c["interior"], c["doble_pagina"], 800, c.get("interior_gris", False),
                       c.get("papel") == "blanco", c.get("sangrado", 0))
    con_sombra(im, ab, (W - 95 - ab.width, 300))
    t = Image.open(base / c["portada"]).convert("RGBA")
    t = t.resize((round(t.width * 780 / t.height), 780), Image.LANCZOS)
    dt = ImageDraw.Draw(t)
    dt.rectangle([0, 0, t.width - 1, t.height - 1], outline=(92, 76, 50, 255), width=2)
    con_sombra(im, t, (110, 330), 255)
    return im


def ficha(c, p, base):
    im = papel_negro((300, 600), p, 5)
    t = Image.open(base / c["portada"]).convert("RGB")
    t = t.resize((264, round(t.height * 264 / t.width)), Image.LANCZOS)
    y = (600 - t.height) // 2
    im.paste(t, (18, y))
    d = ImageDraw.Draw(im)
    d.rectangle([17, y - 1, 282, y + t.height], outline=(92, 76, 50), width=1)
    for yy in (y // 2, 600 - y // 2):
        filete(d, 60, 240, yy, p)
    return im


def guardar(im, ruta):
    im = im.convert("RGB")
    for q in (94, 90, 86, 80):
        im.save(ruta, "JPEG", quality=q, subsampling=0, dpi=(300, 300))
        if ruta.stat().st_size < LIMITE:
            break
    else:
        sys.exit(f"{ruta.name} pasa de 2 MB")
    print(f"{ruta.name:34s} {im.width} x {im.height}  {ruta.stat().st_size // 1024} KB")
    return im


def envolver(d, texto, f, ancho):
    out, l = [], ""
    for w in texto.split():
        if l and d.textlength(l + " " + w, font=f) > ancho:
            out.append(l); l = w
        else:
            l = (l + " " + w).strip()
    return out + [l]


def vista(cfg, ims, ancho, movil):
    """Simulación aproximada de la página (texto de Amazon en Carlito). ancho en px reales, a 2x."""
    s = 2; W = ancho * s; pad = (14 if movil else 0) * s
    im = Image.new("RGB", (W, 12000), "white"); d = ImageDraw.Draw(im); y = 10 * s
    C = lambda t, b=False: ImageFont.truetype(str(FUENTES / f"Carlito-{'Bold' if b else 'Regular'}.ttf"), t * s)

    def texto(t, x, y, w, tam, b=False):
        for l in envolver(d, t, C(tam, b), w):
            d.text((x, y), l, font=C(tam, b), fill=(15, 17, 17)); y += int(tam * 1.4 * s)
        return y

    def banda(i, y):
        w = W - 2 * pad; o = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS)
        im.paste(o, (pad, y)); return y + o.height + 14 * s

    def cuadro(y0, alto):
        """Simula el cuadro superpuesto de KDP (fondo oscuro, 70 % de opacidad) con la cita en la letra de Amazon."""
        w = W - 2 * pad; bw = int(w * (0.9 if movil else 0.4)); x0 = pad + int(w * .96) - bw
        lineas_ = envolver(d, cfg["voz"]["cita"].replace("|", " "), C(15 if movil else 17), bw - 40 * s)
        bh = int(len(lineas_) * 17 * 1.4 * s + 52 * s)
        yb = y0 + max(0, (alto - bh) // 2)
        caja = Image.new("RGBA", (bw, bh), (15, 17, 17, 178)); im.paste(caja, (x0, yb), caja)
        yy = yb + 16 * s
        for l in lineas_:
            d.text((x0 + 20 * s, yy), l, font=C(15 if movil else 17), fill="white"); yy += int(17 * 1.4 * s)
        d.text((x0 + 20 * s, yy + 4 * s), cfg["voz"]["autor_cuadro"], font=C(14, True), fill="white")

    for clave in ("umbral", "voz", "laminas", "pieza"):
        if clave == "voz":
            y0 = y; y = banda(ims[clave], y); cuadro(y0, y - y0 - 14 * s); y += 24 * s; continue
        if clave != "laminas":
            y = banda(ims[clave], y)
            if cfg[clave].get("texto_titulo"):
                y = texto(cfg[clave]["texto_titulo"], pad, y, W - 2 * pad, 19, True)
                y = texto(cfg[clave]["texto"], pad, y + 4 * s, W - 2 * pad, 15)
            y += 24 * s
        elif movil:
            for i, l in zip(ims["laminas"], cfg["laminas"]):
                y = banda(i, y); y = texto(l["titulo"], pad, y, W - 2 * pad, 17, True)
                y = texto(l["texto"], pad, y + 2 * s, W - 2 * pad, 15) + 20 * s
        else:
            col = 300 * s; hueco = (W - 3 * col) // 2; ys = []
            for k, (i, l) in enumerate(zip(ims["laminas"], cfg["laminas"])):
                x = k * (col + hueco); im.paste(i.resize((col, col), Image.LANCZOS), (x, y))
                yy = texto(l["titulo"], x, y + col + 12 * s, col, 17, True); ys.append(texto(l["texto"], x, yy + 2 * s, col, 14))
            y = max(ys) + 30 * s
    libros = cfg["coleccion"]["libros"]; filas = cfg["coleccion"]["filas"]
    izq = (0 if movil else 130) * s; n = 2 if movil else len(libros); col = (W - izq - 2 * pad) // n
    x0 = pad + izq; hh = 0
    for k, (i, l) in enumerate(list(zip(ims["fichas"], libros))[:n]):
        im.paste(i.resize((150 * s, 300 * s), Image.LANCZOS), (x0 + k * col, y))
        hh = max(hh, texto(l["titulo"], x0 + k * col, y + 310 * s, col - 14 * s, 14, True))
    y = hh + 10 * s
    for j, fila in enumerate(filas):
        d.line([(pad, y), (W - pad, y)], fill=(213, 217, 217), width=s); y += 8 * s
        if movil:
            y = texto(fila, pad, y, W, 13, True)
        fin = y if movil else texto(fila, 0, y, izq - 10 * s, 13, True)
        for k, l in enumerate(libros[:n]):
            fin = max(fin, texto(l["valores"][j], x0 + k * col, y, col - 14 * s, 13))
        y = fin + 8 * s
    return im.crop((0, 0, W, y + 20 * s))


def pasos(cfg, out):
    """Guía para montar el A+ en KDP, módulo a módulo, con los textos de cada campo."""
    u, v, pz, col = cfg["umbral"], cfg["voz"], cfg["pieza"], cfg["coleccion"]
    t = [f"# Contenido A+ · cómo montarlo en KDP", "",
         "Generado por `scripts/aplus.py`. Administrador de contenido A+ de KDP → *Crear contenido A+* → *Contenido A+ básico*.", "",
         "**Antes de empezar:** KDP abre el diseño con un módulo **«Logotipo estándar de la empresa» (600:180)**. No forma parte",
         "de las cinco estancias: **bórralo con la ✕** (el máximo son cinco módulos y los cinco son nuestros).", "",
         "Después, con *Añadir módulo*, crea estos cinco en este orden:", "",
         "## 1. Encabezado de imagen con texto estándar · «El umbral»",
         "- Imagen (970 × 600): `1_umbral.jpg` (1940 × 1200, la misma proporción, al doble).",
         f"- Título: {u['texto_titulo']}", f"- Texto: {u['texto']}", f"- Texto alternativo: {u['alt']}", "",
         "## 2. Superposición estándar de imagen y texto · «La voz»",
         "- Imagen de fondo (1940 × 600): `2_voz.jpg`. **No lleva texto**: KDP lo prohíbe en este módulo.",
         "- Módulo «Superposición de texto **oscuro** e imagen estándar»: el cuadro sale siempre a la **derecha**.",
         f"- Título del cuadro: (vacío)", f"- Texto del cuadro (en cursiva): {v['cita'].replace('|', ' ')}",
         f"- Segunda línea, sin cursiva: {v['autor_cuadro']}", f"- Texto alternativo: {v['alt']}", "",
         "## 3. Tres imágenes y texto estándar · «Las láminas»",
         "- Título del módulo: (vacío)"]
    for i, l in enumerate(cfg["laminas"], 1):
        t += [f"- Imagen {i} (600 × 600): `3_lamina_{i}.jpg` · título: {l['titulo']} · texto: {l['texto']} · alt: {l['alt']}"]
    t += ["", "## 4. Encabezado de imagen con texto estándar · «La pieza»",
          "- Imagen (970 × 600): `4_pieza.jpg` (1940 × 1200).",
          f"- Título: {pz['texto_titulo']}", f"- Texto: {pz['texto']}", f"- Texto alternativo: {pz['alt']}", "",
          "## 5. Tabla comparativa estándar · «La colección»",
          f"- Título: {col['titulo']}", f"- Filas (métricas): {', '.join(col['filas'])}"]
    for l in col["libros"]:
        t += [f"- `5_{l['slug']}.jpg` · ASIN {l['asin']} · título: {l['titulo']} · " +
              " · ".join(f"{f}: {x}" for f, x in zip(col["filas"], l["valores"]))]
    t += ["", "Al terminar: *Vista previa* (escritorio y móvil) → *Aplicar ASIN* (tapa dura y, si lo hay, ebook) → *Enviar para su",
          "aprobación*. KDP lo revisa en un máximo de ocho días hábiles. Se crea por separado en cada mercado.", ""]
    (out / "KDP_PASOS.md").write_text("\n".join(t), encoding="utf-8")
    print("KDP_PASOS.md")


def main():
    base = Path(sys.argv[1]).resolve()
    out = base / "aplus"
    cfg = tomllib.loads((out / "aplus.toml").read_text(encoding="utf-8"))
    # `paleta` en aplus.toml, para los libros cuya colección no tiene paleta propia en libro.toml
    clave = cfg.get("paleta") or tomllib.loads((base / "libro.toml").read_text(encoding="utf-8"))["coleccion"]
    p = PALETAS[clave] | {"color": cfg.get("color", False)}
    if len(cfg["laminas"]) != 3 or len(cfg["coleccion"]["libros"]) > 5:
        sys.exit("Tienen que ser tres láminas y, como mucho, cinco libros en la tabla")
    ims = {"umbral": guardar(umbral(cfg["umbral"], p, base), out / "1_umbral.jpg"),
           "voz": guardar(voz(cfg["voz"], p, base), out / "2_voz.jpg"),
           "laminas": [guardar(lamina(l, p, base), out / f"3_lamina_{i}.jpg") for i, l in enumerate(cfg["laminas"], 1)],
           "pieza": guardar(pieza(cfg["pieza"], p, base), out / "4_pieza.jpg"),
           "fichas": [guardar(ficha(l, p, base), out / f"5_{l['slug']}.jpg") for l in cfg["coleccion"]["libros"]]}
    pasos(cfg, out)
    vista(cfg, ims, 970, False).save(out / "vista_escritorio.jpg", quality=88)
    vista(cfg, ims, 390, True).save(out / "vista_movil.jpg", quality=88)


if __name__ == "__main__":
    main()
