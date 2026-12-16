import typst, io, numpy as np
from PIL import Image
PX = 407 / 72
def render(txt, size, style="normal", weight=400, track=0.0, bottom="baseline"):
    src = (f'#set page(width: auto, height: auto, margin: 0pt)\n'
           f'#text(font: "EB Garamond", size: {size}pt, style: "{style}", weight: {weight}, tracking: {track}em, '
           f'top-edge: "ascender", bottom-edge: "{bottom}")[{txt}]')
    open('r.typ', 'w').write(src)
    a = np.array(Image.open(io.BytesIO(typst.compile('r.typ', format='png', ppi=407, font_paths=['.']))).convert('L'))
    return a   # fondo blanco; la última fila es la línea base
def ink_w(a):
    c = np.where((a < 128).any(0))[0]; return c.max() - c.min() + 1
def baseline(a, y0, y1):
    """línea base de una banda: moda de la última fila con tinta por columna"""
    seg = a[y0:y1 + 1] < 128; cols = np.where(seg.any(0))[0]
    bot = [y0 + np.where(seg[:, c])[0].max() for c in cols]
    vals, cnt = np.unique(bot, return_counts=True); return int(vals[np.argmax(cnt)])
def ajusta(ref_txt, ref_w, style="normal", weight=400, s0=8.0):
    """cuerpo que da al texto de referencia (línea sin cambios) el mismo ancho de tinta"""
    s = s0
    for _ in range(4): s = s * ref_w / ink_w(render(ref_txt, s, style, weight))
    return round(s, 3)
def sustituye(a, banda, txt, size, style="normal", weight=400, x_izq=None):
    y0, y1 = banda; bl = baseline(a, y0, y1)
    cols = np.where((a[y0:y1 + 1] < 128).any(0))[0]; x0 = x_izq if x_izq is not None else cols.min()
    rb = render(txt, size, style, weight)                       # hasta la línea base: su alto fija la posición
    r = render(txt, size, style, weight, bottom="descender")    # con descendentes, para pegar
    hb = rb.shape[0]
    rc = np.where((r < 128).any(0))[0]; r = r[:, rc.min():]
    a[y0 - 4:y1 + 5, 255:1560] = 255
    h = r.shape[0]; top = bl - hb + 1
    reg = a[top:top + h, x0:x0 + r.shape[1]]
    a[top:top + h, x0:x0 + r.shape[1]] = np.minimum(reg, r[:reg.shape[0], :reg.shape[1]])
    return a
