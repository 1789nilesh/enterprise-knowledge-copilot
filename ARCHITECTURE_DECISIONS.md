# Architecture Decision Records (ADR)
## Enterprise Knowledge & Research Copilot

---

## ADR-001: FastAPI + Pydantic Settings for Backend Foundation
- **Date:** 2026-12-26 (Milestone 1)
- **Decision:** Use FastAPI with an application factory (`create_app()`) and `pydantic-settings` (`BaseSettings` + `@lru_cache`) for configuration.
- **Alternatives:** Flask + `os.getenv`, Django REST Framework.
- **Trade-offs:** FastAPI provides automatic OpenAPI docs, native Pydantic validation, and clean `Depends()` injection, with minimal boilerplate compared to Django.
- **Reason:** Aligns with `PROJECT_SPEC.md` and enables easy test overrides via `app.dependency_overrides`.

---

## ADR-002: Provider-Agnostic `BaseLLMClient` Abstraction & Error Translation Boundary
- **Date:** 2026-12-26 (Milestone 2)
- **Decision:** Define an abstract `BaseLLMClient` interface (`app/services/llm/base.py`) returning a normalized `LLMResponse`, and translate all OpenAI SDK exceptions into domain exceptions (`app/core/exceptions.py`) inside `OpenAILLMClient`.
- **Alternatives:** Calling `openai.OpenAI().chat.completions.create()` directly inside FastAPI route handlers.
- **Trade-offs:** Adds a small layer of indirection (`base.py` + `openai_client.py`), but prevents vendor lock-in and keeps HTTP routes decoupled from SDK internals.
- **Reason:** `PROJECT_SPEC.md` requires keeping the LLM provider replaceable without major application changes, and clean error handling prevents leaking SDK details or credentials in HTTP responses.

---

## ADR-003: FastAPI Dependency Injection (`get_llm_client`) & Lazy SDK Initialization
- **Date:** 2026-12-26 (Milestone 2)
- **Decision:** Inject `BaseLLMClient` into `POST /ask` via `Depends(get_llm_client)` and validate `OPENAI_API_KEY` lazily when `generate()` is called rather than at application startup.
- **Alternatives:** Global singleton `OpenAI()` instantiated at module import time.
- **Trade-offs:** Missing API keys are caught on `/ask` (returning HTTP `503`) rather than crashing the whole server at startup.
- **Reason:** Keeps `/health` operational and allows `pytest` to run 100% offline using `app.dependency_overrides[get_llm_client]` without needing a real API key.
