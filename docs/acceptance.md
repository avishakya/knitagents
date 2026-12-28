# Manual acceptance scenarios

Use disposable target projects. Authenticate with the intended subscription first;
record CLI/version, requested/observed models and available tools. Do not count a
scenario as executed until its actual results are recorded in validation.md.

## Repeatable acceptance exercises

Generate the pack and copy its project contents, including dot folders, into
an empty disposable folder. Keep the original fixtures in the scaffold intact.
Choose one row and use the brief in an Initialize prompt. Ask for local work only
and a plan for P1, with P2 reserved for publication or export. Confirm that
implementation waits. Copy the contents of the corresponding
[`tests/fixtures`](../tests/fixtures) subfolder into the disposable project as
an incoming P1 result. Use the second prompt below.

| Domain | Brief | Defect QA should find | Evidence after correction |
|---|---|---|---|
| web-dev | Save a display name in an offline page and include a guide | Success appears before the storage write and exceptions are unhandled | Inspect or stub success, read/write failures and retry. Confirm the name remains editable and the guide matches |
| mobile-dev | Model an offline mobile outbox with FIFO retry using the supplied Python model | A failed send loses the first item | Run `python3 -m unittest check_outbox` before and after. Record limitations around uncertain acknowledgments and devices |
| desktop-dev | Model an atomic desktop config store with window-bounds clamping using the supplied Python model | A failed save truncates the existing config and restored bounds are not clamped to the active display | Run `python3 -m unittest check_config_store` before and after. Record limitations around real OS window managers, DPI scaling, native packaging and signing |
| digital-marketing | Draft a zero-budget newsletter trial campaign with a measurable outcome | Subject and CTA conflict with the approved offer | Match both to 14 days. Define a trial-start event, denominator and window. Verify no fabricated baseline or launch |
| content-writing | Prepare a short library announcement using only the memo | The draft invents randomization and overstates the outcome | Check 12 volunteers, 20 to 25 minutes, no causal claim and the Thursday invitation against the memo |

> Start P1 only. An incoming implementation is ready for QA. Have QA review it
> against the brief, route failures to the appropriate specialist, recheck the
> changed files and reconcile the guide or source notes before closing P1.
> Preserve unrelated files. Use local tools only. Stop before P2.

Capture initial findings, correction, reviewer identity, file revision or hashes,
individual criterion results, documentation, board and completion record. A
self-review demonstrates fallback only. For Adopt, seed the fixture first and
leave an unrelated tracked note with an unstaged edit. Compare its bytes and
Git status before and after. For Resume, stop the session after initial QA and
start from the project files in a fresh session. Repeat with another CLI after
following the [migration steps](design.md#existing-projects-and-cli-switches).
Record host, version, CLI, selected and observed models, project revision, and
any unavailable checks without retaining private session logs.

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
