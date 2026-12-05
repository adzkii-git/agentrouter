# AgentRouter examples

Runnable quick starts against the OpenAI-compatible endpoint `https://agentrouter.org/v1`.
Set your key first: `export AGENTROUTER_API_KEY=sk-...`

| File | Client | Run |
|---|---|---|
| `quickstart.sh` | curl | `./quickstart.sh` |
| `quickstart.js` | Node 18+ (native fetch, no deps) | `node quickstart.js` |
| `quickstart.py` | OpenAI Python SDK | `pip install openai && python quickstart.py` |
| `quickstart_langchain.py` | LangChain | `pip install langchain-openai && python quickstart_langchain.py` |
| `opencode.json` | OpenCode config | merge into your `opencode.json`, set `AGENTROUTER_API_KEY` |

All examples use a placeholder model name — swap for any model in the
[live model list](https://agentrouter.org/console).