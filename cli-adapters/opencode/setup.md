## OpenCode specifics

- Entry: `AGENTS.md`. Agents: `.opencode/agents/*.md`. Bundled skills:
  `.opencode/skills/`. (OpenCode also discovers optional public skills installed
  under `.agents/skills/`.)
- Launch the project-manager main session with `opencode --agent project-manager`
  (or `opencode run --agent project-manager "..."` for non-interactive runs).
  Inspect discovered workspace agents with `opencode debug agents` from the
  project root.
- Agent frontmatter sets `mode` (`primary` for `project-manager`, `all` for
  on-demand `release-manager`, and `subagent` for specialists). Because OpenCode
  is provider-agnostic, `model-policies/default.json` leaves `model` and `effort`
  as `null` so roles inherit your active OpenCode session model.
- To pin per-role models or reasoning effort in `model-policies/local.json`, set
  `model` to a `provider/model` ID from `opencode models` (for example
  `zai-coding-plan/glm-5.4` or `anthropic/claude-sonnet-5-5`) and optional
  `effort` (`low`, `medium`, `high`), which renders as `provider/model#effort`.
  Setting `effort` without `model` is rejected by the generator.
- Authenticate providers with `opencode auth login` or `/connect` inside the
  TUI, and choose models with `/models`. This pack never reads, writes, or
  copies credentials.
- OpenCode shares `AGENTS.md` with Codex, Grok, and Antigravity (and
  `.agents/skills/` for optional public skills). When combining CLI packs, merge
  `AGENTS.md` carefully and keep `.agent-team/clis/opencode/` alongside other
  CLI metadata.

References: https://opencode.ai/docs/agents/ , https://opencode.ai/docs/skills/ ,
and https://opencode.ai/docs/config/ .
