import json
import os

import httpx
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("JOOBLE_API_KEY")

all_jobs = []
for kw in ["data scientist", "internship", "software engineer"]:
    r = httpx.post(
        f"https://jooble.org/api/{key}",
        json={"keywords": kw, "location": "Lahore", "page": "1"},
        timeout=30,
    )
    all_jobs += r.json().get("jobs", [])

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/jooble_lahore.json", "w", encoding="utf-8") as f:
    json.dump(all_jobs, f, ensure_ascii=False, indent=2)

print("total jobs:", len(all_jobs))
if all_jobs:
    print("fields:", list(all_jobs[0].keys()))
for j in all_jobs[:15]:
    snip = (j.get("snippet") or "")
    print("-", j.get("title"), "|", j.get("company"), "|", j.get("location"),
          "| source:", j.get("source"), "| snippet chars:", len(snip))