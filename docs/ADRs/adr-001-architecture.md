# ADR-001: Overall Architecture

## Context
We need a 3-agent marketing system with adaptive memory, JSON-RPC over HTTP/WS, and MCP-ready data access.

## Decision
Use FastAPI with a lightweight JSON-RPC layer. Agents are Python classes. Memory layers are modular.
WebSocket + HTTP transports are supported.

## Consequences
- Easy local dev & cloud deploy (Uvicorn).
- Clear extension points for ML and MCP.
- Simple to test and observe.
