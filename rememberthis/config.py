import os
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_DEFAULT_OLLAMA_HOST = "http://localhost:11434"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="REMEMBERTHIS_",
        env_file=".env",
        env_file_encoding="utf-8",
    )

    log_file_path: Path = Path.home() / ".local" / "share" / "rememberthis" / "items.log"
    ollama_model: str = "llama3.2:latest"
    ollama_host: str = os.environ.get("OLLAMA_HOST", _DEFAULT_OLLAMA_HOST)


settings = Settings()
