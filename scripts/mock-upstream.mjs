// Fake OpenAI-compatible upstream for gateway smoke tests. It is NOT a model.
// Model "coder-broken" always returns 503 (to exercise fallback). Any other model asks for one
// file-write tool call, then answers with text once it sees the tool result.
import http from "node:http";
const PORT = Number(process.env.MOCK_PORT || 39001);
const log = [];
http.createServer((req, res) => {
  const json = (code, body) => { res.writeHead(code, { "content-type": "application/json" }); res.end(JSON.stringify(body)); };
  if (req.url === "/log") return json(200, log);
  if (req.url.endsWith("/models")) return json(200, { object: "list", data: ["coder-broken", "coder-ok"].map((id) => ({ id, object: "model" })) });
  let raw = "";
  req.on("data", (c) => (raw += c));
  req.on("end", () => {
    let body; try { body = JSON.parse(raw || "{}"); } catch { return json(400, { error: { message: "bad json" } }); }
    const tools = (body.tools || []).map((t) => t.function?.name);
    log.push({ model: body.model, tools: tools.length, stream: !!body.stream });
    if (body.model === "coder-broken") return json(503, { error: { message: "mock outage" } });
    const last = body.messages?.at(-1);
    let message = { role: "assistant", content: "MOCK-OK" };
    const write = (body.tools || []).find((t) => t.function?.name === "write");
    if (write && last?.role !== "tool") {
      const keys = Object.keys(write.function.parameters?.properties || {});
      const args = { [keys.find((k) => /path/i.test(k)) || "path"]: "mock-edit.txt", content: "edited through the gateway\n" };
      message = { role: "assistant", content: null, tool_calls: [{ id: "call_1", type: "function", function: { name: "write", arguments: JSON.stringify(args) } }] };
    }
    const finish = message.tool_calls ? "tool_calls" : "stop";
    const base = { id: "mock", created: Math.floor(Date.now() / 1000), model: body.model };
    const usage = { prompt_tokens: 1, completion_tokens: 1, total_tokens: 2 };
    if (!body.stream) return json(200, { ...base, object: "chat.completion", choices: [{ index: 0, message, finish_reason: finish }], usage });
    res.writeHead(200, { "content-type": "text/event-stream" });
    const send = (delta, finish_reason = null) => res.write(`data: ${JSON.stringify({ ...base, object: "chat.completion.chunk", choices: [{ index: 0, delta, finish_reason }] })}\n\n`);
    send(message.tool_calls ? { role: "assistant", tool_calls: message.tool_calls.map((t, index) => ({ index, ...t })) } : message);
    send({}, finish);
    res.end("data: [DONE]\n\n");
  });
}).listen(PORT, "127.0.0.1", () => console.log(`mock upstream on 127.0.0.1:${PORT}`));
