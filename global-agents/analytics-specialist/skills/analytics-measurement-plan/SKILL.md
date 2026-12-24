---
name: "analytics-measurement-plan"
description: "Define outcome metrics and event contracts, or evaluate campaign/product data when measurement or attribution needs validation."
---

# Analytics Measurement Plan

Start with the decision the measurement should inform and the available data.
For each outcome define the population, numerator/denominator, time window,
source and useful segments. Distinguish a target or forecast from an observed
baseline; document missing access rather than substituting plausible numbers.

Specify each needed event's trigger, properties, identity/deduplication rule and
consent requirements. Reuse existing instrumentation where it answers the
question. Minimize personal data and distinguish an instrumentation proposal
from tracking actually enabled.

For analysis, check missing/duplicate records, time zones, filtering and sample
coverage before interpreting changes. State attribution assumptions; a before/after
comparison alone does not establish causation. Report the query or reproducible
method, observed results, limitations and what decision the evidence supports.
Return event validation cases and instrumentation gaps for implementation/QA
(or deliver them through PM as an external implementation spec when no
engineering role is present in the active pack); do not enable tracking services
or spend without applicable authorization.
