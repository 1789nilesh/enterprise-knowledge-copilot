class LLMError(Exception):
    """Base exception for all LLM integration errors."""


class LLMConfigurationError(LLMError):
    """Raised when required LLM configuration (such as an API key) is missing."""


class LLMTimeoutError(LLMError):
    """Raised when an LLM provider request times out."""


class LLMRateLimitError(LLMError):
    """Raised when the LLM provider rejects a request due to rate limiting."""


class LLMProviderError(LLMError):
    """Raised when the LLM provider returns an unexpected error or invalid response."""
