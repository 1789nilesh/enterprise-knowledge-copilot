from pydantic import BaseModel, Field, field_validator

from app.services.llm.base import TokenUsage


class AskRequest(BaseModel):
    """Request payload for asking a question to the LLM."""

    question: str = Field(
        ...,
        min_length=1,
        max_length=4000,
        description="Natural-language question for the assistant.",
    )

    @field_validator("question")
    @classmethod
    def validate_non_blank_question(cls, value: str) -> str:
        """Strip surrounding whitespace and reject blank questions."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Question must not be empty or whitespace only.")
        return cleaned


class AskResponse(BaseModel):
    """Structured response returned by the question-answering endpoint."""

    answer: str
    model: str
    usage: TokenUsage
    latency_ms: float
