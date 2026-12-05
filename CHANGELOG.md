# Changelog

All notable changes to the AgentRouter docs, examples, and GitHub Pages site are
documented here. Format follows [Keep a Changelog](https://keepachangelog.com/),
and the project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

- Repo social preview image (pending token with Administration: write, or manual set).

## [10.0.0] - 2026-12-05

### Added
- `examples/quickstart_anthropic.py` — Anthropic-surface quick start (bare
  domain, NO `/v1`; the #1 setup gotcha).
- `examples/claude-code/` — Claude Code `settings.local.json` template +
  setup guide (no-`/v1` rule, model rotation, UA-gated smoke test).
- `examples/aider/` — one-key Aider setup (CLI flags + `aider.conf.yml`).
- Profile identity: display name, bio, and blog link on the GitHub profile.

### Changed
- `examples/opencode.json` — richer verified config (named models,
  `{env:AGENTROUTER_API_KEY}` key injection, `glm-5.3-flash`).
- `examples/README.md` — index now covers both API surfaces and every
  example file.
- README keywords section trimmed to high-intent phrases (anti-stuffing;
  keyword-farm footprints read as SEO manipulation to mods and reviewers).


## [8.2.0] - 2026-12-05

### Added
- Second Google Search Console verification tag (URL-Prefix properties).

## [8.1.0] - 2026-12-05

### Added
- Google Search Console verification tag (`google-site-verification`).

## [8.0.0] - 2026-12-05

### Added
- Quick-start examples: `examples/quickstart.js` (Node 18+, no deps) and
  `examples/quickstart_langchain.py` (LangChain).
- `CONTRIBUTING.md` and GitHub issue templates (bug / feature).
- `robots.txt` and `sitemap.xml` on both Pages sites (root robots lists both sitemaps).
- Reciprocal descriptive backlink between the root and project Pages sites.

## [7.0.0] - 2026-12-05

### Added
- `FAQPage` + `SoftwareApplication` + `WebSite` JSON-LD on the Pages landing,
  mirroring the visible FAQ verbatim.
- Visible FAQ block on the landing.

## [6.0.0] - 2026-12-05

### Added
- 1280x640 PNG Open Graph social card (`assets/og-card.png`); SVG kept as source.
- Full Open Graph + Twitter `summary_large_image` meta on the Pages landing.
- Root Pages landing at `adzkii-git.github.io` (previously 404).

## [5.0.0] - 2026-12-05

### Added
- SVG banner, GitHub Pages landing, expanded FAQ, cross-links, and topics refresh.

[Unreleased]: https://github.com/adzkii-git/agentrouter/compare/v8.2.0...HEAD
[8.2.0]: https://github.com/adzkii-git/agentrouter/releases/tag/v8.2.0
[8.1.0]: https://github.com/adzkii-git/agentrouter/releases/tag/v8.1.0
[8.0.0]: https://github.com/adzkii-git/agentrouter/releases/tag/v8.0.0
[7.0.0]: https://github.com/adzkii-git/agentrouter/releases/tag/v7.0.0
[6.0.0]: https://github.com/adzkii-git/agentrouter/releases/tag/v6.0.0
[5.0.0]: https://github.com/adzkii-git/agentrouter/releases/tag/v5.0.0