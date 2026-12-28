# Public skills as optional dependencies

Bundled skills define this scaffold's role workflow. Public skills can add domain
expertise without copying their source into this repository. For example, designer
and frontend keep their assignment/acceptance workflow and consult UI UX Pro Max
for relevant design-system or stack guidance when it is installed.

The first optional dependency is `ui-ux-pro-max`, declared once beside designer's
instructions and referenced by designer, frontend, mobile-developer and
desktop-developer metadata. It is included as a dependency in the sixteen web,
mobile, desktop and marketing packs that contain those roles.
Content-writing packs have no public dependencies by default. No global skills
source folder is introduced.

## User workflow

Generate and copy the selected pack normally, including hidden folders. From the
target project, inspect and install its declared public skills:

```sh
python3 .agent-team/install_public_skills.py --list
python3 .agent-team/install_public_skills.py --dry-run
python3 .agent-team/install_public_skills.py --install
```

With multiple packs installed add `--cli claude`, `--cli codex` or `--cli grok`
to select a manifest. An existing single-CLI project can keep using its original
flat manifest until migration. See the [upgrade steps](design.md#existing-projects-and-cli-switches).

On Windows use `py -3` or `python`. To install only one declared dependency:

```sh
python3 .agent-team/install_public_skills.py --install --skill ui-ux-pro-max
```

You can also prepare skills inside an already generated pack before copying it:

```sh
python3 scripts/install_public_skills.py --project dist/claude/web-dev/project --install
```

Installation requires **Node.js >=22.20 and npx**, in addition to Python. The helper
does not install Node or change system packages. It uses `npx` to run a pinned
`skills` CLI version (1.12.2), which may download the tool into the npm cache, then
fetches the explicitly declared GitHub skill at a pinned commit. Generation,
listing, checking and dry-run remain offline and do not need Node. Existing
project-native skill folders are preserved and reported as present with source
unverified; incomplete/conflicting folders produce an error instead of overwrite.

Each possible destination gets a record under
`.agent-team/public-skill-installs/<skill-dir>/<skill>.pending.json`.
Codex and Grok share the `.agents/skills` record. The helper also checks legacy
per-CLI records. Claude preflights both native and shared destinations and
preserves existing shared copies. Successful installation requires a nonempty
`SKILL.md`, declared support files and `UPSTREAM-LICENSE` before cleanup. Failed or interrupted attempts keep the record. If a partial
skill folder remains, subsequent commands report an unfinished installation;
inspect and move that folder aside, then rerun `--install`. Review any canonical
`.agents/skills/` copy and lockfile left by the upstream tool as well. Retry directly when all affected folders are absent. Pre-existing skills
without an installation record remain preserved with their source unverified.
Failures predating installation records require manual inspection.

The helper selects only the manifest's CLI and skill names, uses copy mode rather
than symlinks, and runs inside the target project. The upstream tool may write its
canonical `.agents/skills/` storage and skills-lock.json alongside the native copy.
Keep those files when copying an installed pack. Review the upstream install
confirmation; optional `--yes` also accepts those prompts. The helper does not
disable upstream audit checks or alter telemetry environment settings. The tool's
behavior and data collection remain governed by its own documentation/settings.

The pinned upstream license is retained as `UPSTREAM-LICENSE` inside each newly
installed skill directory. The original skill files, data, scripts and resources
are handled by the upstream skills CLI, not our restricted bundled-skill parser.
After installation, restart/reload your CLI as needed and verify discovery.
`--check` exits 1 for missing optional skills, 2 for conflicts or invalid input and
0 for present local skills. Existing copies are checked for a nonempty skill
file. Their behavior, source revision and global installs remain unverified.

| Target CLI | Public skill location used by this helper |
|---|---|
| Claude Code | .claude/skills/ui-ux-pro-max/ |
| Codex | .agents/skills/ui-ux-pro-max/ |
| Grok Build | .agents/skills/ui-ux-pro-max/ (universal discovery) |
| Antigravity CLI | .agents/skills/ui-ux-pro-max/ |

Grok's bundled scaffold skills still use `.grok/skills/`. The public installer
uses the universal location supported by the skills CLI. Actual Grok discovery
remains unverified locally. Skills already installed globally can be used through
native discovery; the helper only reports project-local presence.

## Agent behavior

Public dependencies are optional. They are listed in generated instructions and
`.agent-team/clis/<cli>/public-skills.json`, including `skill_dir`, pinned source, license and
consumer roles. Their names are deliberately omitted from Claude's preload list
so missing optional files cannot cause preload failures. After installation, workers
may invoke the installed skill through native discovery, or read its SKILL.md at
the manifest's project-relative skill_dir when native invocation is unavailable.

The public skill provides specialist guidance; it does not replace the role's
inputs, scope, project decisions, output/evidence contract or QA handoff. If a
dependency is missing, continue with the bundled workflow and mention the optional
enhancement. Agents do not run installation as an automatic side effect of a task.
An upstream skill's own prerequisites and execution limits still apply.

## Add another public dependency

1. Put its definition in the owning role's `external-skills.json`.
2. Add its name to `external_skills` in any consuming agent's agent.json.
3. Explain when to consult it in the consumer's workflow skill.
4. Regenerate and review the generated dependency manifest and instructions.

Definitions are keyed by the upstream skill's name, unique across the library,
and distinct from bundled skill names. Fields are `source` (GitHub owner/repo),
`revision` (full 40-character commit), `description`, `license` (identifier), and
`license_path` (repository-relative text). Use optional `required_files` for
relative support files a fresh install must contain. Review the repository and its root
license before selecting it. Do not vendor entire external repositories under a
bundled skill: their YAML/resources and path assumptions may differ from ours.

Pinning source and installer versions makes changes intentional; it does not
establish trust or guarantee compatibility. To update, review the new upstream
revision/license, edit the owning definition, regenerate, and use the upstream
skills tooling to review/update an existing installation. The helper intentionally
preserves existing native folders, so rerunning it does not upgrade them. Retain
the relevant lockfile and original upstream license when redistributing installs.

Current source: [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill),
commit d18aea91eae076fc7259ac546a4774b6c2f25752. UI UX Pro Max also documents its
own `ui-ux-pro-max-cli`/`uipro` installer; use that official route if the generic
skills installation is incompatible with your CLI/version. Do not mix installers
on the same existing folder without reviewing their update behavior.

References checked 2026-12-23:

- [UI UX Pro Max installation and prerequisites](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill#installation)
- [Skills CLI and Node requirement](https://github.com/vercel-labs/skills)
- [Skills source refs, copy mode and lockfiles](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
- [Skills supported agents/paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

On 2026-12-23 a disposable web pack for each target passed an installation,
presence check and repeat install with the pinned tool. The three lockfiles
recorded the expected commit and copy mode. See [validation](validation.md)
for the environment and limits of this check.
