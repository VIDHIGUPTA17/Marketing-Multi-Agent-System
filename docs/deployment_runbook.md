# Deployment Runbook

## Prereqs
- Python 3.10+
- `pip install -r requirements.txt`

## Local
- `uvicorn src.main:app --port 8080 --workers 2`

## Docker (example)
- Build: `docker build -t marketing-agents:0.1 .`
- Run: `docker run -p 8080:8080 marketing-agents:0.1`

## Health & Observability
- Liveness: `POST /rpc` with `method=lead.classify` test payload
- Logs: app stdout; add structured logging in production

## Scaling
- Horizontal via multiple Uvicorn workers behind a reverse proxy.
- WebSocket sticky sessions (e.g., NGINX ip_hash).

## Data
- Place CSVs into `src/data/`.
