
from typing import List, Optional, Dict
from pydantic import BaseModel, Field

class JDRequest(BaseModel):
    job_title: str = Field(..., example="Senior Data Engineer")
    job_description: str

class RankResponseItem(BaseModel):
    index: int
    filename: str
    score: float
    meta: Dict

class RankResponse(BaseModel):
    job_title: str
    results: List[RankResponseItem]
