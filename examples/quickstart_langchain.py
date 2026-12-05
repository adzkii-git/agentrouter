"""AgentRouter quick start — LangChain (OpenAI-compatible endpoint).

Usage:
    pip install langchain-openai
    AGENTROUTER_API_KEY=sk-... python quickstart_langchain.py
"""
import os

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-5.5",
    api_key=os.environ["AGENTROUTER_API_KEY"],
    base_url="https://agentrouter.org/v1",
)

resp = llm.invoke("Say hello in one sentence.")
print(resp.content)