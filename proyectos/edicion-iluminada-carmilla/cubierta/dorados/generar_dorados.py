#!/usr/bin/env python3
"""Hierros dorados para la cubierta B (API de OpenAI). Se generan en oro plano sobre negro puro para extraerlos como
máscara y teñirlos después con el dorado de la cubierta."""
import base64, os, sys, requests, datetime
from pathlib import Path
BASE = ("Flat 2D gilt bookbinding tools as used in hand gold-tooling on a fine leather binding: crisp, symmetrical, "
        "made of small stamped tools (dots, small leaves, fleurons, curls, fillets), uniform flat gold colour #D4AF37 "
        "with no shading, no gradients, no texture, no shadows, on a PURE BLACK #000000 background. Thin even lines that "
        "would read well printed small. No text, no letters, no frame around the sheet, no perspective. ")
n, prompt, size = sys.argv[1], sys.argv[2], sys.argv[3]
r = requests.post("https://api.openai.com/v1/images/generations", timeout=900,
    headers={"Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy-inyecta-la-clave")},
    json={"model": "gpt-image-2", "prompt": BASE + prompt, "n": 1, "size": size, "quality": "high"})
if r.status_code != 200: sys.exit(f"{n}: {r.status_code} {r.text[:200]}")
Path(__file__).with_name(f"{n}.png").write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
with open(Path(__file__).with_name("PROMPTS.md"), "a") as f: f.write(f"\n## {n} · {datetime.date.today()} · {size}\n\n{BASE + prompt}\n")
print(n, "ok")
