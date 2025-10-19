from pydantic import BaseModel
from typing import List

class ChatRequest(BaseModel):
    message: str

class PricingRequest(BaseModel):
    materials: List[str]
    quantities: List[float]