# AgentRouter examples

Runnable quick starts against both AgentRouter surfaces.

- **OpenAI-compatible:** `https://agentrouter.org/v1` (OpenCode, Aider, LangChain, any OpenAI SDK)
- **Anthropic-compatible:** `https://agentrouter.org` — bare domain, **no `/v1`** (Claude Code, Anthropic SDK)

Set your key first: `export AGENTROUTER_API_KEY=sk-...`

| File | Client | Run |
|---|---|---|
| `quickstart.sh` | curl | `./quickstart.sh` |
| `quickstart.js` | Node 18+ (native fetch, no deps) | `node quickstart.js` |
| `quickstart.py` | OpenAI Python SDK | `pip install openai && python quickstart.py` |
| `quickstart_langchain.py` | LangChain | `pip install langchain-openai && python quickstart_langchain.py` |
| `quickstart_anthropic.py` | Anthropic Python SDK | `pip install anthropic && python quickstart_anthropic.py` |
| `claude-code/` | Claude Code | copy `settings.local.json`, see its README |
| `aider/` | Aider | one-key setup, see its README |
| `opencode.json` | OpenCode | merge into your `opencode.json`, set `AGENTROUTER_API_KEY` |

All example model IDs are placeholders — use any model the AgentRouter console
lists for your account group (IDs rotate with supply).
