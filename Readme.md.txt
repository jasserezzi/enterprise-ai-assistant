
# Enterprise AI Assistant

An enterprise-oriented AI assistant designed to help organizations interact with internal documents and approved business tools.

## Current Features

- FastAPI backend
- Health-check endpoint
- Centralized application configuration
- API versioning (`/api/v1`)
- Automated tests with Pytest

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic Settings
- Pytest
- HTTPX

## Project Structure

```text
backend/
├── app/
│   ├── core/
│   ├── api/
│   └── main.py
├── tests/
└── requirements.txt
```

## Run Locally

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest -v
```

## Roadmap

- PostgreSQL integration
- Authentication and authorization
- Document ingestion
- Retrieval-Augmented Generation (RAG)
- AI agent orchestration with LangGraph
- MCP tool integrations
- Human approval workflows
- Audit logging
