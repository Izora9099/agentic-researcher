from pydantic import BaseModel
from typing import List


class SRSOutput(BaseModel):
    title: str
    introduction: str
    functional_requirements: List[str]
    non_functional_requirements: List[str]
    assumptions: List[str]
    constraints: List[str]
    references: List[str]
