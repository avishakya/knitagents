# KnitAgents compatibility and verification matrix

This is an initial alpha scaffold, not an end-to-end certification of the CLIs.
The generator targets each documented native format. Model availability, native
discovery, delegation and actual workflow behavior are separate claims.

Evidence baseline: local Linux, Python 3.14.4, Claude Code 2.1.332 and Codex CLI
0.179.0, checked on 2026-12-23. See [validation](validation.md) for results and
[acceptance scenarios](acceptance.md) for live verification procedures.

| CLI / all four project types | Generation and static checks | Native evidence | Live phase / handoff |
|---|---|---|---|
| Claude Code | Pack generation, portable frontmatter, skill/resource resolution | Strict native validation passed for agent and skill folders | Unverified |
| Codex | Pack generation, TOML parsing, skill/resource resolution | Startup context rendering passed; full delegation not exercised | Unverified |
| Grok Build | Pack generation and portable Markdown/frontmatter checks | Unverified; CLI unavailable locally | Unverified |

The four types are web-dev, mobile-dev, digital-marketing and content-writing.
No row claims that a model has executed the agents or completed a real project.

## Runtime and platform matrix

| Environment | Evidence | Status |
|---|---|---|
| Python 3.14.4, local Linux | Automated suite, generator/check, Unix wrapper including paths with spaces | Passed locally; Windows-specific test skipped |
| Python 3.11, Ubuntu | Configured GitHub Actions matrix | Hosted run pending |
| Python 3.14, Ubuntu | Configured GitHub Actions matrix | Hosted run pending |
| Python 3.11 / 3.14, Windows | Configured matrix and Windows batch execution test | Hosted run pending |
| macOS | POSIX wrapper supplied; no macOS run performed | Unverified |

Python 3.11+ is required by the generator (including standard-library tomllib).
Generation and unit tests do not require model credentials. The CLI must be
installed and authenticated separately for native/live work.

Optional public-skill installation additionally requires Node.js >=22.20 and npx.
The helper uses pinned skills@1.12.2 and source commits. Its process behavior,
path checks, license retention and offline modes are fixture-tested; no real npm
or third-party skill installation has been run. Public Grok skills use universal
`.agents/skills/` discovery, which remains unverified locally. See
[public skills](public-skills.md) for the separate prerequisites and limitations.

## Native files

| CLI | Entry instructions | Agents | Skills |
|---|---|---|---|
| Claude | CLAUDE.md | .claude/agents/*.md | .claude/skills/ |
| Codex | AGENTS.md | .codex/agents/*.toml | .agents/skills/ |
| Grok Build | AGENTS.md | .grok/agents/*.md | .grok/skills/ |

CLI configuration and skill loading can change across versions. The versions
above describe evidence, not a tested minimum-version guarantee. Existing global
or compatibility-scanned instructions can affect results; inspect actual loading.

## Models and accounts

Defaults and override instructions are in [model policies](../model-policies/README.md).
Subscription intent in metadata does not authenticate an account or prevent API
environment variables/provider settings from affecting billing. No current
entitlement, quota, price or spending cap is guaranteed.

Claude and Codex receive requested per-role model/effort settings. Grok inherits
the session model/effort; this adapter rejects non-null per-role overrides because
their emission is not verified. A bundled model catalog establishes client
knowledge, not account access. Check actual models and substitutions before work.

## Updating evidence

For a new result, record date, source revision, platform, Python/CLI versions,
commands or scenario, actual outcome and limitations in validation.md. Preserve
historical evidence rather than upgrading a cell based solely on documentation or
successful generation. Complete the documented handoff scenarios before claiming
live cross-CLI portability.
