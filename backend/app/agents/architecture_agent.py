from app.core.llm import generate_llm_response


def run_architecture_agent(state: dict) -> dict:
    system_prompt = (
        "You are a systems architect. Recommend resilient architecture "
        "improvements for the given scenario."
    )

    user_prompt = (
        f"Scenario:\n{state['title']}\n\n{state['description']}\n\n"
        f"Requirements:\n{state.get('requirements', '')}\n\n"
        f"Risks:\n{state.get('risks', '')}\n\n"
        f"Recommend architecture improvements, redundancy measures, "
        f"and operational design strategies."
    )

    response = generate_llm_response(system_prompt, user_prompt)

    if state.get("llm_mode") == "mock":
        response = (
            "Architecture Recommendations:\n"
            "- Add redundant backhaul or failover transport path.\n"
            "- Introduce degraded-mode service operation.\n"
            "- Add remote telemetry and health monitoring.\n"
            "- Buffer peak demand through traffic shaping and prioritization."
        )

    state["architecture"] = response
    return state
