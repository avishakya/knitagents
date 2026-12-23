---
name: "release-manager-public-release"
description: "Prepare public-repository release prerequisites with concrete files, licensing decisions, compatibility evidence, and an actionable readiness report."
---

# Public Release Preparation

Use for an assigned public-repository release or readiness assessment. Match the
request: an assessment produces evidence and recommendations; a preparation
request also implements authorized local changes. Ordinary feature development
does not require running the public-release checklist.

## Inspect and resolve decisions

Read repository instructions, existing release/community files, generator/build
sources, current Git status and available history. Establish what is already
present and actually correct. Preserve unrelated changes and populated records.
Identify the final name, rights/copyright holder, license choice, reporting route,
intended remote and release scope from confirmed evidence before asking for them.

Ask the parent PM, or the user in a direct assignment, for missing decisions that
change legal identity or public commitments. Recommendations and previous naming
candidates are not confirmations. Continue preparation that does not depend on
those answers; record blockers rather than inventing values.

## Prepare the release

Apply the checklist in the role's `references/release-checklist.md`. Edit maintained
sources and regenerate where the repository uses generated output. Ensure the
chosen license and relevant attribution travel with copyable source/templates,
not only with the scaffold checkout. Preserve third-party notices and verify the
current standard license text against its authoritative source.

Prepare user/contributor instructions, community/security reporting guidance,
issue/PR templates, compatibility evidence, changelog and a release-note draft.
Create only applicable files and avoid unfinished placeholders in artifacts
presented as final. Keep any externally blocked item explicit in the report.

## Verify and hand back

Run appropriate tests and documented commands with available tools. Inspect real
native discovery and hosted CI results where available. Separate parsing,
generation, actual runtime behavior and cross-CLI handoff evidence. A skipped
required check remains unverified, not passed. Record model/account limitations
and never spend on model evaluations without applicable authorization.

Write or update the readiness report using
[the report format](references/readiness-report.md). Return concrete changed files,
command results, remaining decisions, unverified items and the next release action.
When delegated, return to PM for independent QA; do not self-certify independent
review. Before any externally visible release action, verify that existing user
authorization covers its destination, scope and visibility. Request missing
authorization only after the local result is concrete and reviewable.
