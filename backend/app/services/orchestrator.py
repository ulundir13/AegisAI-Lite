from app.agents.requirements_agent import run_requirements_agent
from app.agents.risk_agent import run_risk_agent
from app.agents.architecture_agent import run_architecture_agent
from app.agents.summary_agent import run_summary_agent
from app.core.settings import settings


def run_agent_orchestration(title: str, description: str) -> dict:
    state = {
        "title": title,
        "description": description,
        "llm_mode": settings.llm_mode,
    }

    state = run_requirements_agent(state)
    state = run_risk_agent(state)
    state = run_architecture_agent(state)
    state = run_summary_agent(state)

    return state
