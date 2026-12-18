# Runbook

## One-time
Docker must be running. The shared network is created automatically by any service's `make up`; manually: `docker network create fcps-net`.

## Start / stop
| Want to… | Command |
|---|---|
| Start everything | `make up` (root) |
| Stop everything | `make down` (root) |
| Start one service | `cd <service> && make up` |
| Stop one service | `cd <service> && make down` |
| Tail logs | `cd <service> && make logs` |
| See what's running | `make ps` (root) |

Start order matters only for first boot: **db → rag-service → orchestrator → web**. Each service restarts independently afterwards.

## Ports
| Service | Container | Host |
|---|---|---|
| db | fcps-db | 5432 |
| rag-service | fcps-rag-service | 8000 (docs at /docs) |
| orchestrator | fcps-orchestrator | 8080 (health at /actuator/health) |
| web | fcps-web | 3000 (dev server 5173) |

## Env vars (copy each service's `.env.example` to `.env`; defaults work for local dev)
- `POSTGRES_PASSWORD` — same value in `db`, `rag-service`, `orchestrator`.
- `SERVICE_TOKEN` (rag-service) = `RAG_SERVICE_TOKEN` (orchestrator) — must match.
- `ANTHROPIC_API_KEY` — rag-service, needed from Phase 1.

## Working on one service without docker
`rag-service`: `make dev` · `orchestrator`: `make dev` (needs db up) · `web`: `make dev`.
Mix and match: e.g. run rag-service locally while the others stay in docker (point orchestrator's `RAG_BASE_URL` at `http://host.docker.internal:8000`).

## Troubleshooting
- *"network fcps-net not found"* → `docker network create fcps-net`.
- *orchestrator exits at boot* → db not up yet; `cd db && make up`, then `cd ../orchestrator && make up`.
- *UI streams nothing in docker* → check nginx buffering is off (`web/nginx.conf`) and orchestrator logs.
- *401 from rag-service* → token mismatch between the two `.env` files.
- *Need a clean DB* → `cd db && make reset` (destroys data).
