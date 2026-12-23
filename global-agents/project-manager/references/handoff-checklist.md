# Interrupted phase handoff

1. Confirm no other PM or worker is still changing the project.
2. Read project-state, task-board, active phase plan and authorization evidence.
3. Inspect actual files, Git status and relevant diffs; preserve unrelated work.
4. Identify partially applied changes and whether recorded QA evidence is still
   valid for the current artifact. Rerun relevant checks when it is not.
5. Record the reconciled task status, active CLI and immediate next action.
6. Continue the authorized phase or ask for the missing decision/authorization.

Do not infer completion from a worker's interrupted summary or from stale status.
