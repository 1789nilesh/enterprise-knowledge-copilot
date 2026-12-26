from types import SimpleNamespace
from unittest.mock import MagicMock

import httpx
import pytest
from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

from app.core.config import Settings
from app.core.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMRateLimitError,
    LLMTimeoutError,
)
from app.services.llm.openai_client import OpenAILLMClient


def _make_request() -> httpx.Request:
    return httpx.Request("POST", "https://api.openai.com/v1/chat/completions")


def _make_response(status_code: int) -> httpx.Response:
    return httpx.Response(status_code=status_code, request=_make_request())


def test_generate_returns_normalized_response() -> None:
    """OpenAILLMClient.generate should return content, model, usage, and latency."""
    fake_completion = SimpleNamespace(
        model="gpt-4o-mini",
        choices=[SimpleNamespace(message=SimpleNamespace(content="  RAG stands for Retrieval-Augmented Generation.  "))],
        usage=SimpleNamespace(prompt_tokens=12, completion_tokens=10, total_tokens=22),
    )
    mock_sdk = MagicMock()
    mock_sdk.chat.completions.create.return_value = fake_completion

    settings = Settings(openai_api_key="test-key", openai_model="gpt-4o-mini")
    llm_client = OpenAILLMClient(settings=settings, client=mock_sdk)

    result = llm_client.generate(prompt="What is RAG?", system_prompt="Be concise.")

    assert result.content == "RAG stands for Retrieval-Augmented Generation."
    assert result.model == "gpt-4o-mini"
    assert result.usage.prompt_tokens == 12
    assert result.usage.completion_tokens == 10
    assert result.usage.total_tokens == 22
    assert result.latency_ms >= 0.0

    mock_sdk.chat.completions.create.assert_called_once_with(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Be concise."},
            {"role": "user", "content": "What is RAG?"},
        ],
        temperature=settings.openai_temperature,
        max_tokens=settings.openai_max_tokens,
    )


def test_generate_raises_configuration_error_when_api_key_missing() -> None:
    """Missing or blank OPENAI_API_KEY should raise LLMConfigurationError without calling OpenAI."""
    settings = Settings(openai_api_key="   ")
    llm_client = OpenAILLMClient(settings=settings)

    with pytest.raises(LLMConfigurationError, match="OPENAI_API_KEY"):
        llm_client.generate(prompt="Hello?")


def test_generate_maps_timeout_error() -> None:
    """APITimeoutError should be mapped to LLMTimeoutError."""
    mock_sdk = MagicMock()
    mock_sdk.chat.completions.create.side_effect = APITimeoutError(request=_make_request())

    llm_client = OpenAILLMClient(settings=Settings(openai_api_key="test-key"), client=mock_sdk)

    with pytest.raises(LLMTimeoutError):
        llm_client.generate(prompt="Hello?")


def test_generate_maps_rate_limit_error() -> None:
    """RateLimitError should be mapped to LLMRateLimitError."""
    mock_sdk = MagicMock()
    mock_sdk.chat.completions.create.side_effect = RateLimitError(
        message="Rate limit",
        response=_make_response(429),
        body=None,
    )

    llm_client = OpenAILLMClient(settings=Settings(openai_api_key="test-key"), client=mock_sdk)

    with pytest.raises(LLMRateLimitError):
        llm_client.generate(prompt="Hello?")


def test_generate_maps_authentication_error_to_provider_error() -> None:
    """AuthenticationError should be mapped to LLMProviderError."""
    mock_sdk = MagicMock()
    mock_sdk.chat.completions.create.side_effect = AuthenticationError(
        message="Invalid key",
        response=_make_response(401),
        body=None,
    )

    llm_client = OpenAILLMClient(settings=Settings(openai_api_key="test-key"), client=mock_sdk)

    with pytest.raises(LLMProviderError, match="authentication"):
        llm_client.generate(prompt="Hello?")


def test_generate_maps_connection_and_status_errors() -> None:
    """APIConnectionError, APIStatusError, and APIError should map to LLMProviderError."""
    for exc in [
        APIConnectionError(request=_make_request()),
        APIStatusError(message="Server error", response=_make_response(500), body=None),
        APIError(message="Generic error", request=_make_request(), body=None),
    ]:
        mock_sdk = MagicMock()
        mock_sdk.chat.completions.create.side_effect = exc
        llm_client = OpenAILLMClient(settings=Settings(openai_api_key="test-key"), client=mock_sdk)

        with pytest.raises(LLMProviderError):
            llm_client.generate(prompt="Hello?")


def test_generate_raises_provider_error_on_empty_content() -> None:
    """Empty choices or blank message content should raise LLMProviderError."""
    mock_sdk = MagicMock()
    mock_sdk.chat.completions.create.return_value = SimpleNamespace(
        model="gpt-4o-mini",
        choices=[SimpleNamespace(message=SimpleNamespace(content="   "))],
        usage=None,
    )
    llm_client = OpenAILLMClient(settings=Settings(openai_api_key="test-key"), client=mock_sdk)

    with pytest.raises(LLMProviderError, match="empty"):
        llm_client.generate(prompt="Hello?")
