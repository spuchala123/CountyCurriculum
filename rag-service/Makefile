NET := fcps-net

.PHONY: net up down restart logs ps dev test openapi

net:   ## create the shared docker network once (no-op if it exists)
	@docker network inspect $(NET) >/dev/null 2>&1 || docker network create $(NET)

up: net
	docker compose up --build -d

down:
	docker compose down

restart: down up

logs:
	docker compose logs -f

ps:
	docker compose ps

dev:      ## run locally without docker (hot reload) on :8000
	pip install -e ".[dev]" && uvicorn app.main:app --reload --port 8000

test:
	pip install -e ".[dev]" && pytest -q

openapi:  ## regenerate contracts/openapi.json from the FastAPI code
	python scripts/export_openapi.py contracts/openapi.json
