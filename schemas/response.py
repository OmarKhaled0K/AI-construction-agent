from pydantic import BaseModel
from typing import Dict, List, Optional

class ChatResponse(BaseModel):
    message: str

class PricingResponse(BaseModel):
    our_pricing: Dict[str, float]
    competitor_pricing: Dict[str, Dict[str, float]]
    comparison: Dict
    analysis: Dict