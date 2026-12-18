-- Runs once on first container start.
CREATE EXTENSION IF NOT EXISTS vector;
-- `app` schema is owned by Flyway (orchestrator); `rag` schema by the rag-service.
CREATE SCHEMA IF NOT EXISTS rag;
