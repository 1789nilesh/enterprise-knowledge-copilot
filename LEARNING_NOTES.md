# Learning Notes
## Enterprise Knowledge & Research Copilot

---

## Milestone 2: Integrating an LLM through an API

### 1. Concepts Learned
- **Dependency Inversion Principle (DIP):** High-level modules (`ask.py` route) should depend on abstractions (`BaseLLMClient`), not concrete implementations (`OpenAILLMClient`).
- **Error Translation Boundary:** Third-party SDKs raise their own exceptions (`APITimeoutError`, `RateLimitError`, `AuthenticationError`). Translating them at the service boundary into domain exceptions (`LLMTimeoutError`, `LLMRateLimitError`, `LLMProviderError`) keeps the API layer clean and provider-independent.
- **Lazy Client Initialization:** Deferring `OpenAI(api_key=...)` creation until `generate()` runs ensures the app can boot, serve `/health`, and run unit tests even when `OPENAI_API_KEY` is unset.
- **Observability Basics:** Measuring wall-clock latency with `time.perf_counter()` (monotonic high-resolution timer) and capturing token usage (`prompt_tokens`, `completion_tokens`, `total_tokens`) for cost/performance tracking.

### 2. Code Patterns
- **FastAPI `Depends()` + `app.dependency_overrides`:** Injecting `get_llm_client` into the route lets tests swap in `FakeLLMClient` without monkeypatching globals.
- **Pydantic `@field_validator`:** Stripping whitespace and rejecting blank strings (`"   "`) before they ever reach the LLM API saves tokens and prevents confusing responses.
- **Exception-to-HTTP Mapping Table:** Using a dictionary (`_EXCEPTION_STATUS_MAP`) instead of a long `if/elif` chain keeps route handlers concise and uniform.

### 3. Common Misconceptions
- *"I need a real API key to test my LLM integration."* -> False. You should unit-test your wrapper and API routes with mocked SDK responses and fake clients so tests are fast, free, and deterministic; reserve live calls for occasional smoke tests.
- *"Default `min_length=1` in Pydantic rejects whitespace."* -> False. `"   "` has length 3, so it passes `min_length=1` unless you strip/validate it explicitly.

### 4. Interview Questions
1. Why wrap the OpenAI SDK behind a `BaseLLMClient` interface instead of calling it directly in the FastAPI route?
2. How do you test an LLM-powered endpoint in CI/CD without incurring API costs or flaky network failures?
3. What HTTP status codes should an API return when an upstream LLM times out, rate-limits, or has a missing API key?
4. Why use `time.perf_counter()` instead of `time.time()` to measure API latency?
5. How do you prevent sensitive values like `OPENAI_API_KEY` from appearing in logs or error responses?
