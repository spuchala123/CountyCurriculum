# rag-service

FastAPI + LangGraph. Everything LLM-related lives here: ingestion, chunking, embeddings, retrieval, the agent graph, prompts.
It is **private** (the browser never calls it); only `orchestrator` does, using a shared `X-Service-Token` header.

## Run
```bash
cp .env.example .env
make up          # docker, port 8000, joins network fcps-net
make dev         # or: run locally with hot reload (no docker)
make test        # pytest
make openapi     # refresh contracts/openapi.json
```
Smoke test:
```bash
curl -N -X POST localhost:8000/v1/chat/stream \
  -H 'X-Service-Token: dev-service-token' -H 'Content-Type: application/json' \
  -d '{"message":"What is 6th grade math this week?","grade":6,"subject":"math"}'
```
Interactive docs: http://localhost:8000/docs

## Depends on
`db` (Phase 1+; the scaffold works without it).

## Learn — read in this order
1. `app/main.py` – app wiring
2. `app/api/chat.py` – the SSE endpoint (`token` → `sources` → `done`)
3. `app/graph/graph.py` – the LangGraph: `classify → retrieve → generate` (stubs today)
4. `app/graph/runner.py` – turns graph output into a token stream
5. `app/security.py` – service-token check
6. `tests/test_api.py` – behavior spec

`app/ingestion/` and `app/retrieval/` are empty on purpose; they fill in during Phase 1.
`data/raw/` (mounted into the container) is where downloaded curriculum docs go.
