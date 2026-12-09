import json
import os
import time

import httpx

BASE = "https://himalayas.app/jobs/api"
HEADERS = {"User-Agent": "job-tracker-portfolio/0.1 (student project)"}

jobs, cursor, total = [], None, None
with httpx.Client(headers=HEADERS, timeout=30) as client:
    for page in range(3):  # 3 pages x 20 = 60 jobs, polite sample
        params = {"limit": 20}
        if cursor:
            params["cursor"] = cursor
        r = client.get(BASE, params=params)
        print("page", page + 1, "status", r.status_code)
        if r.status_code != 200:
            print(r.text[:200])
            break
        data = r.json()
        total = data.get("totalCount")
        jobs += data.get("jobs", [])
        cursor = data.get("nextCursor")
        if not cursor:
            break
        time.sleep(2)

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/himalayas_sample.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print("totalCount in feed:", total)
print("jobs fetched:", len(jobs))
if jobs:
    print("fields:", list(jobs[0].keys()))
    n = len(jobs)
    with_salary = sum(1 for j in jobs if j.get("minSalary"))
    worldwide = sum(1 for j in jobs if not j.get("locationRestrictions"))
    pk = sum(
        1 for j in jobs
        if any(c.get("alpha2") == "PK" for c in j.get("locationRestrictions") or [])
    )
    avg_desc = sum(len(j.get("description") or "") for j in jobs) / n
    print(f"with salary: {with_salary}/{n}")
    print(f"worldwide (no restriction): {worldwide}/{n}")
    print(f"explicitly lists Pakistan: {pk}/{n}")
    print(f"avg description chars: {avg_desc:.0f}")
    print("categories seen:", sorted({c for j in jobs for c in (j.get('categories') or [])})[:15])
    for j in jobs[:6]:
        print("-", j.get("title"), "|", j.get("companyName"), "|", j.get("seniority"))