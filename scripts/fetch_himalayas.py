import json
import os
import time
from collections import Counter
from datetime import datetime

import httpx

from jobtracker.adapters.himalayas import HimalayasAdapter

QUERIES = ["data scientist", "machine learning", "data analyst",
           "python", "software engineer", "intern"]
MAX_PAGES = 3  # 20 jobs per page, polite sample per query
DELAY = 2.0

adapter = HimalayasAdapter()
raw_all, postings = [], {}

for q in QUERIES:
    for page in range(1, MAX_PAGES + 1):
        try:
            raw = adapter.fetch_raw(q, "PK", page)
        except httpx.HTTPStatusError as e:
            print(f"{q!r} page {page}: HTTP {e.response.status_code}, stopping this query")
            break
        raw_all += raw
        for j in raw:
            p = adapter.parse(j)
            postings[p.source_id] = p
        print(f"{q!r} page {page}: {len(raw)} jobs")
        time.sleep(DELAY)
        if len(raw) < 20:
            break

stamp = datetime.now().strftime("%Y%m%d")
os.makedirs("data/raw", exist_ok=True)
with open(f"data/raw/himalayas_raw_{stamp}.json", "w", encoding="utf-8") as f:
    json.dump(raw_all, f, ensure_ascii=False)
rows = [p.to_dict() for p in postings.values()]
with open(f"data/raw/himalayas_jobs_{stamp}.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)

n = len(rows)
print(f"\nraw rows: {len(raw_all)} | unique jobs: {n}")
if n:
    print("worldwide:", sum(1 for r in rows if not r["location_restrictions"]))
    print("lists Pakistan:", sum(1 for r in rows if any("pakistan" in x.lower() for x in r["location_restrictions"])))
    print("with salary:", sum(1 for r in rows if r["salary_min"]))
    print("job types:", Counter(r["job_type"] for r in rows).most_common())
    print("seniority:", Counter(r["seniority"] for r in rows).most_common(6))
    print("avg description chars:", round(sum(len(r["description"] or "") for r in rows) / n))