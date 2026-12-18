NET := fcps-net

.PHONY: net up down restart logs ps reset psql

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

reset:  ## DANGER: drop the volume (all data) and start fresh
	docker compose down -v
	$(MAKE) up

psql:   ## open a psql shell
	docker exec -it fcps-db psql -U fcps -d fcps
