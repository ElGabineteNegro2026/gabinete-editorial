#!/usr/bin/env python3
"""Maquetación de un proyecto de El Gabinete Negro.

Uso:  python3 scripts/maquetar.py proyectos/<slug> [--solo pdf|docx|epub]

Lee  proyectos/<slug>/libro.toml   (metadatos; ver plantillas/libro.ejemplo.toml)
     proyectos/<slug>/texto/*.md   (en orden alfabético; ver CLAUDE.md, «Formato del texto»)
Genera en proyectos/<slug>/:
     build/libro.json                       datos intermedios
     interior/<slug>_interior_6x9.pdf      PDF de imprenta (Typst, plantillas/libro.typ)
     ebook/<slug>_kindle_create.docx        para importar en Kindle Create y exportar el KPF
     ebook/<slug>.epub                      EPUB (alternativa: KDP lo acepta directamente)
"""
import json, re, subprocess, sys, tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- lectura

INLINE = re.compile(r"(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|\*[^*]+\*)")

# Nota al pie en línea (22-12-2026): «palabra^[texto de la nota]». En el PDF, nota a pie de página (Typst #footnote);
# en el DOCX y el EPUB, llamada numerada y notas al final del capítulo. Run: ['', 'fn', runs_de_la_nota]
NOTA = re.compile(r"(\^\[[^\]]+\])")

def runs(texto):
    """'Hola *mundo*' -> [['Hola ', ''], ['mundo', 'i']]"""
    if "^[" in texto:
        out = []
        for trozo in NOTA.split(texto):
            if trozo.startswith("^[") and trozo.endswith("]"):
                out.append(["", "fn", runs(trozo[2:-1])])
            elif trozo:
                out += runs(trozo)
        return out
    out = []
    for trozo in INLINE.split(texto):
        if not trozo:
            continue
        if trozo.startswith("***"):
            out.append([trozo[3:-3], "bi"])
        elif trozo.startswith("**"):
            out.append([trozo[2:-2], "b"])
        elif trozo.startswith("*") and trozo.endswith("*") and len(trozo) > 2:
            out.append([trozo[1:-1], "i"])
        else:
            out.append([trozo, ""])
    return out

IMAGEN = re.compile(r"^!\[(.*)\]\(([^)]+)\)(?:\{([\d.]+)cm\})?$")   # «{7cm}» opcional: ancho en el PDF
# Lámina a página completa (Archivo Arcano): «@lamina ruta | pie» en cualquier línea del relato → página par frente a su apertura
LAMINA = re.compile(r"^@lamina\s+([^|]+?)\s*(?:\|\s*(.*))?$")

# Edición bilingüe enfrentada (22-12-2026, *El albatros y el cuervo*): «@bilingue original.txt traduccion.txt [max=N]» (N, estrofas por página)
# en una línea del capítulo. Los dos ficheros van por estrofas (línea en blanco entre ellas), con el mismo número de estrofas y
# de versos. Página par, original; impar, traducción. Dentro de una estrofa: «~glosa marginal», «@voz» (rótulo),
# «~~» (punto donde se puede partir) y, solo en la traducción, «!ruta | pie» (lámina a página completa, colocada por pares).
# Una estrofa de una línea en mayúsculas es un subtítulo. Solo sale en el PDF de imprenta.
BILINGUE = re.compile(r"^@bilingue\s+(\S+)\s+(\S+)(?:\s+max=(\d+))?$")

def lee_bilingue(f1, f2):
    a, b = ([e.split("\n") for e in re.split(r"\n\s*\n", f.read_text(encoding="utf-8").strip())] for f in (f1, f2))
    if len(a) != len(b): sys.exit(f"@bilingue: {f1.name} tiene {len(a)} estrofas y {f2.name}, {len(b)}")
    items, base = [], f2.parent.parent
    for ea, eb in zip(a, b):
        lams = [l[1:].partition("|") for l in eb if l.startswith("!")]
        def lado(e):
            return {"glosas": [runs(l[1:].strip()) for l in e if re.match(r"~[^~]", l)],
                    "trozos": [[([[l[1:], "voz"]] if l.startswith("@") else runs(l)) for l in t if not re.match(r"~[^~]|!", l)]
                               for t in _parte(e)]}
        def _parte(e):
            t = [[]]
            for l in e:
                if l.strip() == "~~": t.append([])
                else: t[-1].append(l)
            return t
        x, y = lado(ea), lado(eb)
        if [len(t) for t in x["trozos"]] != [len(t) for t in y["trozos"]]:
            sys.exit(f"@bilingue: versos distintos en la estrofa «{eb[0]}»")
        if len(eb) == 1 and eb[0].isupper():
            items.append({"titulo": [ea[0], eb[0]]}); continue
        laminas = []
        for ruta, _, pie in lams:
            r = (base / ruta.strip()).resolve()
            if not r.exists(): sys.exit(f"Falta la lámina {r}")
            laminas.append({"imagen": str(r.relative_to(RAIZ)), "pie": runs(pie.strip())})
        for i, (tx, ty) in enumerate(zip(x["trozos"], y["trozos"])):
            items.append({"en": tx, "es": ty, "seguido": i > 0, "gen": x["glosas"] if i == 0 else [],
                          "ges": y["glosas"] if i == 0 else [], "laminas": laminas if i == 0 else []})
    return items

def bloques_de(lineas, base=RAIZ):
    """Convierte líneas Markdown (sin títulos) en bloques.

    `![pie opcional](ruta)` en una línea propia inserta una imagen (ruta relativa al proyecto)."""
    bloques, buf, tipo = [], [], "p"
    menor = None   # «@menor»: el resto del capítulo va en cuerpo 9 pt (notas finales, bibliografía; 1-1-2027)
    def cierra():
        nonlocal buf, tipo
        if buf:
            bloques.append({"verso": [runs(x) for x in buf]} if tipo == "verso" else {tipo: runs(" ".join(buf))})
        buf, tipo = [], "p"
    for l in lineas:
        s = l.strip()
        if not s:
            cierra(); continue
        if s in ("***", "* * *", "---"):
            cierra(); bloques.append({"sep": True}); continue
        if s == "@menor":
            cierra(); menor = len(bloques); continue
        if s == "@pagina":   # salto de página manual, solo en el PDF de imprenta (25-12-2026)
            cierra(); bloques.append({"pagina": True}); continue
        if s.startswith("|"):   # verso: «| línea» conserva cada línea; una línea en blanco separa estrofas
            if tipo != "verso": cierra(); tipo = "verso"
            buf.append(s[1:].strip()); continue
        if s.startswith(">"):
            if tipo != "cita": cierra(); tipo = "cita"
            buf.append(s.lstrip("> ").strip()); continue
        if s.startswith("->") and s.endswith("<-"):
            cierra(); bloques.append({"centrado": runs(s[2:-2].strip())}); continue
        if s.startswith("-->"):
            cierra(); bloques.append({"derecha": runs(s[3:].strip())}); continue
        m = BILINGUE.match(s)
        if m:
            cierra(); bloques.append({"bilingue": lee_bilingue(base / m.group(1), base / m.group(2)),
                                       "max": int(m.group(3) or 99)}); continue
        m = IMAGEN.match(s)
        if m:
            ruta = (base / m.group(2)).resolve()
            if not ruta.exists():
                sys.exit(f"Falta la imagen {ruta}")
            cierra(); bloques.append({"imagen": str(ruta.relative_to(RAIZ)), "pie": runs(m.group(1).strip()),
                                       **({"ancho_cm": float(m.group(3))} if m.group(3) else {})}); continue
        buf.append(s)
    cierra()
    return [dict(b, menor=True) if menor is not None and k >= menor else b for k, b in enumerate(bloques)]

# Página de petición de reseña (encargo del 20-11-2026): breve, sin promesas ni incentivos
# (Amazon prohíbe ofrecer nada a cambio de una reseña). Se desactiva con `pagina_resena = false`
# en libro.toml; el texto puede cambiarse con `texto_resena = ["párrafo", …]`.
# Textos fijos del libro según el idioma (`idioma = "en"` en libro.toml para la línea en inglés)
TEXTOS = {
    "es": {"copyright": "© De la presente edición: El Gabinete Negro", "coleccion": "Colección", "volumen": "Volumen",
           "dp": "Esta edición utiliza un texto en dominio público revisado y adaptado para esta colección.",
           "publicada": "Edición publicada por El Gabinete Negro", "derechos": "Reservados todos los derechos de esta edición.",
           "firma": "— El Editor", "apendice": "APÉNDICE EXPLICATIVO", "indice": "Índice", "lang": "es", "region": "ES"},
    "en": {"copyright": "© This edition: El Gabinete Negro", "coleccion": "Collection", "volumen": "Volume",
           "dp": "This edition is based on public-domain texts, revised and edited for this collection.",
           "publicada": "Published by El Gabinete Negro", "derechos": "All rights in this edition reserved.",
           "firma": "— The Editor", "apendice": "NOTES ON THE STORIES", "indice": "Contents", "lang": "en", "region": "US"},
}
RESENA_EN = ("A Request from the Cabinet", [
    "If this book has kept you company through a long night, we would be grateful if you left a short review "
    "on the store where you bought it.",
    "A few lines are enough, favourable or not. An honest opinion helps other readers find these pages and allows "
    "an independent press to keep rescuing forgotten texts that deserve to be read again.",
    "Thank you for reading.",
])

RESENA_TITULO = "Una petición del Gabinete"
RESENA = [
    "Si este libro le ha acompañado en alguna noche larga, le agradeceríamos que dejara una breve reseña "
    "en la tienda donde lo adquirió.",
    "Bastan unas líneas, favorables o no. Una opinión sincera ayuda a otros lectores a encontrar estas páginas "
    "y permite a una editorial independiente seguir rescatando del olvido textos que merecen volver a leerse.",
    "Gracias por su lectura.",
]

def lee_proyecto(dir_proy: Path, tapa_dura=False):
    meta = tomllib.loads((dir_proy / "libro.toml").read_text(encoding="utf-8"))
    if tapa_dura:
        # [tapa_dura] puede cambiar subtítulo, volumen, créditos y traducción, y añadir textos propios de esa edición
        # (`texto_extra = "texto_tapa_dura"`: ficheros .md que se intercalan por nombre con los de texto/), 16-12-2026
        td = meta.get("tapa_dura", {})
        for k in ("subtitulo", "volumen", "creditos_obra", "traduccion", "nota_dp"):
            if k in td: meta[k] = td[k]
    col = json.loads((RAIZ / "colecciones" / f"{meta['coleccion']}.json").read_text(encoding="utf-8"))
    ficheros = list((dir_proy / "texto").glob("*.md"))
    if tapa_dura and meta.get("tapa_dura", {}).get("texto_extra"):
        ficheros += list((dir_proy / meta["tapa_dura"]["texto_extra"]).glob("*.md"))
    ficheros = sorted(ficheros, key=lambda f: f.name)
    prologo, apendice, cuerpo = [], [], []
    capitulos_impar = meta.get("capitulos_en_impar", False)
    for f in ficheros:
        lineas = f.read_text(encoding="utf-8").splitlines()
        nombre = f.stem.lower()
        if "prologo" in nombre:
            prologo += bloques_de([l for l in lineas if not l.startswith("#")], dir_proy); continue
        if "apendice" in nombre:
            apendice += bloques_de([l for l in lineas if not l.startswith("#")], dir_proy); continue
        actual, buf = None, []
        def vuelca():
            if actual is not None and actual["tipo"] == "capitulo":
                actual["bloques"] = bloques_de(buf, dir_proy)
            elif actual is not None and actual["tipo"] == "titulo-obra" and any(x.strip() for x in buf):
                actual["bloques"] = bloques_de(buf, dir_proy)   # dedicatoria / epígrafe bajo el título interior
        for l in lineas:
            if l.startswith("% "):
                vuelca(); buf = []
                tit, _, sub = l[2:].partition("|")   # «% TÍTULO|Subtítulo»
                actual = {"tipo": "titulo-obra", "titulo": tit.strip(), "subtitulo": sub.strip() or None}; cuerpo.append(actual)
            elif l.startswith("# "):
                vuelca(); buf = []
                actual = {"tipo": "parte", "titulo": l[2:].strip(), "subtitulo": None}; cuerpo.append(actual)
            elif l.startswith("## "):
                if actual is not None and actual["tipo"] == "parte" and actual["subtitulo"] is None and not any(x.strip() for x in buf) \
                        and not re.match(r"[IVXLC]+(\. |$)", l[3:].strip()):   # «## I» o «## I. TÍTULO» es capítulo, no subtítulo
                    actual["subtitulo"] = l[3:].strip(); continue
                vuelca(); buf = []
                actual = {"tipo": "capitulo", "titulo": l[3:].strip(), "impar": capitulos_impar, "bloques": []}
                cuerpo.append(actual)
            else:
                m = LAMINA.match(l.strip())
                if m and actual is not None and actual["tipo"] in ("capitulo", "parte"):   # también tras «# PARTE»
                    ruta = (dir_proy / m.group(1).strip()).resolve()
                    if not ruta.exists(): sys.exit(f"Falta la lámina {ruta}")
                    actual["lamina"] = {"imagen": str(ruta.relative_to(RAIZ)), "pie": runs((m.group(2) or "").strip())}
                    continue
                buf.append(l)
        vuelca()
    datos = {
        "titulo": meta["titulo"], "subtitulo": meta.get("subtitulo"), "autor": meta["autor"],
        "volumen": meta.get("volumen", "x"),
        # «XX» → «Volumen XX»; un texto («Edición especial») se imprime tal cual
        "volumen_txt": (f"{TEXTOS[meta.get('idioma', 'es')]['volumen']} {meta.get('volumen', 'x')}" if re.fullmatch(r"[IVXLC]+|\d+|x", str(meta.get("volumen", "x")))
                        else str(meta.get("volumen"))),
        "isbn": meta.get("isbn", "En trámite"),
        # ISBN del ebook: el de KDP para tapa blanda (979-8…) no vale para el ebook; "" = sin línea de ISBN
        "isbn_ebook": meta.get("isbn_ebook", meta.get("isbn", "En trámite")),
        "aire_rotulos": meta.get("aire_rotulos", False),
        # ilustración en la portadilla (1-1-2027): `portadilla_imagen = "laminas/x.jpg"`
        "portadilla_imagen": (str((dir_proy / meta["portadilla_imagen"]).resolve().relative_to(RAIZ)) if meta.get("portadilla_imagen") else None),
        "creditos_obra": meta.get("creditos_obra"), "traduccion": meta.get("traduccion"),
        "proximo_titulo": meta.get("proximo_titulo"),
        # `nota_dp` en libro.toml sustituye la nota de dominio público; `apendice_titulo`, el título del apéndice
        "textos": {**TEXTOS[meta.get("idioma", "es")],
                   **({"dp": meta["nota_dp"]} if "nota_dp" in meta else {}),
                   **({"apendice": meta["apendice_titulo"]} if "apendice_titulo" in meta else {})},
        # Apéndice compuesto de páginas PDF ya diseñadas (p. ej. «Documentos reservados» de Cultos prohibidos):
        # `apendice_pdf = "fuente/x.pdf"`; en el PDF de imprenta se insertan a página completa (con su propio folio);
        # en DOCX/EPUB van como imágenes (`apendice_imagenes = ["fuente/x-01.png", …]`).
        "apendice_pdf": ({"ruta": str((dir_proy / meta["apendice_pdf"]).relative_to(RAIZ)),
                          "paginas": int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(dir_proy / meta["apendice_pdf"])],
                                         capture_output=True, text=True).stdout).group(1))}
                         if meta.get("apendice_pdf") else None),
        "resena": ({"titulo": RESENA_EN[0] if meta.get("idioma") == "en" else RESENA_TITULO,
                    "texto": meta.get("texto_resena", RESENA_EN[1] if meta.get("idioma") == "en" else RESENA)}
                   if meta.get("pagina_resena", True) else None),
        "prologo": prologo, "cuerpo": cuerpo, "coleccion": col,
        # `partes_ilustradas = true`: la lámina de cada parte ES la página de parte (la imagen ya lleva el título)
        "partes_ilustradas": meta.get("partes_ilustradas", False),
        "apendice": apendice + [{"imagen": str((dir_proy / r).relative_to(RAIZ)), "pie": []} for r in meta.get("apendice_imagenes", [])],
    }
    return meta, col, datos

# ---------------------------------------------------------------- PDF (Typst)

def hace_pdf(dir_proy, slug, json_path, sufijo=""):
    import typst
    out = dir_proy / "interior" / f"{slug}_interior{sufijo}_6x9.pdf"
    out.parent.mkdir(exist_ok=True)
    def compila(extra):
        typst.compile(str(RAIZ / "plantillas" / "libro.typ"), output=str(out), root=str(RAIZ),
                      font_paths=[str(RAIZ / "fuentes")],
                      sys_inputs={"datos": "/" + str(json_path.relative_to(RAIZ)), **extra})
        info = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True).stdout
        return int(re.search(r"Pages:\s+(\d+)", info).group(1))
    paginas = compila({})
    if paginas % 2:  # la imprenta exige un número par de páginas
        paginas = compila({"blanca_final": "1"})
    print(f"PDF: {out.relative_to(RAIZ)} ({paginas} páginas)")
    return out, paginas

# ---------------------------------------------------------------- DOCX para Kindle Create

def hace_docx(dir_proy, slug, meta, col, datos):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.shared import Pt, Cm, RGBColor
    from docx.oxml.ns import qn

    d = Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(15.24), Cm(22.86)
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, m, Cm(2.03))

    def fuente(estilo, nombre, tam, negrita=None, color=None):
        st = d.styles[estilo]
        st.font.name = nombre; st.font.size = Pt(tam)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), nombre)
        if negrita is not None: st.font.bold = negrita
        st.font.color.rgb = color or RGBColor(0, 0, 0)
        return st
    n = fuente("Normal", "Cambria", 11)
    n.paragraph_format.space_after = Pt(6); n.paragraph_format.line_spacing = 1.15
    for est, tam in (("Heading 1", 14), ("Heading 2", 13)):
        h = fuente(est, "Calibri", tam, True)
        h.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        h.paragraph_format.space_before = Pt(24); h.paragraph_format.space_after = Pt(24)
        h.paragraph_format.page_break_before = True
        h.font.italic = False

    notas = []   # notas del capítulo en curso (se vuelcan con vuelca_notas)
    def p_runs(rs, align=WD_ALIGN_PARAGRAPH.JUSTIFY, estilo=None):
        p = d.add_paragraph(style=estilo); p.alignment = align
        for r_ in rs:
            t, s = r_[0], r_[1]
            if s == "fn":
                notas.append(r_[2]); r = p.add_run(str(len(notas))); r.font.superscript = True; continue
            r = p.add_run(t); r.italic = "i" in s; r.bold = "b" in s
        return p
    def vuelca_notas():
        if not notas: return
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(18)
        r = p.add_run("Notas"); r.bold = True; r.font.size = Pt(9.5)
        for k, rs in enumerate(notas, 1):
            p = p_runs([[f"{k}. ", ""]] + rs)
            for r in p.runs: r.font.size = Pt(9.5)
        notas.clear()
    def bloques(bs):
        for b in bs:
            if "pagina" in b: continue
            if "sep" in b: p_runs([["* * *", ""]], WD_ALIGN_PARAGRAPH.CENTER)
            elif "cita" in b:
                p = p_runs(b["cita"]); p.paragraph_format.left_indent = Cm(1); p.paragraph_format.right_indent = Cm(1)
            elif "verso" in b:
                p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.left_indent = Cm(1.5)
                for k, linea in enumerate(b["verso"]):
                    if k: p.add_run().add_break()
                    for r_ in linea:
                        t, st = r_[0], r_[1]
                        if st == "fn":   # nota al pie dentro de un verso (25-12-2026)
                            notas.append(r_[2]); r = p.add_run(str(len(notas))); r.font.superscript = True; continue
                        r = p.add_run(t); r.italic = "i" in st; r.bold = "b" in st
            elif "centrado" in b: p_runs(b["centrado"], WD_ALIGN_PARAGRAPH.CENTER)
            elif "derecha" in b: p_runs(b["derecha"], WD_ALIGN_PARAGRAPH.RIGHT)
            elif "imagen" in b:
                p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                ruta = RAIZ / b["imagen"]
                try:
                    p.add_run().add_picture(str(ruta), width=Cm(11))
                except Exception:   # JPEG sin cabecera JFIF/Exif (p. ej. de Wikimedia): se normaliza con ImageMagick
                    tmp = RAIZ / "build" / "img"; tmp.mkdir(parents=True, exist_ok=True)
                    norm = tmp / (ruta.stem + "_docx.jpg")
                    subprocess.run(["convert", str(ruta), "-colorspace", "sRGB", "-quality", "92", str(norm)], check=True)
                    p.add_run().add_picture(str(norm), width=Cm(11))
                if b["pie"]: p_runs(b["pie"], WD_ALIGN_PARAGRAPH.CENTER)
            else: p_runs(b["p"])
    def salto():
        d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    def centrado(texto, tam=None, negrita=False, antes=0):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(antes)
        r = p.add_run(texto); r.bold = negrita
        if tam: r.font.size = Pt(tam)

    if col.get("emblema_inicial"):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(RAIZ / col["emblema_inicial"]), width=Cm(3.2)); salto()
    # Portadilla
    centrado(datos["titulo"], 22, True, 60)
    if datos["subtitulo"]: centrado(datos["subtitulo"], *((14, False) if len(datos["subtitulo"]) > 40 else (22, True)))
    centrado(datos["autor"], 14, antes=30)
    if datos.get("portadilla_imagen"):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(12)
        p.add_run().add_picture(str(RAIZ / datos["portadilla_imagen"]), height=Cm(11))
    centrado(f"{col['linea_coleccion']} · {datos['volumen']}\nEl Gabinete Negro", 9, antes=12 if datos.get("portadilla_imagen") else 60)
    salto()
    # Créditos
    T = datos["textos"]
    for t in [T["copyright"], f"{T['coleccion']}: {col['nombre']}\n{datos['volumen_txt']}"] \
             + (datos["creditos_obra"] or []) \
             + [T["dp"]] \
             + ([datos["traduccion"]] if datos["traduccion"] else []) \
             + ([f"ISBN: {datos['isbn_ebook']}"] if datos["isbn_ebook"] else []) + [T["publicada"], T["derechos"]]:
        p = d.add_paragraph(t); p.runs[0].font.size = Pt(9.5)
    salto()
    if col.get("ex_libris"):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(RAIZ / col["ex_libris"]), width=Cm(8)); salto()
    # Manifiesto
    if col.get("manifiesto_subtitulo"):
        centrado(col["manifiesto_titulo"], negrita=True); centrado(col["manifiesto_subtitulo"], negrita=True)
    else:
        d.add_paragraph().add_run(col["manifiesto_titulo"]).bold = True
    for g in col["manifiesto"]:
        p = d.add_paragraph("\n".join(g))
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if len(g) == 1 else WD_ALIGN_PARAGRAPH.LEFT
    # Prólogo
    if datos["prologo"]:
        d.add_heading(col["prologo_titulo"], level=2)
        bloques(datos["prologo"])
        p_runs([[datos["textos"]["firma"] + "\nEl Gabinete Negro", ""]], WD_ALIGN_PARAGRAPH.RIGHT)
        vuelca_notas()
    # Cuerpo
    for s in datos["cuerpo"]:
        if s["tipo"] == "titulo-obra":
            salto(); centrado(s["titulo"], 12, True, 70)
            if s.get("subtitulo"): centrado(s["subtitulo"], 11)
            if s.get("bloques"): bloques(s["bloques"]); vuelca_notas()
        elif s["tipo"] == "parte":
            d.add_heading(s["titulo"], level=1)
            if s["subtitulo"]: centrado(s["subtitulo"], 14, True)
        else:
            d.add_heading(s["titulo"], level=2)
            if s.get("lamina"):
                bloques([{"imagen": s["lamina"]["imagen"], "pie": s["lamina"]["pie"]}])
            bloques(s["bloques"])
            vuelca_notas()
    # Apéndice
    d.add_heading(datos["textos"]["apendice"], level=2)
    bloques(datos["apendice"])
    vuelca_notas()
    salto()
    r = d.add_paragraph().add_run("El Gabinete Negro"); r.bold = True; r.italic = True
    d.add_paragraph("\n".join(col["apendice"]))
    if col.get("proximo_titulo") and datos["proximo_titulo"]:
        centrado("Próximo título: " + (datos["proximo_titulo"] or ""))
    if datos.get("resena"):
        salto(); centrado(datos["resena"]["titulo"], 12, True, 60)
        for t in datos["resena"]["texto"]:
            p = d.add_paragraph(t); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_runs([["— El Gabinete Negro", ""]], WD_ALIGN_PARAGRAPH.RIGHT)
    # Sin índice: Kindle Create genera la tabla de contenidos a partir de los títulos.
    out = dir_proy / "ebook" / f"{slug}_kindle_create.docx"
    out.parent.mkdir(exist_ok=True)
    d.core_properties.title = datos["titulo"]; d.core_properties.author = datos["autor"]
    d.core_properties.language = "es-ES"
    d.save(out)
    print(f"DOCX: {out.relative_to(RAIZ)}")
    return out

# ---------------------------------------------------------------- EPUB

def hace_epub(dir_proy, slug, docx_path, meta, datos):
    out = dir_proy / "ebook" / f"{slug}.epub"
    cmd = ["pandoc", str(docx_path), "-o", str(out), "--split-level=2", "--toc", "--toc-depth=2",
           "-M", f"title={datos['titulo']}", "-M", f"author={datos['autor']}", "-M", "lang=es-ES",
           "-M", "publisher=El Gabinete Negro", "--css", str(RAIZ / "plantillas" / "ebook.css")]
    portada = dir_proy / "cubierta" / f"{slug}_portada_ebook.jpg"
    if portada.exists():
        cmd += ["--epub-cover-image", str(portada)]
    subprocess.run(cmd, check=True)
    print(f"EPUB: {out.relative_to(RAIZ)}")
    return out

# ----------------------------------------------------------------

def main():
    dir_proy = (Path.cwd() / sys.argv[1]).resolve()
    solo = sys.argv[sys.argv.index("--solo") + 1] if "--solo" in sys.argv else None
    slug = dir_proy.name
    tapa_dura = "--tapa-dura" in sys.argv
    meta, col, datos = lee_proyecto(dir_proy, tapa_dura)
    if tapa_dura:
        # Edición en tapa dura de un libro de tapa blanda: mismo texto + láminas de [tapa_dura] e ISBN propio.
        # Solo genera el PDF interior_tapa_dura; la tapa blanda y el ebook no cambian.
        td = meta.get("tapa_dura", {})
        datos["isbn"] = td.get("isbn", "En trámite")
        caps = [s for s in datos["cuerpo"] if s["tipo"] in ("capitulo", "parte")]   # primera coincidencia por título
        for titulo, ruta, pie in td.get("laminas", []):
            c = next((x for x in caps if x["titulo"] == titulo), None)
            if c is None: sys.exit(f"[tapa_dura] lámina para un capítulo que no existe: {titulo}")
            r = (dir_proy / ruta).resolve()
            if not r.exists(): sys.exit(f"Falta la lámina {r}")
            c["lamina"] = {"imagen": str(r.relative_to(RAIZ)), "pie": runs(pie)}
        solo = "pdf"
    build = dir_proy / "build"; build.mkdir(exist_ok=True)
    jp = build / ("libro_tapa_dura.json" if tapa_dura else "libro.json")
    jp.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    capitulos = sum(1 for s in datos["cuerpo"] if s["tipo"] == "capitulo")
    palabras = sum(len(r[0].split()) for s in datos["cuerpo"] if s["tipo"] == "capitulo"
                   for b in s["bloques"] for k in ("p", "cita", "centrado", "derecha") if k in b for r in b[k] if r[1] != "fn")
    print(f"{datos['titulo']} — {col['nombre']} — {capitulos} capítulos, {palabras} palabras")
    if solo in (None, "pdf"):
        hace_pdf(dir_proy, slug, jp, "_tapa_dura" if tapa_dura else "")
    if solo in (None, "docx", "epub"):
        dx = hace_docx(dir_proy, slug, meta, col, datos)
        if solo in (None, "epub"):
            hace_epub(dir_proy, slug, dx, meta, datos)

if __name__ == "__main__":
    main()
