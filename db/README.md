# db

Postgres 16 + pgvector. Shared by the other services, but each owns its own schema:

| Schema | Owner | Managed by |
|---|---|---|
| `app` | orchestrator | Flyway migrations |
| `rag` | rag-service | (Phase 1) Alembic |

## Run
```bash
make up        # start (creates the fcps-net network if needed)
make psql      # shell into the DB
make down      # stop; data survives in the `pgdata` volume
make reset     # wipe everything and start over
```
Listens on `localhost:5432` (user `fcps`, db `fcps`, password from `.env`, default `fcps_dev`).

## Learn
- `init.sql` runs only the first time the volume is created: enables the `vector` extension and creates the `rag` schema.
- Try: `make psql`, then `\dx` (extensions) and `\dn` (schemas).
