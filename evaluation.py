"""Lightweight structural evaluation helpers."""
from .schemas import LearningRoadmap

def evaluate_roadmap(data: dict) -> dict:
    roadmap = LearningRoadmap.model_validate(data)
    checks = {
        "schema_valid": True,
        "stage_count_valid": 2 <= len(roadmap.learning_stages) <= 6,
        "topic_count_valid": 3 <= len(roadmap.key_topics) <= 20,
        "unique_stages": len({x.casefold() for x in roadmap.learning_stages}) == len(roadmap.learning_stages),
        "unique_topics": len({x.casefold() for x in roadmap.key_topics}) == len(roadmap.key_topics),
        "summary_present": len(roadmap.learning_goal_summary.strip()) >= 20,
    }
    return {
        "checks": checks,
        "score_percent": round(100 * sum(checks.values()) / len(checks), 1),
    }
