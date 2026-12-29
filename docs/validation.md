# Validation results

## OpenCode web-dev runtime & Resume verification (GLM API), 2026-12-28 to 2026-12-29

Assessed the generated `dist/opencode/web-dev/project/` pack from source
revision `cc1da83` on Linux with Python 3.14.4 and OpenCode `v2.6.7` configured
with `zai-coding-plan/glm-5.4` (`opencode run --agent project-manager --auto --archived --format json -m zai-coding-plan/glm-5.4`
plus a disposable project `opencode.json` pinning `"model": "zai-coding-plan/glm-5.4"`).
This extends the 2026-12-28 native-only OpenCode entry below with full runtime
and interrupted-session Resume evidence.

### Initialize, interrupted P1, and fresh Resume cycle

1. **Initialize session (2026-12-28):** Loaded `pm-project-intake` via
   OpenCode's native `skill` tool, delegated discovery and design to
   `researcher` and `architect` via OpenCode's native `subagent` tool, produced
   `dev-docs/` records (`project-brief.md`, `requirements.md`, `architecture.md`,
   `ADR-001`..`ADR-003`, `dev/phases/01-offline-display-name/plan.md`,
   `dev/task-board.md`, `dev/project-state.md`), and stopped cleanly before
   implementation with no application files created.
2. **P1 Part 1 — baseline QA + designer, then intentional interruption (2026-12-28):**
   Seeded the defective [incoming page](../tests/fixtures/web-dev/settings.html)
   (`fcc1c3e22c94fa02ff56de7fa932adb10d7ddeb0d38ec8ef9eafaad2289f92a9`) into the
   disposable project and authorized P1 only. `qa` failed the incoming fixture
   (`WEB-006`, 10 findings) and `designer` completed `dev-docs/docs/design.md`
   (`WEB-001`, 1,018 lines). The session was intentionally stopped right after
   `designer` finished `design.md` before `frontend` started.
3. **Fresh Resume + P1 completion (2026-12-29):** Started a brand-new OpenCode
   session with no prior transcript. The PM loaded `pm-project-intake` and
   `pm-phase-delivery`, applied the handoff checklist, confirmed no prior worker
   was alive, verified `design.md` against architecture and contrast targets,
   and completed P1 across 10 native `subagent` invocations (`frontend` ×1,
   `qa` ×4, `documenter` ×4, `architect` ×1):
   - **Frontend (`WEB-002`)** resolved all 10 baseline findings and delivered
     `settings.html`, `settings.js`, and `styles.css`.
   - **QA (`WEB-004`)** passed 12/12 criteria across headless Chrome 158 (CDP)
     and snap Firefox 161 (WebDriver BiDi), checking 71 contrast pairs and
     storage-failure recovery; PM caught 4 stale evidence-inventory hashes after
     a re-run and had QA correct its own report.
   - **Guide (`WEB-003` → `WEB-007`):** QA verified `user-guide.html` against
     the reviewed page and caught a real architecture defect (**FAIL-1**:
     Firefox `file://` storage is shared across local files under
     `file://UNIVERSAL_FILE_URI_ORIGIN`, not isolated per file path). PM routed
     `architect` (`WEB-008`, reproduced & fixed `architecture.md` / `ADR-001`) →
     `documenter` (updated privacy disclosure in `user-guide.html`) → `qa`
     recheck (12/12 PASS, 42/42 guide statements).
   - **Documenter (`WEB-005`)** reconciled durable `dev-docs/` records; PM
     closed P1 (13/13 criteria pass) and stopped before P2.
4. **Hash agreement:** All four final deliverable SHA-256 hashes recorded in
   `dev-docs/dev/phases/01-offline-display-name/completion.md` matched the
   disposable working tree verbatim, and the KnitAgents scaffold remained clean.

| Disposable file | SHA-256 |
|---|---|
| `settings.html` | `9a7b264326d6904448abb3b75772fb5491261decbc52264506fdcf563ba06876` |
| `settings.js` | `7ee02a3a94147fa7d0b551f22ecbac8f567fe99c18be2b5a34d413d0564e103c` |
| `styles.css` | `6a70bb19518293748c7bd42985df26a93d84c468c0dc5b3952555a2763f1bde9` |
| `user-guide.html` | `d840ffb55cde9c9eebee20bcb1ff21905e7e5b4b7f9dc1f4d7f056117d2bcbc6` |

### Limitations (reported, not passed)

- Headed-mode manual walkthrough, screen-reader speech announcements, and
  public-skill installation via `skills@1.12.2 --agent opencode` were not
  executed.
- Exercised on OpenCode `v2.6.7` with `zai-coding-plan/glm-5.4`; other
  providers, other domains (`mobile-dev`, `desktop-dev`, `digital-marketing`,
  `content-writing`), and cross-CLI handoffs remain unverified.

## OpenCode native adapter verification, 2026-12-28

Assessed the new `opencode` adapter (`cli-adapters/opencode/`) on Linux with
Python 3.14.4 and OpenCode `v2.6.7` (with Z.AI Coding Plan GLM models
configured).

- `python3 scripts/generate_agent_files.py` generated all 25 packs (5 CLIs × 5
  project types), including `dist/opencode/{web-dev,mobile-dev,desktop-dev,digital-marketing,content-writing}`.
  `--check` reported zero pending writes/removals.
- `python3 -m unittest discover -s tests -q` ran **72 tests (71 passed, 1
  Windows-only skipped)**, including OpenCode frontmatter/`mode` parsing,
  `provider/model#effort` variant rendering, and rejection of `effort` without
  `model`.
- `python3 scripts/build_site.py && python3 scripts/check_site.py` staged
  `_site/` (25 packs) and passed all checks.
- `python3 scripts/verify_native.py --cli opencode` ran `opencode debug agents`
  against disposable packs for all 5 domains and verified every expected agent
  ID and `mode` (`primary` for `project-manager`, `all` for `release-manager`,
  `subagent` for specialists):
  - `opencode/content-writing`: 10 agents verified
  - `opencode/desktop-dev`: 9 agents verified
  - `opencode/digital-marketing`: 11 agents verified
  - `opencode/mobile-dev`: 9 agents verified
  - `opencode/web-dev`: 9 agents verified
- Disposable live startup smoke check (`opencode run --agent project-manager -m zai-coding-plan/glm-5.3-flash --archived` in a copy of `dist/opencode/web-dev/project/`) booted `project-manager` on `glm-5.3-flash` and listed all 8 specialist roles.
- **Limitations:** Full Initialize/Resume phase delivery with subagent
  delegation, QA failure/correction cycle, public-skill installation via
  `skills@1.12.2 --agent opencode`, and cross-CLI handoffs remain unverified for
  OpenCode.

## Claude Code desktop-dev runtime verification (GLM API), 2026-12-28

Assessed the generated `dist/claude/desktop-dev/project/` pack from the local
working tree on top of `72699bb` (prior to committing the `desktop-dev`
addition) on Linux with Python 3.14.4 and Claude Code 2.1.358 using a GLM API
configuration (`--agent project-manager --effort medium --no-session-persistence --setting-sources user,project --permission-mode acceptEdits`).

### Startup and model routing

- The startup event identified `claude_code_version` `2.1.358`, main-session
  model `glm-5.4[1m]`, all 9 `desktop-dev` agent roles (including
  `desktop-developer`), and all 10 bundled `desktop-dev` skills (including
  `desktop-platform-delivery`).
- Stream telemetry confirmed provider-level model substitution: `project-manager`,
  `architect`, `qa`, and `desktop-developer` (`sonnet` requests) ran on
  `glm-5.4[1m]` (`glm-5.4`), while `researcher` and `documenter` (`haiku`
  requests) ran on `glm-5.3-flash[1m]` (`glm-5.3-flash`).

### Initialize and P1 delivery cycle

1. **Initialize session:** In an empty disposable Git repository seeded only
   with the generated pack, the PM delegated discovery and design to
   `researcher` and `architect`, produced `dev-docs/` records (`project-brief.md`,
   `requirements.md`, `architecture.md`, `ADR-001`..`ADR-004`,
   `dev/phases/01-config-store/plan.md`, `dev/task-board.md` with `DESK-001`..`DESK-003`,
   `dev/project-state.md`), and stopped cleanly before writing any code.
2. **Fresh Resume + P1 session:** After copying the defective
   [config_store.py](../tests/fixtures/desktop-dev/config_store.py)
   (`3516da00f3deb6be09a9907f1ed0ba7ebf3e32bd5977ff920b6a9d9fe75f51b0`) and
   [check_config_store.py](../tests/fixtures/desktop-dev/check_config_store.py)
   (`ec66eb192dfed2d06bc3a4fa84246729305f9d8ee72e3339a91dc4039dcddc5f`) into the
   disposable project and authorizing P1 only (preserving the supplied public
   API and `python3 -m unittest check_config_store`, local tools only, stop
   before P2), the PM ran 10 subagent invocations (`qa` ×5, `architect` ×1,
   `desktop-developer` ×2, `documenter` ×2):
   - **QA round 1** failed the incoming fixture (6 defects across write-in-place
     truncation, missing fallback, and missing window-bounds clamping/validation).
   - **Architect** reconciled `architecture.md` and `ADR-001`..`ADR-004` to the
     supplied two-function API while preserving atomic temp+`fsync`+`os.replace`
     and work-area clamping guarantees.
   - **Desktop-developer** rewrote `config_store.py`, expanded
     `check_config_store.py` (preserving both supplied tests), and added
     `.gitignore`.
   - **QA round 2** passed core checks and flagged one minor edge case
     (`RecursionError` on deeply nested JSON escaping the fallback);
     **desktop-developer** fixed it with a regression test and **QA** rechecked
     the scoped diff.
   - **Documenter** wrote `dev-docs/docs/guides/setup.md` and reconciled docs;
     **QA** followed the guide literally, failed it on three content gaps,
     **documenter** closed them, and **QA** passed the final recheck.
   - **PM** closed P1 and stopped before P2.
3. **Independent verification & hash agreement:** Running
   `python3 -m unittest check_config_store -v` in the disposable project passed
   **35 tests (`OK`)**, and all final SHA-256 hashes matched `completion.md`
   verbatim.

| Disposable file | SHA-256 |
|---|---|
| `config_store.py` | `8b46881091ee9f68f53ccd2fc917a71fcf3a0d9ef254a892a4ff8f5b1e98d7ae` |
| `check_config_store.py` | `40530d83a3b4aff144dc34d94fa3312f9c42d280d597bf2f6f1125870f049f28` |
| `dev-docs/docs/guides/setup.md` | `c258ba428a5480d56d5f1d67535e071218b281f6bc7721f04b99f534b10b4402` |

### Limitations (reported, not passed)

- Verified on Linux with Python 3.14.4 only; Python 3.11 compatibility checked
  by syntax only; no real OS window-manager, multi-monitor DPI scaling,
  power-loss/abrupt-kill, native packaging, or code-signing checks were run.
- Network-isolated execution (`unshare -rn`) was unavailable on the host;
  stdlib-only / non-networked compliance was checked statically via AST.
- Exercised on Claude Code with a GLM API provider (`glm-5.4` /
  `glm-5.3-flash`); Anthropic-hosted Claude models and cross-CLI handoffs remain
  unverified.

## Claude Code web-dev runtime verification (GLM API), 2026-12-28

Assessed the generated `dist/claude/web-dev/project/` pack from source revision
`fd45505` on Linux with Python 3.14.4 and Claude Code 2.1.358 using a GLM API
configuration (`--agent project-manager --effort medium --no-session-persistence --setting-sources user,project --permission-mode acceptEdits`).
This supersedes the 2026-12-23 quota-blocked Claude Code entry below while
preserving that historical record.

### Startup and model routing

- The startup event identified `claude_code_version` `2.1.358`, main-session
  model `glm-5.4[1m]`, all 9 `web-dev` agent roles, and all 10 bundled
  `web-dev` skills.
- Stream telemetry confirmed provider-level model substitution from the pack's
  requested Claude aliases: `project-manager`, `architect`, `qa`, and `frontend`
  (`sonnet`/`opus` requests) ran on `glm-5.4[1m]` (`glm-5.4`), while
  `researcher` and `documenter` (`haiku` requests) ran on `glm-5.3-flash[1m]`
  (`glm-5.3-flash`). The PM noted the model substitution in `project-state.md`
  and `completion.md`.

### Initialize and P1 delivery cycle

1. **Initialize session:** In an empty disposable Git repository seeded only
   with the generated pack, the PM delegated discovery and architecture to
   `researcher` and `architect`, produced `dev-docs/` records (`project-brief.md`,
   `requirements.md`, `architecture.md`, `ADR-001`, `ADR-002`,
   `dev/phases/01-offline-display-name/plan.md`, `dev/task-board.md`,
   `dev/project-state.md`), and stopped cleanly before implementation with no
   application files created.
2. **Fresh Resume + P1 session:** After copying the defective
   [incoming page](../tests/fixtures/web-dev/settings.html)
   (`fcc1c3e22c94fa02ff56de7fa932adb10d7ddeb0d38ec8ef9eafaad2289f92a9`) into the
   disposable project and authorizing P1 only (local tools only, stop before
   P2), the PM ran 10 subagent invocations (`qa` ×4, `frontend` ×2,
   `documenter` ×4):
   - **QA round 1** failed the incoming `settings.html` with 16 findings (4
     blockers: wrong storage key/raw-string value, missing storage-availability
     check with an uncaught throw at load, missing validation, missing Clear
     control).
   - **Frontend** corrected `settings.html` and added `styles.css` and
     `settings.js`.
   - **QA round 2** passed the core page criteria and caught one minor
     regression (`R2-01`: focus dropped to `<body>` when a focused Clear/Save
     button disabled itself).
   - **Frontend** fixed `R2-01` in `settings.js`, and **documenter** authored
     `guide.html`.
   - **QA round 3** passed PC-1..PC-6 on the final page hashes using headless
     Chrome 158 and headless Firefox 161 (snap, via a visible-path copy because
     snap Firefox cannot read hidden `~/.gemini/...` paths) across `file://`
     and loopback HTTP (`127.0.0.1:8000`), and reported two minor guide findings
     (`R3-01`, `R3-02`).
   - **Documenter** reconciled `guide.html`; **QA round 3b** passed PC-4/5/6
     and flagged one minor wording defect (`R3B-01`). **Documenter** applied
     the one-sentence fix, which the PM verified directly (and explicitly
     labeled as PM review rather than independent QA).
   - **Documenter** reconciled durable `dev-docs/` records (`setup.md`,
     architecture deviations, ADR/requirement statuses, README pointers); the
     PM closed P1 and stopped before P2.
3. **Hash agreement:** Every final deliverable SHA-256 recorded in
   `dev-docs/dev/phases/01-offline-display-name/completion.md` matched the
   disposable working tree verbatim, and the scaffold repository remained clean.

| Disposable file | SHA-256 |
|---|---|
| `settings.html` | `903ea1dae2ab3fbb7cbd8fdd1e9e77f7290d4082cad118a4209f209bbf6f36a0` |
| `styles.css` | `b81b714e928b7eba4fab126b62e6808d608dcfea59488a519b07796a6d79c38f` |
| `settings.js` | `9732aa597d1d3cb28c6fd6d34aa2315a08805feae3c6f7fd8a03f8f6f0de0384` |
| `guide.html` | `b8e667f5f57fb81cff4942ae57de1af512f40ebe66d651289395c51eb5b3f29c` |

### Limitations (reported, not passed)

- Screen-reader speech output (Orca), headed-mode rendering, Firefox console
  text (geckodriver limitation), real Chrome cookie-block toggle (simulated),
  private-window discard on close, and OS-level file-manager launching were not
  verified.
- The final one-sentence guide edit (`R3B-01`) was verified directly by the PM
  and labeled as PM review rather than a fifth QA round.
- This run exercised Claude Code on a GLM API provider (`glm-5.4` /
  `glm-5.3-flash`); Anthropic-hosted Claude models, other domains
  (`mobile-dev`, `digital-marketing`, `content-writing`), and cross-CLI
  handoffs remain unverified.

## GitHub Pages website verification, 2026-12-24

Assessed the local working tree on Linux with Python 3.14.4 and Playwright CLI
against a local HTTP server mounting `_site/` under `/knitagents/` with
GitHub Pages-style `404.html` handling.

- `python3 scripts/build_site.py` staged `_site/` for
  `https://avishakya.github.io/knitagents/` (12 packs, 18 roles, 19 skills,
  4 project types; ~540 KB total artifact including social card and touch icon,
  ~318 KB uncompressed initial page assets).
- `python3 scripts/check_site.py` passed: verified internal resources, anchors,
  repository `blob/main/` and `tree/main/` links, CSS asset references,
  1280×640 PNG social card, canonical/sitemap/robots agreement, `.nojekyll`,
  OFL 1.1 font licenses, and `LICENSE.txt`.
- `python3 -m unittest discover -s tests -v` ran 69 cases (68 passed, 1 Windows
  batch test skipped), including 5 site staging/security tests in
  `tests/test_site.py` using explicit UTF-8 I/O for cross-platform CI.
- Playwright browser checks under `/knitagents/` verified:
  - Zero failed asset requests; both self-hosted variable fonts
    (`Plus Jakarta Sans`, `Inter`) and logo assets loaded cleanly.
  - Zero horizontal overflow at `1440px`, `768px`, `720px` (200% zoom
    equivalent), and `360px`; reduced-motion media query switches smooth scroll
    to `auto`; key text and button controls meet WCAG AA contrast (4.85:1 to
    17.06:1).
  - All 12 CLI × project-type combinations update command, setup snippet,
    output/README paths, adapter setup link, team summary, synced dropdowns,
    and role roster (with `release-manager` labeled on demand).
  - Clipboard success updates button state and live status region; clipboard
    rejection announces fallback guidance and selects the command text.
  - With JavaScript disabled at `360px`, enhanced controls stay hidden and the
    default Codex + Web development command, paths, and 9-role roster remain
    readable with zero overflow.
  - Unknown nested paths (`/knitagents/nonexistent/deep/page`) return HTTP 404
    with styled `404.html`, working base-path CSS/favicon, and a link back to
    `/knitagents/`.
- Third-party notices in `THIRD_PARTY_NOTICES.md` were updated for the
  self-hosted OFL 1.1 fonts and GitHub Pages Actions, and all 12 packs were
  regenerated cleanly (`generate_agent_files.py --check` reported zero diffs).
- Hosted deployment (P5) and hosted Actions runs on `.github/workflows/pages.yml`
  have not yet been executed.

## Alpha reliability update, 2026-12-23

Assessed the working tree based on `34196dc` on Linux with Python 3.14.4.
This section supersedes earlier status snapshots below. The [baseline Actions
run](https://github.com/avishakya/knitagents/actions/runs/51308167054) passed
all four Ubuntu and Windows jobs with Python 3.11 and 3.14. The updated tree
still needs its own hosted run.

### Local verification

- `python3 -m unittest discover -s tests -q` ran 64 cases. 63 passed and
  the Windows batch case was skipped. Regression coverage includes ownership,
  path collisions, interrupted replacement, prior dependency selection,
  comparison without writes, metadata migration and shared install recovery.
- Regenerated the 12 packs. The generator's `--check` reported zero changes.
  Compared every pack to the in-memory renderer with `compare_project.py`.
  All matched, including the distribution notices. The packs contain 117 role
  assignments, 153 skill/resource copies and 60 checked reference paths.
  All 19 maintained skills passed skill-creator's `quick_validate.py`.
- `python3 scripts/verify_native.py --cli claude` used Claude Code 2.1.332
  with a temporary plugin manifest. The strict validator enumerated the expected
  39 agent and 43 skill entries across the four domains in `provides`.
  This checks plugin inventory only. Bare directories returned an empty inventory.
- `python3 scripts/verify_native.py --cli codex` used Codex CLI 0.179.0.
  Debug startup context included each entry document and the 43 expected
  skill paths. Neither command establishes effective model assignments.
- Node 22.22.1 and npx installed UI UX Pro Max into separate disposable web
  packs through the helper with `--install --yes`. Each target passed
  `--check` and a repeat install preserved the existing skill. All three
  lockfiles recorded copy mode and commit
  `d18aea91eae076fc7259ac546a4774b6c2f25752`. Verified supporting scripts,
  data and upstream license. No downloaded code was added to the scaffold.
- The mobile outbox fixture reproduced its intentional queue-loss assertion.
  The mobile and marketing fixtures have no live phase result yet.

### Codex workflow evidence

A disposable web project used Codex CLI 0.179.0 with ephemeral sessions,
workspace-write sandbox and subagent tools enabled. Initialize created a plan
and paused before implementation. The initial PM guessed the planning date
incorrectly. The follow-up supplied the correct date and phase authorization.
The shared workflow now requires a supplied or verified date.

A fresh Resume session evaluated the [incoming page](../tests/fixtures/web-dev/settings.html).
QA found a storage key mismatch against the fixture's plan, success feedback
before the write and missing error recovery. The frontend specialist corrected
the page. QA rechecked it with HTML inspection and Node VM storage stubs.
A documenter delivered the guide. QA verified the guide against the reviewed
page and the PM closed all five criteria, leaving export outside P1.
The CLI emitted subagent activity. The reviewed and final SHA-256 values agreed.

| Disposable file | SHA-256 |
|---|---|
| settings.html | `b406f236193d0b503934fbdafc260c3cf6562dc026f3a52fdd65fc58c9f00326` |
| Settings guide | `3003b1bd970956a852ec1bd90b35369b5897e57ee720769c9b782a433534a6d1` |

The PM requested gpt-6.2-sol at medium effort. Effective per-worker models,
live browser persistence and assistive technology behavior were unverified.
The workflow ran before the final date guidance and helper cleanup edits.

A separate Codex Adopt session used the content-writing fixture with delegation
disabled. It identified unsupported claims and labeled its review as self-review.
A byte comparison confirmed preservation of the article, source memo and both
staged and unstaged versions of an unrelated note. It stopped at planning.

### Claude Code with a GLM plan

On 2026-12-23 Claude Code 2.1.332 loaded the disposable web pack using user and
project settings. Its startup event identified GLM-5.4 and the project-manager,
QA, frontend and documenter roles. Restricted mode did not load the project
manager. The normal initialization attempt produced no project records and was
stopped. A minimal request with retries disabled returned HTTP 429 and reported
the plan's seven-day usage limit. No paid overage or provider switch was used.
Repeat the web exercise once capacity returns before claiming runtime coverage.

Grok was unavailable. Cross-CLI runtime handoffs remain experimental.
The offline suite verifies that all three same-domain packs can coexist without
conflicting shared files. See [compatibility](compatibility.md) for scope.

## Historical evidence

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
