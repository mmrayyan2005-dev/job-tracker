import os
import time

import httpx
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("JOOBLE_API_KEY")
if not key:
    raise SystemExit("JOOBLE_API_KEY missing in .env")

keywords = ["data scientist", "python developer", "software engineer", "internship", "machine learning"]
locations = ["", "Pakistan", "Islamabad", "Lahore", "Karachi", "Peshawar"]

print(f"{'keyword':<20} {'location':<12} count")
for kw in keywords:
    for loc in locations:
        payload = {"keywords": kw, "location": loc, "page": "1"}
        try:
            r = httpx.post(f"https://jooble.org/api/{key}", json=payload, timeout=30)
            n = r.json().get("totalCount") if r.status_code == 200 else f"HTTP {r.status_code}"
        except Exception as e:
            n = type(e).__name__
        print(f"{kw:<20} {loc or '(none)':<12} {n}")
        time.sleep(1.5)