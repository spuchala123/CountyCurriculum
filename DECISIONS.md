# Decisions

## 001 — Service split (accepted)
Spring Boot is the orchestration/BFF layer; everything LLM-adjacent lives in Python (FastAPI + LangGraph). Keeps the Java side in familiar enterprise territory and lets the AI side use the Python ecosystem directly.

## 002 — Independent services, not a monorepo build (accepted)
One folder per service with its own Dockerfile, compose file, Makefile, env example and README. Start/stop/rebuild any one without touching the others; any folder can become its own git repo later. A thin root Makefile only orchestrates ordering.

## 003 — Shared docker network, one Postgres (accepted)
Services join an external network `fcps-net` and address each other by container name. One Postgres instance, separate schema per service. Revisit a dedicated vector DB only if scale demands.

## 004 — SSE for streaming (accepted)
One-directional, plain HTTP, proxies cleanly through Spring and nginx. The browser uses fetch + manual parsing because EventSource can't POST.

## 005 — Contract source of truth (accepted)
rag-service's FastAPI code defines its API; `contracts/openapi.json` is generated and checked in. Orchestrator DTOs are hand-written until generation is worth it.
