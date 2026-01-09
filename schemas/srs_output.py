from pydantic import BaseModel
from typing import List


class SRSOutput(BaseModel):
    title: str
    introduction: str
    functional_requirements_section: str
    non_functional_requirements_section: str
    assumptions_section: str
    constraints_section: str
    references_section: str
