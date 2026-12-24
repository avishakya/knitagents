## Antigravity CLI specifics

- This adapter targets Google's **Antigravity CLI** (`agy`). Entry: `AGENTS.md`.
  Agents: `.agents/agents/*.md`. Skills: `.agents/skills/`.
- Launch the project-manager main session with `agy --agent project-manager`.
  Inspect discovered workspace agents with `agy agents` from the project root.
- Agent frontmatter supports portable `model` tiers (`pro`, `inherit`, `flash`)
  and repo-root skill references (`//.agents/skills/<skill-name>`). Reasoning
  effort is configured per session (`agy --effort low|medium|high|xhigh`) or in
  user settings (`~/.gemini/antigravity-cli/settings.json`), not in agent
  frontmatter. Non-null per-agent effort overrides in `model-policies/local.json`
  are rejected by the generator rather than silently ignored.
- Use the normal Google/Workspace/Enterprise sign-in flow; this pack never reads,
  writes, or copies credentials. Check available models and quota with `/usage`
  before executing a phase.
- Antigravity shares `AGENTS.md` with Codex and Grok, and `.agents/skills/` with
  Codex (and public Grok skills). When combining CLI packs, merge `AGENTS.md`
  carefully and keep `.agent-team/clis/antigravity/` alongside other CLI metadata.

References: https://antigravity.google/docs/customization-discovery ,
https://antigravity.google/docs/subagents , and
https://antigravity.google/docs/cli/reference .
