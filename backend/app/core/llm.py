from app.core.settings import settings


def generate_llm_response(system_prompt: str, user_prompt: str) -> str:
    mode = getattr(settings, "llm_mode", "mock")

    if mode == "mock":
        return (
            "Mock response generated for development. "
            "Replace with Ollama or OpenAI mode later."
        )

    if mode == "ollama":
        from litellm import completion

        response = completion(
            model=f"ollama/{settings.llm_model}",
            base_url=settings.ollama_base_url,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response["choices"][0]["message"]["content"]

    if mode == "openai":
        from litellm import completion

        response = completion(
            model=settings.llm_model,
            api_key=settings.openai_api_key,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response["choices"][0]["message"]["content"]

    raise ValueError(f"Unsupported LLM mode: {mode}")
