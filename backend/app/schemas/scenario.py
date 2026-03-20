from pydantic import BaseModel
from datetime import datetime


class ScenarioCreate(BaseModel):
    title: str
    description: str


class ScenarioResponse(BaseModel):
    id: int
    title: str
    description: str
    created_at: datetime

    class Config:
        from_attributes = True
