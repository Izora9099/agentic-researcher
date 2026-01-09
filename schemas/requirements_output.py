from pydantic import BaseModel
from typing import List


class FunctionalRequirement(BaseModel):
    id: str
    description: str


class NonFunctionalRequirement(BaseModel):
    id: str
    description: str


class RequirementsOutput(BaseModel):
    functional_requirements: List[FunctionalRequirement]
    non_functional_requirements: List[NonFunctionalRequirement]
    assumptions: List[str]
    constraints: List[str]
