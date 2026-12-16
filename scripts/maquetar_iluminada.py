#!/usr/bin/env python3
"""Interior de la línea iluminada (color prémium, tapa dura 7 × 10 in) con plantillas/iluminada.typ.

Uso: python3 scripts/maquetar_iluminada.py proyectos/<slug>

Lee libro.toml ([[relatos]] con archivo, expediente, color, pestana, emblema, lamina, lema, caso, lugar, sintomas,
original) y texto/*.md en el formato de la casa, con los capítulos como `### NUM | Título` (NUM vacío = prólogo).
Escribe build/libro.typ y interior/<slug>_iluminada_7x10.pdf.
"""
import re, shutil, sys, tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RESENA = [
    "Si este libro le ha acompañado en alguna noche larga, le agradeceríamos que dejara una breve reseña "
    "en la tienda donde lo adquirió.",
    "Bastan unas líneas, favorables o no. Una opinión sincera ayuda a otros lectores a encontrar estas páginas "
    "y permite a una editorial independiente seguir rescatando del olvido textos que merecen volver a leerse.",
    "Gracias por su lectura.",
]

def esc(t):
    return re.sub(r'([\\#$@<>\[\]`_*~=/])', r'\\\1', t)

def inline(t):
    """Markdown en línea (**negrita**, *cursiva*) → Typst, escapando el resto."""
    out, pos = [], 0
    for m in re.finditer(r'\^\[(.+?)\]|\*\*(.+?)\*\*|\*(.+?)\*', t):
        out.append(esc(t[pos:m.start()]))
        if m.group(1) is not None: out.append(f'#footnote[{inline(m.group(1))}]')
        else: out.append(f'#strong[{inline(m.group(2))}]' if m.group(2) is not None else f'#emph[{inline(m.group(3))}]')
        pos = m.end()
    out.append(esc(t[pos:]))
    return ''.join(out)

def tstr(s):
    return '"' + str(s).replace('\\', '\\\\').replace('"', '\\"') + '"'

def relato_dict(r, titulo):
    campos = dict(titulo=titulo, color=r["color"], tab=r["color"], pestana=r.get("pestana", 70), expediente=r.get("expediente", ""),
                  emblema=r.get("emblema"), lema=r.get("lema", ""), caso=r.get("caso", ""), lugar=r.get("lugar", ""),
                  sintomas=r.get("sintomas", ""), original=r.get("original", ""))
    def v(x):
        if x is None: return "none"
        if isinstance(x, (int, float)): return str(x)
        if x == campos["emblema"]: return tstr("../" + x)
        return tstr(x)
    return "(" + ", ".join(f"{k}: {v(x)}" for k, x in campos.items()) + ")"

def palabras_typst(t):
    """Convierte un párrafo a Typst y lo parte en palabras sin romper #emph[...] ni #strong[...]."""
    src = inline(t); out, cur, prof, i = [], "", 0, 0
    while i < len(src):
        ch = src[i]
        if ch == "\\" and i + 1 < len(src): cur += src[i:i + 2]; i += 2; continue
        if ch == "[": prof += 1
        elif ch == "]": prof -= 1
        if ch == " " and prof == 0:
            if cur: out.append(cur)
            cur = ""
        else: cur += ch
        i += 1
    if cur: out.append(cur)
    return out

def mezcla(c1, c2, f):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * f):02X}" for x, y in zip(a, b))

def cuerpo_relato(md, c, progresion=None, cabecera=None, capitulares=None):
    L = md.split("\n"); out = []; tras_titulo = False
    ncap = sum(1 for l in L if l.strip().startswith("### ")); icap = -1; fondo_actual = None
    parrafo = []
    def vuelca():
        nonlocal tras_titulo
        if not parrafo: return
        t = " ".join(parrafo).strip(); parrafo.clear()
        if tras_titulo and re.match(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]', t):
            m = re.match(r'(\w)(\w*)(.*)', t, re.S)
            letra, resto_palabra, resto = m.group(1), m.group(2), m.group(3)
            pal = palabras_typst(resto.strip())
            primera = f'[#smallcaps[{esc(resto_palabra)}]' + (']' if resto.startswith(" ") or not pal else pal.pop(0) + ']')
            arr = ", ".join([primera] + [f"[{w}]" for w in pal])
            fondo = f', fondo: "../{fondo_actual}"' if fondo_actual else ""
            out.append(f'#capitular([{esc(letra.upper())}], ({arr},), c{fondo})')
        elif tras_titulo:
            out.append(f'#par(first-line-indent: 0pt)[{inline(t)}]')
        else:
            out.append(inline(t))
        out.append("")
        tras_titulo = False
    for l in L:
        s = l.strip()
        if s.startswith("## "): continue
        if s.startswith("### "):
            vuelca(); num, _, tit = s[4:].partition("|"); icap += 1
            if progresion:
                col = mezcla(progresion[0], progresion[1], icap / max(ncap - 1, 1))
                out.append(f'#let c = rgb("{col}")'); out.append(f'#relato-actual.update(r => (..r, color: "{col}"))')
            cab = (f', cab: "../{cabecera}"' if cabecera else "") if icap == 0 else ""   # cada capítulo en página nueva (16-12-2026)
            out.append(f'#capitulo({tstr(num.strip())}, [{inline(tit.strip())}], c{cab})'); tras_titulo = True
            ncapnum = sum(1 for x in out if x.startswith("#capitulo(") and not x.startswith('#capitulo(""'))
            fondo_actual = capitulares[ncapnum - 1] if (capitulares and num.strip() and ncapnum - 1 < len(capitulares)) else None
            continue
        if not s: vuelca(); continue
        if s == "***": vuelca(); out.append("#separador(c: c)"); continue
        if s.startswith("> "): vuelca(); out.append(f'#cita[{inline(s[2:])}]'); continue
        if s.startswith("| ") or s == "|":   # versos: líneas consecutivas en un bloque sangrado
            vuelca()
            if out and out[-1].startswith("#verso["): out[-1] = out[-1][:-1] + " #linebreak() " + inline(s[2:]) + "]"
            else: out.append(f'#verso[{inline(s[2:])}]')
            continue
        if s.startswith("->") and s.endswith("<-"): vuelca(); out.append(f'#centrado[{inline(s[2:-2])}]'); continue
        if s.startswith("-->"): vuelca(); out.append(f'#derecha[{inline(s[3:])}]'); continue
        m = re.fullmatch(r'@lamina\s+(.+?)\s*(?:\|\s*(.*))?', s)
        if m:
            vuelca(); pie = f'[{inline(m.group(2))}]' if m.group(2) else "none"
            if (PROY / m.group(1)).exists(): out.append(f'#lamina-sangre("../{m.group(1)}", pie: {pie}, c: c)')
            else: out.append(f'#hueco-lamina([{inline(m.group(2) or m.group(1))}], c: c)')
            continue
        m = re.fullmatch(r'@doble\s+(.+?)\s*(?:\|\s*(.*))?', s)
        if m:
            vuelca(); pie = f'[{inline(m.group(2))}]' if m.group(2) else "none"
            out.append(f'#lamina-doble("../{m.group(1)}", pie: {pie}, c: c)'); continue
        m = re.fullmatch(r'!\[(.*?)\]\((.+?)\)', s)
        if m:
            vuelca(); out.append(f'#vineta("../{m.group(2)}", pie: [{inline(m.group(1))}])'); continue
        parrafo.append(s)
    vuelca()
    return "\n".join(out)

# ── comprobación de paridad sobre el PDF (más fiable que `salto-a`, que a veces mide la página anterior) ──
# (anclaje en build/libro.typ, detector de la página en el PDF, paridad exigida). Si una página cae en la paridad
# equivocada se inserta una página en blanco sin folio justo antes de su anclaje y se recompila.
REGLAS = [
    ("#ficha-expediente(", lambda p: "SÍNTOMAS" in p.get_text().replace(" ", ""), "par"),
    ("#lamina-doble(", lambda p: any(r.width > 900 and r.x0 > -200 for im in p.get_images(full=True) for r in p.get_image_rects(im[0])), "par"),
    ("[ILUSTRACIONES])", lambda p: p.get_text().replace(" ", "").strip().startswith("ILUSTRACIONES"), "impar"),
    ("[PRÓLOGO])", lambda p: p.get_text().replace(" ", "").strip().startswith("PRÓLOGO"), "impar"),
    ("[APÉNDICE])", lambda p: p.get_text().replace(" ", "").strip().startswith("APÉNDICE"), "impar"),
    ("[SOBRE LAS ILUSTRACIONES])", lambda p: "SOBRELASILUSTRACIONES" in p.get_text().replace(" ", ""), "impar"),
]
BLANCA = "#page(header: none, footer: none)[#sin-folio()#sin-cabeza()]\n"

def paridades(proy, compila, pdf):
    """Corrige siempre la PRIMERA infracción del libro (en orden de páginas) y recompila: así un ajuste nunca deja
    obsoleto otro anterior (antes podían acumularse dos páginas en blanco seguidas)."""
    import fitz
    f = proy / "build/libro.typ"
    for _ in range(30):
        doc = fitz.open(stream=pdf, filetype="pdf"); src = f.read_text(encoding="utf-8"); peor = None
        for ancla, detecta, paridad in REGLAS:
            paginas = [i + 1 for i, p in enumerate(doc) if detecta(p)]
            pos = []; k = src.find(ancla)
            while k >= 0: pos.append(k); k = src.find(ancla, k + 1)
            for pg, k in zip(paginas, pos):
                if (pg % 2 == 0) != (paridad == "par"):
                    if peor is None or pg < peor[0]:
                        ini = src.rfind("#page", 0, k) if ancla.startswith("[") else src.rfind("\n", 0, k) + 1
                        peor = (pg, ini)
                    break
        if peor is None: return pdf
        src = src[:peor[1]] + BLANCA + src[peor[1]:]
        f.write_text(src, encoding="utf-8"); pdf = compila()
    print("AVISO: no se han podido ajustar todas las paridades"); return pdf

def main():
    global PROY
    proy = PROY = (Path.cwd() / sys.argv[1]).resolve()
    cfg = tomllib.loads((proy / "libro.toml").read_text(encoding="utf-8"))
    (proy / "build").mkdir(exist_ok=True); (proy / "interior").mkdir(exist_ok=True)
    shutil.copy(RAIZ / "plantillas/iluminada.typ", proy / "build/iluminada.typ")
    tit, sub, autor, ilus = cfg["titulo"], cfg.get("subtitulo", ""), cfg["autor"], cfg.get("ilustrador", "")
    fp = proy / "texto/00_prologo.md"
    if fp.exists():
        ps = [x.strip() for x in fp.read_text(encoding="utf-8").split("\n\n") if x.strip()]
        prologo = "\n\n".join(inline(x) for x in ps) + '\n\n#v(6mm)\n#derecha[— El Editor\\ #text(size: 10pt, style: "italic")[El Gabinete Negro]]'
    else:
        prologo = '#align(center, text(style: "italic", fill: sepia)[Prólogo pendiente.])'
    if cfg.get("portada_orla"):
        portada = (f'#portada-orla("../{cfg["portada_orla"]}", {tstr(autor.upper())}, {tstr(tit)}, [{inline(sub)}], {tstr(ilus.upper())})')
    else:
        portada = f'''#page[#sin-folio()
  #set par(first-line-indent: 0pt)
  #v(14mm)
  #align(center)[
    #text(font: "Cinzel", size: 9pt, tracking: 0.32em, fill: sepia)[{esc(autor.upper())}]
    #v(12mm)
    #text(font: "Cormorant Garamond", size: 54pt, weight: "semibold", fill: rgb("#8E1B24"))[{esc(tit)}]
    #v(-4mm)
    #text(font: "Cormorant Garamond", style: "italic", size: 17pt)[{esc(sub)}]
    #v(8mm)
    #floron(rgb("#8E1B24"))
    #v(1fr)
    #text(size: 10pt, style: "italic")[Ilustraciones de]\\
    #text(font: "Cinzel", size: 10.5pt, tracking: 0.2em)[{esc(ilus.upper())}]
    #v(10mm)
    #text(size: 9pt)[Traducción y notas de El Gabinete Negro]
    #v(12mm)
    #text(font: "Cinzel", size: 9pt, tracking: 0.3em, fill: sepia)[EL GABINETE NEGRO]
    #v(4mm)
  ]
]
'''
    B = ['#import "iluminada.typ": *',
         f'#show: libro.with(titulo: {tstr(tit + " " + sub)}, sangrado: {"true" if cfg.get("sangrado", True) else "false"}, '
         f'canto: {"(color: " + tstr(cfg["canto"]["color"]) + ", ancho: " + str(cfg["canto"].get("ancho", 6)) + ")" if cfg.get("canto") else "none"})']
    # ── preliminares ──
    if cfg.get("guardas_imagen"): B.append(f'#guarda-imagen("../{cfg["guardas_imagen"]}")\n#guarda-imagen("../{cfg["guardas_imagen"]}")')
    elif cfg.get("guardas"): B.append(f'#guarda(rgb({tstr(cfg["guardas"])}))\n#guarda(rgb({tstr(cfg["guardas"])}))')
    B.append(f'''#page[#sin-folio()#v(55mm)#align(center, text(font: "Cormorant Garamond", size: 26pt, fill: sepia)[{esc(tit)}])]
#lamina-pegada("../{cfg["frontispicio"]}", pie: [{inline(cfg.get("pie_frontispicio", ""))}])
{portada}
#page[#sin-folio()
  #set par(first-line-indent: 0pt, justify: false, spacing: 0.9em)
  #set text(size: 8.5pt)
  #v(1fr)
  © De la presente edición: El Gabinete Negro, {cfg.get("anio", 2027)}\\
  {esc(cfg.get("coleccion", ""))}

  Títulos originales: {"; ".join(inline(r.get("original", "")) for r in cfg["relatos"])}. Textos de J. Sheridan Le Fanu
  reunidos en _In a Glass Darkly_ (Londres, 1872).

  Esta edición utiliza textos en dominio público, traducidos, revisados y anotados para El Gabinete Negro.

  Ilustraciones de {esc(ilus)}, seudónimo del taller gráfico de El Gabinete Negro: imágenes creadas con herramientas
  digitales y de inteligencia artificial bajo la dirección artística de la editorial.

  ISBN: {esc(cfg.get("isbn", "En trámite"))}\\
  Edición publicada por El Gabinete Negro\\
  Reservados todos los derechos de esta edición.
]
#salto-a("impar")
#page[#sin-folio()
  #v(28mm)
  #align(center, text(size: 9pt, tracking: 0.3em, fill: sepia)[ILUSTRACIONES])
  #v(10mm)
  #indice-ilustraciones()
]
#salto-a("impar")
#page(footer: none)[#sin-folio()
  #v(28mm)
  #align(center, text(size: 9pt, tracking: 0.3em, fill: sepia)[PRÓLOGO])
  #v(10mm)
  {prologo}
]''')
    # ── relatos ──
    for r in cfg["relatos"]:
        md = (proy / "texto" / r["archivo"]).read_text(encoding="utf-8")
        titulo = re.search(r'^## (.+)$', md, re.M).group(1).strip()
        B.append(f'#let c = rgb({tstr(r["color"])})')
        B.append('#salto-a("par")')
        B.append(f'#ficha-expediente({relato_dict(r, titulo)})')
        B.append(f'#portadilla-relato({relato_dict(r, titulo)})')
        if r.get("lamina"):
            pie = f'[{inline(r["pie_lamina"])}]' if r.get("pie_lamina") else "none"
            if (proy / r["lamina"]).exists(): B.append(f'#lamina-sangre("../{r["lamina"]}", pie: {pie}, c: c)')
            else: B.append(f'#hueco-lamina({pie if pie != "none" else "[]"}, c: c)')
        B.append(cuerpo_relato(md, None, r.get("progresion"), r.get("cabecera"), r.get("capitulares")))
        B.append('#relato-actual.update(none)')
    # ── finales ──
    ap = cfg.get("apendice_1872")
    if ap:
        B.append(f'''#salto-a("impar")
#page[#sin-folio()
  #v(28mm)
  #align(center, text(size: 9pt, tracking: 0.3em, fill: sepia)[APÉNDICE])
  #v(4mm)
  #align(center, text(font: "Cormorant Garamond", style: "italic", size: 19pt)[{esc(ap["titulo"])}])
  #v(4mm)
  #floron(sepia)
  #v(10mm)
  {"\n\n".join(inline(x) for x in ap["texto"])}
]
''' + "\n".join(f'#lamina-pegada("../{l["ruta"]}", pie: [{inline(l["pie"])}], ancho: 112mm)' for l in ap["laminas"]))
    res = "\n\n".join(esc(p) for p in RESENA)
    B.append(f'''#salto-a("impar")
#page[#sin-folio()
  #v(30mm)
  #align(center, text(size: 9pt, tracking: 0.3em, fill: sepia)[SOBRE LAS ILUSTRACIONES])
  #v(8mm)
  Las ilustraciones de este volumen son obra de {esc(ilus)}, nombre del taller gráfico de El Gabinete Negro. Están
  pensadas como grabados en madera de testa coloreados a mano con plantilla, a la manera de las estampas populares de la
  Europa central, y se han creado con herramientas digitales y de inteligencia artificial bajo la dirección artística de
  la editorial. En cada lámina se esconde un pequeño cuervo.
  #v(1fr)
  #align(center)[#floron(sepia)
  #v(4mm)
  #text(size: 9pt, style: "italic")[Este libro se compuso en Libertinus Serif, Cormorant Garamond y Cinzel.\\
  Primera edición, {cfg.get("anio", 2027)}.]
  #v(5mm)
  #text(font: "Cinzel", size: 8pt, tracking: 0.25em, fill: sepia)[BIBLIOTHECA ARCANA]\\
  #text(size: 9pt, style: "italic", fill: sepia)[{esc(cfg.get("lema", ""))}]]
]
#page[#sin-folio()
  #v(40mm)
  #align(center, text(font: "Cormorant Garamond", size: 20pt)[Una petición del Gabinete])
  #v(10mm)
  {res}
]
#page[#sin-folio()
  #v(28mm)
  #align(center, text(size: 9pt, tracking: 0.3em, fill: sepia)[ÍNDICE])
  #v(10mm)
  #set par(first-line-indent: 0pt)
  #indice()
]''')
    if cfg.get("guardas_imagen"):
        B.append(f'#salto-a("impar")\n#guarda-imagen("../{cfg["guardas_imagen"]}")\n#guarda-imagen("../{cfg["guardas_imagen"]}")')
    (proy / "build/libro.typ").write_text("\n".join(B), encoding="utf-8")
    import typst
    compila = lambda: typst.compile(str(proy / "build/libro.typ"), root=str(proy), font_paths=[str(RAIZ / "fuentes")])
    pdf = compila()
    pdf = paridades(proy, compila, pdf)
    import io, pypdf
    if len(pypdf.PdfReader(io.BytesIO(pdf)).pages) % 2:   # el total de páginas debe ser par
        with open(proy / "build/libro.typ", "a", encoding="utf-8") as f: f.write("\n#page[#sin-folio()]\n")
        pdf = compila()
    # sin enlaces ni anotaciones: KDP elimina las «marcas no imprimibles» y avisa en el previewer (norma de la casa)
    import io, pypdf
    r = pypdf.PdfReader(io.BytesIO(pdf)); w = pypdf.PdfWriter()
    for pg in r.pages:
        if "/Annots" in pg: del pg[pypdf.generic.NameObject("/Annots")]
        w.add_page(pg)
    buf = io.BytesIO(); w.write(buf); pdf = buf.getvalue()
    out = proy / "interior" / f"{proy.name}_iluminada_7x10.pdf"
    out.write_bytes(pdf); print(out.relative_to(RAIZ))

if __name__ == "__main__":
    main()
