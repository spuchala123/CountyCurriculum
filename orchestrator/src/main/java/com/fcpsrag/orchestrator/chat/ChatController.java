package com.fcpsrag.orchestrator.chat;

import com.fcpsrag.orchestrator.client.RagChatRequest;
import com.fcpsrag.orchestrator.client.RagClient;
import jakarta.validation.Valid;
import org.springframework.http.MediaType;
import org.springframework.http.codec.ServerSentEvent;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import reactor.core.publisher.Flux;

@RestController
@RequestMapping("/api/chat")
public class ChatController {

    private final RagClient ragClient;

    public ChatController(RagClient ragClient) {
        this.ragClient = ragClient;
    }

    @PostMapping(path = "/stream", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> stream(@Valid @RequestBody ChatRequest request) {
        // TODO(phase4): resolve family from auth, persist session/messages, then proxy.
        return ragClient.streamChat(new RagChatRequest(
                request.sessionId(), request.message(), request.grade(), request.subject()));
    }
}
