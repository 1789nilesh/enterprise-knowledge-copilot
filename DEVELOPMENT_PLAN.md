# Development Plan
## Enterprise Knowledge & Research Copilot

**Current Stage:** Week 1 — Milestone 2 Completed (LLM API Integration)  
**Last Updated:** 2026-12-26

---

## Completed Milestones

### Milestone 1: Project Setup, Config & Health Endpoint
- Python virtual environment (`.venv`) and `requirements.txt`
- Typed configuration via `pydantic-settings` (`app/core/config.py`)
- FastAPI application factory (`app/main.py`)
- `GET /health` endpoint and `HealthResponse` schema
- Pytest fixture and health-check tests (`tests/test_health.py`)

### Milestone 2: Integrate an LLM through an API
- Extended `Settings` with default LLM configuration (`openai_model`, `openai_timeout_seconds`, `openai_max_retries`, `openai_temperature`, `openai_max_tokens`)
- Added domain exceptions (`app/core/exceptions.py`)
- Created provider-agnostic `BaseLLMClient`, `LLMResponse`, and `TokenUsage` (`app/services/llm/base.py`)
- Implemented `OpenAILLMClient` (`app/services/llm/openai_client.py`) with latency measurement, token tracking, and SDK error mapping
- Added `POST /ask` endpoint and `AskRequest` / `AskResponse` schemas (`app/api/routes/ask.py`, `app/schemas/ask.py`)
- Added unit tests (`tests/test_llm_client.py`) and API tests (`tests/test_ask.py`) using mocks/dependency overrides

---

## Pending Milestones

### Week 1 (Remaining)
- **Milestone 3:** Conversation history & multi-turn context management
- **Milestone 4:** Document upload & text extraction (PDF, TXT, Markdown)
- **Milestone 5:** Basic Streamlit UI

### Week 2 — RAG Implementation
- Document chunking & preprocessing
- Local embeddings via Sentence Transformers
- Qdrant vector database integration & metadata filtering
- Semantic search & RAG pipeline with source citations

### Week 3 — Agents and MCP
- Function/tool calling & LangGraph stateful workflow
- Multi-document comparison & structured report generation
- MCP server exposing document search & summary tools

### Week 4 — Evaluation and Deployment
- 30–50 question evaluation dataset & retrieval/answer benchmarks
- Hallucination & prompt-injection testing
- Docker Compose setup & final documentation

---

## Dependencies
- **Runtime:** `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `python-dotenv`, `openai`, `httpx`
- **Testing:** `pytest`
- **External Services (optional until live testing):** OpenAI API (`OPENAI_API_KEY` in `.env`)
