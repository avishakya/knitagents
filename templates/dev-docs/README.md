# Project knowledge and development state

Status: uninitialized

This is a template, not evidence that discovery or implementation has happened.
The PM replaces this status only after Initialize or Adopt establishes a baseline.

## Read order

1. This README and `dev/project-state.md`.
2. `dev/task-board.md` and the active phase's plan.
3. Relevant requirements, architecture, design, and decision records in `docs/`.
4. Actual project files and working-tree changes before resuming work.

## Ownership

The PM maintains development state and authorization records. The researcher
establishes requirements with the user; architect owns architecture and decisions;
designer owns applicable design specifications; QA returns verification evidence;
documenter consolidates durable docs after acceptance. Specialists provide
documentation notes with each task. PM confirms reconciliation before closure.

Reference maintained external/project docs instead of copying them. Each important
claim should be marked observed, user-confirmed, assumed, or unknown until verified.
Do not store secrets, raw credentials, or hidden model reasoning in these records.
Keep these records in the target project's version control so another checkout
or CLI can resume. The scaffold's generated-output ignore rules do not apply here.

## Consistency

Task-board is authoritative for task status; project-state summarizes it without
maintaining a second task list. Phase completion reports are historical evidence.
Record decisions with stable IDs; supersede old decisions instead of rewriting
their rationale. When documents disagree with files, investigate and record the
resolution before continuing. Never infer authorization from a copied template.
