from sqlalchemy.orm import Session

from app.db.models import Scenario, ScenarioAnalysis, AnalysisTask
from app.services.analysis_service import analyze_system_scenario


def create_scenario(db: Session, title: str, description: str):
    scenario = Scenario(
        title=title,
        description=description
    )

    db.add(scenario)
    db.commit()
    db.refresh(scenario)

    return scenario


def get_scenarios(db: Session):
    return db.query(Scenario).all()


def run_scenario_analysis(db: Session, scenario_id: int):
    scenario = db.query(Scenario).filter(Scenario.id == scenario_id).first()

    if not scenario:
        return None

    result = analyze_system_scenario(scenario.title, scenario.description)

    analysis = ScenarioAnalysis(
        scenario_id=scenario.id,
        risk_score=result["risk_score"],
        failure_points=result["failure_points"],
        architecture_recommendation=result["architecture_recommendation"],
        summary=result["summary"],
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return analysis


def get_analysis_for_scenario(db: Session, scenario_id: int):
    return (
        db.query(ScenarioAnalysis)
        .filter(ScenarioAnalysis.scenario_id == scenario_id)
        .order_by(ScenarioAnalysis.id.desc())
        .first()
    )

def create_analysis_task(db: Session, scenario_id: int):
    task = AnalysisTask(
        scenario_id=scenario_id,
        status="pending"
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int):
    return db.query(AnalysisTask).filter(AnalysisTask.id == task_id).first()


def process_analysis_task(task_id: int):
    from app.db.session import SessionLocal

    db = SessionLocal()

    try:
        task = db.query(AnalysisTask).filter(AnalysisTask.id == task_id).first()
        if not task:
            return

        task.status = "processing"
        db.commit()

        scenario = db.query(Scenario).filter(Scenario.id == task.scenario_id).first()
        if not scenario:
            task.status = "failed"
            task.error_message = "Scenario not found"
            db.commit()
            return

        result = analyze_system_scenario(scenario.title, scenario.description)

        analysis = ScenarioAnalysis(
            scenario_id=scenario.id,
            risk_score=result["risk_score"],
            failure_points=result["failure_points"],
            architecture_recommendation=result["architecture_recommendation"],
            summary=result["summary"],
        )

        db.add(analysis)
        task.status = "completed"
        db.commit()

    except Exception as exc:
        task = db.query(AnalysisTask).filter(AnalysisTask.id == task_id).first()
        if task:
            task.status = "failed"
            task.error_message = str(exc)
            db.commit()
    finally:
        db.close()
