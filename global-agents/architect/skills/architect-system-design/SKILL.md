---
name: "architect-system-design"
description: "Design or revise technical or operational architecture when requirements, interfaces, or consequential tradeoffs need a documented decision."
---

# Architect System Design

Establish the existing system and confirmed constraints before proposing changes.
Separate observed architecture, required changes and optional improvements.
Preserve the chosen stack and operational workflow unless requirements justify a
change within the assignment.

Compare viable approaches against the constraints that actually distinguish them:
data ownership, compatibility, delivery environment, recurring cost, maintenance
and relevant quality requirements. For writing or marketing, design the editorial
or channel workflow rather than inventing application infrastructure.

Define the boundaries implementers need: inputs/outputs, ownership, error behavior,
dependencies and integration assumptions. For changes affecting persisted data or
external consumers, describe transition, compatibility and recovery implications.
Use a decision record for consequential choices, including alternatives and the
reason for selection; do not require one for every local implementation detail.

Return the selected approach, contracts, verification implications and decisions
needing PM/user input. Distinguish designing a migration or paid integration from
authorization to execute it.
