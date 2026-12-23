---
name: "qa-acceptance-review"
description: "Review completed artifacts or an adoption baseline against explicit acceptance criteria and report reproducible defects and verification gaps."
---

# QA Acceptance Review

Identify the artifact revision, assigned scope and acceptance criteria. Inspect
the actual changes and relevant baseline rather than relying on an implementation
summary. Map each criterion to observable evidence; select checks based on the
changed behavior and risk, including relevant failure and regression paths.

For software, distinguish parse/build checks, exercised runtime behavior and live
integrations. For content or campaigns, inspect the delivered text, claims,
links, placement constraints and measurement definitions as applicable. Do not
add an unrelated audit to ordinary acceptance review.

For each confirmed defect provide trigger, expected behavior, observed behavior,
location and impact. Separate suggestions from failures. A baseline failure is
pre-existing only with evidence; an unavailable check is unverified, not a pass.
Identify whether review is independent or performed by the implementing session.

Use [the report format](references/report-format.md) for criterion dispositions
and overall pass/fail/blocked. Route corrections to the responsible specialist
through PM instead of quietly fixing the work being reviewed. Recheck affected
criteria on the corrected artifact; do not carry forward invalidated evidence.
