from app.core.llm import generate_llm_response


def run_requirements_agent(state: dict) -> dict:
    scenario_text = f"{state['title']}\n\n{state['description']}"

    system_prompt = (
        "You are a systems engineering requirements analyst. "
        "Extract key functional needs, constraints, assumptions, "
        "and operational conditions from the scenario."
    )

    user_prompt = (
        f"Analyze this scenario and identify:\n"
        f"1. Key requirements\n"
        f"2. Constraints\n"
        f"3. Assumptions\n"
        f"4. Operating conditions\n\n"
        f"{scenario_text}"
    )

    response = generate_llm_response(system_prompt, user_prompt)

    if state.get("llm_mode") == "mock":
        response = (
            "Requirements:\n"
            "- Maintain connectivity during peak demand.\n"
            "- Support remote operations.\n"
            "- Preserve service continuity during uplink degradation.\n\n"
            "Constraints:\n"
            "- Remote Arctic environment.\n"
            "- Limited maintenance access.\n\n"
            "Assumptions:\n"
            "- Existing satellite dependency remains in place."
        )

    state["requirements"] = response
    return state
