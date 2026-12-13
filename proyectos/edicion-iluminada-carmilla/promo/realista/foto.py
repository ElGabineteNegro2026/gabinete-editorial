import base64, os, sys, requests, datetime
from pathlib import Path
n, prompt, size = sys.argv[1], sys.argv[2], sys.argv[3]; refs = sys.argv[4:]
files = [("image[]", (Path(r).name, open(r, "rb"), "image/png")) for r in refs]
r = requests.post("https://api.openai.com/v1/images/edits", timeout=900, files=files,
    headers={"Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "proxy-inyecta-la-clave")},
    data={"model": "gpt-image-2", "prompt": prompt, "size": size, "quality": "high", "n": "1"})
if r.status_code != 200: sys.exit(f"{n}: {r.status_code} {r.text[:300]}")
Path(f"{n}.png").write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
with open("PROMPTS.md", "a") as f: f.write(f"\n## {n} · {datetime.date.today()} · {size} · refs: {', '.join(refs)}\n\n{prompt}\n")
print(n, "ok")
