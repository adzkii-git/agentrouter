"""AgentRouter quick start — Anthropic-compatible endpoint.

Claude Code / any Anthropic SDK: base URL is the bare domain (NO /v1).
Usage:
    pip install anthropic
    AGENTROUTER_API_KEY=sk-... python quickstart_anthropic.py
"""
import os

import anthropic

client = anthropic.Anthropic(
    auth_token=os.environ["AGENTROUTER_API_KEY"],
    base_url="https://agentrouter.org",
)

resp = client.messages.create(
    model="deepseek-v4.1-flash",
    max_tokens=64,
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(resp.content[0].text)
