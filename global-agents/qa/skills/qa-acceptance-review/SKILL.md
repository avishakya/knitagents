---
name: "qa-acceptance-review"
description: "Evaluate acceptance criteria independently and report reproducible failures or verification gaps."
---

# Qa Acceptance Review

Map each acceptance criterion to a check and evidence. Inspect actual artifacts rather than trusting an implementation summary. Run the smallest meaningful checks, including relevant negative/error cases and regression paths.

For each failure provide the triggering input, expected result, observed result and location/evidence. Classify unavailable checks as unverified with the reason. Separate confirmed defects from suggestions. Return a criterion-level disposition to PM. Pass only when required criteria are evidenced; corrections go back to the responsible specialist.

Use [the report format](references/report-format.md) when preparing the result
so the PM can trace each acceptance criterion to actual evidence.
