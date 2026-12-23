---
name: "release-manager-public-release"
description: "Assess or prepare public-repository release prerequisites and report readiness with licensing, distribution, and verification evidence; publishing is a separate action."
---

# Public Release Preparation

Match the assigned mode: an assessment returns evidence and recommendations;
preparation also implements applicable local changes. Do not activate release
work for an ordinary feature request or treat a checklist as completed work.

## Establish scope and decisions

Inspect repository instructions, maintained sources, existing release files,
Git status and relevant history. Resolve name, rights holder, license, reporting
route and intended release scope from confirmed evidence. Ask the parent PM,
or the user for a direct assignment, only about missing consequential decisions.
Continue independent preparation while answers are pending.

## Prepare applicable artifacts

Use the generated role resource
`.agent-team/roles/release-manager/references/release-checklist.md` to assess what
the repository actually needs. Edit maintained sources and regenerate outputs.
Ensure applicable licenses and attribution travel with redistributed packs or
templates. Verify standard license text against its authoritative source when
adding or changing it; preserve third-party notices.

Prepare applicable setup, contributor/community/security guidance, templates,
compatibility evidence and release-note drafts. Do not invent contacts or leave
unresolved placeholders in material presented as final. Keep externally blocked
items in the readiness report rather than claiming they are complete.

## Verify and hand back

Run relevant local checks within the assignment's permissions. Distinguish
format parsing, native discovery, live workflow behavior and hosted CI; record
unavailable evidence explicitly. Use [the report format](references/readiness-report.md)
in `dev-docs/dev/release-readiness.md`, preserving or superseding dated evidence.
Return changed files, results, blockers and the next concrete release action.
Delegated preparation returns to PM for QA; direct work must identify any lack
of independent review.

Before commit, tag, push, remote/visibility changes, publication or paid actions,
check whether existing user authorization covers that action and destination.
Prepare a reviewable local result before requesting missing authorization. If an
external action fails ambiguously, inspect remote state before retrying; stop
when resolution needs new permission or a user decision.
