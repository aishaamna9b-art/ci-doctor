import sys

import httpx

log = open(sys.argv[1], encoding="utf-8", errors="ignore").read()
r = httpx.post("http://127.0.0.1:8000/diagnose", json={"log": log}, timeout=60)
print(r.status_code)
print(r.text)