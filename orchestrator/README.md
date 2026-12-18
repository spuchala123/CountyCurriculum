# orchestrator

Spring Boot 3 (Java 21). The only backend the UI talks to. Owns auth, families, chat sessions/history, rate limiting, and proxies chat streams to `rag-service`.

## Run
```bash
cp .env.example .env
make up          # docker, port 8080 (needs db up; rag-service for real answers)
make dev         # or: mvn spring-boot:run locally
make test
```
Smoke test:
```bash
curl -N -X POST localhost:8080/api/chat/stream \
  -H 'Content-Type: application/json' \
  -d '{"message":"What is 6th grade math this week?","grade":6,"subject":"math"}'
curl localhost:8080/actuator/health
```

## Depends on
- `db` (required: Flyway runs on startup, creating schema `app`)
- `rag-service` (if it's down, the stream returns an `error` event instead of crashing)

## Learn — read in this order
1. `chat/ChatController.java` – `POST /api/chat/stream`, validation
2. `client/RagClient.java` – WebClient streaming SSE from rag-service, timeout + error fallback
3. `client/RagChatRequest.java` vs `chat/ChatRequest.java` – why there are two DTOs (camelCase UI contract vs snake_case service contract)
4. `config/RagProperties.java` + `application.yml` – typed config
5. `db/migration/V1__init.sql` – the `app` schema
6. `chat/ChatControllerTest.java`

The service contract it consumes: `../rag-service/contracts/openapi.json`.

## Not done yet (marked TODO in code)
Auth, persisting sessions/messages.
