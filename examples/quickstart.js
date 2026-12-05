// AgentRouter quick start — OpenAI-compatible chat completion (Node 18+, no deps).
// Usage: AGENTROUTER_API_KEY=sk-... node quickstart.js
const key = process.env.AGENTROUTER_API_KEY;
if (!key) {
  console.error("set AGENTROUTER_API_KEY first");
  process.exit(1);
}

const res = await fetch("https://agentrouter.org/v1/chat/completions", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${key}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: "gpt-5.5",
    messages: [{ role: "user", content: "Say hello in one sentence." }],
  }),
});

if (!res.ok) {
  console.error("error:", res.status, await res.text());
  process.exit(1);
}

const data = await res.json();
console.log(data.choices[0].message.content);