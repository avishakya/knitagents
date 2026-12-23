---
name: "frontend-interface-delivery"
description: "Implement or fix a scoped web interface, interaction, or API integration using the project design and frontend conventions."
---

# Frontend Interface Delivery

Inspect neighboring components, state management and relevant project commands.
Map the requested interaction to the supplied design and API contracts. Resolve
contract discrepancies through PM rather than inventing backend responses or
changing the agreed product scope.

Implement the user-visible states the feature needs, including loading, empty,
error/recovery and success. Preserve in-progress user input where appropriate;
account for stale responses or repeated submissions when they can affect the
outcome. Use semantic controls, labels and intentional focus/keyboard behavior
within existing component patterns.

Verify affected interactions and responsive states with available browser tools,
then run relevant type/build/test checks. Keep fixture or mocked behavior distinct
from a verified live integration. Return changed files, observed evidence,
unavailable checks and design/API discrepancies for PM and QA.

Consult optional `ui-ux-pro-max` for relevant UI/stack guidance when installed.
Keep the selected stack and design specification as constraints. The generated
project's `.agent-team/clis/<cli>/public-skills.json` provides source/install information;
continue without automatically installing it when unavailable.
