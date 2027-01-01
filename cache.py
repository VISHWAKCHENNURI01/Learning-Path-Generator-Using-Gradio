"""Optional Redis cache."""
import hashlib
import json
import logging
from .config import settings

logger = logging.getLogger(__name__)

class RoadmapCache:
    def __init__(self):
        self.client = None
        if settings.redis_url:
            try:
                import redis
                self.client = redis.Redis.from_url(
                    settings.redis_url, decode_responses=True,
                    socket_connect_timeout=3, socket_timeout=3
                )
                self.client.ping()
                logger.info("Redis cache connected.")
            except Exception as exc:
                logger.warning("Redis unavailable; cache disabled: %s", exc)
                self.client = None

    @staticmethod
    def key(skill: str) -> str:
        raw = f"v1|{settings.gemini_model}|{skill.casefold().strip()}"
        return "learning_path:" + hashlib.sha256(raw.encode()).hexdigest()

    def get(self, skill: str):
        if self.client is None:
            return None
        try:
            value = self.client.get(self.key(skill))
            return json.loads(value) if value else None
        except Exception as exc:
            logger.warning("Redis read failed: %s", exc)
            return None

    def set(self, skill: str, result: dict):
        if self.client is None:
            return
        try:
            self.client.setex(
                self.key(skill), settings.redis_ttl_seconds,
                json.dumps(result, ensure_ascii=False)
            )
        except Exception as exc:
            logger.warning("Redis write failed: %s", exc)
