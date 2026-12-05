# AgentRouter — One API Key for Every Major AI Model

**AgentRouter** is a unified LLM API gateway that gives you a single OpenAI-compatible endpoint for the world's top models — OpenAI GPT, Anthropic Claude, DeepSeek, Zhipu GLM, Google Gemini and more. One base URL, one key, one balance. No per-provider signups, no juggling five dashboards.

> **Get started → [agentrouter.org/register](https://agentrouter.org/register?aff=U1iX)**
> **Up to $200 in welcome credit** — stacks a daily check-in, referral credit, and a qualifying-GitHub-account bonus. Terms apply.


---

## Why AgentRouter

- **One endpoint, every model.** Point your existing OpenAI client at `https://agentrouter.org/v1` and swap the model name. That's the whole migration.
- **OpenAI / Anthropic compatible.** Drop-in for the OpenAI SDK, `@ai-sdk/openai-compatible`, Anthropic `/v1/messages`, and more.
- **Pay as you go.** No subscription. New accounts get a **$1 welcome bonus**, and there's a daily check-in credit plus referral credit.
- **Works with the tools you already use.** Claude Code, Codex, OpenCode, Cline, Roo Code, Kilo Code, Qwen Code, Gemini CLI, and any OpenAI-compatible client.
- **Built on open source.** AgentRouter runs on the open-source [new-api](https://github.com/QuantumNous/new-api) project (a fork of [One API](https://github.com/songquanpeng/one-api)) — a transparent, community-driven gateway.

---

## What you get

| Perk | Detail |
|---|---|
| **Welcome credit** | Up to **$200** with a qualifying GitHub account |
| **Daily check-in** | **$25/day** credit |
| **Referral credit** | **$50** per referral |
| **Stacking** | All three stack |

*Amounts and eligibility per AgentRouter's current terms — confirm in the [console](https://agentrouter.org/console).*

---

## Supported models (examples)

| Model | Provider | Context | Good for |
|---|---|---|---|
| Claude Opus 5 / 4.8 | Anthropic | 1M | Agents, long-horizon coding, complex reasoning |
| GPT-5.6 Sol | OpenAI | ~1.1M | Frontier reasoning, coding, agentic workflows |
| GLM-5.3 | Zhipu | 1M | Long-horizon coding, project delivery |
| DeepSeek V4 Flash | DeepSeek | 1M | Fast, cheap reasoning and code |
| Gemini 4 (carbon / neon) | Google | — | Multimodal, long context |

*Model catalog and capacity change; check the [live model list](https://agentrouter.org/console) in the console.*

---

## Quick start

### 1. Get a key
Sign up and grab your key from the [console](https://agentrouter.org/console).

### 2. Call it like OpenAI

```bash
curl https://agentrouter.org/v1/chat/completions \
  -H "Authorization: Bearer $AGENTROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-opus-4-6",
    "messages": [{"role": "user", "content": "Say hello in one sentence."}]
  }'
```

### 3. Or use the OpenAI SDK

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_AGENTROUTER_KEY",
    base_url="https://agentrouter.org/v1",
)

resp = client.chat.completions.create(
    model="gpt-5.5",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

### 4. Use it in OpenCode (`opencode.json`)

```json
{
  "provider": {
    "agentrouter": {
      "npm": "@ai-sdk/openai-compatible",
      "options": { "baseURL": "https://agentrouter.org/v1" },
      "models": { "claude-opus-4-6": {}, "gpt-5.5": {}, "glm-5.2": {} }
    }
  }
}
```

Set `AGENTROUTER_API_KEY` in your environment and start coding.

---

## Available endpoints

AgentRouter speaks the OpenAI and Anthropic wire formats:

```
/v1/chat/completions     /v1/responses
/v1/messages             /v1beta/models
/v1/embeddings           /v1/rerank
/v1/images/generations   /v1/images/edits   /v1/images/variations
/v1/audio/speech         /v1/audio/transcriptions   /v1/audio/translations
```

---

## FAQ

**Is it really one key for all providers?** Yes — routing is automatic by model name (e.g. `claude*` → Anthropic, `deepseek*` → DeepSeek, `glm*`/`moonshot*` → their providers, everything else → OpenAI format).

**Do I need a subscription?** No. It's pay-as-you-go with a welcome bonus and daily check-in credit.

**Will it work with my current app?** If it works with the OpenAI API, it works here — just change the base URL.

---

## Keywords

`AgentRouter` · `AgentRouter API` · `unified LLM API` · `OpenAI compatible API` · `one API key for all AI models` · `LLM gateway` · `Claude Code API` · `GPT-5.6 API` · `Claude Opus 5 API` · `GLM-5.3` · `DeepSeek V4 API` · `free AI API credits` · `agentrouter.org`

---

## License

MIT — see [LICENSE](LICENSE).

[Sign up for AgentRouter](https://agentrouter.org/register?aff=U1iX) · *affiliate link, may earn credit.*
