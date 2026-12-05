"""AgentRouter quick start — OpenAI-compatible chat completion.

Usage:
    pip install openai
    AGENTROUTER_API_KEY=sk-... python quickstart.py
"""
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AGENTROUTER_API_KEY"],
    base_url="https://agentrouter.org/v1",
)

resp = client.chat.completions.create(
    model="gpt-5.5",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(resp.choices[0].message.content)