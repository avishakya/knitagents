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
All project manifests require a PM. Models are configured independently by CLI,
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
and identify stale owned output. Edited output requires explicit force. Generation
is preflighted, not a filesystem transaction: an OS/disk error during writes can
leave partial output; rerun generation after resolving it. No target installer
is included. Existing-app merging stays reviewable and explicit.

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
