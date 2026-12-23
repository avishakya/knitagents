# Validation results

Executed locally on 2026-12-23. Platform: Linux, Python 3.14.4.
Installed CLIs: Claude Code 2.1.332 and Codex CLI 0.179.0. Grok is not installed.

## Initial scaffold checks

- Standard-library unittest suite: 29 cases, 28 passed, 1 skipped on Linux
  (Windows batch execution). Tests use disposable scaffold copies and no model
  inference requests. Coverage includes all 12 packs, native format parsing,
  shared-skill dependencies and consumer regeneration, stale output removal,
  modified/unmanaged-file protection, source/output symlink and traversal rejection,
  model-policy validation, no-write dry-run/check behavior, deterministic no-op
  regeneration, CRLF skill sources, Git ignore rules, and the Unix wrapper from
  a path containing spaces.
- All 12 packs generated; `--check` reports no pending writes/removals.
- Source metadata JSON and generated Codex config/agent TOML parse successfully.
- All 18 maintained skills passed the skill-creator validation utility.
- All four Claude packs passed `claude plugin validate <agent-dir> --strict --json`
  and the equivalent skill-directory command (8 native validator invocations).
  A deliberately invalid temporary agent fixture failed validation as expected.
- Codex `debug prompt-input` rendered startup context for all four domains,
  including the PM entry instructions and shared-workflow pointer. Output was
  inspected programmatically without storing or printing private user context.
- Codex's bundled model catalog contains the configured Sol/Terra identifiers
  and their requested effort levels. This does not prove subscription entitlement.

## Release-manager addition

- Library now contains 18 agents and 19 skills. Release-manager is available in
  all 12 packs, with its role checklist and skill-local readiness-report reference.
- Reran the 29-case unittest suite: 28 passed, 1 Windows-only case skipped.
- The new public-release skill passed the skill-creator validator. All eight
  Claude agent/skill directory strict validations passed after regeneration.
- Checked release-manager metadata, copied resources, Codex model/effort settings,
  and local Markdown links. All packs are current according to `--check`.
- Explicit main-session role selection is documented alongside the default PM
  entry path. No live release-manager session has been run; creating the role
  does not complete the repository's public-release prerequisites.

## Limits and checks not executed

- `codex --strict-config debug prompt-input` is unsupported in this CLI; ordinary
  `codex debug prompt-input` succeeded. This is context-loading verification,
  not proof of every native custom-agent schema or live delegation behavior.
- Grok native discovery, subscription access and actual model inheritance are
  unverified locally. Its files follow documented native locations and source
  formats; unsupported per-role model/effort emission is explicitly rejected.
- Windows batch execution and Python 3.11 were not run locally. The committed
  GitHub Actions matrix covers Python 3.11/3.14 on Ubuntu and Windows, but that
  remote workflow has not been executed from this local repository.
- No live model-driven Initialize/Adopt/Resume, QA correction cycle, or CLI
  handoff scenario has been executed. The reproducible scenarios are in
  [acceptance.md](acceptance.md). Valid prompt/config syntax does not establish
  behavioral compliance, independent QA, current prices, or account availability.
- No credentials changed, no inference requests were made, no target application
  was installed into, and no Git remote or initial commit was created.

## Public-release preparation

The user confirmed MIT, copyright Avista Shakya, and GitHub reporting. Local
release preparation was performed directly using the maintained release-manager
instructions; this supersedes the earlier role-creation-only status above.

- Automated suite: 34 cases, 33 passed and 1 Windows-only test skipped on Linux.
  Five new tests exercise detached-pack license/notice retention, propagation,
  missing/empty/symlink license rejection and cleanup of removed optional notices.
- All 12 packs regenerated with `.agent-team/LICENSE`, applicable notices and
  `license_file`/`notices_file` metadata. `--check` reports no pending changes.
- Issue-form YAML parsed and required structure checked. CI YAML parsed with
  four matrix combinations and a read-only contents token; hosted CI is pending.
- Limited offline key/token-pattern scan of 116 maintained Git-visible text files
  returned zero findings. This is not a comprehensive secret scan or IP audit;
  ignored/generated files and history were outside that snapshot's scope.
- Original community/security/contribution guidance and a draft alpha changelog,
  release description and compatibility matrix were prepared. No live agent
  workflow/handoff, Grok runtime, hosted CI or independent QA was executed.
- See [release readiness](../dev-docs/dev/release-readiness.md) for completed
  prerequisites, evidence, confirmed decisions and remaining hosted launch steps.

## Optional public-skill dependencies

- Current automated suite: 47 cases, 46 passed, 1 Windows-only case skipped.
  New tests cover scoped public manifests, detached-helper use, regeneration of
  consumers, offline modes, pinned command construction, mocked install/license
  retention, existing folders, missing/old Node, bad sources/paths, subprocess
  failures and symlink escape protection. No npm/network install ran in tests.
- Regenerated all 12 packs; nine declare optional UI UX Pro Max and the three
  content-writing packs have no public dependency. All packs carry the
  standalone helper. `--check` reports no pending output changes.
- The helper's real --dry-run succeeded against a generated Claude web pack.
  It displayed pinned skills@1.12.2 and the pinned UI UX Pro Max source commit.
- Public sources, supported-agent paths, copy mode and Node requirements were
  checked against upstream documentation/npm metadata. Actual npm execution,
  upstream resource installation, model usage and native public-skill discovery
  remain unverified. The project does not vendor downloaded public skill code.
- Claude's strict validator passed the generated web pack's agent and skill
  directories. Both modified bundled skills passed the skill-creator validator.
  The pinned upstream SKILL.md uses skill-relative script paths and its root
  license was inspected; these observations are not an installation smoke test.

## Agent skill refresh

Executed on 2026-12-23 against the working tree following commit `77fb8be`,
using Linux and Python 3.14.4.

- Updated all 19 owned skills across 18 roles using skill-creator guidance:
  more specific discovery descriptions, role-specific decision criteria and
  evidence expectations, scoped handoffs and conditional reference usage.
  Existing names, ownership, dependency metadata and invocation defaults remain.
- All 19 skill folders passed skill-creator's `quick_validate.py`. This checks
  authored format, not runtime compliance.
- Automated suite: 50 cases, 49 passed and 1 Windows-only case skipped.
- Regenerated all 12 packs; `--check` reports no pending changes. Compared 153
  generated skill/resource copies with maintained sources and checked the
  skill-relative Markdown reference links.
- Claude Code 2.1.332's strict plugin validator returned success for the generated
  web skill directory with an empty `contents` list. Checking an individual skill
  directory instead produced a missing-plugin-manifest error. These invocations
  do not establish that the updated skills were inspected by the native validator;
  no new native-discovery or live cross-CLI behavior claim is made.
- An independent agent exercised two isolated fixtures. Resume reconciliation
  kept an in-review task and its authorized phase open when the worker claimed
  completion but QA evidence was stale and documentation still differed. A
  release assessment produced only a readiness report, identified missing license
  artifacts and unsupported platform claims, and distinguished local checks from
  unavailable hosted/platform evidence. No subsequent phase or external release
  action occurred. Fixture paths substituted for generated role resources;
  these checks do not establish native delegation or live CLI handoff behavior.
