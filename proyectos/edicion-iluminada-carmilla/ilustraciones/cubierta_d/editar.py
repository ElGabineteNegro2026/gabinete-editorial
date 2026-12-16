#!/usr/bin/env python3
"""Edición con máscara (API de OpenAI): solo se repinta la zona transparente de la máscara.
Uso: python3 editar.py entrada.png mascara.png salida.png "prompt" """
import base64, os, sys, datetime, requests
from pathlib import Path
ent, mas, sal, prompt = sys.argv[1:5]
r = requests.post("https://api.openai.com/v1/images/edits", timeout=900,
    headers={"Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy-inyecta-la-clave")},
    files=[("image[]", (Path(ent).name, open(ent, "rb"), "image/png")), ("mask", (Path(mas).name, open(mas, "rb"), "image/png"))],
    data={"model": "gpt-image-2", "prompt": prompt, "size": "1024x1536", "quality": "high", "n": "1"})
if r.status_code != 200: sys.exit(f"{r.status_code} {r.text[:300]}")
Path(sal).write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
with open(Path(__file__).with_name("PROMPTS.md"), "a") as f: f.write(f"\n## {Path(sal).name} · edición con máscara · {datetime.date.today()}\n\n{prompt}\n")
print(sal, "ok")
