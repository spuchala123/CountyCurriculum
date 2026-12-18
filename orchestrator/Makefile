NET := fcps-net

.PHONY: net up down restart logs ps dev test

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

dev:      ## run locally without docker on :8080 (needs db up, JDK 21, Maven)
	mvn spring-boot:run

test:
	mvn -q test
