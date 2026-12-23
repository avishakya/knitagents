# Design and extension guide

## Source contracts

An agent folder contains `agent.json`, `instructions.md`, optional `references/`,
and owned skills. Agent metadata fields are `name` (folder identifier),
`description`, `policy` (model category), and `skills` (unique required skill names).
Names use lowercase letters/digits separated by hyphens.

Optional `external_skills` names reference public dependency definitions owned in
one role's external-skills.json. These are separate from required bundled skills;
the generator validates pinned sources and emits instructions/manifests, not
downloaded code. See [public skills](public-skills.md). `--agent` regeneration also
includes consumers of that role's public dependency definitions.

Skill sources use portable frontmatter with JSON-valued `name` and `description`
on separate lines (JSON strings are valid YAML). Keep the body focused on the
workflow; put substantial supporting material beside it. The generator accepts
this deliberately small authored subset without a YAML dependency. Third-party
skills should be reviewed and normalized to this source format before inclusion;
the generator is not a general YAML parser.

A project manifest contains `name`, `title`, and ordered `agents`. Its sibling
instructions specialize the workflow. Shared roles remain domain-neutral.
All project manifests require a PM and a nonempty title. Models are configured independently by CLI,
category, and optional role override. See the model policy guide.

## Rendering and outputs

Adapters declare native agent/skill directories, entry filename, extension and
verified capabilities. Claude emits YAML-frontmatter Markdown plus project
settings. Codex emits standalone TOML agents and a minimal model config. Grok
emits Markdown agents and native skill folders; AGENTS.md establishes the PM.
Native fields are rendered in Python; adding an adapter requires implementing
and testing its renderer, not only adding a JSON directory map.

Effective agent definitions contain their instructions and a common worker
contract, with pointers to copied role resources and native skills. The PM
definition lists the selected roster. Entry instructions distinguish main-session
PM behavior from delegated workers to prevent accidental recursive PM behavior.
The generated `.agent-team/` directory contains portable role resources, workflow,
domain guidance, pack metadata, LICENSE and applicable THIRD_PARTY_NOTICES.md.
Generation requires a nonempty root LICENSE. Notices are copied byte-for-byte;
root licensing/notice changes require regenerating all packs. Metadata points to
the copied files through `license_file` and optional `notices_file` (null when
absent). Target applications retain their own license files at the root.
The pack does not contain credentials or sessions.

All selected packs are rendered and checked for path/file conflicts before output
mutation. Ownership manifests track hashes, allow deterministic no-op generation,
and identify stale owned output. Edited output requires explicit force. Each file is replaced atomically
from its own directory. The ownership manifest is replaced last in each pack.
A disk error can leave a partial pack. Follow the recovery steps below. No target installer
is included. Existing-app merging stays reviewable and explicit.

The CLI delegates to `scripts/knit/`. Source loading resolves role ownership,
dependencies and model policy. Validation checks metadata and portable paths.
Rendering produces a mapping of paths to bytes. The generator preflights all
selected packs before mutation. The comparison CLI uses the same renderer and
never calls the writer. A manifest's `contributors` includes roster members and
owners of all required or public skills. Older manifests use recorded paths and
available source ownership. Run full regeneration during migration.

## Existing projects and CLI switches

1. Stop the prior PM and workers. Back up local work. From the scaffold run
   `python3 scripts/compare_project.py --cli codex --project-type web-dev --target PATH`
   with the intended CLI and domain. The target must exist.
2. Copy missing files including hidden directories. Merge entry instructions and
   native configuration by hand. Preserve populated `dev-docs/`, shared role
   resources, decisions and personal instructions. Inspect modified files with
   a local diff. An obsolete candidate comes from the prior roster or skill list
   for that CLI. Check current users before retiring anything.
3. Legacy packs kept `pack.json` and `public-skills.json` directly under
   `.agent-team/`, with `AGENT-TEAM-SETUP.md` at the project root. Check their
   CLI identity. Install the new copies together under `.agent-team/clis/<cli>/`
   as `pack.json`, `public-skills.json` and `setup.md`. Review local changes
   before archiving old files. Keep each CLI's metadata separate and update the
   shared helper. A matching scoped manifest takes precedence over a legacy one.
4. For a second CLI, use the same domain. Keep one shared workflow and one set
   of development records. Codex and Grok share the entry file. Verify the
   desired pack with the comparison command and review intentional differences.
   Resume from actual working files and authorization records.

JSON reports include `cli`, `project_type` and a sorted `files` array of
`path` and `status`. Status values are `identical`, `missing`, `modified`,
`merge required`, `protected`, `obsolete candidate` and `conflict`. Populated
records and intentional merges continue to return 1. A conflicting file type
or symlink returns 2. Unrelated files are outside the comparison.

## Troubleshooting

- **Interrupted generation.** Resolve the I/O error and run `--check`. Preserve
  local edits. Move conflicting files or the affected pack aside and regenerate.
  Use `--force` only after review, including for adopting byte-identical files.
- **Obsolete managed pack.** Move the old managed directory outside the CLI
  output tree after reviewing its contents. The generator leaves it intact.
- **Multiple packs.** Specify `--cli` when running the public skill helper.
  Check [interruption recovery](public-skills.md) before rerunning it.
- **No specialist discovery.** Check hidden folders and the host's project
  settings. Record fallback review as self-review and keep missing checks open.

## Extending the library

1. Add a role with a clear input/output contract and at least one useful skill.
2. Add its name to relevant project manifests and choose a model category.
3. Add domain guidance only where behavior actually differs.
4. Run tests, regenerate, check output, and perform native validation when available.

To share a skill, reference its name from another agent's metadata. Do not copy
its source into a second folder. All skill names are library-wide unique, even
across domains. Supporting files are copied as bytes; avoid source-only links
or absolute paths. Relative references inside a skill remain valid after copying.
Role-local references are available beneath `.agent-team/roles/<role>/`.

For an installed-project update, review generated changes, merge native config
and instructions, and preserve populated dev-docs. Renamed/deleted agents or
skills are removed in scaffold output only: remove their installed copies manually
after checking they are no longer used. Do not regenerate over an application.

## Compatibility boundary

The PM coordinates sequentially with one active PM. Specialists do not delegate.
Clients may load other global or compatibility-scanned instructions; inspect those
when behavior differs. Prompt-level roles are not sandboxes. Native approvals,
provider policies, model substitutions and context limits still apply. Runtime
validation must report what was observed, not infer behavior from valid syntax.
