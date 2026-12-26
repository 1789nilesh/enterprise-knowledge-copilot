# Development Log
## Enterprise Knowledge & Research Copilot

---

## 2026-12-26 — Milestone 1: Foundation & Health Check (Retrospective)
- **Implementation Summary:** Initialized FastAPI app factory (`app/main.py`), `Settings` (`app/core/config.py`), `GET /health` route (`app/api/routes/health.py`), and Pytest setup (`tests/conftest.py`, `tests/test_health.py`).
- **Tests Performed:** `pytest` — 2 passed (`test_health_check_returns_ok`, `test_health_check_respects_settings_override`).
- **Note:** Tracking documents (`DEVELOPMENT_PLAN.md`, `DEVELOPMENT_LOG.md`, `ARCHITECTURE_DECISIONS.md`, `LEARNING_NOTES.md`) were initialized starting from Milestone 2.

---

## 2026-12-26 — Milestone 2: Integrate an LLM through an API
- **Implementation Summary:**
  - Added `openai>=1.50.0,<2.0.0` to `requirements.txt` and installed `openai-1.109.1` in `.venv`.
  - Added LLM settings with sensible defaults (`openai_model="gpt-4o-mini"`, `openai_timeout_seconds=30.0`, `openai_max_retries=2`, `openai_temperature=0.2`, `openai_max_tokens=1000`) to `app/core/config.py` and `.env.example`.
  - Created domain exceptions (`LLMError`, `LLMConfigurationError`, `LLMTimeoutError`, `LLMRateLimitError`, `LLMProviderError`) in `app/core/exceptions.py`.
  - Created `BaseLLMClient`, `LLMResponse`, and `TokenUsage` in `app/services/llm/base.py`.
  - Implemented `OpenAILLMClient` in `app/services/llm/openai_client.py` with lazy SDK client initialization, `time.perf_counter()` latency tracking, token usage extraction, and SDK-to-domain exception mapping.
  - Created `AskRequest` / `AskResponse` schemas (`app/schemas/ask.py`) and `POST /ask` endpoint (`app/api/routes/ask.py`), registered in `app/main.py`.
- **Tests Performed:**
  - `.venv/bin/pytest` — **19 passed in 0.05s** (all mocked/offline; no live OpenAI endpoints were called).
  - Verified FastAPI app route registration: `['/openapi.json', '/docs', '/docs/oauth2-redirect', '/redoc', '/health', '/ask']`.
- **Issues & Solutions:**
  - *Issue:* `pip install` inside sandbox failed DNS resolution (`NewConnectionError`). *Solution:* Re-ran `.venv/bin/pip install` outside sandbox; installed cleanly.
  - *Issue:* Python 3.9.6 in `.venv` does not support PEP 604 `X | Y` union syntax at runtime. *Solution:* Used `typing.Optional` consistently.
- **Pending Work:**
  - Live smoke test against OpenAI API (deferred until developer approval / API key configuration).
  - Next milestone: Conversation history or document upload/ingestion.
