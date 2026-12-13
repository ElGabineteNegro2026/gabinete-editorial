#!/usr/bin/env python3
"""Vídeo de preventa (≈ 15 s, sin sonido) a partir de las fotos realistas R1 (libro) y R2 (pack).
Movimiento de cámara lento, parpadeo de la vela, motas de polvo en la luz y cierre con el sello.
Uso: python3 video.py [4x5|9x16]  → ../salida/video_preventa_<formato>.mp4
"""
import math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
FMT = sys.argv[1] if len(sys.argv) > 1 else "4x5"
W, H = (1080, 1350) if FMT == "4x5" else (1080, 1920)
FPS = 30
ORO = (201, 166, 98); CREMA = (238, 228, 205)
CINZEL = str(RAIZ / "fuentes/Cinzel.ttf"); CORM = str(RAIZ / "fuentes/CormorantGaramond-Italic.ttf")

def suave(t): return t * t * (3 - 2 * t)

class Polvo:
    def __init__(self, n, semilla):
        r = np.random.default_rng(semilla)
        self.p = r.random((n, 2)) * [W, H]; self.v = (r.random((n, 2)) - [0.5, 0.8]) * [0.35, 0.6]
        self.t = r.random(n) * 6; self.s = 1 + r.random(n) * 2.2
    def pinta(self, img, f, luz_xy):
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
        for (x, y), (vx, vy), ph, s in zip(self.p, self.v, self.t, self.s):
            x = (x + vx * f) % W; y = (y + vy * f) % H
            cerca = max(0.0, 1 - math.hypot(x - luz_xy[0], y - luz_xy[1]) / (W * 0.9))
            a = int(140 * cerca * (0.5 + 0.5 * math.sin(f / 18 + ph)))
            if a > 6: d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 226, 170, a))
        return Image.alpha_composite(img.convert("RGBA"), capa.filter(ImageFilter.GaussianBlur(0.8)))

def parpadeo(img, f, luz_xy, fuerza=0.07):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.exp(-(((xx - luz_xy[0]) / (W * 0.8)) ** 2 + ((yy - luz_xy[1]) / (H * 0.8)) ** 2))
    k = 1 + fuerza * (math.sin(f * 0.53) * 0.6 + math.sin(f * 1.37 + 1) * 0.4)
    a *= (1 + (k - 1) * g)[..., None] * np.array([1.0, 0.985, 0.95])
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))

def vineta(img):
    a = np.asarray(img.convert("RGB")).astype(np.float32); yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - 0.35 * np.clip(r - 0.6, 0, 1))[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))

def encuadre(src, cx, cy, zoom):
    """Recorte de proporción W:H centrado en (cx, cy) con el zoom dado, sobre la imagen fuente."""
    sw, sh = src.size; base = min(sw / W, sh / H)
    w = W * base / zoom; h = H * base / zoom
    cx = min(max(cx, w / 2), sw - w / 2); cy = min(max(cy, h / 2), sh - h / 2)
    return src.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W, H), Image.LANCZOS)

def texto(img, xy, t, fuente, tam, color, alfa=255, tracking=0):
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa); f = ImageFont.truetype(fuente, tam)
    ancho = sum(d.textlength(c, font=f) for c in t) + tracking * (len(t) - 1); x = xy[0] - ancho / 2
    for c in t:
        d.text((x, xy[1]), c, font=f, fill=color + (alfa,), anchor="lm"); x += d.textlength(c, font=f) + tracking
    return Image.alpha_composite(img.convert("RGBA"), capa)

def main():
    libro = Image.open(AQUI / "R1_libro_real.jpg").convert("RGB")
    pack = Image.open(AQUI / "R2_pack_real.jpg").convert("RGB")
    sello = Image.open(RAIZ / "colecciones/recursos/sello-casa/sello_casa_pegatina_60mm_transparente.png").convert("RGBA")
    out = AQUI.parent / "salida" / f"video_preventa_{FMT}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "slow", "-movflags", "+faststart", str(out)],
                          stdin=subprocess.PIPE)
    polvo = Polvo(90, 1)
    def emite(img): ff.stdin.write(np.asarray(img.convert("RGB")).tobytes())
    # escena 1 (6 s): el libro; acercamiento lento hacia el camafeo
    n1 = 6 * FPS; cam = (940, 1107)                     # camafeo en R1 (2048 px), por la homografía de la tapa
    for f in range(n1):
        t = suave(f / (n1 - 1))
        img = encuadre(libro, 1024 + (cam[0] - 1024) * t, 1024 + (cam[1] - 1024) * t, 1.0 + 0.55 * t)
        img = parpadeo(img, f, (W * 0.05, H * 0.25)); img = polvo.pinta(img, f, (W * 0.1, H * 0.3)); img = vineta(img)
        if f < 20: img = Image.blend(Image.new("RGB", (W, H)), img.convert("RGB"), f / 20)
        emite(img)
    # fundido a la escena 2 (5 s): el pack desde arriba, deslizamiento lateral
    n2 = 5 * FPS; prev = img.convert("RGB")
    for f in range(n2):
        t = suave(f / (n2 - 1))
        img = encuadre(pack, 820 + 400 * t, 1100 - 150 * t, 1.25 - 0.1 * t)
        img = parpadeo(img, f + n1, (W * 0.05, H * 0.05), 0.05); img = polvo.pinta(img, f + n1, (W * 0.1, H * 0.1)); img = vineta(img)
        if f < 18: img = Image.blend(prev, img.convert("RGB"), f / 18)
        emite(img)
    # cierre (4 s): sello y textos sobre negro
    n3 = 4 * FPS; prev = img.convert("RGB"); s = int(W * 0.34); sel = sello.resize((s, s), Image.LANCZOS)
    oro = Image.new("RGBA", (s, s), ORO + (0,)); oro.putalpha(sel.split()[3])
    for f in range(n3):
        a = min(1, f / 25)
        img = Image.new("RGBA", (W, H), (10, 8, 9, 255))
        o = oro.copy(); o.putalpha(o.split()[3].point(lambda v: int(v * a))); img.alpha_composite(o, ((W - s) // 2, int(H * 0.2)))
        b = int(255 * min(1, max(0, (f - 20) / 25)))
        y0 = int(H * 0.2) + s + int(H * 0.06)
        img = texto(img, (W / 2, y0), "PREVENTA", CINZEL, 54, ORO, b, tracking=12)
        img = texto(img, (W / 2, y0 + 80), "Carmilla y los casos del doctor Hesselius", CORM, 50, CREMA, b)
        img = texto(img, (W / 2, y0 + 140), "EDICIÓN ILUMINADA · J. SHERIDAN LE FANU", CINZEL, 24, ORO, b, tracking=4)
        img = texto(img, (W / 2, H - int(H * 0.08)), "elgabinetenegro.com", CINZEL, 30, ORO, int(b * 0.9), tracking=5)
        img = texto(img, (W / 2, H - int(H * 0.04)), "Prototipo digital: el producto final puede variar ligeramente.", CORM, 22, (150, 140, 125), int(b * 0.8))
        if f < 18: img = Image.blend(prev, img.convert("RGB"), f / 18)
        emite(img)
    ff.stdin.close(); ff.wait(); print(out.name)

if __name__ == "__main__":
    main()
