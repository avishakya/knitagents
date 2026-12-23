## Grok Build specifics

- This adapter targets xAI's **Grok Build** `grok` CLI, not unrelated community
  programs with a similar name. Entry: `AGENTS.md`. Agents: `.grok/agents/*.md`.
  Skills: `.grok/skills/`.
- Main-session PM behavior comes from `AGENTS.md`; launch with `grok`. Confirm
  custom agents using `/config-agents` and discovered resources with `grok inspect`
  where available in your installed version.
- Model and effort inherit the subscription session. This adapter intentionally
  emits no unverified per-agent model/effort keys. Configure a session model
  using the installed CLI's picker or `grok --model YOUR_AVAILABLE_MODEL`.
  Per-role overrides are rejected by the generator until a verified adapter
  implementation is added; they are never silently ignored.
- Project `.grok/config.toml` supports only selected sections. Model and default
  reasoning configuration belong in user settings when supported; consult the
  settings reference rather than copying them into project config. This pack
  does not write user configuration. Keeping Grok defaults inherited avoids
  assuming a model is available on every subscription; it is not a cheapest-model
  guarantee. Use smaller scoped tasks and concise context for efficiency.
- Use the normal browser/session login. API-key use is a separate intentional
  account setup. Inspect available agents, skills, model and billing before work.
- Grok may also discover Claude files already in the target. Check for duplicate
  or stale definitions during CLI switching; prefer one consistent set of shared
  instructions. Compatibility scanner settings are documented in the reference.

References: https://docs.grok.com/build/features/subagents ,
https://docs.grok.com/build/features/skills-plugins-marketplaces , and
https://docs.grok.com/build/settings/reference .
