# Architecture

```
 browser ──► web (nginx :3000) ──/api──► orchestrator (:8080) ──/v1 + X-Service-Token──► rag-service (:8000)
                                              │                                              │
                                              └──────────► db (:5432, Postgres + pgvector) ◄─┘
                                                     schema `app`                 schema `rag`
```
All containers share one docker network, `fcps-net`, and reach each other by container name (`fcps-db`, `fcps-rag-service`, `fcps-orchestrator`, `fcps-web`).

## Responsibilities
| Service | Owns | Does NOT own |
|---|---|---|
| web | Chat UI, filters, SSE rendering | Business logic |
| orchestrator | Auth, family tenancy, sessions/history, rate limits, stream proxy | Retrieval, prompts, embeddings |
| rag-service | Ingestion, chunking, embeddings, retrieval, LangGraph agent, prompts | Users, sessions, auth |
| db | Storage, extensions | Schema contents (each service owns its schema) |

## Contracts
- **UI ⇄ orchestrator:** `POST /api/chat/stream`, camelCase JSON in, SSE out.
- **orchestrator ⇄ rag-service:** `POST /v1/chat/stream`, snake_case JSON in, SSE out. Source of truth is the FastAPI code; `rag-service/contracts/openapi.json` is generated (`make openapi`).
- **SSE events:** `token {text}` … → `sources [{title,url,snippet}]` → `done {}`; or `error {message}`.

## Rules
- rag-service is stateless and never exposed to the browser.
- Each service owns its schema and migrations; no cross-schema joins.
- No service imports another's code; they only speak the contracts above.
- A service going down degrades, it doesn't crash its neighbors (orchestrator emits an `error` event if rag-service is unreachable).

## Request flow (today)
1. UI POSTs the question with grade + subject.
2. orchestrator validates and re-posts to rag-service with the service token.
3. rag-service runs the graph (classify → retrieve → generate) and streams events.
4. orchestrator passes the events through untouched; UI appends tokens and renders sources.
