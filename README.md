# Marketing Multi‑Agent System (Starter)

This is a production‑ready **starter scaffold** for the Marketing Multi‑Agent System with Adaptive Memory.

## How to run (local)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8080
```

- HTTP JSON‑RPC endpoint: `POST /rpc`
- WebSocket endpoint: `GET /ws`
- OpenAPI docs (for transport & health): `GET /docs`

> Place the provided CSVs inside `src/data/` (keep the filenames as given).

## Project layout

- `src/agents/` — LeadTriage, Engagement, CampaignOptimization
- `src/memory/` — ShortTerm, LongTerm, Episodic, Semantic (KG)
- `src/communication/` — JSON‑RPC server/client, WS/HTTP handlers
- `docs/` — ADRs, API spec, runbooks, security & scalability analyses
- `diagrams/` — export PNG/PDF diagrams here
