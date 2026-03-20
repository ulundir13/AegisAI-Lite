from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.scenario import ScenarioCreate, ScenarioResponse
from app.services.scenario_service import create_scenario, get_scenarios

router = APIRouter(prefix="/scenarios", tags=["scenarios"])


@router.post("/", response_model=ScenarioResponse)
def create_new_scenario(
    scenario: ScenarioCreate,
    db: Session = Depends(get_db)
):

    return create_scenario(
        db,
        scenario.title,
        scenario.description
    )


@router.get("/", response_model=list[ScenarioResponse])
def list_scenarios(
    db: Session = Depends(get_db)
):

    return get_scenarios(db)
