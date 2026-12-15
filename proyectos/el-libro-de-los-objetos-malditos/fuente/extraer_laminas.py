# Extrae las 14 viñetas de apertura de la edición publicada (pdfimages, resolución original) a laminas/NN_<tema>.jpg.
# La de «La Venus de Ille» (p. 81) iba estirada en vertical un 11 % en la maqueta (1248 × 832 px en un hueco de
# 299,9 × 222 pt): se guarda con sus píxeles originales, que tienen la proporción correcta (3:2).
# Uso: python3 extraer_laminas.py <publicado_interior_6x9.pdf> <dir_laminas> <dir_temporal>
import sys, os, subprocess, glob
from PIL import Image
pdf, salida, tmp = sys.argv[1:4]
LAMINAS = [(13, "01_pata-de-mono"), (27, "02_botella"), (63, "03_retrato-oval"), (67, "04_pie-de-momia"),
           (81, "05_venus"), (119, "06_grabado-mansion"), (133, "07_album-alberico"), (149, "08_piedra-siete-ojos"),
           (171, "09_silbato"), (197, "10_casa-de-munecas"), (213, "11_estampado-poynter"), (227, "12_calavera"),
           (267, "13_embudo"), (285, "14_huevo-de-cristal")]
os.makedirs(salida, exist_ok=True); os.makedirs(tmp, exist_ok=True)
for pag, nombre in LAMINAS:
    for f in glob.glob(os.path.join(tmp, "l-*")): os.remove(f)
    subprocess.run(["pdfimages", "-f", str(pag), "-l", str(pag), "-png", pdf, os.path.join(tmp, "l")], check=True)
    (src,) = glob.glob(os.path.join(tmp, "l-*.png"))
    im = Image.open(src).convert("L")
    dpi = 500 if im.width >= 1700 else 300
    im.save(os.path.join(salida, nombre + ".jpg"), quality=95, dpi=(dpi, dpi))
    print(pag, nombre, im.size)
