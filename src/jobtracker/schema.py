from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import List, Optional


@dataclass
class JobPosting:
    source: str
    source_id: str
    title: str
    url: str
    company: Optional[str] = None
    location: Optional[str] = None
    location_restrictions: List[str] = field(default_factory=list)
    pakistan_eligible: bool = False
    description: Optional[str] = None
    salary_min: Optional[float] = None
    salary_max: Optional[float] = None
    salary_currency: Optional[str] = None
    salary_period: Optional[str] = None
    seniority: Optional[str] = None
    job_type: Optional[str] = None
    categories: List[str] = field(default_factory=list)
    posted_at: Optional[str] = None
    expires_at: Optional[str] = None
    fetched_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def to_dict(self) -> dict:
        return asdict(self)