# Agentic Honeypot API

Minimal FastAPI service for scam detection, agentic engagement, and intelligence extraction.

## Setup

1. Create a virtual environment and install dependencies.
2. Copy `.env.example` to `.env` and set `API_KEY`.
3. Run the API.

## Run

```bash
uvicorn app.main:app --reload
```

## Endpoints

- `POST /honeypot` – primary API
- `GET /health` – health check

## Notes

- The API expects the schema described in Problem Statement 2.
- Callback to the evaluation endpoint is optional and controlled by `CALLBACK_ENABLED`.
