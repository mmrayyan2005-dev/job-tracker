from datetime import datetime, timezone
from typing import List, Optional

import httpx
from bs4 import BeautifulSoup

from jobtracker.adapters.base import BaseAdapter
from jobtracker.schema import JobPosting

SEARCH_URL = "https://himalayas.app/jobs/api/search"
HEADERS = {"User-Agent": "job-tracker-portfolio/0.1 (student project)"}


def _ts(value) -> Optional[str]:
    if not value:
        return None
    try:
        return datetime.fromtimestamp(int(value), tz=timezone.utc).isoformat()
    except (ValueError, OSError, TypeError):
        return None


def _names(items) -> List[str]:
    out = []
    for c in items or []:
        if isinstance(c, dict):
            out.append(c.get("name") or c.get("alpha2") or "")
        else:
            out.append(str(c))
    return [x for x in out if x]


class HimalayasAdapter(BaseAdapter):
    name = "himalayas"

    def __init__(self, client: Optional[httpx.Client] = None):
        self.client = client or httpx.Client(headers=HEADERS, timeout=30)

    def fetch_raw(self, query: str, country: str = "PK", page: int = 1) -> List[dict]:
        r = self.client.get(
            SEARCH_URL, params={"q": query, "country": country, "page": page}
        )
        r.raise_for_status()
        return r.json().get("jobs", [])

    def fetch(
        self, query: str, location: Optional[str] = "PK", page: int = 1
    ) -> List[JobPosting]:
        return [self.parse(j) for j in self.fetch_raw(query, location or "PK", page)]

    @staticmethod
    def parse(j: dict) -> JobPosting:
        restrictions = _names(j.get("locationRestrictions"))
        html = j.get("description") or ""
        text = BeautifulSoup(html, "lxml").get_text("\n", strip=True) if html else None
        seniority = ", ".join(j.get("seniority") or []) or None
        return JobPosting(
            source="himalayas",
            source_id=str(j.get("guid") or j.get("applicationLink")),
            title=j.get("title") or "",
            url=j.get("applicationLink") or "",
            company=j.get("companyName"),
            location=", ".join(restrictions) if restrictions else "Worldwide",
            location_restrictions=restrictions,
            pakistan_eligible=(not restrictions)
            or any("pakistan" in r.lower() for r in restrictions),
            description=text,
            salary_min=j.get("minSalary"),
            salary_max=j.get("maxSalary"),
            salary_currency=j.get("currency"),
            salary_period=j.get("salaryPeriod"),
            seniority=seniority,
            job_type=j.get("employmentType"),
            categories=list(j.get("categories") or []),
            posted_at=_ts(j.get("pubDate")),
            expires_at=_ts(j.get("expiryDate")),
        )