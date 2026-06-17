from pydantic import BaseModel
from typing import Dict, List, Any, Optional

class AnalysisRequest(BaseModel):
    text: str
    advanced: bool = False

class AnalysisResponse(BaseModel):
    final_score: float
    confidence_score: float
    confidence_label: str
    risk_category: str
    signals: Dict[str, float]
    contributors: List[str]
    mode: str

class HealthResponse(BaseModel):
    status: str
    version: str
