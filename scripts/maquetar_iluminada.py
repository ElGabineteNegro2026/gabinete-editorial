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
    for m in re.finditer(r'\*\*(.+?)\*\*|\*(.+?)\*', t):
        out.append(esc(t[pos:m.start()]))
        out.append(f'#strong[{inline(m.group(1))}]' if m.group(1) is not None else f'#emph[{inline(m.group(2))}]')
        pos = m.end()
    out.append(esc(t[pos:]))
    return ''.join(out)

def tstr(s):
    return '"' + str(s).replace('\\', '\\\\').replace('"', '\\"') + '"'

def relato_dict(r, titulo):
    campos = dict(titulo=titulo, color=r["color"], pestana=r.get("pestana", 70), expediente=r.get("expediente", ""),
                  emblema=r.get("emblema"), lema=r.get("lema", ""), caso=r.get("caso", ""), lugar=r.get("lugar", ""),
                  sintomas=r.get("sintomas", ""), original=r.get("original", ""))
    def v(x):
        if x is None: return "none"
        if isinstance(x, (int, float)): return str(x)
        if x == campos["emblema"]: return tstr("../" + x)
        return tstr(x)
    return "(" + ", ".join(f"{k}: {v(x)}" for k, x in campos.items()) + ")"

def cuerpo_relato(md, c):
    L = md.split("\n"); out = []; tras_titulo = False
    parrafo = []
    def vuelca():
        nonlocal tras_titulo
        if not parrafo: return
        t = " ".join(parrafo).strip(); parrafo.clear()
        if tras_titulo and re.match(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]', t):
            m = re.match(r'(\w)(\w*)(.*)', t, re.S)
            letra, resto_palabra, resto = m.group(1), m.group(2), m.group(3)
            out.append(f'#inicial([{esc(letra.upper())}], [#smallcaps[{esc(resto_palabra)}]{inline(resto)}], c)')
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
            vuelca(); num, _, tit = s[4:].partition("|")
            out.append(f'#capitulo({tstr(num.strip())}, [{inline(tit.strip())}], c)'); tras_titulo = True; continue
        if not s: vuelca(); continue
        if s == "***": vuelca(); out.append("#separador(c: c)"); continue
        if s.startswith("> "): vuelca(); out.append(f'#cita[{inline(s[2:])}]'); continue
        if s.startswith("->") and s.endswith("<-"): vuelca(); out.append(f'#centrado[{inline(s[2:-2])}]'); continue
        if s.startswith("-->"): vuelca(); out.append(f'#derecha[{inline(s[3:])}]'); continue
        m = re.fullmatch(r'@lamina\s+(.+?)\s*(?:\|\s*(.*))?', s)
        if m:
            vuelca(); pie = f'[{inline(m.group(2))}]' if m.group(2) else "none"
            out.append(f'#lamina-sangre("../{m.group(1)}", pie: {pie}, c: c)'); continue
        m = re.fullmatch(r'!\[(.*?)\]\((.+?)\)', s)
        if m:
            vuelca(); out.append(f'#vineta("../{m.group(2)}", pie: [{inline(m.group(1))}])'); continue
        parrafo.append(s)
    vuelca()
    return "\n".join(out)

def main():
    proy = (Path.cwd() / sys.argv[1]).resolve()
    cfg = tomllib.loads((proy / "libro.toml").read_text(encoding="utf-8"))
    (proy / "build").mkdir(exist_ok=True); (proy / "interior").mkdir(exist_ok=True)
    shutil.copy(RAIZ / "plantillas/iluminada.typ", proy / "build/iluminada.typ")
    tit, sub, autor, ilus = cfg["titulo"], cfg.get("subtitulo", ""), cfg["autor"], cfg.get("ilustrador", "")
    B = ['#import "iluminada.typ": *',
         f'#show: libro.with(titulo: {tstr(tit + " " + sub)}, sangrado: {"true" if cfg.get("sangrado", True) else "false"}, '
         f'canto: {"(color: " + tstr(cfg["canto"]["color"]) + ", ancho: " + str(cfg["canto"].get("ancho", 6)) + ")" if cfg.get("canto") else "none"})']
    # ── preliminares ──
    B.append(f'''#page[#sin-folio()#v(55mm)#align(center, text(font: "Cormorant Garamond", size: 26pt, fill: sepia)[{esc(tit)}])]
#lamina-pegada("../{cfg["frontispicio"]}", pie: [{inline(cfg.get("pie_frontispicio", ""))}])
#page[#sin-folio()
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
  #align(center, text(size: 9pt, tracking: 0.3em, fill: sepia)[PRÓLOGO])
  #v(10mm)
  #align(center, text(style: "italic", fill: sepia)[Prólogo firmado por «El Editor»: pendiente de aprobación del responsable.])
]''')
    # ── relatos ──
    for r in cfg["relatos"]:
        md = (proy / "texto" / r["archivo"]).read_text(encoding="utf-8")
        titulo = re.search(r'^## (.+)$', md, re.M).group(1).strip()
        B.append(f'#let c = rgb({tstr(r["color"])})')
        B.append('#salto-a("par")')
        B.append(f'#relato-actual.update({relato_dict(r, titulo)})')
        B.append(f'#ficha-expediente({relato_dict(r, titulo)})')
        B.append(f'#portadilla-relato({relato_dict(r, titulo)})')
        if r.get("lamina"):
            B.append(f'#lamina-sangre("../{r["lamina"]}", c: c)')
        B.append(cuerpo_relato(md, None))
        B.append('#relato-actual.update(none)')
    # ── finales ──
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
  Primera edición iluminada, {cfg.get("anio", 2027)}.]]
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
    (proy / "build/libro.typ").write_text("\n".join(B), encoding="utf-8")
    import typst
    compila = lambda: typst.compile(str(proy / "build/libro.typ"), root=str(proy), font_paths=[str(RAIZ / "fuentes")])
    pdf = compila()
    import io, pypdf
    if len(pypdf.PdfReader(io.BytesIO(pdf)).pages) % 2:   # el total de páginas debe ser par
        with open(proy / "build/libro.typ", "a", encoding="utf-8") as f: f.write("\n#page[#sin-folio()]\n")
        pdf = compila()
    out = proy / "interior" / f"{proy.name}_iluminada_7x10.pdf"
    out.write_bytes(pdf); print(out.relative_to(RAIZ))

if __name__ == "__main__":
    main()
