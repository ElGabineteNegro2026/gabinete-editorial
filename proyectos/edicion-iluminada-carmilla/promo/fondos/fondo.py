import base64, os, sys, requests, datetime
from pathlib import Path
n, prompt, size = sys.argv[1:4]
r = requests.post("https://api.openai.com/v1/images/generations", timeout=900,
    headers={"Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy-inyecta-la-clave")},
    json={"model": "gpt-image-2", "prompt": prompt, "n": 1, "size": size, "quality": "high"})
if r.status_code != 200: sys.exit(f"{n}: {r.status_code} {r.text[:200]}")
Path(f"{n}.png").write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
with open("PROMPTS.md", "a") as f: f.write(f"\n## {n} · {datetime.date.today()} · {size}\n\n{prompt}\n")
print(n, "ok")
