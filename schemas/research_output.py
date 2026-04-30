from pydantic import BaseModel
from typing import List


class CompetitorInsight(BaseModel):
    name: str
    strengths: List[str]
    weaknesses: List[str]


class ResearchOutput(BaseModel):
    competitors: List[CompetitorInsight]
    common_features: List[str]
    user_pain_points: List[str]
    opportunities: List[str]
    source_urls: List[str]
