# KnitAgents 0.1.0-alpha.1 release draft

**Specialized agents. One close-knit team.**

Status: draft; not tagged or published. GitHub destination pending.

## Release description

The first alpha of KnitAgents provides shared role definitions,
agent-local skills, domain configurations and native CLI adapters. Generate a
self-contained pack, copy it into a project, and use the PM to Initialize, Adopt
or Resume with persistent development records.

Included: 18 roles, 19 skills and 12 packs covering Claude Code, Codex and Grok
Build across web/mobile development, digital marketing and content writing.
The Python generator supports selective rebuilds, dry-run/check modes, ownership
tracking and preservation of modified output. MIT licensing and attribution
travel with copied packs. See [CHANGELOG.md](../CHANGELOG.md) for the inventory.

Designer/frontend can also refer to the optional public UI UX Pro Max skill.
Agent-local definitions pin the source, and each pack includes a user-run helper
to list, preview or install dependencies. Optional installation needs Node.js
>=22.20/npx in addition to Python; it does not change normal offline generation.
Actual third-party installation has not been exercised end to end.

## Getting started

Use the tagged source once a release exists. Until then, use an identified source
revision. Python 3.11+ is required; generation needs no third-party packages or
model account. Generate with `python3 scripts/generate_agent_files.py`, read the
selected pack's README, and review its file list before copying. Preserve hidden
folders, existing configuration and populated development records.

## Important alpha limitations

- Live model-driven phases, independent QA behavior and cross-CLI handoffs have
  not been verified. Native format validation is not behavioral certification.
- Grok runtime/discovery remains unverified; its per-role model/effort settings
  inherit the session. Check the [compatibility matrix](compatibility.md).
- Hosted Ubuntu/Windows CI has not run from this local checkout. A configured
  workflow is not a passing matrix. Windows and minimum-Python claims need evidence.
- No credentials, subscriptions, vendor software or model access are included.
- Copying into existing projects is a reviewed merge, not an automatic installer.

## Maintainer release gate

Before tagging or publishing, choose the GitHub destination, complete the
required verification or explicitly scope alpha support, review source/privacy
and provenance findings, enable GitHub private vulnerability and content reporting,
and obtain applicable authorization for the exact external actions. Track this in
the [readiness report](../dev-docs/dev/release-readiness.md).
