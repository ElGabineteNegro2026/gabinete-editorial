# Prepara el apéndice «Expedientes reservados» a partir de la edición publicada (326 págs.), como en
# el-libro-de-los-cultos-prohibidos/fuente/preparar_apendice.py:
#   - páginas 309-323: portada del apéndice y fichas AA-001 a AA-014, que en la edición publicada son imágenes
#     (1800 × 2700 px, 407 ppp) con su propio pie («Archivo Arcano III · El libro de los objetos malditos · AA-0nn»)
#     y, debajo, el folio de la maqueta: doble pie;
#   - se quita el pie propio de cada imagen (lo que hay bajo el filete de cierre) y se deja un único folio, el de la
#     casa (Caladea 9 pt, centrado, a la altura del folio de la plantilla), con el número definitivo;
#   - la imagen se coloca en la caja de texto de la plantilla (318,6 pt de ancho, el mismo que en la edición publicada),
#     con los márgenes en espejo según la paridad de cada página;
#   - para el ebook, la misma imagen sin el pie y recortada al contenido (fuente/apendice_ebook/exp-NN.png).
# Uso: python3 preparar_apendice.py <interior_publicado.pdf> <primera_página_del_apéndice> <salida.pdf> <dir_png_ebook>
import sys, os, io, fitz
import numpy as np
from PIL import Image
src, inicio, salida, dir_png = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
CAL = "/home/user/gabinete-editorial/fuentes/Caladea-Regular.ttf"
ORIG = list(range(309, 324))
PT = 72 / 2.54
INT, EXT, SUP = 2.1 * PT, 1.9 * PT, 2.0 * PT          # márgenes de plantillas/libro.typ
FOLIO_Y = 613.58                                     # línea base del folio en la plantilla (medida en el PDF compilado)
s = fitz.open(src)
os.makedirs(dir_png, exist_ok=True)
out = fitz.open()
for i, p in enumerate(ORIG):
    pg = s[p - 1]
    (info,) = pg.get_image_info(xrefs=True)
    corr = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fichas_corregidas", "p%d.png" % p)
    if os.path.exists(corr):                         # fichas con los títulos de la reedición (16-12-2026)
        im = Image.open(corr).convert("L")
    else:
        im = Image.open(io.BytesIO(fitz.Pixmap(s, info["xref"]).tobytes("png"))).convert("L")
    a = np.array(im)
    # filete de cierre: la fila oscura más larga del último sexto de la página; se blanquea todo lo que hay debajo
    filas = (a < 128).sum(1); y0 = a.shape[0] * 5 // 6
    filete = y0 + int(np.argmax(filas[y0:]))
    assert filas[filete] > a.shape[1] * 0.6, (p, filete, filas[filete])
    fin = filete
    while filas[fin + 1] > a.shape[1] * 0.6: fin += 1
    a[fin + 6:, :] = 255
    a[a >= 250] = 255                                # fondo del raster (254) a blanco puro
    limpia = Image.fromarray(a)
    # ebook: recorte al contenido con un margen de 60 px
    ys, xs = np.where(a < 200)
    limpia.crop((max(xs.min() - 60, 0), max(ys.min() - 60, 0), min(xs.max() + 61, a.shape[1]), min(ys.max() + 61, a.shape[0]))) \
          .save(os.path.join(dir_png, "exp-%02d.png" % (i + 1)), optimize=True)
    buf = io.BytesIO(); limpia.save(buf, "png", optimize=True)
    n = inicio + i
    impar = n % 2 == 1
    x0 = INT if impar else EXT
    w = info["bbox"][2] - info["bbox"][0]; h = info["bbox"][3] - info["bbox"][1]
    nueva = out.new_page(width=432, height=648)
    nueva.insert_image(fitz.Rect(x0, SUP, x0 + w, SUP + h), stream=buf.getvalue())
    folio = str(n)
    f = fitz.Font(fontfile=CAL); tw = f.text_length(folio, fontsize=9)
    centro = x0 + (432 - INT - EXT) / 2
    nueva.insert_text((centro - tw / 2, FOLIO_Y), folio, fontfile=CAL, fontname="Cal", fontsize=9)
out.subset_fonts()
out.save(salida, garbage=4, deflate=True)
print("apéndice:", len(ORIG), "páginas, de la", inicio, "a la", inicio + len(ORIG) - 1)
