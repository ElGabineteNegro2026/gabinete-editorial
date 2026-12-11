#!/usr/bin/env python3
"""Ilustraciones de la edición iluminada con el ESTILO DE CASA fijo (API de OpenAI, de pago).
Uso: python3 generar.py <nombre> "<escena>" [vertical|horizontal|cuadrado] [--ref img1.png --ref img2.png] [--dir libro]
Con --ref se usan imágenes de referencia (fichas de personaje) a través del endpoint de edición, para mantener
caras y vestuario. Guarda <dir>/<nombre>.png y anota el prompt en <dir>/PROMPTS.md."""
import base64, datetime, json, os, sys, urllib.request
from pathlib import Path
import requests
ESTILO = ("Fine nineteenth-century end-grain wood engraving (white-line engraving) with crisp parallel hatching and "
  "cross-hatching; every dark area is broken by engraved lines, never a solid black mass. Hand-coloured afterwards "
  "with transparent stencil washes (pochoir) limited to madder red #8E1B24, moon grey-blue #7C8FA6, candle gold "
  "#D9A441 and faded verdigris #4F7A6E, slightly off-register; warm white paper #F5EFE3 shows through generously. "
  "Central European and Slavic folk-art undertone in costume and ornament. Quiet, uncanny, unsettling rather than gory. "
  "Somewhere small and discreet in the picture hide a tiny raven. "
  "No text, no letters, no signature, no watermark.")
TAM = {"vertical": "1024x1536", "horizontal": "1536x1024", "cuadrado": "1024x1024"}
a = sys.argv[1:]
nombre, escena = a[0], a[1]
fmt = a[2] if len(a) > 2 and not a[2].startswith("--") else "vertical"
refs = [a[i + 1] for i, x in enumerate(a) if x == "--ref"]
dirn = a[a.index("--dir") + 1] if "--dir" in a else "pruebas_estilo"
prompt = f"{escena} Style: {ESTILO}"
H = {"Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy-inyecta-la-clave")}
if refs:
    files = [("image[]", (Path(r).name, open(r, "rb"), "image/png")) for r in refs]
    r = requests.post("https://api.openai.com/v1/images/edits", headers=H, files=files, timeout=900,
                      data={"model": "gpt-image-2", "prompt": prompt, "size": TAM[fmt], "quality": "high", "n": "1"})
else:
    r = requests.post("https://api.openai.com/v1/images/generations", headers=H, timeout=900,
                      json={"model": "gpt-image-2", "prompt": prompt, "n": 1, "size": TAM[fmt], "quality": "high"})
if r.status_code != 200: sys.exit(f"{nombre}: OpenAI {r.status_code} {r.text[:300]}")
out = Path(__file__).parent / dirn; out.mkdir(exist_ok=True)
(out / f"{nombre}.png").write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
with open(out / "PROMPTS.md", "a", encoding="utf-8") as f:
    f.write(f"\n## {nombre} · {datetime.datetime.now():%Y-%m-%d %H:%M} · gpt-image-2 · {TAM[fmt]}"
            + (f" · referencias: {', '.join(Path(x).name for x in refs)}" if refs else "") + f"\n\n{prompt}\n")
print(nombre, "ok")
