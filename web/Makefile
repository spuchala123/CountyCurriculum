NET := fcps-net

.PHONY: net up down restart logs ps dev build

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

dev:      ## Vite dev server on :5173 (proxies /api -> localhost:8080)
	npm install && npm run dev

build:
	npm install && npm run build
