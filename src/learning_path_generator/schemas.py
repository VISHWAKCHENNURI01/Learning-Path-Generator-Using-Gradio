"""Pydantic schemas for the required application output."""
from pydantic import BaseModel, Field, field_validator

class LearningRoadmap(BaseModel):
    learning_stages: list[str] = Field(min_length=2, max_length=6)
    key_topics: list[str] = Field(min_length=3, max_length=20)
    learning_goal_summary: str = Field(min_length=20, max_length=600)

    @field_validator("learning_stages", "key_topics")
    @classmethod
    def validate_items(cls, values):
        cleaned = [str(value).strip() for value in values]
        if any(not value for value in cleaned):
            raise ValueError("List items cannot be empty.")
        if len({value.casefold() for value in cleaned}) != len(cleaned):
            raise ValueError("List items must be unique.")
        if any(len(value) > 100 for value in cleaned):
            raise ValueError("List items must not exceed 100 characters.")
        return cleaned
