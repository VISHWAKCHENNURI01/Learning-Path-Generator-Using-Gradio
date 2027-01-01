"""Core Learning Path Generator service."""
import logging
import time
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from .config import settings
from .schemas import LearningRoadmap
from .guardrails import validate_skill_input, validate_output
from .cache import RoadmapCache
from .observability import create_langfuse, create_langchain_handler

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a careful curriculum designer.
Create a general, logically ordered learning roadmap for the exact skill supplied.
Use only the supplied skill as context. Do not assume learner background, location,
timeline, personal goals, or preferred resources.
For a broad domain, create a broad progression. For a narrow tool, keep the roadmap
focused on that tool. For an advanced topic, include only foundations directly
needed before advanced practice. Avoid unrelated topics.
Return only data matching the required schema:
{format_instructions}"""

class LearningPathService:
    def __init__(self):
        if not settings.google_api_key:
            raise RuntimeError("GOOGLE_API_KEY is missing. Configure it in your .env file.")
        self.llm = init_chat_model(
            model=settings.gemini_model,
            model_provider="google_genai",
            temperature=0.2,
            max_retries=2,
            google_api_key=settings.google_api_key,
        )
        self.parser = PydanticOutputParser(pydantic_object=LearningRoadmap)
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            ("human", "Target skill: {skill}")
        ]).partial(format_instructions=self.parser.get_format_instructions())
        self.chain = self.prompt | self.llm | self.parser
        self.cache = RoadmapCache()
        self.langfuse = create_langfuse()

    def generate(self, skill: str) -> dict:
        started = time.perf_counter()
        skill = validate_skill_input(skill)

        cached = self.cache.get(skill)
        if cached is not None:
            return {
                "result": validate_output(cached),
                "cache_status": "HIT",
                "execution_seconds": round(time.perf_counter() - started, 3),
            }

        handler = create_langchain_handler()
        callbacks = [handler] if handler else []
        try:
            if self.langfuse is not None:
                with self.langfuse.start_as_current_observation(
                    as_type="span",
                    name="learning-path-generation",
                    input={"skill": skill},
                ) as span:
                    raw = self.chain.invoke(
                        {"skill": skill},
                        config={"callbacks": callbacks} if callbacks else {},
                    )
                    result = validate_output(raw)
                    span.update(output=result)
            else:
                raw = self.chain.invoke(
                    {"skill": skill},
                    config={"callbacks": callbacks} if callbacks else {},
                )
                result = validate_output(raw)

            self.cache.set(skill, result)
            return {
                "result": result,
                "cache_status": "MISS (generated)",
                "execution_seconds": round(time.perf_counter() - started, 3),
            }
        except Exception as exc:
            logger.exception("Roadmap generation failed")
            raise RuntimeError(f"Could not generate roadmap: {exc}") from exc

    def flush_observability(self):
        if self.langfuse is not None:
            try:
                self.langfuse.flush()
            except Exception:
                logger.exception("Langfuse flush failed")
