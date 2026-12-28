# KnitAgents — {{CLI}} / {{DOMAIN}}

Specialized agents. One close-knit team.

Generated pack. Edit maintained scaffold sources, then regenerate; direct edits
to scaffold output may be replaced only with the generator's explicit `--force`.

## Copy into a project

Copy the **contents** of `project/`, including hidden folders, into the target
project root. Review the file list first. For an existing project, merge existing
entry instructions and CLI configuration by hand; do not replace them wholesale.
Preserve existing `.agent-team/` conventions and populated `dev-docs/` records.
Copy only missing documentation templates. Never replace the application's README.

For an empty destination on Unix, `cp -R project/. /path/to/target/` includes hidden
files. This command can overwrite files: use it only after reviewing the target.
On Windows enable hidden-file visibility and copy all contents, or use an
equivalent copy tool with overwrite handling. No installer is run by this pack.

From the scaffold checkout, preview an existing project with
`python3 scripts/compare_project.py --cli {{CLI}} --project-type {{DOMAIN}} --target /path/to/target`.
Review each change manually. Keep the shared workflow, populated development
records and other CLIs' folders. This CLI's setup, pack and dependency metadata
belong together under `.agent-team/clis/{{CLI}}/`. Old installations may have
flat metadata. Match its recorded CLI, review against the new files, and archive
the obsolete metadata only after migrating that CLI. Select the running CLI with
`--cli {{CLI}}` for every helper command in a combined project.

When switching CLIs, stop prior workers, add the new native files and merge its
entry instructions. Keep the existing project state and documentation. Codex, Grok, Antigravity and OpenCode share the `AGENTS.md` entrypoint; merge rather than replace it. Preserve one
consistent workflow in `.agent-team/` and review old packs for stale instructions.

## Start the PM

Open a terminal in the target project root and launch:

```sh
{{LAUNCH}}
```

Then use one of these natural-language prompts:

- `Initialize this project. I want to ...`
- `Adopt this project. I want to ...`
- `Resume the project and continue the authorized phase.`
- `Start phase 1.` after reviewing and accepting its plan.

The main session owns PM coordination; specialist definitions are for delegation.
If delegation is unavailable, the PM reports the limitation and uses sequential
role steps without claiming independent QA. Native permission prompts still apply.

## Account and model setup

Use the CLI's normal subscription/browser login by default. The pack never reads,
writes, exports, or copies credentials. Existing API-key environment variables or
provider settings can affect billing; verify the active account in the CLI before
starting. Account intent in generated metadata does not change authentication.

Check requested models in the CLI's model picker before a phase. Availability,
effort support, aliases, quotas, and prices vary by account/version. Record any
actual model substitutions. Defaults are an economical starting policy, not a
promise of the cheapest model or a hard spending limit.

Edit `model-policies/default.json` in the scaffold for shared changes, or create
the ignored `model-policies/local.json` from its example for personal overrides.
Values merge recursively; per-agent model/effort fields override category fields.
A null model/effort omits that setting (Claude uses `inherit` for a null model).
Regenerate affected packs and merge changed native files into the target.
Set `account_mode` to `api` only to document an intentional API setup; configure
keys/providers separately through the CLI. This field does not switch billing.

## Skills and optional dependencies

Bundled skills are ready after copying the pack. Each skill contains its own
instructions and any required resources. No external skill is required in v1.
Optional public dependencies are declared in `.agent-team/clis/{{CLI}}/public-skills.json`.
List them with `python3 .agent-team/install_public_skills.py --cli {{CLI}} --list`, preview with
`--dry-run`, and download with `--install`. The user runs installation explicitly;
normal generation and agent tasks do not download software automatically.
Installation needs Node.js >=22.20/npx and uses pinned skills@1.12.2, a pinned
GitHub commit and copy mode. No global package installation is performed.
The helper preserves existing native skill folders without verifying their source.
New downloads retain their upstream license as UPSTREAM-LICENSE. Restart/reload
the CLI and verify skill discovery after installation. The upstream tool may also
create `.agents/skills/` and skills-lock.json; keep those with the copied pack.
Public Codex/Grok/Antigravity skills use `.agents/skills/`; Claude uses `.claude/skills/`.
Public dependencies are optional and not preloaded before they exist: when missing,
agents use the bundled workflow. Tools and MCP servers are separate dependencies.

## License and attribution

The scaffold material in this pack is MIT-licensed; preserve its license at
`.agent-team/LICENSE` and any accompanying `.agent-team/THIRD_PARTY_NOTICES.md`
when copying or redistributing it. Keep the target application's own license
separate. The scaffold license does not require independently authored application
code or content to use MIT. Third-party material retains its own applicable terms.
