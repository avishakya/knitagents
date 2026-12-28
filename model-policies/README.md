# Model and account policy

`default.json` is the maintained shared policy. Copy `local.example.json` to
`local.json` for ignored personal overrides, then regenerate. Dictionaries merge
recursively; category settings are applied before agent-specific model/effort
overrides. Allowed effort preferences are low, medium and high; null omits the
setting. A null Claude model renders `inherit`. Never store credentials here.

| Category | Typical roles | Claude | Codex | Antigravity | Effort (Claude/Codex) |
|---|---|---|---|---|---|
| coordination | PM | sonnet | gpt-6.2-sol | pro | medium |
| architecture | architect | sonnet | gpt-6.2-sol | pro | high |
| execution | design/development/strategy/release-manager | sonnet | gpt-6.2-sol | inherit | medium |
| verification | QA/editor/fact checker | sonnet | gpt-6.2-sol | pro | medium |
| routine | researcher/documenter/writer/copywriter | haiku | gpt-6.1-terra | flash | low |

Antigravity uses portable model tiers (`pro`, `inherit`, `flash`) in custom agent
frontmatter and `null` effort, because reasoning effort is a session-level CLI
setting (`agy --effort ...`). Non-null per-role effort overrides for Antigravity
are rejected by the generator.

OpenCode is provider-agnostic and uses `null` model/effort by default so roles
inherit the active OpenCode session model. In `model-policies/local.json`, set
`model` to a `provider/model` ID from `opencode models` (and optional `effort`
`low`/`medium`/`high`, rendered as `provider/model#effort`). Setting `effort`
without `model` is rejected by the generator.

Grok uses null model/effort for all categories, inheriting the session. Its
per-role renderer is not verified; non-null overrides fail clearly. Change its
session through the installed model picker or `grok --model <available-model>`.
Consult the Grok setup guide for user-level reasoning configuration. This
limitation is visible in generated capability metadata.

These defaults prioritize moderate models and bounded context. They are not a
benchmark or a guarantee of lowest total cost. Routine researcher work means
collection/discovery; complex synthesis may need an explicit model override.
QA and architecture retain more capable defaults to avoid cheap but unreliable
acceptance decisions. No automatic premium escalation is implemented.

`account_mode` accepts subscription (default) or api and records intent only.
Authentication, active credentials, provider and billing remain the CLI's
responsibility. Existing environment variables can select API usage despite
subscription intent. Confirm the active account before executing a phase.

Model names, alias resolutions, effort support and availability can change by
version/provider/account. Check each selected model in the CLI before use. A
bundled model catalog verifies client knowledge, not entitlement or price. The
generator validates policy shape and supported adapter fields, not live accounts.
If a selected model is unavailable or its effort is unsupported, explicitly
adjust this policy instead of assuming a silent fallback. Native clients may
still substitute models; record observed configuration and resolve cost conflicts.

Sources checked 2026-12-23:

- [Claude model configuration](https://code.claude.com/docs/en/model-config)
- [Claude subagent configuration](https://code.claude.com/docs/en/sub-agents)
- [Codex model guidance](https://learn.chatgpt.com/docs/models)
- [Codex agent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- [Grok settings](https://docs.grok.com/build/settings/reference)
- [Antigravity models](https://antigravity.google/docs/models)
- [Antigravity subagents](https://antigravity.google/docs/subagents)
- [OpenCode agents](https://opencode.ai/docs/agents/)
- [OpenCode configuration](https://opencode.ai/docs/config/)
