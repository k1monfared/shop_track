"""Configuration management for receipt OCR server."""
from pydantic_settings import BaseSettings
from typing import Literal


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Actual Budget Connection
    actual_server_url: str = "http://localhost:5006"
    actual_password: str = ""
    budget_id: str = ""

    # OCR Configuration
    ocr_engine: Literal["paddleocr", "google-vision"] = "paddleocr"

    # LLM Provider
    llm_provider: str = "ollama/llama3.2"
    anthropic_api_key: str | None = None
    openai_api_key: str | None = None
    ollama_base_url: str = "http://localhost:11434"

    # Storage
    storage_backend: Literal["local", "s3"] = "local"
    storage_path: str = "/app/receipts"
    s3_bucket: str | None = None
    s3_region: str | None = None

    # Database
    database_url: str = "postgresql://receipts:receipts@postgres:5432/receipts"

    # Matching Configuration
    matching_date_window_days: int = 2
    matching_confidence_threshold: float = 0.85

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
