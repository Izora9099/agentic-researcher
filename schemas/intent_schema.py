from pydantic import BaseModel
from typing import List


class IntentOutput(BaseModel):
    assumed_project_type: str
    key_concepts: List[str]
    search_queries: List[str]
    assumptions: List[str]
