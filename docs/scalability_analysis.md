# Scalability Analysis (10x Load)

- **Bottlenecks**: single-process memory, WS fanout, CPU-bound inference.
- **Mitigations**:
  - Scale out Uvicorn workers + autoscaling.
  - Move LongTerm/Episodic to external store (Redis/Postgres/Neo4j).
  - Async I/O for ESP/CRM calls; batch writes.
  - Caching sequences for frequent categories.
- **SLOs**: median RPC < 100ms, p95 < 300ms under 10x.
