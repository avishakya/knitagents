# KnitAgents shared operating workflow

## Startup and authorization

Read `dev-docs/README.md`, `dev-docs/dev/project-state.md`, the task board,
and the active phase plan first. Then inspect the working tree and relevant
project files. For Git repositories inspect status and relevant diffs; for
non-Git projects inspect the files directly. Do not discard changes.

New project without records: Initialize. Existing application or content without
records: Adopt. Partial records: assess and repair. Populated records: Resume.
Ignore empty template headings as evidence. Ask a focused question if the project
classification changes what work would be authorized.

Planning and adoption do not authorize implementation. Record phase authorization
with the phase ID, scope, and the user's instruction/date. Use an explicit
date or verify against the project clock. Record an unknown date if unavailable. Resume continues only
an already authorized incomplete phase; if that evidence is missing, ask first.
The user's explicit pause instructions override the phase-autonomy default.

## Initialize

The researcher discusses goals, audience, requirements, constraints, budget, and
success measures. The architect chooses a stack or operational architecture from
those constraints and records alternatives and rationale. The PM defines phases
and acceptance criteria, then obtains authorization for the first phase.
Decisions involving paid commitments, publishing, substantial scope changes,
or destructive actions require the user's applicable authorization.

## Adopt

The PM owns adoption. Inspect code/content, existing docs, manifests, CI, tests,
and uncommitted changes before creating missing records. Researcher identifies
goals and missing requirements. Architect records the current system and its
constraints before proposing changes. QA establishes the observed verification
baseline. Documenter consolidates findings and references maintained documents.

Preserve populated records. Link existing documentation instead of moving it.
Separate observed facts, user-confirmed requirements, assumptions, and unknowns.
Report baseline failures as pre-existing only when evidence supports that claim.
Never invent past phases, ownership of dirty changes, or historical QA approvals.
Adoption is sufficient when the requested next work can be planned reliably;
record unrelated unknowns rather than blocking indefinitely on full archaeology.

## Execute an authorized phase

Link each phase criterion to requirement IDs and each task to those criteria.
Supply the task record, relevant decisions and verification expectations.
The PM creates stable task IDs with owner role, dependencies, scope, acceptance
criteria, and expected evidence. Delegate substantive work to the relevant roles
one at a time. Architect resolves proposed changes to established architecture;
the PM coordinates delivery and acceptance. Specialists return results to PM.

Move tasks through todo -> in-progress -> in-review -> qa -> accepted -> done.
Use blocked for an unresolved dependency; record the prior state for resumption.
QA failure returns the task to in-progress with evidence and correction scope.
`accepted` means PM verified QA results against acceptance criteria. `done` also
requires documentation reconciliation (or an explicit evidence-based no-docs-needed
decision). Do not create a repeated QA/implementation loop without diagnosing the
failure; stop when a new user decision is necessary or progress is blocked.

Tie QA evidence to the reviewed revision and relevant uncommitted file state
(use file hashes or a saved diff identifier when HEAD alone is insufficient).
A changed artifact invalidates affected checks. Reopen those criteria and
review the correction before accepting. Required unverified checks block
acceptance. When blocked, record the missing input, prior status, responsible
role and next check. On Resume inspect partial effects before replaying work.

QA evaluates meaningful completed work during the phase and regression checks
appropriate to the domain. QA reports findings and does not quietly fix the
implementation it is reviewing. Unavailable checks remain explicitly unverified.
The documenter records accepted behavior and limitations. PM closes the phase
only when its criteria pass, required documentation is reconciled, and unresolved
limitations are reported. Report delivered work, evidence, limitations, and the
proposed next phase. Await authorization before starting it.

## State and CLI handoff

The task board is authoritative for task status; project-state is a short summary
and pointer to the next action. PM updates both before dispatch, on results,
on QA outcomes, on blockers, and before interruption/phase completion. Each worker
returns evidence immediately; durable docs do not wait until phase completion.

One active PM session owns coordination. Before changing CLI, stop the old PM
and workers. On Resume, inspect actual files/diffs, reconcile interrupted tasks,
and rerun relevant checks before accepting inherited results. An in-progress task
does not prove a worker is still running. Record the requesting and observed CLI,
model, and effort when available; mark unavailable execution metadata unknown.
Do not claim hidden reasoning, transcripts, or live sessions transferred.

## Model and tool limits

Use the running CLI's `.agent-team/clis/<cli>/pack.json` for requested model
policy. For old installs use `.agent-team/pack.json` only if its cli matches.
Resolve an unknown CLI before using another pack's settings. Confirm availability in the
CLI's model control. Request explicit overrides for unavailable models; never
silently upgrade to a premium model or change billing/provider. Native client
fallbacks may override requests: record observed substitutions and ask before
continuing when they conflict with the user's cost constraints.

Keep prompts scoped and return concise evidence summaries. Load only relevant
skills and references. Do not spawn agents to perform trivial administrative
edits. Phase autonomy does not disable native tool approvals or sandboxing.
Roles and prompts are behavioral contracts, not access-control enforcement.
