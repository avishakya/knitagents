---
name: "backend-contract-delivery"
description: "Implement or fix service, API, persistence, or integration behavior against an existing backend contract."
---

# Backend Contract Delivery

Trace the affected request or job through validation, authorization, service logic
and persistence. Inspect callers and existing tests before changing an interface.
Preserve the agreed stack, error semantics and data ownership; surface contract
discrepancies rather than silently making consumers incompatible.

Choose checks around the changed behavior: representative success and failure,
access boundaries, and retries/concurrency where duplicate work or partial state
would matter. An idempotency key is useful only if its persistence and failure
semantics also prevent duplicate effects. Reuse project transaction and migration
patterns instead of adding a parallel mechanism.

For schema or stored-data changes, identify old/new reader compatibility, rollout
order and recovery limits before execution. Run safe local checks with available
infrastructure; obtain applicable authorization before destructive or live-data
operations. If an external write fails ambiguously, inspect its outcome before
retrying a potentially non-idempotent action.

Return changes, contract/migration notes, commands with actual results and any
unverified integration behavior for PM and QA.
