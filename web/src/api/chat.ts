export interface ChatRequest {
  sessionId?: string;
  message: string;
  grade?: number;
  subject?: string;
}

export interface Source {
  title?: string;
  url?: string;
  snippet?: string;
}

export type ChatEvent =
  | { event: "token"; data: { text: string } }
  | { event: "sources"; data: Source[] }
  | { event: "done"; data: Record<string, never> }
  | { event: "error"; data: { message: string } };

function parseFrame(frame: string): ChatEvent | null {
  let event = "message";
  const dataLines: string[] = [];
  for (const line of frame.split("\n")) {
    if (line.startsWith("event:")) event = line.slice(6).trim();
    else if (line.startsWith("data:")) dataLines.push(line.slice(5).trimStart());
  }
  if (dataLines.length === 0) return null;
  try {
    return { event, data: JSON.parse(dataLines.join("\n")) } as ChatEvent;
  } catch {
    return null;
  }
}

/** POST + SSE (EventSource only supports GET, so we parse the stream by hand). */
export async function streamChat(
  req: ChatRequest,
  onEvent: (e: ChatEvent) => void,
  signal?: AbortSignal
): Promise<void> {
  const res = await fetch("/api/chat/stream", {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "text/event-stream" },
    body: JSON.stringify(req),
    signal,
  });
  if (!res.ok || !res.body) throw new Error(`HTTP ${res.status}`);

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buf = "";
  for (;;) {
    const { value, done } = await reader.read();
    if (done) break;
    buf += decoder.decode(value, { stream: true }).replace(/\r\n/g, "\n");
    let idx: number;
    while ((idx = buf.indexOf("\n\n")) !== -1) {
      const parsed = parseFrame(buf.slice(0, idx));
      buf = buf.slice(idx + 2);
      if (parsed) onEvent(parsed);
    }
  }
}
