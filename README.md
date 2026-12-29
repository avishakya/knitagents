# KnitAgents

**Specialized agents. One close-knit team.**

The first alpha is being prepared. All 25 packs generate locally.
Codex completed a web development phase, Claude Code (GLM API) completed web and desktop development phases, and OpenCode (GLM API) completed a web development phase with interrupted-session Resume, QA, and corrections. See [compatibility](docs/compatibility.md) for tested
coverage and [release readiness](dev-docs/dev/release-readiness.md) for launch status.

Maintain agents once. Generate a team for **Claude Code, Codex, Grok Build, Antigravity CLI, or OpenCode**,
then copy it into a new or existing project. All CLIs support packs for
**web development, mobile development, desktop development, digital marketing, and content writing**
(see [project types log & pipeline](docs/project-types.md)).

## Quick start

Requires Python 3.11+; no Python packages, API calls, or external skills are needed
to generate packs. Install and authenticate your chosen CLI separately.
On Windows use `py -3` or `python` in place of `python3` in the examples.

```sh
python3 scripts/generate_agent_files.py
```

Or run `./generate_agent_files.sh` on Unix / `generate_agent_files.bat` on Windows.
On Windows the wrapper tries `py -3`, then `python`; it forwards all arguments and
returns the generator's exit code. On Unix it uses `python3`.

Choose `dist/<cli>/<project-type>/`, read its generated README, then copy the contents
of `project/` **including hidden folders** into the target project. Merge existing
instructions/configuration and preserve populated development records. Packs do
not depend on this scaffold checkout after copying.

Launch the CLI in the target project root and tell the PM:

```text
Initialize this project. I want to build ...
Adopt this project. I want to add ...
Resume the project and continue the authorized phase.
```

Use one appropriate prompt, then review the plan and authorize a phase, e.g.
`Start phase 1.` The PM completes that phase through specialist work, QA,
corrections and documentation. It pauses only for required decisions, unresolved
blockers or an explicit task-by-task preference. The next phase needs authorization.

## First project example

Generate one pack, copy it to a new empty directory and start Codex there.
This Unix example uses a temporary project. Save it elsewhere to keep it.

```sh
python3 scripts/generate_agent_files.py --cli codex --project-type web-dev
demo_dir=$(mktemp -d) || exit 1
cp -R dist/codex/web-dev/project/. "$demo_dir/"
python3 scripts/compare_project.py --cli codex --project-type web-dev --target "$demo_dir"
cd "$demo_dir" || exit 1
codex
```

Ask the PM to initialize an offline settings page that saves a display name and
handles unavailable browser storage. Review the plan, then say `Start P1` using
the actual phase ID. Inspect the task board, QA evidence and guide at completion.
See [repeatable exercises](docs/acceptance.md) for all five domains.

## Upgrading or switching CLIs

From this checkout, preview the selected pack against an existing project.

```sh
python3 scripts/compare_project.py --cli codex --project-type web-dev --target /path/to/project
```

Add `--json` for automation. Exit 0 means all expected files match, 1 means
review is needed, and 2 indicates invalid input or a conflict. The preview
renders from source in memory and leaves both folders untouched. Manually
merge entry files and configuration, keep populated records, and review
[legacy metadata and recovery](docs/design.md#existing-projects-and-cli-switches)
before updating. In a combined project pass `--cli codex` (or the running CLI)
to the optional skill helper.

## Maintained sources

```mermaid
flowchart LR
    A[Roles and skills] --> V[Validate sources]
    B[Project types and policy] --> V
    V --> R[Render pack in memory]
    C[Adapters and templates] --> R
    R --> G[Preflight and generate]
    R --> D[Compare with target]
    G --> P[Standalone CLI pack]
    P --> M[Manual project merge]
    D --> M
```


```text
global-agents/<agent>/
  agent.json                  # identity, description, policy category, skills
  external-skills.json        # optional owned public-skill source definitions
  instructions.md             # role contract
  references/                 # optional role resources
  skills/<skill>/SKILL.md      # owned skill; supporting files stay alongside it
project-types/<domain>/        # selected agents and domain instructions
cli-adapters/<cli>/            # native formats, setup instructions, capabilities
model-policies/                # shared defaults and ignored personal overrides
templates/                    # workflow, entry instructions and dev-docs records
scripts/                      # standard-library generator
tests/                        # isolated behavioral/format tests
dist/<cli>/<domain>/          # generated, ignored; generate after cloning
```

There is no global skills folder. Each skill has one owning agent. Other agents
reference its unique name in metadata; the generator copies the dependency even
if its owner is not otherwise part of the selected team. It copies supporting
references/scripts/assets unchanged. Skill names are unique across the library.

Each of the 19 agents includes a focused skill; the PM owns two (20 skills total).
Common roles are PM, researcher, architect, QA and documenter. Every pack also
includes an on-demand release-manager for public-repository preparation. Domain
manifests add appropriate design, development, marketing and editorial specialists.
See [public-release agent usage](docs/public-release.md) for invocation and scope.

## Optional public skills

Designer, frontend, mobile developer and desktop developer can consult public UI UX Pro Max for relevant UI work.
Dependencies are declared beside the owning agent; their code is downloaded only
when the user asks for installation. After copying a pack into your project:

```sh
python3 .agent-team/install_public_skills.py --list
python3 .agent-team/install_public_skills.py --install
```

Installation additionally needs Node.js >=22.20 and npx; generation stays offline
and Python-only. Sources and the installer are pinned. Existing native skills
are preserved. See [public-skill dependencies](docs/public-skills.md) for preview,
single-skill installation, agent references, upstream licenses and limitations.

## Regenerate selectively

```sh
python3 scripts/generate_agent_files.py --cli claude
python3 scripts/generate_agent_files.py --project-type mobile-dev
python3 scripts/generate_agent_files.py --cli codex --agent project-manager
python3 scripts/generate_agent_files.py --check
python3 scripts/generate_agent_files.py --dry-run
```

`--agent` rebuilds every matching pack containing that role or depending on its
owned skills, including previous contributors recorded in each pack manifest. Output is deterministic: unchanged runs write
nothing. `--check` exits 1 for stale/missing output; `--dry-run` reports without
writing. Invalid input/conflicts exit 2; successful generation exits 0.

The ownership manifest tracks generated files. The generator removes obsolete
owned files within active packs. A full check flags removed project types and
preserves their folders for manual review.
Modified generated files and unmanaged files at expected output paths cause a
conflict, even for identical unmanaged files. Move the edits into maintained sources or explicitly use `--force` to
replace those generated files. Unrelated unmanaged files are preserved. Force
never means overwriting an installed target project. Source and output symlinks
are rejected. All packs are validated before the first output change.

## Shared project memory

The installed pack provides `dev-docs/docs/` for requirements, design, decisions
and guides, plus `dev-docs/dev/` for project-state, task-board and phase records.
The PM updates development state at task/checkpoint boundaries. Documenter
reconciles durable docs after acceptance. Keep these records in the target's Git.

When adopting an old project, existing populated docs and dirty changes are
preserved. Researcher clarifies goals, architect records the current system,
QA establishes an observed baseline, and documenter links maintained sources.
No historical task completion or QA approval is invented.

To switch CLI, stop the old PM/workers, merge the new native files and entry
instructions, then ask to Resume. Actual files and diffs must be reconciled with
recorded state. One active PM coordinates each project. Recorded context transfers;
live workers, private reasoning and conversations do not.

## Models and accounts

Subscription login is the default intent; authenticate separately with your CLI.
The generator does not touch credentials, switch billing, or install providers.
API usage is configurable and deliberate. See [model policy](model-policies/README.md).

Claude and Codex receive native model/effort assignments. Grok inherits the
subscription session model because per-role configuration is not verified by
this adapter. It rejects requested per-role overrides instead of silently ignoring
them; its setup guide explains session/user-level configuration. Account access
and actual fallback behavior must be checked in the CLI before a phase.

## Verification and development

```sh
python3 -m unittest discover -s tests -v
python3 scripts/generate_agent_files.py
python3 scripts/generate_agent_files.py --check
```

See [design and extension guide](docs/design.md), [manual acceptance scenarios](docs/acceptance.md),
and [validation results](docs/validation.md). Native format validation is separate
from end-to-end agent behavior. No prompt guarantees permissions enforcement,
independent review, uninterrupted operation, model availability or spending limits.

## Community and license

See the [brand guidelines](docs/brand-guidelines.md) and
[logo assets](assets/brand/README.md) for the KnitAgents identity and reusable sizes.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes and follow the
[code of conduct](CODE_OF_CONDUCT.md). Report vulnerabilities using
[SECURITY.md](SECURITY.md); never include secret values or private transcripts in
public issues. Bug/feature forms and a PR template are provided for GitHub.

Copyright 2026 Avista Shakya. Distributed under the [MIT license](LICENSE).
Every generated pack includes `.agent-team/LICENSE` and applicable
[attribution notices](THIRD_PARTY_NOTICES.md). Preserve those notices when copying
or redistributing scaffold material; your independently authored project can use
its own license. No vendor affiliation or endorsement is claimed.

See the [changelog](CHANGELOG.md) and [proposed alpha release](docs/release-draft.md).
