import { useRef, useState } from "react";
import { streamChat, type Source } from "./api/chat";

interface Msg {
  role: "user" | "assistant";
  text: string;
  sources?: Source[];
}

const SUBJECTS = ["math", "ela", "science", "social studies"];

export default function App() {
  const [messages, setMessages] = useState<Msg[]>([]);
  const [input, setInput] = useState("");
  const [grade, setGrade] = useState(6);
  const [subject, setSubject] = useState("math");
  const [busy, setBusy] = useState(false);
  const abortRef = useRef<AbortController | null>(null);

  async function send() {
    const message = input.trim();
    if (!message || busy) return;
    setInput("");
    setBusy(true);
    setMessages((m) => [...m, { role: "user", text: message }, { role: "assistant", text: "" }]);

    const patchLast = (fn: (m: Msg) => Msg) =>
      setMessages((all) => [...all.slice(0, -1), fn(all[all.length - 1])]);

    abortRef.current = new AbortController();
    try {
      await streamChat(
        { message, grade, subject },
        (e) => {
          if (e.event === "token") patchLast((m) => ({ ...m, text: m.text + e.data.text }));
          else if (e.event === "sources") patchLast((m) => ({ ...m, sources: e.data }));
          else if (e.event === "error") patchLast((m) => ({ ...m, text: m.text + `\n[error: ${e.data.message}]` }));
        },
        abortRef.current.signal
      );
    } catch (err) {
      patchLast((m) => ({ ...m, text: m.text + `\n[request failed: ${String(err)}]` }));
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="app">
      <h1>FCPS Curriculum Assistant</h1>
      <div className="filters">
        <label>
          Grade{" "}
          <select value={grade} onChange={(e) => setGrade(Number(e.target.value))}>
            {Array.from({ length: 13 }, (_, g) => (
              <option key={g} value={g}>{g === 0 ? "K" : g}</option>
            ))}
          </select>
        </label>
        <label>
          Subject{" "}
          <select value={subject} onChange={(e) => setSubject(e.target.value)}>
            {SUBJECTS.map((s) => <option key={s}>{s}</option>)}
          </select>
        </label>
      </div>

      <div className="thread">
        {messages.map((m, i) => (
          <div key={i} className={`msg ${m.role}`}>
            <div>{m.text}</div>
            {m.sources && m.sources.length > 0 && (
              <ul className="sources">
                {m.sources.map((s, j) => (
                  <li key={j}><a href={s.url} target="_blank" rel="noreferrer">{s.title ?? s.url}</a></li>
                ))}
              </ul>
            )}
          </div>
        ))}
      </div>

      <div className="composer">
        <input
          value={input}
          placeholder="What is my kid learning this week?"
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && send()}
        />
        <button onClick={send} disabled={busy}>{busy ? "…" : "Send"}</button>
      </div>
    </main>
  );
}
