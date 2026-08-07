import os
from dotenv import load_dotenv
from dataclasses import dataclass


# Explicitly load the .env file at the top of the settings file
load_dotenv()


@dataclass(frozen=True)
class DatabaseSettings:
    url: str = "sqlite:///data/trading_os.db"


@dataclass(frozen=True)
class Settings:
    app_name: str = "Trading OS"
    version: str = "0.1.0"
    environment: str = "development"
    database: DatabaseSettings = DatabaseSettings()

    # Broker provider configuration
    dhan_client_id: str = os.environ.get("DHAN_CLIENT_ID", "")
    dhan_access_token: str = os.environ.get("DHAN_ACCESS_TOKEN", "")
    dhan_base_url: str = os.environ.get("DHAN_BASE_URL", "https://api.dhan.co/v2")
    dhan_timeout: int = int(os.environ.get("DHAN_TIMEOUT", "30"))

    # LLM provider configuration
    ollama_base_url: str = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/api/generate")
    ollama_timeout: float = float(os.environ.get("OLLAMA_TIMEOUT", "120.0"))
    poolside_base_url: str = os.environ.get("POOLSIDE_BASE_URL", "https://inference.poolside.ai/v1")
    gemini_model: str = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")
    openai_model: str = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    poolside_model: str = os.environ.get("POOLSIDE_MODEL", "poolside/laguna-s-2.1")


settings = Settings()
