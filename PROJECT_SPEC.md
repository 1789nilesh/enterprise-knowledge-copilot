# Enterprise Knowledge & Research Copilot

**Project:** AI Engineering Portfolio – Project 1  
**Version:** 1.0  
**Development approach:** Build while learning  
**Initial deployment:** Local using Docker Compose

## 1. Project Overview

Build an AI-powered knowledge assistant that allows users to upload documents, search information across them, ask natural-language questions and receive accurate, context-aware answers with references to the original documents.

The application should eventually support multi-step research workflows using AI agents and external tools.

The objective is to build a practical enterprise-grade AI application while learning LLM integration, embeddings, RAG, vector databases, agent orchestration, MCP and AI evaluation through implementation.

## 2. Problem Statement

Organisations maintain large amounts of information in PDFs, technical documentation, research papers, Markdown files and internal knowledge bases.

Finding relevant information manually is time-consuming.

Traditional keyword search often fails to understand semantic meaning and relationships between concepts.

We want to build an assistant that can:

- Ingest and process different document formats.
- Understand the semantic content of documents.
- Retrieve relevant information based on natural-language queries.
- Generate answers using retrieved information.
- Provide citations and references to source documents.
- Support multi-document analysis and research.
- Eventually execute controlled workflows using AI agents and tools.

## 3. Core Functional Requirements

### Phase 1: Basic LLM Application

1. Build a backend using FastAPI.
2. Integrate an LLM through an API.
3. Provide an endpoint to accept user questions.
4. Return structured responses.
5. Maintain conversation history.
6. Handle API failures, timeouts and invalid inputs.

### Phase 2: Document Ingestion

Support initial document formats:

- PDF
- TXT
- Markdown

Implement:

1. Document upload.
2. Text extraction.
3. Text cleaning and preprocessing.
4. Document chunking.
5. Metadata extraction, including filename and page number where available.
6. Storage of document information.

### Phase 3: Embeddings and Vector Database

1. Use a pretrained embedding model.
2. Generate vector embeddings for document chunks.
3. Integrate Qdrant as the vector database.
4. Store embeddings with relevant metadata.
5. Implement semantic similarity search.
6. Support top-K retrieval.
7. Implement metadata-based filtering.

Initially use a local embedding model through Sentence Transformers to avoid unnecessary API costs.

### Phase 4: Retrieval-Augmented Generation (RAG)

Implement the following workflow:

1. Receive a user query.
2. Convert the query into an embedding.
3. Retrieve relevant document chunks from Qdrant.
4. Construct context from retrieved chunks.
5. Pass the query and context to the LLM.
6. Generate an answer grounded in the retrieved information.
7. Return the answer with source citations.

The assistant should clearly communicate when the available documents do not contain sufficient information instead of inventing an answer.

### Phase 5: Agentic Capabilities

Introduce LangGraph for stateful workflow orchestration.

Build an agent capable of:

- Understanding user requests.
- Retrieving relevant documents.
- Deciding which available tools to use.
- Comparing information across documents.
- Generating research summaries.
- Producing structured reports.
- Saving generated reports.

Start with a controlled workflow. Avoid introducing unnecessary multi-agent complexity.

### Phase 6: MCP Integration

Build a simple MCP server exposing selected application capabilities.

Initial tools:

- Search documents.
- Retrieve document content.
- Search relevant knowledge.
- Generate a research summary.

Connect the MCP server to the agent through an MCP client.

Understand and implement the host-client-server architecture, tool schemas and controlled tool execution.

### Phase 7: Evaluation and Quality

Create a labelled evaluation dataset of approximately 30–50 questions.

Evaluate:

- Retrieval relevance.
- Precision@K and Recall@K where applicable.
- Answer correctness.
- Answer groundedness.
- Citation accuracy.
- Hallucination frequency.
- Response latency.
- Token consumption.

Experiment with different chunk sizes, overlap values, retrieval counts and embedding models.

Document actual results rather than assuming performance improvements.

## 4. Proposed Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3 |
| Backend | FastAPI |
| Data validation | Pydantic |
| LLM | OpenAI API initially |
| Embedding model | Sentence Transformers |
| Vector database | Qdrant |
| Relational database | PostgreSQL |
| Agent orchestration | LangGraph |
| Tool integration | MCP Python SDK |
| Frontend | Streamlit |
| Testing | Pytest |
| Containerization | Docker and Docker Compose |
| Version control | Git and GitHub |

Keep the implementation modular so that the LLM provider and embedding model can be replaced without major changes to the application.

## 5. High-Level Architecture

User Interface (Streamlit)

↓

FastAPI Backend

↓

Application Services

- Document ingestion service
- Document processing service
- Retrieval service
- LLM service
- Agent orchestration service

↓

RAG Pipeline

- Chunking
- Embedding generation
- Qdrant storage
- Semantic retrieval
- Context construction

↓

LLM Provider

↓

Answer generation with source citations

Additional components:

- LangGraph for agent workflows.
- MCP server for external tool integration.
- PostgreSQL for application metadata and conversation history.
- Logging and evaluation modules.

## 6. Development Roadmap

### Week 1 — Basic LLM Application

- Set up Python project and virtual environment.
- Create FastAPI application.
- Integrate LLM API.
- Implement question-answering endpoint.
- Add document upload and text extraction.
- Implement basic conversation history.
- Create Streamlit interface.

**Deliverable:** A functioning document-based LLM application.

### Week 2 — RAG Implementation

- Implement document chunking.
- Generate embeddings.
- Set up Qdrant locally.
- Store and retrieve document embeddings.
- Implement semantic search.
- Connect retrieval to LLM generation.
- Add citations and source references.
- Experiment with retrieval configurations.

**Deliverable:** A functioning RAG application.

### Week 3 — Agents and MCP

- Learn and implement function/tool calling.
- Introduce LangGraph.
- Implement agent state and workflow.
- Add document-search tools.
- Implement multi-document comparison.
- Build an MCP server.
- Connect MCP tools to the agent.
- Implement workflow error handling.

**Deliverable:** A stateful research assistant capable of controlled tool execution.

### Week 4 — Evaluation and Deployment

- Create evaluation dataset.
- Implement retrieval and answer-quality evaluation.
- Add automated tests.
- Test hallucinations and prompt injection.
- Improve error handling.
- Add logging and performance measurements.
- Dockerize the application.
- Write technical documentation.
- Publish the GitHub repository.

**Deliverable:** Portfolio-ready application with reproducible local deployment.

## 7. Non-Functional Requirements

The application should be designed with the following considerations:

- Modular and maintainable code.
- Proper API validation.
- Secure handling of API keys.
- No hardcoded credentials.
- Configurable model and embedding settings.
- Appropriate exception handling.
- Logging of application failures.
- Reasonable response latency.
- Reproducible local setup.
- Automated unit and integration tests.
- Protection against prompt injection and malicious document content.
- Source-level traceability for generated answers.

## 8. Important Engineering Decisions to Explore

Do not simply implement the first solution suggested by an AI coding assistant.

Understand and document:

1. Why use RAG instead of passing entire documents to an LLM?
2. Why choose a particular chunking strategy?
3. Why use vector search?
4. When should hybrid search be considered?
5. How do embedding models affect retrieval quality?
6. How can we reduce hallucinations?
7. How do we handle documents that are too large?
8. How do we evaluate retrieval quality independently of answer quality?
9. When is an agent necessary instead of a deterministic workflow?
10. How should MCP tools be secured?
11. How do we handle LLM provider failures?
12. How do we measure latency and token consumption?

Maintain an Architecture Decision Record (ADR) for important choices.

## 9. Expected Final Deliverables

By the end of the project, produce:

1. Working application.
2. Public GitHub repository.
3. Clear README with setup instructions.
4. Architecture diagram.
5. Docker Compose configuration.
6. API documentation.
7. Automated tests.
8. Evaluation dataset and results.
9. Benchmark comparing retrieval configurations.
10. Technical documentation describing architecture and trade-offs.
11. A 5–10 minute demonstration video.

## 10. Development Instructions for Cursor

Follow these principles throughout development:

- Implement incrementally, one feature at a time.
- Do not generate the entire application in one go.
- Before implementing a feature, explain the concepts and architecture involved.
- Prefer simple, readable and modular Python code.
- Use type hints and Pydantic validation.
- Write tests alongside implementation.
- Explain dependencies and design decisions.
- Identify failure scenarios and security concerns.
- Avoid unnecessary frameworks and abstractions.
- Do not silently make architectural changes.
- Maintain updated documentation.
- Ensure I understand the generated code before proceeding.

Use AI coding assistance to accelerate development, but do not treat generated code as automatically correct.

For every completed milestone, provide:

1. What was implemented?
2. How does it work?
3. Which concepts were used?
4. Why were these technologies selected?
5. What are the possible failure scenarios?
6. How can the implementation be improved?
7. What interview questions can be derived from this feature?

## 11. Definition of Success

The project is complete when a user can:

1. Upload multiple documents.
2. Ask questions across those documents.
3. Receive contextually relevant answers.
4. See citations pointing to the original documents.
5. Compare information across documents.
6. Request structured research reports.
7. Use controlled AI tools through an agent workflow.
8. Run the complete application locally using Docker Compose.

The final application must be demonstrable, testable, understandable and reproducible.

**Overall objective:** Build a genuine enterprise-oriented AI application while developing practical understanding of modern AI engineering, rather than merely completing tutorials or theoretical courses.