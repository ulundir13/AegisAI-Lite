from app.services.orchestrator import run_agent_orchestration


def analyze_system_scenario(title: str, description: str) -> dict:
    state = run_agent_orchestration(title, description)

    risk_score = 0.65
    if "remote" in description.lower() or "arctic" in description.lower():
        risk_score += 0.1
    if "failure" in title.lower() or "outage" in description.lower():
        risk_score += 0.1

    risk_score = min(risk_score, 0.95)

    return {
        "risk_score": risk_score,
        "failure_points": state["risks"],
        "architecture_recommendation": state["architecture"],
        "summary": (
            f"{state['summary']}\n\n"
            f"Requirements Extracted:\n{state['requirements']}"
        ),
    }
