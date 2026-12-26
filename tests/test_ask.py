from typing import Optional

import pytest
from fastapi.testclient import TestClient

from app.api.routes.ask import get_llm_client
from app.core.config import Settings, get_settings
from app.core.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMRateLimitError,
    LLMTimeoutError,
)
from app.main import app
from app.services.llm.base import BaseLLMClient, LLMResponse, TokenUsage


class FakeLLMClient(BaseLLMClient):
    """Test double for BaseLLMClient that returns a canned response or raises an error."""

    def __init__(
        self,
        response: Optional[LLMResponse] = None,
        error: Optional[Exception] = None,
    ) -> None:
        self._response = response
        self._error = error
        self.last_prompt: Optional[str] = None
        self.last_system_prompt: Optional[str] = None

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> LLMResponse:
        self.last_prompt = prompt
        self.last_system_prompt = system_prompt
        if self._error is not None:
            raise self._error
        assert self._response is not None
        return self._response


def test_ask_returns_structured_response(client: TestClient) -> None:
    """POST /ask should return 200 OK with answer, model, usage, and latency_ms."""
    fake_client = FakeLLMClient(
        response=LLMResponse(
            content="FastAPI is a modern Python web framework.",
            model="gpt-4o-mini",
            usage=TokenUsage(prompt_tokens=15, completion_tokens=9, total_tokens=24),
            latency_ms=42.5,
        )
    )
    app.dependency_overrides[get_llm_client] = lambda: fake_client
    try:
        response = client.post("/ask", json={"question": "  What is FastAPI?  "})
        assert response.status_code == 200
        assert response.json() == {
            "answer": "FastAPI is a modern Python web framework.",
            "model": "gpt-4o-mini",
            "usage": {
                "prompt_tokens": 15,
                "completion_tokens": 9,
                "total_tokens": 24,
            },
            "latency_ms": 42.5,
        }
        assert fake_client.last_prompt == "What is FastAPI?"
        assert fake_client.last_system_prompt is not None
    finally:
        app.dependency_overrides.clear()


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"question": ""},
        {"question": "   \n\t  "},
        {"question": "x" * 4001},
    ],
)
def test_ask_rejects_invalid_inputs(client: TestClient, payload: dict) -> None:
    """POST /ask should return 422 for missing, blank, or oversized questions."""
    response = client.post("/ask", json=payload)
    assert response.status_code == 422


@pytest.mark.parametrize(
    ("error", "expected_status"),
    [
        (LLMConfigurationError("API key missing"), 503),
        (LLMTimeoutError("Timed out"), 504),
        (LLMRateLimitError("Rate limited"), 429),
        (LLMProviderError("Upstream error"), 502),
    ],
)
def test_ask_maps_llm_errors_to_http_status_codes(
    client: TestClient,
    error: Exception,
    expected_status: int,
) -> None:
    """POST /ask should map domain LLM exceptions to appropriate HTTP status codes."""
    fake_client = FakeLLMClient(error=error)
    app.dependency_overrides[get_llm_client] = lambda: fake_client
    try:
        response = client.post("/ask", json={"question": "Explain embeddings."})
        assert response.status_code == expected_status
        assert response.json()["detail"] == str(error)
    finally:
        app.dependency_overrides.clear()


def test_ask_returns_503_when_openai_api_key_not_set(client: TestClient) -> None:
    """Real OpenAILLMClient should return 503 if OPENAI_API_KEY is empty."""
    app.dependency_overrides[get_settings] = lambda: Settings(openai_api_key="")
    try:
        response = client.post("/ask", json={"question": "Explain RAG."})
        assert response.status_code == 503
        assert "OPENAI_API_KEY" in response.json()["detail"]
    finally:
        app.dependency_overrides.clear()
