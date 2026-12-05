#!/usr/bin/env bash
# AgentRouter quick start — OpenAI-compatible chat completion.
# Usage: AGENTROUTER_API_KEY=sk-... ./quickstart.sh
set -euo pipefail

: "${AGENTROUTER_API_KEY:?set AGENTROUTER_API_KEY first}"

curl -sS https://agentrouter.org/v1/chat/completions \
  -H "Authorization: Bearer ${AGENTROUTER_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-opus-4-6",
    "messages": [{"role": "user", "content": "Say hello in one sentence."}]
  }'