## Claude Code specifics

- Entry: `CLAUDE.md`. Agents: `.claude/agents/`. Skills: `.claude/skills/`.
- Merge `.claude/settings.json` to select the PM as the main session agent and
  its requested model. `claude --agent project-manager --effort medium` makes
  startup explicit without relying on an existing default agent.
- Agent frontmatter sets model/effort and preloaded skills. Worker definitions
  ask workers not to delegate; this is a behavioral boundary, not sandboxing.
- Check `/model`, `/status`, and `/tasks` for actual execution configuration.
  Aliases and environment/organization overrides can change the selected model.
- Native offline validation: `claude plugin validate .claude/agents --strict`
  and `claude plugin validate .claude/skills --strict`.
- Use subscription login via `claude auth login`; inspect `claude auth --help`
  for account-management commands in your installed version. API usage requires
  an intentional separate credential/provider setup.

References: https://code.claude.com/docs/en/sub-agents and
https://code.claude.com/docs/en/model-config .
