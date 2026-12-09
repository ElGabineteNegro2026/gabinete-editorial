#!/usr/bin/env python3
"""Ilustraciones de la edición iluminada con el ESTILO DE CASA fijo (API de OpenAI, de pago).
Uso: python3 generar.py <nombre> "<escena>" [vertical|horizontal|cuadrado]
Guarda pruebas_estilo/<nombre>.png y anota el prompt en pruebas_estilo/PROMPTS.md."""
import base64, datetime, json, os, sys, urllib.request
from pathlib import Path
ESTILO = ("Fine nineteenth-century end-grain wood engraving (white-line engraving) with crisp parallel hatching and "
  "cross-hatching; every dark area is broken by engraved lines, never a solid black mass. Hand-coloured afterwards "
  "with transparent stencil washes (pochoir) limited to madder red #8E1B24, moon grey-blue #7C8FA6, candle gold "
  "#D9A441 and faded verdigris #4F7A6E, slightly off-register; warm white paper #F5EFE3 shows through generously. "
  "Central European and Slavic folk-art undertone in costume and ornament. Quiet, uncanny, unsettling rather than gory. "
  "No text, no letters, no signature, no watermark.")
TAM = {"vertical": "1024x1536", "horizontal": "1536x1024", "cuadrado": "1024x1024"}
nombre, escena = sys.argv[1], sys.argv[2]; fmt = sys.argv[3] if len(sys.argv) > 3 else "vertical"
prompt = f"{escena} Style: {ESTILO}"
req = urllib.request.Request("https://api.openai.com/v1/images/generations",
  data=json.dumps({"model": "gpt-image-2", "prompt": prompt, "n": 1, "size": TAM[fmt], "quality": "high"}).encode(),
  headers={"Content-Type": "application/json", "Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy-inyecta-la-clave")})
d = json.load(urllib.request.urlopen(req, timeout=900))
out = Path(__file__).parent / "pruebas_estilo"; out.mkdir(exist_ok=True)
(out / f"{nombre}.png").write_bytes(base64.b64decode(d["data"][0]["b64_json"]))
with open(out / "PROMPTS.md", "a", encoding="utf-8") as f:
    f.write(f"\n## {nombre} · {datetime.datetime.now():%Y-%m-%d %H:%M} · gpt-image-2 · {TAM[fmt]}\n\n{prompt}\n")
print(nombre, "ok")
