# Enterprise Knowledge & Research Copilot

An AI-powered knowledge and research assistant built incrementally with FastAPI, Pydantic, and Python.

> **Current Stage:** Week 1, Milestone 2 — Provider-agnostic LLM client abstraction, OpenAI integration, error mapping, and `POST /ask` endpoint.

## Project Structure

```text
enterprise-knowledge-copilot/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app factory & router registration
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py            # Pydantic Settings for environment configuration
│   │   └── exceptions.py        # Domain exceptions for LLM failures
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── ask.py           # POST /ask question-answering endpoint
│   │       └── health.py        # GET /health endpoint
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── ask.py               # AskRequest & AskResponse schemas
│   │   └── health.py            # HealthResponse schema
│   └── services/
│       ├── __init__.py
│       └── llm/
│           ├── __init__.py
│           ├── base.py          # BaseLLMClient interface & LLMResponse
│           └── openai_client.py # OpenAI Chat Completions implementation
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest fixtures (TestClient)
│   ├── test_ask.py              # /ask endpoint tests (mocked LLM client)
│   ├── test_health.py           # /health endpoint tests
│   └── test_llm_client.py       # OpenAILLMClient unit tests (mocked SDK)
├── .env                     # Local environment variables (ignored by Git)
├── .env.example             # Template of environment variables (no secrets)
├── .gitignore
├── pyproject.toml           # Pytest configuration
├── requirements.txt         # Python dependencies
├── PROJECT_SPEC.md          # Full project specification and roadmap
└── README.md
```

## Local Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy `.env.example` to `.env` if `.env` does not exist yet:

```bash
cp .env.example .env
```

Edit `.env` as needed (keep real API keys out of version control).

## Running the Application

Start the FastAPI development server with auto-reload:

```bash
uvicorn app.main:app --reload
```

By default, the server runs at `http://127.0.0.1:8000`.

- Interactive API docs (Swagger UI): `http://127.0.0.1:8000/docs`
- Alternative API docs (ReDoc): `http://127.0.0.1:8000/redoc`

## Testing the Health-Check Endpoint

With the server running, send a request to `/health`:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "ok",
  "app_name": "Enterprise Knowledge & Research Copilot",
  "version": "0.1.0",
  "environment": "development"
}
```

## Running Automated Tests

Run the Pytest suite:

```bash
pytest
```
