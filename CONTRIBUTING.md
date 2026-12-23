# Contributing to KnitAgents

Contributions that improve reusable teams, agent-local skills, CLI compatibility,
documentation or evidence are welcome. The project is preparing its first alpha;
see [compatibility](docs/compatibility.md) and [release readiness](dev-docs/dev/release-readiness.md)
before assuming a workflow has been tested end to end.

## Before starting

Read the [code of conduct](CODE_OF_CONDUCT.md). Search existing issues and use
the feature form for substantial changes so scope can be discussed first. Report
vulnerabilities through [SECURITY.md](SECURITY.md), not a public bug report.
Do not include credentials, private prompts, proprietary project files or raw
CLI transcripts containing personal data.

## Local setup

Install Python 3.11+ and Git, then clone or fork this repository. Generation and
the automated tests require no third-party Python packages or model account.
Install/authenticate a CLI separately only when performing its native or live
checks. Live model checks consume the contributor's own account quota or billing.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/generate_agent_files.py
python3 scripts/generate_agent_files.py --check
```

On Windows, use `py -3` or `python` instead of `python3`. The root shell/batch
wrappers forward generator arguments and can be launched from other directories.

Optional local native checks use disposable projects. Run
`python3 scripts/verify_native.py --cli claude` for plugin inventory or
`python3 scripts/verify_native.py --cli codex` for startup context. The script
reports resource counts and keeps private prompt contents out of its output.
These checks do not request model inference.

## Edit the maintained source

- Roles: edit `global-agents/<role>/instructions.md` and `agent.json`.
- Skills: keep each skill in its owning agent's `skills/` folder, including its
  own references/scripts/assets. Reference shared skills by unique name.
- Public dependencies: declare pinned source/license metadata in the owning role's
  external-skills.json and reference its name with `external_skills`. Keep the
  actual downloads out of maintained source; see [public skills](docs/public-skills.md).
- Domains: edit their manifests and instructions under `project-types/`.
- CLI integration: edit adapter definitions/guides and the Python renderer.
- Shared project records: edit `templates/`, preserving Initialize/Adopt/Resume.
- Shared models: edit `model-policies/default.json`; keep personal overrides in
  the ignored local file and do not submit them.

Read the [design guide](docs/design.md) for source formats and extension rules.
Do not submit ignored generated packs. Regenerate to inspect your changes, then
submit maintained sources and relevant documentation/tests. Use `--agent <role>`,
`--cli <cli>`, or `--project-type <domain>` for focused iteration; regenerate all
packs after changing shared workflow, licensing or attribution.

LICENSE and THIRD_PARTY_NOTICES.md are copied into generated packs. Preserve
existing notices; identify any new third-party material and its source, revision,
license and redistribution requirements. By submitting a contribution, you offer
it under this project's MIT license and confirm you have the rights needed to do
so. AI-assisted contributions are welcome, but you remain responsible for their
accuracy, provenance, relevance and verification.

## Validate the change

Run checks appropriate to the change. Add meaningful tests for generator behavior
or fixed regressions; avoid tests that only match prompt wording. For agent/skill
changes, inspect the generated roles, dependencies and copied resources. When a
CLI is available, record its version and actual validation result. Mark unavailable
checks as unverified. Do not equate file parsing with live delegation or a complete
cross-CLI handoff. The [acceptance scenarios](docs/acceptance.md) define live checks.

Before opening a PR, run the commands above and review the source diff for private
data and accidental unrelated edits. If a generated file was hand-edited, move
the intended change to its maintained source before using `--force` to regenerate.

## Pull requests and review

Use the PR template to describe the concrete problem/result, affected CLIs and
domains, verification evidence, limitations and any licensing changes. Keep the
scope reviewable. Maintainers may request revisions or decline changes that
expand dependencies, impose a stack, or overstate native/runtime capabilities.
Hosted CI results supplement local checks; a workflow file alone is not evidence
that its matrix has passed. There is no guaranteed review response time.
