# Contributing to AgentRouter

Thanks for your interest in improving the AgentRouter docs and examples.

## What lives here

This repository is the public documentation and quick-start examples for
[AgentRouter](https://agentrouter.org) — a unified, OpenAI-compatible LLM API
gateway. It is not the gateway's source code (that is the open-source
[new-api](https://github.com/QuantumNous/new-api) project).

## Ground rules

- **No fabricated numbers.** Do not add pricing, latency, benchmark, or credit
  figures that are not confirmed on the [console](https://agentrouter.org/console)
  or in the official terms. Link to the source instead.
- **Keep examples runnable.** Every file in `examples/` must be syntax-valid and
  use the public base URL `https://agentrouter.org/v1`.
- **Affiliate disclosure stays.** The sign-up link is an affiliate link and must
  keep its disclosure.
- **One change per pull request.** Keep diffs small and reviewable.

## Editing the docs

The GitHub Pages landing is `docs/index.html`. If you change visible FAQ text,
update the matching `FAQPage` JSON-LD in the same file so they stay verbatim
(Google penalizes structured-data / visible-content mismatch).

## Reporting issues

Use the issue templates (bug / feature). For security-sensitive reports, do not
open a public issue — contact the maintainer privately.