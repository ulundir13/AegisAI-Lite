from datetime import datetime
from pydantic import BaseModel


class AnalysisTaskResponse(BaseModel):
    id: int
    scenario_id: int
    status: str
    error_message: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True
