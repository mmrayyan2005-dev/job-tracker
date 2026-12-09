import json
from collections import Counter

with open("data/raw/himalayas_sample.json", encoding="utf-8") as f:
    jobs = json.load(f)

n = len(jobs)


def names(j):
    """locationRestrictions items can be str or dict, handle both."""
    out = []
    for c in j.get("locationRestrictions") or []:
        if isinstance(c, dict):
            out.append(c.get("name") or c.get("alpha2") or "")
        else:
            out.append(str(c))
    return out


print("sample locationRestrictions values:")
for j in jobs[:5]:
    print("  ", j.get("locationRestrictions"))

worldwide = sum(1 for j in jobs if not names(j))
pk = sum(1 for j in jobs if any("pakistan" in x.lower() or x.upper() == "PK" for x in names(j)))
with_salary = sum(1 for j in jobs if j.get("minSalary"))
avg_desc = sum(len(j.get("description") or "") for j in jobs) / n

print(f"\njobs: {n}")
print(f"with salary: {with_salary}/{n}")
print(f"worldwide (no restriction): {worldwide}/{n}")
print(f"explicitly lists Pakistan: {pk}/{n}")
print(f"avg description chars: {avg_desc:.0f}")
print("employment types:", Counter(j.get("employmentType") for j in jobs).most_common())
print("categories:", Counter(c for j in jobs for c in (j.get("categories") or [])).most_common(8))
print("salary periods:", Counter(j.get("salaryPeriod") for j in jobs).most_common())
print("currencies:", Counter(j.get("currency") for j in jobs).most_common())
print()
for j in jobs[:6]:
    print("-", j.get("title"), "|", j.get("companyName"), "|", j.get("seniority"))