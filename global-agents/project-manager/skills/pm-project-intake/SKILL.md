---
name: "pm-project-intake"
description: "Establish project context for Initialize, Adopt, or Resume, including interrupted work and CLI handoff; does not itself authorize implementation."
---

# PM Project Intake

Inspect actual artifacts, relevant Git status/diffs when available, and populated
project records before classifying the work. Empty headings and
`Status: uninitialized` templates do not establish prior progress.

- **Initialize:** establish the problem, audience, constraints and measurable
  outcomes with researcher; have architect justify the approach before planning
  implementation phases.
- **Adopt:** map existing behavior, maintained docs, manifests and check commands.
  Obtain a current-system assessment and observed QA baseline. Preserve dirty
  changes and populated records; link existing documentation rather than replacing
  it with templates. Stop discovery when the requested next work can be planned.
- **Partial records:** assess populated records against actual files, repair
  missing or drifted records without overwriting valid evidence, and determine
  whether the work proceeds as Adopt or Resume.
- **Resume:** reconcile task-board, phase scope and authorization with actual files.
  Confirm the prior PM/workers have stopped before a CLI handoff. Read
  `references/handoff-checklist.md` inside `.agent-team/roles/project-manager/`
  for interrupted work; revalidate evidence invalidated by later changes.

Record facts, user confirmations, assumptions and unknowns distinctly. Report the
classification, evidence, unresolved decisions and next action. Missing phase
authorization requires a decision before implementation; existing authorization
supports continuing its incomplete scope. Never invent historical completion,
QA approval or transferred live workers.

When used by a delegated researcher, return discovery findings to the parent PM;
do not take over coordination or update PM-owned task status.
