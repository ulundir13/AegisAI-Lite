from app.core.llm import generate_llm_response


def run_risk_agent(state: dict) -> dict:
    system_prompt = (
        "You are a systems engineering risk analyst. "
        "Identify technical, operational, and supportability risks."
    )

    user_prompt = (
        f"Scenario:\n{state['title']}\n\n{state['description']}\n\n"
        f"Known requirements/context:\n{state.get('requirements', '')}\n\n"
        f"Identify the main risks and likely failure points."
    )

    response = generate_llm_response(system_prompt, user_prompt)

    if state.get("llm_mode") == "mock":
        response = (
            "Risks:\n"
            "- Single-point failure in satellite uplink path.\n"
            "- Peak traffic may saturate transport capacity.\n"
            "- Remote location increases recovery time.\n"
            "- Environmental conditions may reduce hardware reliability."
        )

    state["risks"] = response
    return state
