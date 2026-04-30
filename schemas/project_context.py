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

    def to_prompt(self) -> str:
        """Formats the context into a structured string for LLM consumption."""
        parts = [f"Project: {self.name}"]
        if self.description:
            parts.append(f"Description: {self.description}")
        if self.target_users:
            parts.append(f"Target users: {', '.join(self.target_users)}")
        if self.platforms:
            parts.append(f"Platforms: {', '.join(self.platforms)}")
        if self.constraints:
            parts.append(f"Known constraints: {', '.join(self.constraints)}")
        if self.goals:
            parts.append(f"Goals: {', '.join(self.goals)}")
        return "\n".join(parts)
