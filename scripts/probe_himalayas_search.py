import json
import os
import time

import httpx

URL = "https://himalayas.app/jobs/api/search"
HEADERS = {"User-Agent": "job-tracker-portfolio/0.1 (student project)"}

tests = [
    ("data scientist | worldwide", {"q": "data scientist", "worldwide": "true"}),
    ("data scientist | country=PK", {"q": "data scientist", "country": "PK"}),
    ("data scientist | country=Pakistan", {"q": "data scientist", "country": "Pakistan"}),
    ("software engineer | worldwide", {"q": "software engineer", "worldwide": "true"}),
    ("intern | worldwide", {"q": "intern", "worldwide": "true"}),
]

saved = {}
with httpx.Client(headers=HEADERS, timeout=30) as client:
    for label, params in tests:
        r = client.get(URL, params=params)
        print(f"\n=== {label} -> HTTP {r.status_code}")
        if r.status_code != 200:
            print(r.text[:200])
            time.sleep(2)
            continue
        data = r.json()
        jobs = data.get("jobs", [])
        saved[label] = jobs
        print("response keys:", list(data.keys()))
        print("totalCount:", data.get("totalCount"), "| jobs on page:", len(jobs))
        for j in jobs[:4]:
            print("  -", j.get("title"), "|", j.get("companyName"),
                  "| restrictions:", (j.get("locationRestrictions") or [])[:4])
        time.sleep(2)

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/himalayas_search_probe.json", "w", encoding="utf-8") as f:
    json.dump(saved, f, ensure_ascii=False)