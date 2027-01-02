"""Optional Langfuse integration."""
import logging
from .config import settings

logger = logging.getLogger(__name__)

def create_langfuse():
    if not (settings.langfuse_public_key and settings.langfuse_secret_key):
        logger.info("Langfuse is not configured.")
        return None
    try:
        from langfuse import Langfuse
        return Langfuse(
            public_key=settings.langfuse_public_key,
            secret_key=settings.langfuse_secret_key,
            host=settings.langfuse_host
        )
    except Exception as exc:
        logger.warning("Langfuse initialization failed: %s", exc)
        return None

def create_langchain_handler():
    if not (settings.langfuse_public_key and settings.langfuse_secret_key):
        return None
    try:
        from langfuse.langchain import CallbackHandler
        return CallbackHandler()
    except Exception as exc:
        logger.warning("Langfuse callback unavailable: %s", exc)
        return None
