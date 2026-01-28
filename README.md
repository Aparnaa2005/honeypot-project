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

## Deploy (Render)

1. Push the repo to GitHub (includes render.yaml).
2. In Render, click New → Web Service → Use Blueprint.
3. Select this repo and create the service.
4. Set the `API_KEY` environment variable in Render.
5. Deploy and test `/health` on the Render URL.

## Endpoints

- `POST /honeypot` – primary API
- `GET /health` – health check

## Notes

- The API expects the schema described in Problem Statement 2.
- Callback to the evaluation endpoint is optional and controlled by `CALLBACK_ENABLED`.
