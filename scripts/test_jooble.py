import json
import os

import httpx
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("JOOBLE_API_KEY")
if not key:
    raise SystemExit("JOOBLE_API_KEY missing in .env")

payload = {"keywords": "data science", "location": "Pakistan", "page": "1"}

try:
    r = httpx.post(f"https://jooble.org/api/{key}", json=payload, timeout=30)
except httpx.HTTPError as e:
    raise SystemExit(f"Request failed: {type(e).__name__}")

print("HTTP status:", r.status_code)
if r.status_code != 200:
    raise SystemExit(r.text[:300])

data = r.json()
os.makedirs("data/raw", exist_ok=True)
with open("data/raw/jooble_test.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

jobs = data.get("jobs", [])
print("totalCount:", data.get("totalCount"))
print("jobs on this page:", len(jobs))
if jobs:
    print("fields:", list(jobs[0].keys()))
for j in jobs[:8]:
    print("-", j.get("title"), "|", j.get("company"), "|", j.get("location"))