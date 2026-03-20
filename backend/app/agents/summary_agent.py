from app.core.llm import generate_llm_response


def run_summary_agent(state: dict) -> dict:
    system_prompt = (
        "You are a lead systems engineer writing a concise executive summary."
    )

    user_prompt = (
        f"Scenario:\n{state['title']}\n\n{state['description']}\n\n"
        f"Requirements:\n{state.get('requirements', '')}\n\n"
        f"Risks:\n{state.get('risks', '')}\n\n"
        f"Architecture:\n{state.get('architecture', '')}\n\n"
        f"Write a concise systems engineering summary and recommended next steps."
    )

    response = generate_llm_response(system_prompt, user_prompt)

    if state.get("llm_mode") == "mock":
        response = (
            "Summary:\n"
            "The scenario presents elevated operational risk due to remote deployment, "
            "satellite dependency, and peak-demand conditions. The recommended approach "
            "is to improve resilience through redundancy, degraded-mode operation, and "
            "better observability. Next steps should include trade studies, failure-mode "
            "analysis, and validation of redundancy options."
        )

    state["summary"] = response
    return state
