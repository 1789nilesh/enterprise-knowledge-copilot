import logging
import time
from typing import Optional

from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    OpenAI,
    RateLimitError,
)

from app.core.config import Settings
from app.core.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMRateLimitError,
    LLMTimeoutError,
)
from app.services.llm.base import BaseLLMClient, LLMResponse, TokenUsage

logger = logging.getLogger(__name__)


class OpenAILLMClient(BaseLLMClient):
    """OpenAI Chat Completions implementation of BaseLLMClient."""

    def __init__(
        self,
        settings: Settings,
        client: Optional[OpenAI] = None,
    ) -> None:
        self._settings = settings
        self._client = client

    def _get_client(self) -> OpenAI:
        """Return an initialized OpenAI SDK client or raise LLMConfigurationError."""
        if self._client is not None:
            return self._client

        api_key = (self._settings.openai_api_key or "").strip()
        if not api_key:
            raise LLMConfigurationError(
                "OPENAI_API_KEY is not configured. Set it in .env or environment variables."
            )

        self._client = OpenAI(
            api_key=api_key,
            timeout=self._settings.openai_timeout_seconds,
            max_retries=self._settings.openai_max_retries,
        )
        return self._client

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> LLMResponse:
        """Send a prompt to OpenAI Chat Completions and return a normalized LLMResponse."""
        client = self._get_client()

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        start_time = time.perf_counter()
        try:
            completion = client.chat.completions.create(
                model=self._settings.openai_model,
                messages=messages,
                temperature=self._settings.openai_temperature,
                max_tokens=self._settings.openai_max_tokens,
            )
        except APITimeoutError as exc:
            logger.warning("OpenAI request timed out after %.1fs", self._settings.openai_timeout_seconds)
            raise LLMTimeoutError("The LLM provider request timed out.") from exc
        except RateLimitError as exc:
            logger.warning("OpenAI rate limit exceeded")
            raise LLMRateLimitError("The LLM provider rate limit was exceeded. Please try again later.") from exc
        except AuthenticationError as exc:
            logger.error("OpenAI authentication failed")
            raise LLMProviderError("LLM provider authentication failed. Check your API key.") from exc
        except APIConnectionError as exc:
            logger.error("OpenAI connection error: %s", type(exc).__name__)
            raise LLMProviderError("Unable to connect to the LLM provider.") from exc
        except APIStatusError as exc:
            logger.error("OpenAI API status error: status=%s", exc.status_code)
            raise LLMProviderError(
                f"LLM provider returned an error (status {exc.status_code})."
            ) from exc
        except APIError as exc:
            logger.error("OpenAI API error: %s", type(exc).__name__)
            raise LLMProviderError("LLM provider encountered an unexpected error.") from exc

        latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

        if not completion.choices or completion.choices[0].message.content is None:
            raise LLMProviderError("LLM provider returned an empty response.")

        content = completion.choices[0].message.content.strip()
        if not content:
            raise LLMProviderError("LLM provider returned an empty response.")

        usage_data = completion.usage
        usage = TokenUsage(
            prompt_tokens=usage_data.prompt_tokens if usage_data else 0,
            completion_tokens=usage_data.completion_tokens if usage_data else 0,
            total_tokens=usage_data.total_tokens if usage_data else 0,
        )

        return LLMResponse(
            content=content,
            model=completion.model or self._settings.openai_model,
            usage=usage,
            latency_ms=latency_ms,
        )
