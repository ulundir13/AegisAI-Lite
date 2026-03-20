from datetime import datetime
from pydantic import BaseModel


class ScenarioAnalysisResponse(BaseModel):
    id: int
    scenario_id: int
    risk_score: float
    failure_points: str
    architecture_recommendation: str
    summary: str
    created_at: datetime

    class Config:
        from_attributes = True
