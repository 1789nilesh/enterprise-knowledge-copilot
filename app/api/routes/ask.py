from fastapi import APIRouter, Depends, HTTPException, status

from app.core.config import Settings, get_settings
from app.core.exceptions import (
    LLMConfigurationError,
    LLMError,
    LLMProviderError,
    LLMRateLimitError,
    LLMTimeoutError,
)
from app.schemas.ask import AskRequest, AskResponse
from app.services.llm import BaseLLMClient, OpenAILLMClient

router = APIRouter(tags=["Question Answering"])

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful, accurate enterprise knowledge and research assistant. "
    "Answer clearly and concisely."
)

_EXCEPTION_STATUS_MAP = {
    LLMConfigurationError: status.HTTP_503_SERVICE_UNAVAILABLE,
    LLMTimeoutError: status.HTTP_504_GATEWAY_TIMEOUT,
    LLMRateLimitError: status.HTTP_429_TOO_MANY_REQUESTS,
    LLMProviderError: status.HTTP_502_BAD_GATEWAY,
}


def get_llm_client(settings: Settings = Depends(get_settings)) -> BaseLLMClient:
    """Provide an LLM client instance configured from application settings."""
    return OpenAILLMClient(settings=settings)


@router.post(
    "/ask",
    response_model=AskResponse,
    summary="Ask a question",
    description="Sends a user question to the configured LLM and returns a structured answer.",
)
def ask_question(
    payload: AskRequest,
    llm_client: BaseLLMClient = Depends(get_llm_client),
) -> AskResponse:
    """Handle a natural-language question using the configured LLM client."""
    try:
        llm_response = llm_client.generate(
            prompt=payload.question,
            system_prompt=DEFAULT_SYSTEM_PROMPT,
        )
    except LLMError as exc:
        http_status = _EXCEPTION_STATUS_MAP.get(
            type(exc),
            status.HTTP_502_BAD_GATEWAY,
        )
        raise HTTPException(status_code=http_status, detail=str(exc)) from exc

    return AskResponse(
        answer=llm_response.content,
        model=llm_response.model,
        usage=llm_response.usage,
        latency_ms=llm_response.latency_ms,
    )
