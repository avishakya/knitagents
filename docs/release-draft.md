# KnitAgents 0.1.0-alpha.1 release draft

**Specialized agents. One close-knit team.**

Draft for [avishakya/knitagents](https://github.com/avishakya/knitagents).
The repository is public. The alpha remains untagged.

## Release description

The first alpha of KnitAgents provides shared role definitions,
agent-local skills, domain configurations and native CLI adapters. Generate a
self-contained pack, copy it into a project, and use the PM to Initialize, Adopt
or Resume with persistent development records.

Included: 19 roles, 20 skills and 25 packs covering Claude Code, Codex, Grok
Build, Antigravity CLI and OpenCode across web/mobile/desktop development,
digital marketing and content writing.
The Python generator supports selective rebuilds, dry-run/check modes, ownership
tracking and preservation of modified output. MIT licensing and attribution
travel with copied packs. See [CHANGELOG.md](../CHANGELOG.md) for the inventory.

Designer/frontend can also refer to the optional public UI UX Pro Max skill.
Agent-local definitions pin the source, and each pack includes a user-run helper
to list, preview or install dependencies. Optional installation needs Node.js
>=22.20/npx in addition to Python; it does not change normal offline generation.
Disposable installs passed for all three targets on Linux. Runtime use of
the public skill remains experimental.

## Getting started

Use the tagged source once a release exists. Until then, use an identified source
revision. Python 3.11+ is required; generation needs no third-party packages or
model account. Generate with `python3 scripts/generate_agent_files.py`, read the
selected pack's README, and review its file list before copying. Preserve hidden
folders, existing configuration and populated development records.

## Existing installations

Run `python3 scripts/compare_project.py --cli codex --project-type web-dev --target PATH`
with your CLI and domain before manually merging changes. Migrate the legacy
metadata to `.agent-team/clis/<cli>/`, preserve local records and review obsolete
files. Follow the [upgrade guide](design.md#existing-projects-and-cli-switches).

## Alpha limitations

Codex completed one local web phase with specialist QA, correction, recheck
and documentation. Claude passed plugin inventory checks for all five domains.
Review the [compatibility matrix](compatibility.md) for the scope of each native
and workflow check. Live cross-CLI handoffs and Grok runtime remain experimental.
Each CLI needs its own installation and account access.

## Maintainer release gate

Before tagging, verify the release candidate on Ubuntu and Windows, review
distribution notices, enable private vulnerability reporting and verify community
reporting and hosted forms. Record the evidence in the
[readiness report](../dev-docs/dev/release-readiness.md). Tagging and publishing
require authorization for those actions.
