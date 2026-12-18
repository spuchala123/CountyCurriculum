# web

React + Vite + TypeScript chat UI. Talks only to `orchestrator` through `/api`.

## Run
```bash
make dev         # hot reload at http://localhost:5173 (needs orchestrator on :8080)
make up          # production build served by nginx at http://localhost:3000 (docker)
```
In docker mode nginx proxies `/api/*` to `fcps-orchestrator:8080` with buffering off (needed for streaming).

## Depends on
`orchestrator`.

## Learn — read in this order
1. `src/api/chat.ts` – why we parse SSE by hand (EventSource can't POST) and the event types
2. `src/App.tsx` – state, streaming tokens into the last message, sources list
3. `vite.config.ts` – dev proxy; `nginx.conf` – the production equivalent
