# AgentRouter — One API Key for Every Major AI Model (Claude, GPT, DeepSeek, GLM, Gemini)

[![AgentRouter — One key. Every major AI model.](assets/og-card.png)](https://agentrouter.org/register?aff=U1iX)

<!--
  Social / OG card: assets/og-card.png (1280×640 PNG, rendered from assets/banner.svg).
  GitHub and Google do not render SVG for og:image; the PNG is the canonical social card.
  Keep assets/banner.svg as the editable source of truth.
-->

**AgentRouter** is a unified LLM API gateway and OpenAI-compatible API that gives you one endpoint and one API key for the world's top AI models — Anthropic Claude, OpenAI GPT, DeepSeek, Zhipu GLM, Google Gemini and more. Replace your base URL, keep your existing code, and route every request through a single pay-as-you-go balance. No per-provider signups, no five dashboards, no subscription.

> **Get started → [agentrouter.org/register](https://agentrouter.org/register?aff=U1iX)**
> **Up to $200 in welcome credit** — stacks a daily check-in, referral credit, and a qualifying-GitHub-account bonus. Terms apply.

---

## Table of contents

- [Why AgentRouter](#why-agentrouter)
- [What you get](#what-you-get)
- [Supported models](#supported-models-examples)
- [AgentRouter vs other LLM gateways](#agentrouter-vs-other-llm-gateways)
- [Use cases](#use-cases)
- [Supported clients and tools](#supported-clients-and-tools)
- [Quick start](#quick-start)
- [Available endpoints](#available-endpoints)
- [Pricing and free credits](#pricing-and-free-credits)
- [FAQ](#faq)
- [Keywords](#keywords)
- [License](#license)

---

## Why AgentRouter

- **One endpoint, every model.** Point your existing OpenAI client at `https://agentrouter.org/v1` and swap the model name. That's the whole migration.
- **OpenAI / Anthropic compatible.** Drop-in for the OpenAI SDK, `@ai-sdk/openai-compatible`, and Anthropic `/v1/messages` — no rewrite required.
- **Pay as you go.** No subscription. New accounts get a **$1 welcome bonus**, plus daily check-in and referral credit.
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

## AgentRouter vs other LLM gateways

AgentRouter is a **community-oriented hosted gateway** with an advertised free quota — best when free/pay-as-you-go access matters more than enterprise support. Here's how it compares on the axes buyers actually weigh (verify current pricing before committing — the market moves fast):

| Gateway | Model access | Funding / fees | Best fit |
|---|---|---|---|
| **AgentRouter** | One key, multi-provider (Claude, GPT, DeepSeek, GLM, Gemini) | Pay-as-you-go, welcome + check-in credit | Free-quota experiments, one-key simplicity |
| **OpenRouter** | Hundreds of models, many providers | Pass-through token prices + funding fee (~5.5% card) | Broadest catalog, routing depth |
| **LLM Gateway** | 200+ models, 40+ providers | ~5% on credits, 0% BYOK, AGPLv3 self-host | BYOK / self-host control |
| **Vercel AI Gateway** | Broad, inside Vercel | No token markup; processor fees may apply | Vercel-native apps |
| **Direct provider APIs** | One vendor each | List price | Single-vendor, no proxy |
| **Self-hosted proxy** (LiteLLM etc.) | You wire it (BYOK) | Your infra cost | Full control, you maintain it |

**The AgentRouter pitch:** you get multi-provider breadth and an OpenAI-compatible endpoint without running a proxy or paying a funding markup — just swap the base URL. Source: [RouterPlex LLM gateway comparison](https://routerplex.com/blog/best-llm-gateways) (checked Aug 2026).

---

## Use cases

- **AI coding agents** — route Claude Code, Codex, or OpenCode through one key and one balance.
- **Multi-model apps** — call GPT for one task and Claude for another without managing two SDKs.
- **Cost-sensitive batch jobs** — pick a cheaper model (e.g. DeepSeek Flash) per request.
- **Prototyping** — try several frontier models with a single integration and a small credit balance.

---

## Supported clients and tools

Claude Code · Codex · OpenCode · Cline · Roo Code · Kilo Code · Qwen Code · Gemini CLI · Crush · any OpenAI-compatible SDK (`openai`, `@ai-sdk/openai-compatible`, LangChain, LlamaIndex, …).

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

## Pricing and free credits

- **Pay-as-you-go** — no subscription; you're billed per token against a single balance.
- **New-user credit** — a **$1 welcome bonus** plus daily check-in and referral credit (up to **$200** with a qualifying GitHub account; terms apply).
- **Per-model pricing** varies — see the [console](https://agentrouter.org/console) for current rates.

---

## FAQ

### Is AgentRouter free?
There's no subscription. New accounts get a welcome bonus plus daily check-in and referral credit, and you can stack up to $200 with a qualifying GitHub account. Beyond the credits it's pay-as-you-go.

### Is it really one key for all providers?
Yes — routing is automatic by model name (e.g. `claude*` → Anthropic, `deepseek*` → DeepSeek, `glm*`/`moonshot*` → their providers, everything else → OpenAI format).

### Will it work with my current app?
If it works with the OpenAI API, it works here — just change the base URL to `https://agentrouter.org/v1`.

### Which models can I use?
Claude (Opus 4.6–5), GPT-5.5/5.6, GLM-5.x, DeepSeek V4, Gemini 4, and more. The catalog changes; check the [live model list](https://agentrouter.org/console).

### Does it work with Claude Code?
Yes. Point Claude Code (or Codex, OpenCode, Cline, etc.) at the AgentRouter base URL with your key — see the [docs](https://agentrouter.org/docs).

### AgentRouter vs OpenRouter — which is better?
OpenRouter has the broadest catalog and deepest provider routing but charges a funding fee (~5.5% on card top-ups). AgentRouter is the free-quota, one-key option with no funding markup — better for experiments and cost-sensitive work, narrower for niche models. Compare both before committing.

### Is AgentRouter safe to use?
It's a hosted gateway built on the open-source [new-api](https://github.com/QuantumNous/new-api) project. As with any third-party API gateway, don't send secrets you wouldn't send to a proxy, and review the [official terms](https://agentrouter.org) for data handling.

### How do I get the up-to-$200 credit?
The credit stacks a daily check-in, referral credit, and a qualifying-GitHub-account bonus. Sign up, then confirm current amounts and eligibility in the [console](https://agentrouter.org/console) — terms change.

---

## Keywords

`AgentRouter` · `unified LLM API gateway` · `OpenAI-compatible endpoint` · `OpenRouter alternative` · `one API key for every AI model` · `Claude Code API`

---

<!-- MIRRORS:BEGIN (managed by publish.py --mirrors; do not edit inside) -->
## Mirrors & copy-paste configs

- **GitHub Gist** — https://gist.github.com/adzkii-git/fd0fef30931adf57c5b4c8a6512c1158
- **Dev.to** — https://dev.to/adzkii/free-starter-credits-for-claude-code-opencode-2-minute-agentrouter-setup-5d9i
- **Telegraph** — https://telegra.ph/Free-Starter-Credits-for-Claude-Code--OpenCode-2-Minute-AgentRouter-Setup-12-05
- **Hashnode** — https://agentrouter.hashnode.dev/
- **GitLab snippet** — https://gitlab.com/-/snippets/6099105
- **Repo** — https://github.com/adzkii-git/agentrouter (v10.0.0 examples)
- **Get started** — https://agentrouter.org/register?aff=U1iX
<!-- MIRRORS:END -->

## License

MIT — see [LICENSE](LICENSE).

[Sign up for AgentRouter](https://agentrouter.org/register?aff=U1iX) · *affiliate link.*
