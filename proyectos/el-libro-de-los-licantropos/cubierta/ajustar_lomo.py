#!/usr/bin/env python3
"""Adapta la cubierta completa del responsable (diseñada para 266 páginas) a otro ancho de lomo.

Uso: python3.13 cubierta/ajustar_lomo.py <ancho_total_in> <lomo_in> [alto_total_in]
Estira solo la franja del lomo (el texto del lomo se ensancha unas centésimas); portada y contracubierta no cambian.
Original: cubierta/responsable_cubierta_completa.jpg = 14,429 × 10,417 in (266 págs., crema). En tapa dura KDP,
ancho total = lomo + 13,575 in (2 × 6 in + bisagras + vueltas), así que el lomo original mide 0,854 in.
"""
import sys
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).resolve().parent
DPI = 300
W0_IN = 14.429
LOMO0_IN = W0_IN - 13.575          # 0,854 in
ancho_in, lomo_in = float(sys.argv[1]), float(sys.argv[2])
alto_in = float(sys.argv[3]) if len(sys.argv) > 3 else 10.417
im = Image.open(AQUI / "responsable_cubierta_completa.jpg").convert("RGB")
W, H = im.size; esc = W / W0_IN                       # píxeles por pulgada reales del original
cx = W / 2; l0 = LOMO0_IN * esc / 2
izq = im.crop((0, 0, round(cx - l0), H)); lomo = im.crop((round(cx - l0), 0, round(cx + l0), H)); der = im.crop((round(cx + l0), 0, W, H))
nuevo_lomo = lomo.resize((round(lomo_in * esc), H), Image.LANCZOS)
out = Image.new("RGB", (izq.width + nuevo_lomo.width + der.width, H))
out.paste(izq, (0, 0)); out.paste(nuevo_lomo, (izq.width, 0)); out.paste(der, (izq.width + nuevo_lomo.width, 0))
out = out.resize((round(ancho_in * DPI), round(alto_in * DPI)), Image.LANCZOS)   # tamaño exacto a 300 ppp
pdf = AQUI / "el-libro-de-los-licantropos_cubierta_tapa_dura.pdf"
out.save(pdf, dpi=(out.width / ancho_in, out.height / alto_in))
g = out.copy(); g.thumbnail((2400, 2400)); g.save(AQUI / "el-libro-de-los-licantropos_cubierta_tapa_dura.jpg", quality=88)
print(f"{ancho_in:.3f} × {alto_in:.3f} in · lomo {lomo_in:.3f} in → {pdf.name}")
