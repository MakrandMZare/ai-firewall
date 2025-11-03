from pydantic import BaseModel
from typing import List

class Risk(BaseModel):
    type: str
    match: str

class Decision(BaseModel):
    decision: str
    promptModified: str
    risks: List[Risk]
    explanation: str
