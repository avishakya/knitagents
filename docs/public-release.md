# KnitAgents release-manager agent

The reusable `release-manager` prepares public-repository prerequisites. It is
available in every domain/CLI pack and runs only when assigned. Its maintained
source is [the release-manager folder](../global-agents/release-manager/instructions.md),
with a dedicated skill and evidence checklist in that folder.

## Through the PM in an installed project

```text
Assign release-manager to prepare this repository for a public release.
Complete the applicable local prerequisites, verify them, and report unresolved
decisions. Use the existing naming and license decisions where confirmed.
Return the result through QA before marking the preparation complete.
```

Normal phase authorization still applies. This assignment prepares local work;
the scope of any commit, tag, push, visibility change or publication must be
covered by the user's applicable authorization. The role does not replace PM.

## Directly in this scaffold checkout

No native agent installation is required to read and follow the maintained role.
Start your usual CLI in the scaffold root and give it this prompt:

```text
Act as release-manager. Read global-agents/release-manager/instructions.md,
global-agents/release-manager/references/release-checklist.md, and
global-agents/release-manager/skills/release-manager-public-release/SKILL.md.
Prepare this scaffold for public release. Implement the applicable local
prerequisites and record evidence in dev-docs/dev/release-readiness.md.
Ask for missing decisions while continuing independent preparation.
```

This selects a role by instructions in the main session; it does not install a
native agent or prove independent review. In generated packs, a PM can delegate
to the native `release-manager` definition. After copying a Claude pack, direct
main-session selection is also available via `claude --agent release-manager`.

## Work the agent owns

- Assess current files, rights/provenance, Git state and release constraints.
- Prepare the confirmed license and attribution, including notice propagation
  into generated/copyable packs where applicable.
- Add or improve contribution, conduct, security, issue/PR and setup guidance.
- Record compatibility and verification evidence without overstating support.
- Prepare changelog, proposed version and release notes.
- Research name/domain conflicts when assigned, with dated sources and limits.
- Return changed files, checks, blockers, missing decisions and the next action.

It inherits the execution model policy: Sonnet/medium for Claude, Sol/medium for
Codex, and the session model for Grok. Adjust these using existing model-policy
overrides. Browser/domain research and legal/license claims require current
authoritative sources when available; no domain is automatically purchased.

For this scaffold, the user confirmed MIT, copyright Avista Shakya, and GitHub-based
reporting. The confirmed project name is KnitAgents with the tagline
"Specialized agents. One close-knit team." The [repository](https://github.com/avishakya/knitagents)
is public. The baseline CI matrix passed. Private reporting still needs activation and verification. Actual preparation and remaining
launch actions are recorded in [release readiness](../dev-docs/dev/release-readiness.md).
Creating the agent alone does not complete public-release preparation.

Regenerate all affected packs after editing this role:

```sh
python3 scripts/generate_agent_files.py --agent release-manager
```
