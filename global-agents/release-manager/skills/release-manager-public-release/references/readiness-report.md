# Readiness report format

Use this structure in `dev-docs/dev/release-readiness.md`. Preserve prior dated
evidence or explicitly supersede it. Do not change task-board or phase
authorization records on behalf of the PM.

## Assessment

- Date and assessed revision/working-tree state:
- Scope: assessment or implementation of release preparation:
- Project name and confirmation status:
- Proposed version and maturity:
- Maintainer/copyright holder, license and their confirmation status:
- Intended repository/destination/visibility, if known:
- Overall result: ready locally | pending decisions | blocked

## Checklist evidence

| Item | Status | File/check/source evidence | Remaining action/decision owner |
|---|---|---|---|

Allowed statuses: complete, pending-decision, blocked, unverified, not-applicable.
Explain not-applicable items. Do not equate file existence with completion.

## Verification

| Check | Command/tool and environment | Actual result | Evidence/location |
|---|---|---|---|

Record CLI/platform/runtime versions where relevant. Distinguish local tests,
native discovery, hosted CI, live agent behavior and cross-CLI handoffs. Keep
unavailable checks separate. Redact secret values and private context.

## Changes and remaining decisions

List changed source files and regenerated output, relevant provenance/license
findings, incomplete prerequisites, user decisions and release limitations.

## Final handoff

State the proposed next action, destination, version, visibility and applicable
authorization. List any missing authorization precisely. The report documents
readiness; it does not itself authorize publication, tag creation, or paid actions.
