"""Application configuration loaded from environment variables."""
from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    google_api_key: str = os.getenv("GOOGLE_API_KEY", "")
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    redis_url: str = os.getenv("REDIS_URL", "")
    redis_ttl_seconds: int = int(os.getenv("REDIS_TTL_SECONDS", "86400"))
    langfuse_public_key: str = os.getenv("LANGFUSE_PUBLIC_KEY", "")
    langfuse_secret_key: str = os.getenv("LANGFUSE_SECRET_KEY", "")
    langfuse_host: str = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")
    gradio_server_name: str = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    gradio_server_port: int = int(os.getenv("GRADIO_SERVER_PORT", "7860"))
    gradio_share: bool = os.getenv("GRADIO_SHARE", "false").lower() == "true"

settings = Settings()
