---
name: "desktop-platform-delivery"
description: "Implement or fix a desktop application feature when window lifecycle, OS integration, IPC security boundaries, or local persistence affects its behavior."
---

# Desktop Platform Delivery

Confirm the selected framework (e.g., Electron, Tauri, Qt, Flutter Desktop,
.NET, or OS-native), target operating systems (Windows, macOS, Linux), and
supported versions from the project. Inspect existing UI/host boundaries,
configuration paths, and packaging setup before editing; preserve platform
conventions and agreed API/IPC contracts.

Keep privileged host capabilities behind explicit, narrow boundaries: validate
IPC inputs, normalize and confine file paths, and avoid shell injection. Treat
embedded web content, remote URLs, and update payloads as untrusted: keep them
out of privileged contexts, load no remote code into those contexts, and require
authenticity checks (signature, secure transport, no silent downgrade) for any
updater. Keep user secrets such as tokens and keys in the OS credential store,
never in config files, logs, or source.

Store configuration, data, and cache in OS-standard user directories. Write
crash-safe: temp file in the same directory, flush, then atomically replace the
target. Version stored schemas and migrate forward. For an unreadable or newer
file, keep it aside and fall back to defaults rather than crashing or
overwriting it.

Trace relevant lifecycle states: multi-window and display/DPI changes (clamp
restored window bounds to visible work areas), single-instance handoff,
close-to-tray versus quit, sleep/resume, network changes, and unsaved-changes
prompts. Cover native menus, platform-appropriate shortcuts (`Cmd` vs `Ctrl`),
focus order, high-DPI scaling, and OS accessibility semantics without adding
unrequested platform features.

Enumerate target-OS differences from the architecture rather than assuming
parity, for example path separators and case sensitivity, Linux Wayland/X11 and
tray availability, macOS permission prompts, file/URL-scheme associations, and
per-user versus per-machine installs. State what uninstall or reset keeps and
removes in user data. Keep crash reports, logs, and telemetry local or off by
default, free of personal data, unless the project approves otherwise.

Run available build, unit, integration, and local-host launch checks, naming
the actual OS, architecture, runtime, and unverified targets. Do not claim
Windows/macOS/Linux parity or packaged-installer behavior from a single-OS dev
run. Keep signing certificates, notarization credentials, and live update-feed
publishing out of source and gated behind explicit authorization.

Consult optional `ui-ux-pro-max` for relevant desktop UI/stack guidance when
installed. Keep the selected framework and design specification as constraints.
The generated project's `.agent-team/clis/<cli>/public-skills.json` provides
source/install information; continue without automatically installing it when
unavailable.
