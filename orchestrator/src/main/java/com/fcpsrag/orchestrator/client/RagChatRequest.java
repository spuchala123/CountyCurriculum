package com.fcpsrag.orchestrator.client;

import com.fasterxml.jackson.annotation.JsonProperty;

/** rag-service-facing request (snake_case, matches contracts/rag-service.openapi.json). */
public record RagChatRequest(
        @JsonProperty("session_id") String sessionId,
        String message,
        Integer grade,
        String subject) {}
