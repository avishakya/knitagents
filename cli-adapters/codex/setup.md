## Codex specifics

- Entry: `AGENTS.md`. Agents: `.codex/agents/*.toml`. Skills: `.agents/skills/`.
- Merge `.codex/config.toml` for the main PM's model and effort. Project config
  may require trusting the repository. No global config, provider, or permissions
  are changed by copying this pack. If project settings are not loaded, select
  the requested model/effort in `/model` before starting.
- Custom agents use `name`, `description`, `developer_instructions`, `model`,
  and `model_reasoning_effort`. They inherit the parent session's permissions
  and provider. Skills are inherited/discovered rather than set with a Claude
  `skills` field in TOML. Role instructions list the intended skill dependencies.
- The entry instructions explicitly request specialist delegation. If the
  client has no delegation tool, report that and use the documented fallback.
- Use `codex login` for normal subscription login. API credentials are configured
  separately; `account_mode` in pack metadata does not control authentication.
- Check available models in `/model` or, on versions supporting it,
  `codex debug models --bundled`. A bundled catalog does not prove account access.
  Use `/subagents` and returned metadata to inspect execution when available.

References: https://learn.chatgpt.com/docs/agent-configuration/subagents and
https://developers.openai.com/codex/skills/ .
