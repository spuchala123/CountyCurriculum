# fcps-rag

A RAG assistant that answers parents' questions about what their kids are learning in Fairfax County Public Schools (FCPS).
Built as small, independent services so each can be started, stopped, read and learned on its own.

## Docs (start here)
| File | What's in it |
|---|---|
| [PLAN.md](PLAN.md) | Goal, scope, data sources, phases with checklists, risks |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Services, responsibilities, contracts, data flow |
| [RUNBOOK.md](RUNBOOK.md) | How to start/stop each service, ports, env vars, troubleshooting |
| [DECISIONS.md](DECISIONS.md) | Why we chose what we chose (lightweight ADRs) |

## Services (each is self-contained: own Dockerfile, docker-compose.yml, Makefile, .env.example, README)
| Folder | Tech | Port | Role |
|---|---|---|---|
| [`db/`](db/) | Postgres 16 + pgvector | 5432 | Storage (schemas `app`, `rag`) |
| [`rag-service/`](rag-service/) | FastAPI + LangGraph | 8000 | Ingestion, retrieval, agent |
| [`orchestrator/`](orchestrator/) | Spring Boot 3 / Java 21 | 8080 | API for the UI: auth, sessions, proxy |
| [`web/`](web/) | React + Vite + TS (nginx in docker) | 3000 (5173 dev) | Chat UI |

## Quick start
```bash
make up          # everything, in order (creates the shared fcps-net docker network)
make ps          # what's running
make down        # stop everything
```
Or one at a time: `cd rag-service && make up` / `make down` / `make logs`.
