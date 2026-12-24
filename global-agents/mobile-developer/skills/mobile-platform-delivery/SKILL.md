---
name: "mobile-platform-delivery"
description: "Implement or fix a mobile feature when platform lifecycle, permissions, navigation, or connectivity affects its behavior."
---

# Mobile Platform Delivery

Confirm the selected framework, target platforms and supported versions from the
project. Inspect the affected navigation, state and persistence patterns before
implementation; preserve platform conventions and the agreed API contract.

Trace the relevant lifecycle transitions, such as background/resume, navigation
away/back and process recreation when persistent state matters. Handle permission
denial, connectivity loss and retry behavior for the assigned flow. Distinguish
an unsent action from one whose remote outcome is unknown before retrying.

Cover relevant keyboard, screen-reader and layout behavior. Keep platform-specific
branches explicit rather than assuming a simulator result proves behavior on
other operating systems or device classes. Do not introduce unrelated platform
features merely because they are possible.

Run available build, test and simulator/device checks, naming the actual OS,
device/runtime and limitations. Return changes, API discrepancies, setup notes
and unverified behavior for PM and QA. Keep signing credentials out of source;
store submission and live distribution require applicable authorization.

Consult optional `ui-ux-pro-max` for relevant mobile UI/stack guidance when
installed. Keep the selected framework and design specification as constraints.
The generated project's `.agent-team/clis/<cli>/public-skills.json` provides
source/install information; continue without automatically installing it when
unavailable.
