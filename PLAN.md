# Plan

## Goal
Let a parent ask "what is my kid learning this week / this unit?" and get a cited answer grounded in official FCPS and Virginia curriculum material plus the teacher's own communications.

## MVP scope
- Pilot: 6th grade, math first; then ELA, science, social studies.
- In: curriculum lookup, "this week" questions, concept explanations with home-help tips, citations.
- Out (v1): crowdsourcing across families, mobile apps, anything needing school-portal logins.

## Data sources
| Source | Granularity | Access |
|---|---|---|
| FCPS Program of Studies / curriculum guides | Year / unit | Public |
| Virginia SOL + curriculum framework (VDOE) | Standard | Public |
| Teacher newsletter | Weekly | Email → dedicated forwarding inbox |
| Parent uploads (worksheets, workbook pages) | Daily | Manual upload + OCR |
| Schoology / portals | Daily | Login-gated: skip in v1 |

Day-level data won't come from public sources; newsletters + uploads fill that gap.
Privacy: own family's data only at first; any sharing needs consent and no student PII in a shared index.

## Phases

### Phase 0 — Scaffold ✅
- [x] Four independent services, each with own Docker setup
- [x] Streaming path end to end: web → orchestrator → rag-service (stub graph)
- [x] rag-service tests pass; web builds
- [ ] Verify `orchestrator` builds and `make up` works on your machine (not checked in the authoring sandbox)

### Phase 1 — Static curriculum RAG
- [ ] Download 6th-grade guides + SOL framework into `rag-service/data/raw/`
- [ ] Parsers + structure-aware chunker (by unit / standard)
- [ ] Metadata per chunk: `grade, subject, unit, standard_id, week_of, source_type, source_url, ingested_at`
- [ ] Embeddings + pgvector store (schema `rag`)
- [ ] Hybrid retrieval (BM25 + vector) with metadata filters, reranker
- [ ] Real LangGraph: classify → rewrite → retrieve → grade → generate with citations → "I don't know" fallback
- [ ] LLM streaming into the `token` events
- **Done when:** "What are the unit topics in 6th grade math?" returns a cited answer.

### Phase 2 — Newsletter ingestion
- [ ] Forwarding inbox (Gmail API/IMAP), HTML → clean text, dedupe
- [ ] `week_of` extraction; structured date lookup for "this week"

### Phase 3 — Uploads + evaluation
- [ ] Upload endpoint (orchestrator) → OCR/vision (rag-service)
- [ ] Golden set of 40–50 real questions; metrics: faithfulness, citation accuracy, "I don't know" rate

### Phase 4 — Hardening
- [ ] Auth + family tenancy; persist sessions/messages (`app` schema)
- [ ] Observability (OpenTelemetry / LangSmith), caching, cost controls
- [ ] CI per service; eval regression gate

## Risks
- Scraping/terms of use: prefer official documents; check FCPS site terms.
- Hallucinated curriculum claims: citations + refuse when evidence is thin.
- Stale data: show `ingested_at` and source dates.
- Sparse day-level data: value depends on newsletter/upload coverage.

## Open decisions (current defaults)
- LLM: Claude via API behind a provider interface.
- Embeddings: hosted model (no GPU ops).
- Vector store: pgvector.
- Hosting: local docker first, one cloud environment later.
