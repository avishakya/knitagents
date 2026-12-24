---
name: "pm-phase-delivery"
description: "Coordinate an authorized project phase through specialist delivery, QA correction, acceptance, and documentation; use intake to establish missing context first."
---

# PM Phase Delivery

Establish the active phase, authorized scope and pause preference from the user
instruction and project records. Reuse applicable authorization; do not ask again
for routine work it covers or infer permission for a later phase.

Create stable task IDs with owner, dependencies, scope, acceptance criteria and
verification expectations. Update task-board and project-state before dispatch.
Give each specialist the relevant files, decisions and expected result; collect
the result before dispatching the next worker by default. Specialists do not
recruit more workers. If native delegation is unavailable, perform the role steps
sequentially and identify self-review accurately.

Send completed units to QA against the actual artifact revision. On failure,
preserve reproduction evidence and assign a scoped correction. Diagnose repeated
failures before another attempt; after two consecutive QA failures on the same
criterion, escalate to architect or stop for a user decision rather than
retrying blindly. Stop for an unresolved dependency or decision that changes
authorized scope. When a task is blocked, pivot sequentially to the next
unblocked authorized task where possible. Acceptance requires criterion-level
evidence, not a worker's summary.

When public-repository release preparation is explicitly assigned, delegate
prerequisites and readiness evidence to release-manager, resolve required user
decisions, and route the returned work through QA and documenter reconciliation.

Reconcile status at results, QA outcomes and blockers using the states in
`.agent-team/workflow.md`. Send accepted changes to documenter; record a justified no-docs-needed
outcome where appropriate. Close only after acceptance and documentation are
satisfied. Report delivered work, evidence, limitations and the proposed next
phase; await its authorization.
