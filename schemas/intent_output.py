from dataclasses import dataclass, field
from typing import List


@dataclass
class IntentOutput:
    """
    Output of the Intent & Query Agent.
    Used to guide research.
    """

    assumed_project_type: str

    key_concepts: List[str] = field(default_factory=list)

    search_queries: List[str] = field(default_factory=list)

    assumptions: List[str] = field(default_factory=list)
