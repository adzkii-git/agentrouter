# AgentRouter × Aider

One-key Aider setup against the AgentRouter OpenAI-compatible endpoint.

```bash
export AGENTROUTER_API_KEY=sk-...
aider --model openai/deepseek-v4.1-flash \
      --openai-api-base https://agentrouter.org/v1 \
      --openai-api-key $AGENTROUTER_API_KEY
```

Or persist in `.env` / `aider.conf.yml`:

```yaml
# aider.conf.yml
model: openai/deepseek-v4.1-flash
openai-api-base: https://agentrouter.org/v1
```

```bash
# .env
AGENTROUTER_API_KEY=sk-...
```

Notes:
- Any model ID the AgentRouter console lists works in place of
  `deepseek-v4.1-flash` (IDs rotate with supply).
- The OpenAI-compatible surface lives at `https://agentrouter.org/v1`
  (the Anthropic-compatible surface is the bare domain — Claude Code only).
