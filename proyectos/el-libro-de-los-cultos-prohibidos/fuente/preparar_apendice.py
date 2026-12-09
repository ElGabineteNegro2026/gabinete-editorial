# Prepara el apéndice «Documentos reservados» a partir de la edición publicada (538 págs.):
#   - páginas 521-532 y 534-535 (fuera la ficha A13, «Expediente médico del polvo blanco»: el relato no está en el libro);
#   - signaturas A14→A13 y A15→A14; «A01–A15»→«A01–A14»; Testimonios sin A13 ni «cartas médicas»;
#   - sin el ex libris repetido de la última página;
#   - páginas en espejo según su nueva paridad y folio «Axx · página» con el número definitivo.
# Uso: python3 preparar_apendice.py <interior_publicado.pdf> <primera_página_del_apéndice> <salida.pdf>
import sys, fitz
src, inicio, salida = sys.argv[1], int(sys.argv[2]), sys.argv[3]
F = "/home/user/gabinete-editorial/fuentes/"
LIB = F + "LibertinusSerif-Regular.otf"; LIBI = F + "LibertinusSerif-Italic.otf"; CAL = F + "Caladea-Regular.ttf"
ORIG = list(range(521, 533)) + [534, 535]
s = fitz.open(src)
tmp = fitz.open()
for p in ORIG: tmp.insert_pdf(s, from_page=p - 1, to_page=p - 1)

def reemplaza(pg, viejo, nuevo, fuente, tam, alinear="izq", todas=True):
    rects = pg.search_for(viejo)
    assert rects, (viejo, pg.number)
    if not todas: rects = rects[:1]
    for r in rects: pg.add_redact_annot(r, fill=(1, 1, 1))
    pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    f = fitz.Font(fontfile=fuente)
    for r in rects:
        w = f.text_length(nuevo, fontsize=tam)
        x = r.x0 if alinear == "izq" else r.x1 - w
        pg.insert_text((x, r.y1 - tam * 0.27), nuevo, fontfile=fuente, fontname="F" + str(abs(hash(fuente)) % 999), fontsize=tam)

for i, p in enumerate(ORIG):
    pg = tmp[i]
    cod_viejo = "A%02d" % (p - 520); cod = "A%02d" % (i + 1)
    # folio: se borra «Axx · nnn» y se escribe más abajo, con el número definitivo
    for r in pg.search_for("%s · %d" % (cod_viejo, p)): pg.add_redact_annot(r + (-1, -1, 1, 1), fill=(1, 1, 1))
    pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    if cod != cod_viejo:
        reemplaza(pg, cod_viejo, cod, LIB, 8.8)   # solo la signatura: el resto del encabezado conserva su espaciado
    if p == 521:
        reemplaza(pg, "A01–A15", "A01–A14", LIBI, 10.0)
    if p == 534:
        reemplaza(pg, "A02, A04, A12, A13", "A02, A04, A12", LIB, 9.5, alinear="der")
        for t in ("Papeles de Angell, recuentos de Wraxall, observaciones de Matheson y cartas", "médicas."):
            for r in pg.search_for(t): pg.add_redact_annot(r, fill=(1, 1, 1))
        pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        pg.insert_text((42.5, 402.0), "Papeles de Angell, recuentos de Wraxall y observaciones de Matheson.", fontfile=LIB, fontname="LibR", fontsize=10.5)
    if p == 535:   # fuera el ex libris repetido (texto y filetes)
        pg.draw_rect(fitz.Rect(100, 398, 345, 505), color=None, fill=(1, 1, 1), overlay=True)

out = fitz.open()
for i, p in enumerate(ORIG):
    n = inicio + i
    impar_orig = p % 2 == 1; impar = n % 2 == 1
    dx = 0 if impar_orig == impar else (14.2 if impar else -14.2)   # márgenes en espejo: 56,7 / 42,5 pt
    pg = out.new_page(width=432, height=648)
    pg.show_pdf_page(fitz.Rect(dx, 0, 432 + dx, 648), tmp, i)
    if dx: pg.draw_rect(fitz.Rect(0, 0, abs(dx), 648) if dx > 0 else fitz.Rect(432 + dx, 0, 432, 648), color=None, fill=(1, 1, 1))
    folio = "A%02d · %d" % (i + 1, n)
    f = fitz.Font(fontfile=CAL); w = f.text_length(folio, fontsize=8.2)
    x1 = 389.5 if impar else 375.3
    pg.insert_text((x1 - w, 629.0), folio, fontfile=CAL, fontname="Cal", fontsize=8.2)
out.save(salida, garbage=4, deflate=True)
print("apéndice:", len(ORIG), "páginas, de la", inicio, "a la", inicio + len(ORIG) - 1)
