# Convenience only: every service also works standalone (cd <service> && make up).
UP_ORDER   := db rag-service orchestrator web
DOWN_ORDER := web orchestrator rag-service db

.PHONY: up down ps

up:     ## start everything in dependency order
	@for s in $(UP_ORDER); do echo "==> $$s"; $(MAKE) -C $$s up || exit 1; done

down:   ## stop everything in reverse order
	@for s in $(DOWN_ORDER); do echo "==> $$s"; $(MAKE) -C $$s down; done

ps:
	docker ps --filter name=fcps- --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
