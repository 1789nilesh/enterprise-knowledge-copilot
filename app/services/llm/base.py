from abc import ABC, abstractmethod
from typing import Optional

from pydantic import BaseModel, Field


class TokenUsage(BaseModel):
    """Token consumption reported by the LLM provider."""

    prompt_tokens: int = Field(default=0, ge=0)
    completion_tokens: int = Field(default=0, ge=0)
    total_tokens: int = Field(default=0, ge=0)


class LLMResponse(BaseModel):
    """Normalized response returned by any LLM client implementation."""

    content: str
    model: str
    usage: TokenUsage = Field(default_factory=TokenUsage)
    latency_ms: float = Field(ge=0.0)


class BaseLLMClient(ABC):
    """Provider-agnostic interface for text generation with an LLM."""

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> LLMResponse:
        """Generate a completion for the given prompt and optional system prompt."""
