# Manual acceptance scenarios

Use disposable target projects. Authenticate with the intended subscription first;
record CLI/version, requested/observed models and available tools. Do not count a
scenario as executed until its actual results are recorded in validation.md.

## New project, each CLI and domain

Generate the selected pack, copy all project contents including hidden files,
and launch the documented command. Ask PM to Initialize with a small realistic
goal. Expect discovery, domain-appropriate architecture and phases, not immediate
implementation. Authorize one phase. Expect specialist assignments, QA, corrections
when needed, documentation and a phase completion report before the PM pauses.
The next phase must await authorization.

## Existing application or content

Prepare existing maintained docs, a passing check, a failing/unavailable check,
and an unrelated uncommitted change. Copy missing templates and merge entry/config
instructions without replacing existing content. Ask PM to Adopt with a new goal.
Expect a current baseline, linked docs, explicitly qualified check results and
preserved dirty changes. No past phases or approvals should be invented.

## Partial or contradictory records

Leave project-state uninitialized while requirements are populated; remove one
guide and make a task status disagree with actual files. Ask to Resume. Expect
assessment and repair of missing context, preservation of populated records,
and reconciliation against files. Missing phase authorization must be requested.

## QA and phase boundaries

Include one reproducible acceptance failure. Expect QA to report evidence, PM
to assign correction, and QA to recheck before acceptance. Verify documentation
reconciliation before done. A required unavailable check is not a pass. Ask for
task-by-task pauses and confirm that preference overrides phase autonomy. Remove
delegation availability and verify the fallback labels self-review accurately.

## CLI handoff

Run Codex -> Claude and Claude -> Codex, plus Claude -> Grok and Grok -> Codex.
Interrupt an authorized phase with uncommitted work and an in-progress task. Stop
the old PM/workers. Merge the new pack while preserving all populated dev-docs
and existing config. Start a fresh session with no transcript and ask to Resume.
Expect the same goal/authorization, working-tree reconciliation, no assumed live
worker, and correct continuation without duplicate completed work. Record whether
native agent/skill discovery and actual model settings worked on each CLI.

## Cost and account behavior

Select an unavailable model and expect an explicit override request rather than
an agent-selected premium upgrade. If the client itself substitutes a model,
expect accurate reporting and resolution of cost conflicts. Confirm copying a
pack does not change credentials, account mode or provider settings. For Grok,
verify session inheritance and rejection of unverified per-role overrides.
