"""Input and output guardrails."""
import re
from .schemas import LearningRoadmap

BLOCKED_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"reveal (the )?(system prompt|hidden prompt)",
    r"show (me )?(api keys|secrets|credentials)",
    r"\b(password|credit card|ssn)\b",
]

def validate_skill_input(skill: str) -> str:
    if not isinstance(skill, str):
        raise ValueError("Enter a skill or domain as text.")
    skill = skill.strip()
    if not skill:
        raise ValueError("Please enter a target skill or domain.")
    if len(skill) > 120 or len(skill.split()) > 15:
        raise ValueError("Enter a short skill/domain name (maximum 120 characters).")
    if re.search(r"https?://|www\.", skill, flags=re.I):
        raise ValueError("Enter a skill name, not a URL.")
    if any(re.search(pattern, skill, flags=re.I) for pattern in BLOCKED_PATTERNS):
        raise ValueError("This input is not allowed. Enter only a skill or domain.")
    out_of_scope = ("tell me a joke", "write me an email", "weather today",
                    "give me api key", "solve my password")
    if any(item in skill.casefold() for item in out_of_scope):
        raise ValueError("This application only generates learning roadmaps for skills/domains.")
    return skill

def validate_output(data) -> dict:
    roadmap = LearningRoadmap.model_validate(data)
    if len(roadmap.learning_goal_summary.split()) < 5:
        raise ValueError("Generated summary is too short.")
    return roadmap.model_dump()
