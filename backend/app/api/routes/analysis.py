from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.analysis import ScenarioAnalysisResponse
from app.schemas.task import AnalysisTaskResponse
from app.services.scenario_service import (
    create_analysis_task,
    get_analysis_for_scenario,
    get_task,
    process_analysis_task,
)

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("/{scenario_id}", response_model=AnalysisTaskResponse)
def analyze_scenario(
    scenario_id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    task = create_analysis_task(db, scenario_id)
    background_tasks.add_task(process_analysis_task, task.id)
    return task


@router.get("/{scenario_id}", response_model=ScenarioAnalysisResponse)
def get_scenario_analysis(scenario_id: int, db: Session = Depends(get_db)):
    analysis = get_analysis_for_scenario(db, scenario_id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return analysis


@router.get("/task/{task_id}", response_model=AnalysisTaskResponse)
def get_analysis_task(task_id: int, db: Session = Depends(get_db)):
    task = get_task(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task
