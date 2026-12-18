package com.fcpsrag.orchestrator.client;

import com.fcpsrag.orchestrator.config.RagProperties;
import java.time.Duration;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.MediaType;
import org.springframework.http.codec.ServerSentEvent;
import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClient;
import reactor.core.publisher.Flux;

@Component
public class RagClient {

    private static final ParameterizedTypeReference<ServerSentEvent<String>> SSE =
            new ParameterizedTypeReference<>() {};

    private final WebClient client;

    public RagClient(WebClient.Builder builder, RagProperties props) {
        this.client = builder
                .baseUrl(props.baseUrl())
                .defaultHeader("X-Service-Token", props.serviceToken())
                .build();
    }

    public Flux<ServerSentEvent<String>> streamChat(RagChatRequest request) {
        return client.post()
                .uri("/v1/chat/stream")
                .contentType(MediaType.APPLICATION_JSON)
                .accept(MediaType.TEXT_EVENT_STREAM)
                .bodyValue(request)
                .retrieve()
                .bodyToFlux(SSE)
                .timeout(Duration.ofSeconds(120))
                .onErrorResume(e -> Flux.just(ServerSentEvent.<String>builder()
                        .event("error")
                        .data("{\"message\":\"upstream unavailable\"}")
                        .build()));
    }
}
