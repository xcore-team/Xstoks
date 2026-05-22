from pydantic import BaseModel
from typing import List, Dict, Any

class ABCItem(BaseModel):
    id: int
    name: str
    reference: str
    value: float
    category: str

class ABCAnalysis(BaseModel):
    A: List[ABCItem]
    B: List[ABCItem]
    C: List[ABCItem]

class DemandForecast(BaseModel):
    product_id: int
    forecasted_demand: float
    period_days: int

class AnalyticsSummary(BaseModel):
    status: str
    metrics: List[str]
