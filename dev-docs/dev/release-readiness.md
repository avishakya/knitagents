# KnitAgents public-release readiness

## Current assessment, 2026-12-23

**The repository is public. The proposed 0.1.0-alpha.1 release remains blocked.**
The [GitHub repository](https://github.com/avishakya/knitagents) tracks main.
Remote and local HEAD matched at `34196dc` before this update. No remote Git tags
were returned. This assessment covers the local changes based on that commit.
The earlier preparation snapshots below are retained for historical evidence.

| Area | Result | Remaining action |
|---|---|---|
| Private reporting | Blocked. The [repository reporting endpoint](https://api.github.com/repos/avishakya/knitagents/private-vulnerability-reporting) returned disabled | An administrator must enable and verify the private reporting route before release |
| Community and issue forms | Both local issue forms parsed with unique field IDs. Public form requests redirected to sign-in | Verify signed-in form rendering and administrator content reporting |
| CI | [Four baseline jobs passed](https://github.com/avishakya/knitagents/actions/runs/51308167054) | Verify the same jobs on the actual release candidate |
| Generation and distribution | 63 tests passed locally, one Windows skip. All 12 packs match, license and notices included | Recheck the candidate's source, provenance and generated inventory |
| Optional skills | Disposable installs passed for the three CLI targets | Native use remains unverified |
| Workflow | Codex web P1 completed. Content-writing adoption preserved staged and unstaged changes | Keep untested combinations and cross-CLI handoffs experimental |
| Release | [Draft](../../docs/release-draft.md) updated. No tag or publication made by this work | Review candidate evidence and obtain applicable authorization for release actions |

See [current validation](../../docs/validation.md) for commands, versions and
limits. Earlier claims about missing remotes, test counts and pending baseline
CI below have been superseded.

## Historical local preparation

## Assessment

- Date: 2026-12-23.
- Scope: implement local public-release prerequisites for this scaffold.
- Assessed state: local main branch, no commits/HEAD or remote; maintained files
  are untracked. Generated packs and personal model overrides are ignored.
- Confirmed name: KnitAgents.
- Confirmed tagline: Specialized agents. One close-knit team.
- Suggested repository slug: knitagents; GitHub owner/destination pending.
- Proposed version: 0.1.0-alpha.1; no tag, release date or publication is claimed.
- Confirmed license/holder: MIT, copyright 2026 Avista Shakya. The user explicitly
  confirmed the license and name during this preparation.
- Confirmed reporting preference: GitHub; no separate email address configured.
- Intended destination/visibility: a public GitHub repository; owner/slug not selected.
- Overall result: local preparation complete; pending destination decisions
  and hosted setup/verification before public launch.

## Checklist evidence

| Item | Status | Evidence | Remaining action |
|---|---|---|---|
| Identity | complete locally | User confirmed KnitAgents and its tagline; README, templates and release draft updated | Confirm the GitHub owner/destination before publishing |
| Domain | not-applicable | A custom domain is optional; no domain bought or claimed available | Research/register only if separately requested |
| Rights/license | complete for current inventory | Confirmed holder; [LICENSE](../../LICENSE); [notice inventory](../../THIRD_PARTY_NOTICES.md) | Recheck provenance for new contributions; this is not an independent legal audit |
| Copyable output licensing | complete | All 12 packs contain exact license/notices under .agent-team; detached-copy tests pass | Regenerate all packs after root notice changes |
| User prerequisites/setup | complete locally | [README](../../README.md), per-pack setup guides and verified generation commands | Account-specific model access remains a user/CLI check |
| Contribution guidance | complete | [CONTRIBUTING.md](../../CONTRIBUTING.md) covers source edits, tests, notices and PR expectations | Apply the documented process on GitHub |
| Community policy | complete locally | Original [code of conduct](../../CODE_OF_CONDUCT.md), GitHub content/admin/support reporting paths | Enable and verify repository-admin reported content after remote creation |
| Security reporting | complete locally | [SECURITY.md](../../SECURITY.md) defines GitHub private reporting and support scope | Enable/verify private vulnerability reporting on GitHub before public launch |
| Source/privacy review | complete within stated scope | Limited offline key/token-pattern scan: 116 maintained Git-visible text files, zero findings | Rescan final source/commit before publishing; no comprehensive scanner or history audit was performed |
| Issue/PR templates | complete locally | Two issue forms parsed and structurally reviewed; [PR template](../../.github/PULL_REQUEST_TEMPLATE.md) | Confirm hosted form rendering when the GitHub repository exists |
| Compatibility documentation | complete | [Matrix](../../docs/compatibility.md) separates static/native/live evidence | Update evidence after each new runtime/platform result |
| Live workflows/handoffs | unverified | [Acceptance scenarios](../../docs/acceptance.md) supplied; no live model test executed | Run scenarios before claiming end-to-end support, or explicitly retain alpha limitations |
| CI | unverified on host | [Workflow](../../.github/workflows/validate.yml) parses; read-only contents token; 4 Ubuntu/Windows Python combinations configured | Run hosted matrix and inspect actual results |
| Version/release notes | complete as draft | [Changelog](../../CHANGELOG.md) and [release draft](../../docs/release-draft.md) | Review final version and remove draft status only when actually released |
| Publishing | pending-decision | No remote, tag, push, visibility change or release created | Confirm destination and authorize exact external actions after review |

## Verification

Environment: Linux, Python 3.14.4, Claude Code 2.1.332, Codex CLI 0.179.0.
Grok is unavailable locally.

| Check | Command/tool | Actual result |
|---|---|---|
| Automated suite | python3 -m unittest discover -s tests -v | 34 cases: 33 passed, 1 Windows-only case skipped |
| Pack regeneration | python3 scripts/generate_agent_files.py | All 12 packs updated with legal notices, setup text and metadata |
| Current generated output | python3 scripts/generate_agent_files.py --check | All 12 packs current; zero writes/removals |
| License retention | Detached-copy and propagation tests | Exact root license/notices retained outside the scaffold; missing/empty/symlink license rejected; notice updates/removal handled |
| Issue forms | Local YAML parser plus structural checks | Both forms parse with unique IDs and expected GitHub field types |
| CI configuration | Local YAML parser | Push/PR events, read-only token and four matrix combinations verified; not a hosted run |
| Source key/token patterns | Offline scan of Git-visible maintained text | Zero findings in 116 files; patterns covered private-key headers, GitHub/AWS/provider/Slack tokens |
| Earlier native evidence | [Validation record](../../docs/validation.md) | Claude strict folder validation and Codex startup context previously passed; no live delegation evidence |

The source/privacy scan preceded this report and the final validation-doc update.
Its file count describes that snapshot. It excluded generated/ignored files and
has no history coverage because the repository has no commits. No secret values
or private CLI context were printed or stored in this report.

The work was performed directly using the maintained release-manager instructions.
It was self-reviewed and automatically checked; no independent QA agent or native
release-manager session was executed. Static checks do not certify prompt behavior.

## Changes and decisions

Added the license and notice inventory, contributor/conduct/security policies,
issue/PR templates, changelog, compatibility matrix, draft release description and
this project's dev-docs index/readiness record. Updated README, release usage,
design/setup instructions and CI permissions. The generator now requires a
nonempty root LICENSE, copies license/notices into packs and records their paths.
Five regression tests cover distribution of that material. Regenerated all packs.

Confirmed user decisions are the KnitAgents name and tagline, MIT, Avista Shakya
as copyright holder, and GitHub reporting. No domain registration, GitHub identity
or remote URL was inferred from brainstorming. Known live-runtime, Grok, Windows and minimum-Python gaps remain
explicit in the matrix and alpha release notes.

## Final handoff

Next: choose the GitHub owner/destination, review the local source, then
authorize the exact commit/remote/push/publication actions desired. Once a remote
exists, enable private vulnerability reporting and reported content, verify issue
forms, and inspect hosted CI. A publication request should identify the destination,
visibility and proposed version. This report is evidence of preparation, not
authorization to publish, tag, spend money or register a domain.

## Subsequent optional-public-skills update

On 2026-12-23, added agent-local external dependency definitions and references,
an optional user-run installation helper in every pack, source/install pinning,
upstream license retention, and documentation for Node/npx requirements. UI UX
Pro Max is optional for designer/frontend; normal generation stays offline.

The latest suite has 47 cases: 46 passed and 1 Windows-only case skipped. All
12 packs are current, and the actual dry-run command succeeded. Installer tests
mock npm/network; third-party installation, public-skill discovery and live usage
are not verified. The earlier 116-file source scan describes the earlier snapshot,
not a fresh scan of these additions. Review the updated source before publication.
This update does not resolve the pending remote, reporting-settings or
hosted verification actions above. See [public skills](../../docs/public-skills.md).
