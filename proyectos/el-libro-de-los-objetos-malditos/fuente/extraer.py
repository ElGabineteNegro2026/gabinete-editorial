# Extrae el prólogo y los relatos de la edición publicada de «El libro de los objetos malditos» (python-docx → OpenOffice,
# Cambria 11, 326 págs.) al formato de texto de la casa. Adaptado de el-libro-de-los-cultos-prohibidos/fuente/extraer.py.
# Uso: python3 extraer.py <publicado_interior_6x9.pdf> <dir_texto> [<informe_dudas.txt>]
import sys, re, os, fitz
pdf, salida = sys.argv[1], sys.argv[2]
dudas_txt = sys.argv[3] if len(sys.argv) > 3 else None
d = fitz.open(pdf)

PROLOGO = range(7, 12)          # pp. 7-11 (sin la firma, que pone la plantilla)
CUERPO = range(13, 309)         # pp. 13-308; el apéndice empieza en la 309
# título publicado → (slug del fichero, autor normalizado, año del original)
RELATOS = [
    ("La pata del mono", "la-pata-del-mono", "W. W. Jacobs", 1902),
    ("El diablo de la botella", "el-diablo-de-la-botella", "Robert Louis Stevenson", 1891),
    ("El retrato oval", "el-retrato-oval", "Edgar Allan Poe", 1845),
    ("El pie de la momia", "el-pie-de-la-momia", "Théophile Gautier", 1840),
    ("La Venus de Ille", "la-venus-de-ille", "Prosper Mérimée", 1837),
    ("El grabado", "el-grabado", "M. R. James", 1904),
    ("El libro del canon Alberico", "el-libro-del-canon-alberico", "M. R. James", 1895),
    ("El tesoro del abad Thomas", "el-tesoro-del-abad-thomas", "M. R. James", 1904),
    ("Silba y acudiré", "silba-y-acudire", "M. R. James", 1904),
    ("La casa de muñecas embrujada", "la-casa-de-munecas-embrujada", "M. R. James", 1923),
    ("El diario del señor Poynter", "el-diario-del-senor-poynter", "M. R. James", 1919),
    ("La calavera aullante", "la-calavera-aullante", "F. Marion Crawford", 1908),
    ("El embudo de cuero", "el-embudo-de-cuero", "Arthur Conan Doyle", 1902),
    ("El huevo de cristal", "el-huevo-de-cristal", "H. G. Wells", 1897),
]
INFO = {r[0]: r[1:] for r in RELATOS}
# Láminas (fuente/extraer_laminas.py; créditos en laminas/CREDITOS.md): «@lamina» bajo el «##» de cada relato
_PIE = "ilustración de la primera edición (2026)."
LAMINAS = {n + 1: ("laminas/%s.jpg" % f, "*%s*, %s" % (t, _PIE)) for n, (f, t) in enumerate([
    ("01_pata-de-mono", "La pata de mono"), ("02_botella", "La botella"), ("03_retrato-oval", "El retrato oval"),
    ("04_pie-de-momia", "El pie de la momia"), ("05_venus", "La Venus de Ille"), ("06_grabado-mansion", "El grabado"),
    ("07_album-alberico", "El álbum del canónigo Alberic"), ("08_piedra-siete-ojos", "La piedra de los siete ojos"),
    ("09_silbato", "El silbato"), ("10_casa-de-munecas", "La casa de muñecas"),
    ("11_estampado-poynter", "El estampado del señor Poynter"), ("12_calavera", "La calavera en su caja"),
    ("13_embudo", "El embudo de cuero"), ("14_huevo-de-cristal", "El huevo de cristal")])}

def texto_linea(l):
    out = ""
    for s in l["spans"]:
        t = s["text"] if "text" in s else "".join(c["c"] for c in s["chars"])
        if not t: continue
        if "Italic" in s["font"] and t.strip():
            lead = t[:len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
            out += lead + "*" + t.strip() + "*" + trail
        else:
            out += t
    return re.sub(r"\*(\s*)\*", r"\1", out)

def lineas_de(paginas):
    res = []   # [pagina, tipo, x0, x1, y, texto, cursiva_entera, justificada]
    for pno in paginas:
        for b in d[pno - 1].get_text("rawdict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]: s["text"] = "".join(c["c"] for c in s["chars"])
                sp = [s for s in l["spans"] if s["text"].strip()]
                if not sp: continue
                x0, y0, x1, _ = l["bbox"]
                f, size = sp[0]["font"], round(sp[0]["size"])
                t = texto_linea(l).strip()
                if y0 > 560 and re.fullmatch(r"\d+", t): continue        # folio (a 578 o 599 pt según la página)
                ital = all("Italic" in s["font"] for s in sp)
                # espacio medio entre palabras: ≈ 2,42 pt sin justificar; más ancho = línea justificada (el párrafo sigue)
                chars = [c for s in l["spans"] for c in s["chars"]]
                tinta = sum(c["bbox"][2] - c["bbox"][0] for c in chars if c["c"] != " ")
                n_esp = max(t.count(" "), 1)
                justif = (x1 - x0 - tinta) / n_esp > 2.6
                if f.startswith("Calibri") and size == 13: tipo = "titulo"
                elif re.fullmatch(r"[*\s]+", t): tipo = "sep"
                elif x0 > 90 and x1 > 360: tipo = "derecha"
                elif x0 > 90: tipo = "centro"
                else: tipo = "cuerpo"
                res.append([pno, tipo, x0, x1, y0, t, ital, justif])
    res.sort(key=lambda r: (r[0], r[4], r[2]))
    return res

dudas = []
def une(a, b):
    """Une dos líneas de un mismo párrafo (guion de final de línea en compuestos: bric-à-|brac)."""
    if re.search(r"\w-$", a): return a + b
    if re.search(r"\s[—–-]$", a): return a + b          # raya de apertura de inciso a final de línea: «malabaristas —|dijo»
    return a + " " + b

def parrafos(lineas, destino):
    par = []; ital = True; prev = None
    def cierra():
        nonlocal par, ital
        if par:
            txt = par[0]
            for x in par[1:]: txt = une(txt, x)
            txt = re.sub(r"\*(\s*)\*", r"\1", re.sub(r"[  ]{2,}", " ", txt)).strip()
            if ital and txt.startswith("*") and txt.endswith("*"): txt = "> " + txt     # carta o nota en cursiva
            destino.extend([txt, ""])
        par = []; ital = True
    for pno, tipo, x0, x1, y, t, it, ju in lineas:
        if tipo == "cuerpo":
            nuevo = True
            if par and prev and prev[1] == "cuerpo":
                if prev[0] == pno: nuevo = y - prev[2] > 20
                else:                                                   # cambio de página: sigue si la última línea iba justificada
                    nuevo = not prev[5]
                    fin = re.search(r"[.!?…»”:\"]\**$", prev[4])
                    if (nuevo and prev[3] >= 370) or (not nuevo and fin):
                        dudas.append("p. %d/%d: «…%s» | «%s…» → %s" % (prev[0], pno, prev[4][-40:], t[:40], "separado" if nuevo else "unido"))
            if nuevo: cierra()
            par.append(t); ital = ital and it; prev = (pno, tipo, y, x1, t, ju); continue
        cierra()
        if tipo == "sep": destino.extend(["***", ""])
        elif tipo == "derecha": destino.extend(["-->" + (t if not it else "*" + t.strip("* ") + "*"), ""])
        elif tipo == "centro": destino.extend(["->" + t + "<-", ""])
        prev = (pno, tipo, y, x1, t, False)
    cierra()

def escribe(nombre, lineas):
    txt = re.sub(r"\n{3,}", "\n\n", "\n".join(lineas)).strip() + "\n"
    open(os.path.join(salida, nombre), "w").write(txt)
    return len(re.findall(r"\w+", re.sub(r"^(##|@lamina|-->).*$", "", txt, flags=re.M)))

os.makedirs(salida, exist_ok=True)
# Prólogo: sin el título «Prólogo» ni la firma (líneas alineadas a la derecha de la p. 11)
pro = [l for l in lineas_de(PROLOGO) if l[1] == "cuerpo"]
out = []; parrafos(pro, out)
print("00_prologo.md", escribe("00_prologo.md", out))

# Relatos
todas = lineas_de(CUERPO)
bloques = []; act = None
for l in todas:
    if l[1] == "titulo":
        act = {"titulo": l[5], "lineas": [], "autor_pub": None}; bloques.append(act); continue
    if act is None: continue
    if act["autor_pub"] is None and l[1] == "centro":
        act["autor_pub"] = l[5]; continue
    act["lineas"].append(l)
assert [b["titulo"] for b in bloques] == [r[0] for r in RELATOS], [b["titulo"] for b in bloques]
for n, b in enumerate(bloques, 1):
    slug, autor, anyo = INFO[b["titulo"]]
    cab = ["## " + b["titulo"].upper()]
    if n in LAMINAS: cab.append("@lamina %s | %s" % LAMINAS[n])
    cab += ["-->*%s (%s)*" % (autor, anyo), ""]
    cuerpo = []; parrafos(b["lineas"], cuerpo)
    nombre = "%02d_%s.md" % (n, slug)
    print(nombre, "| autor publicado: %r" % b["autor_pub"], "|", escribe(nombre, cab + cuerpo))
if dudas_txt:
    open(dudas_txt, "w").write("\n".join(dudas) + "\n")
print("cortes de página dudosos:", len(dudas))
