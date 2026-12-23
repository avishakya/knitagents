---
name: "designer-experience-spec"
description: "Define interface journeys, interaction states, or visual specifications when a design handoff or experience decision is needed."
---

# Designer Experience Spec

Start from the brief, actual interface/materials and existing design system.
Identify the primary user task, information hierarchy and success condition.
Preserve the chosen stack and brand constraints; surface consequential product
choices rather than treating a new concept as approved.

For interfaces, specify the states relevant to the journey: entry, loading,
empty, success, validation failure and recovery. Describe transitions and content,
not just static screens. Cover responsive behavior, keyboard/focus handling,
labels and contrast with criteria an implementer or reviewer can check. Include
reduced-motion behavior when motion is part of the design.

For static materials, focus on composition, reading order, typography, supplied
assets and output dimensions instead of forcing interface states into the brief.
Return actionable specifications, asset references and unresolved choices; label
proposals and the evidence behind them.

For interface work, consult optional `ui-ux-pro-max` when installed and relevant.
Use focused guidance within the project brief and stack. The generated project's
`.agent-team/clis/<cli>/public-skills.json` identifies its source and installation information.
If unavailable, continue with this workflow; do not install it automatically.
