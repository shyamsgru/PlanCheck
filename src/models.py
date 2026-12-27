from dataclasses import dataclass
from typing import Optional


@dataclass
class Activity:
    name: str
    duration: int
    location: str = ""

    earliest_start: Optional[int] = None
    deadline: Optional[int] = None
    preferred_start: Optional[int] = None
    fixed_start: Optional[int] = None

    priority: int = 1