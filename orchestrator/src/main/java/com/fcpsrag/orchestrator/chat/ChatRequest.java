package com.fcpsrag.orchestrator.chat;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

/** UI-facing request (camelCase). */
public record ChatRequest(
        String sessionId,
        @NotBlank @Size(max = 4000) String message,
        @Min(0) @Max(12) Integer grade,
        String subject) {}
