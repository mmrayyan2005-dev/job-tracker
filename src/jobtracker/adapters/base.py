from abc import ABC, abstractmethod
from typing import List, Optional

from jobtracker.schema import JobPosting


class BaseAdapter(ABC):
    name: str = "base"

    @abstractmethod
    def fetch(
        self, query: str, location: Optional[str] = None, page: int = 1
    ) -> List[JobPosting]:
        """Return a list of JobPosting for one query/page."""
        raise NotImplementedError