# Extrae los relatos de la edición publicada de «El libro de los cultos prohibidos» al formato de texto de la casa.
import sys, re, fitz, json
pdf, salida = sys.argv[1], sys.argv[2]
d = fitz.open(pdf)
PARTES = {11: "I. LOS LIBROS MALDITOS", 141: "II. SOCIEDADES SECRETAS", 221: "III. RITUALES PROHIBIDOS",
          343: "IV. LOS DIOSES ANTIGUOS", 451: "V. EL ÚLTIMO UMBRAL"}
ANYOS = {"EL REPARADOR DE REPUTACIONES": 1895, "LA MÁSCARA": 1895, "EN LA CORTE DEL DRAGÓN": 1895, "EL PUEBLO BLANCO": 1904,
         "EL CONDE MAGNUS": 1904, "BRUJERÍAS ANCESTRALES": 1908, "EL GRAN DIOS PAN": 1894, "EL HOMBRE QUE FUE DEMASIADO LEJOS": 1904,
         "NEGOTIUM PERAMBULANS": 1922, "EL CEREMONIAL": 1925, "EL HORROR DE DUNWICH": 1929, "LA LLAMADA DE CTHULHU": 1928,
         "LA PIEDRA NEGRA": 1931, "UNA CASA ENTRE LOS LAURELES": 1910, "EL PUEBLO DEL ABISMO": 1918}

def texto_linea(l):
    out = ""
    for s in l["spans"]:
        t = s["text"]
        if not t: continue
        if "Italic" in s["font"] and t.strip():
            lead = t[:len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
            out += lead + "*" + t.strip() + "*" + trail
        else:
            out += t
    return re.sub(r"\*\s*\*", "", out).replace("  ", " ")

lineas = []   # (pagina, tipo, x0, x1, y, texto)
for pno in range(13, 521):
    if pno in PARTES: continue
    for b in d[pno - 1].get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            if not sp: continue
            x0, y0, x1, _ = l["bbox"]
            if y0 > 570: continue                       # folio
            f, size = sp[0]["font"], round(sp[0]["size"])
            t = texto_linea(l).strip()
            if f == "Carlito-Bold" and size == 13: tipo = "titulo"
            elif f == "Carlito-Bold": tipo = "seccion"
            elif f == "Caladea-Bold": tipo = "seccion"
            elif re.fullmatch(r"[*\s]+", t): tipo = "sep"
            elif x0 > 90 and 373 <= x1 <= 377.5: tipo = "derecha"
            elif x0 > 90: tipo = "centro"
            elif size == 10: tipo = "cita"
            else: tipo = "cuerpo"
            lineas.append([pno, tipo, x0, x1, y0, t])
lineas.sort(key=lambda r: (r[0], r[4], r[2]))

relatos = []; actual = None; par = []; partipo = None; prev = None
def cierra():
    global par, partipo
    if par and actual is not None:
        txt = " ".join(par)
        txt = re.sub(r"\s+", " ", txt).strip()
        if partipo == "cita": actual["lineas"].append("> " + txt)
        else: actual["lineas"].append(txt)
        actual["lineas"].append("")
    par = []; partipo = None

parte_pend = None
for i, (pno, tipo, x0, x1, y, t) in enumerate(lineas):
    for pp in sorted(PARTES):
        if prev is not None and prev[0] < pp <= pno: parte_pend = PARTES[pp]
    if prev is None and pno > 11: parte_pend = PARTES[11]
    if tipo == "titulo":
        cierra()
        actual = {"titulo": t, "lineas": [], "parte": parte_pend, "autor": None}; parte_pend = None
        relatos.append(actual); prev = (pno, tipo, y, x1); continue
    if actual is None: continue
    if actual["autor"] is None and tipo == "centro" and prev and prev[1] == "titulo":
        actual["autor"] = t; prev = (pno, "autor", y, x1); continue
    if tipo in ("cuerpo", "cita"):
        nuevo = True
        if par and partipo == tipo and prev:
            if prev[0] == pno and y - prev[2] < 20: nuevo = False
            elif prev[0] != pno and prev[3] >= 370: nuevo = False    # el párrafo sigue en la página siguiente
        if nuevo: cierra(); partipo = tipo
        par.append(t); prev = (pno, tipo, y, x1); continue
    cierra()
    if tipo == "seccion": actual["lineas"] += ["->**" + t + "**<-", ""]
    elif tipo == "sep": actual["lineas"] += ["***", ""]
    elif tipo == "derecha": actual["lineas"] += ["-->" + t]
    elif tipo == "centro": actual["lineas"] += ["->" + t + "<-"]
    if tipo in ("derecha", "centro") and i + 1 < len(lineas) and lineas[i + 1][1] not in ("derecha", "centro"):
        actual["lineas"].append("")
    prev = (pno, tipo, y, x1)
cierra()

import os
os.makedirs(salida, exist_ok=True)
resumen = []
for n, r in enumerate(relatos, 1):
    slug = re.sub(r"[^a-z0-9]+", "-", r["titulo"].lower().translate(str.maketrans("áéíóúñü", "aeiounu"))).strip("-")
    cab = []
    if r["parte"]: cab += ["# " + r["parte"], ""]
    cab += ["## " + r["titulo"], "-->*%s (%s)*" % (r["autor"], ANYOS.get(r["titulo"], "")), ""]
    cuerpo = re.sub(r"\n{3,}", "\n\n", "\n".join(cab + r["lineas"])).strip() + "\n"
    open(os.path.join(salida, "%02d_%s.md" % (n, slug)), "w").write(cuerpo)
    resumen.append((n, r["titulo"], r["autor"], r["parte"], len(cuerpo.split())))
for x in resumen: print(x)
