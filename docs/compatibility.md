# KnitAgents compatibility and verification matrix

Checked 2026-12-29 on Linux with Python 3.14.4, Claude Code 2.1.358 (GLM API),
OpenCode v2.6.7 (GLM API), and Codex CLI 0.179.0 (prior 2026-12-23 run). See
[validation](validation.md) and [acceptance exercises](acceptance.md).

- **Generated** means offline rendering and static checks passed.
- **Native validated** requires the named tooling to identify the resources
  being tested. A successful command with no inventory is insufficient.
- **Runtime tested** requires an observed phase with specialist delivery, QA
  failure, correction, recheck, documentation and closure.
- **Handoff tested** requires an interrupted phase resumed in a different CLI.
- **Experimental** applies to behavior without the required evidence.

| CLI | All five domains | Native evidence | Runtime | Cross-CLI handoff |
|---|---|---|---|---|
| Claude Code | Generated | Plugin inventory validated for all domains. GLM-5.4/GLM-5.3-flash startup and subagent routing verified on `web-dev` and `desktop-dev` | Runtime tested on `web-dev` and `desktop-dev` (GLM API, `glm-5.4` / `glm-5.3-flash`). Other domains and Anthropic-hosted models experimental | Experimental |
| Codex | Generated | Native validated for startup entry and skill paths | Runtime tested on web-dev. Adopt with self-review exercised on content-writing. Other workflows experimental | Experimental |
| Grok Build | Generated | Experimental, executable unavailable | Experimental | Experimental |
| Antigravity CLI | Generated | Experimental (`agy agents` returned empty output in disposable project on CLI 1.6.4) | Experimental | Experimental |
| OpenCode | Generated | Native validated on v2.6.7 (`opencode debug agents` verified all 5 domains + modes; native `skill` and `subagent` tools verified) | Runtime tested on `web-dev` including interrupted-session Resume (`zai-coding-plan/glm-5.4`). Other domains and providers experimental | Experimental |

The domains are web-dev, mobile-dev, desktop-dev, digital-marketing and content-writing.
`desktop-dev` (added 2026-12-28) is generated for all four CLIs, native-verified
on Claude Code and Codex, and runtime-tested on Claude Code (GLM API).
Native checks cover the specific resources named above. They leave account
entitlement, model substitutions and unexercised workflows unverified.

## Runtime and platform matrix

| Environment | Result |
|---|---|
| Python 3.14.4 on local Linux | Current offline checks passed, Windows batch test skipped |
| Python 3.11 and 3.14 on Ubuntu and Windows | [Four jobs passed at 34196dc](https://github.com/avishakya/knitagents/actions/runs/51308167054). Rerun on the release candidate |
| macOS | Unverified |

Generation and unit tests require Python 3.11+ and use its standard library.
The optional public-skill installer passed disposable installation checks on
Linux with Node.js 22.22.1, npx and skills@1.12.2 for all three CLI targets.
Native use of the downloaded skill remains unverified. See
[public skills](public-skills.md) for recovery and installation instructions.

## Native files

| CLI | Entry instructions | Agents | Skills |
|---|---|---|---|
| Claude | CLAUDE.md | .claude/agents/*.md | .claude/skills/ |
| Codex | AGENTS.md | .codex/agents/*.toml | .agents/skills/ |
| Grok Build | AGENTS.md | .grok/agents/*.md | .grok/skills/ |
| Antigravity CLI | AGENTS.md | .agents/agents/*.md | .agents/skills/ |
| OpenCode | AGENTS.md | .opencode/agents/*.md | .opencode/skills/ |

CLI configuration and skill loading can change across versions. The versions
above describe evidence, not a tested minimum-version guarantee. Existing global
or compatibility-scanned instructions can affect results; inspect actual loading.

## Models and accounts

Defaults and override instructions are in [model policies](../model-policies/README.md).
Subscription intent in metadata does not authenticate an account or prevent API
environment variables/provider settings from affecting billing. No current
entitlement, quota, price or spending cap is guaranteed.

Claude and Codex receive requested per-role model/effort settings. Antigravity
receives portable per-role model tiers (`pro`, `inherit`, `flash`) in frontmatter
while rejecting non-null per-role effort overrides (effort is session-level via
`agy --effort`). OpenCode defaults to `null` (session inheritance) because it is
provider-agnostic, and supports `provider/model` (plus optional `#effort`
variant) overrides in `model-policies/local.json` while rejecting `effort`
without `model`. Grok inherits the session model/effort; this adapter rejects
non-null per-role overrides because their emission is not verified. A bundled model catalog establishes client
knowledge, not account access. Check actual models and substitutions before work.

## Updating evidence

For a new result, record date, source revision, platform, Python/CLI versions,
commands or scenario, actual outcome and limitations in validation.md. Preserve
historical evidence rather than upgrading a cell based solely on documentation or
successful generation. Complete the documented handoff scenarios before claiming
live cross-CLI portability.
