# ADR-002: Memory Design

## Context
Four memory types required: short-term, long-term, episodic, semantic (KG).

## Decision
- Short-term: in-process dict keyed by session_id.
- Long-term: JSON file store (starter); can be swapped for graph/NoSQL.
- Episodic: in-memory list of playbooks.
- Semantic: NetworkX over a directed graph.

## Consequences
- Meets assignment needs with clear upgrade paths.
- Enables consolidation/migration later.
