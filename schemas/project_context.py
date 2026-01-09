from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ProjectContext:
    """
    Represents the initial understanding of the project.
    This is provided by the user or calling system.
    """

    name: str
    description: Optional[str] = None

    # Optional guiding metadata
    domain: Optional[str] = None
    target_users: List[str] = field(default_factory=list)
    platforms: List[str] = field(default_factory=list)

    # Known constraints or goals
    constraints: List[str] = field(default_factory=list)
    goals: List[str] = field(default_factory=list)
