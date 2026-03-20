from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AegisAI"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    database_url: str
    cors_origins: str = "http://localhost:3000"

    llm_mode: str = "mock"
    llm_model: str = "gpt-4o-mini"
    ollama_base_url: str = "http://localhost:11434"
    openai_api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
