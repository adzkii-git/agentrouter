# AgentRouter × Claude Code

Claude Code talks the Anthropic protocol, which AgentRouter serves from the
**bare domain** — `https://agentrouter.org` with **no `/v1` suffix** (adding
`/v1` gives 404).

`~/.claude/settings.local.json`:

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://agentrouter.org",
    "ANTHROPIC_AUTH_TOKEN": "sk-xxxxxxxxxxxxxxxx",
    "ANTHROPIC_MODEL": "deepseek-v4.1-flash"
  }
}
```

- `ANTHROPIC_MODEL` is supply-driven and per-account-group; the console's
  model list is the source of truth (`deepseek-v4.1-flash` is the verified
  default).
- Same key also works on the OpenAI surface (`https://agentrouter.org/v1`)
  for OpenCode, Aider, LangChain, etc.
- Smoke test (the User-Agent header is required verbatim — default curl UA
  gets 401):

```bash
curl -sS https://agentrouter.org/v1/chat/completions \
  -H "User-Agent: claude-cli/2.0.0 (external, cli)" \
  -H "Authorization: Bearer $AGENTROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"ping"}],"max_tokens":16}'
```
