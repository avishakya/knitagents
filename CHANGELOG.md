# KnitAgents changelog

## Unreleased

Proposed first version: **0.1.0-alpha.1**. No tag, release date or published artifact
is claimed. The project name is **KnitAgents** with the tagline
**Specialized agents. One close-knit team.**

### Added

- Branded static GitHub Pages landing site (`site/`), stdlib staging and check
  scripts (`scripts/build_site.py`, `scripts/check_site.py`), site unit tests,
  self-hosted OFL 1.1 fonts, 1280×640 social card, and a pinned GitHub Pages
  Actions workflow (`.github/workflows/pages.yml`). Verified locally; hosted
  publication is pending.
- Read-only project comparison with text and JSON output, per-CLI metadata,
  disposable acceptance fixtures and optional native validation commands.

- Agent-local optional public-skill dependencies, a user-run installer helper and
  pinned UI UX Pro Max references for designer, frontend, mobile and desktop developers. Normal generation stays
  offline; public downloads preserve upstream licensing and existing native skills.
- A maintained library of 19 roles and 20 agent-local workflow skills.
- Twenty-five generated packs: Claude Code, Codex, Grok Build, Antigravity CLI
  and OpenCode across web, mobile and desktop development, digital marketing and
  content writing.
- A Python standard-library generator, Unix/Windows wrappers, selective generation,
  deterministic ownership manifests and protection for modified output.
- Shared Initialize, Adopt and Resume workflows; phase coordination; independent
  QA contracts; documentation reconciliation; and portable development records.
- Configurable subscription-oriented model policies and explicit Grok limitations.
- A release-manager role, public-release checklist and evidence-report format.
- MIT licensing with license/attribution propagation into generated packs.
- Contribution, conduct and security policies; issue/PR templates; compatibility
  evidence; release notes draft; and a local release-readiness report.
- Automated generator tests and a configured Ubuntu/Windows Python CI matrix.

### Changed

- Pack metadata and setup guides now live in `.agent-team/clis/<cli>/`.
  See [migration instructions](docs/design.md#existing-projects-and-cli-switches).
  Combined projects must select a CLI when running the public skill helper.
- Shared workflow instructions now link requirements to QA evidence and
  identify which results need rechecking after interrupted work.

### Fixed

- Generation rejects planned path collisions, incompatible adapters, malformed
  settings and unmanaged files with identical content. It updates ownership
  after atomic file replacements and detects removed roles and obsolete packs.
- Shared skill destinations recognize interrupted installations across CLI
  switches and check required support files before marking new installs complete.

### Known limitations

- [Compatibility](docs/compatibility.md) records demonstrated workflows and
  experimental targets. Cross-CLI runtime handoffs remain experimental.
- Private reporting needs activation on the public repository. Hosted CI passed
  at `34196dc`. A release candidate still needs its own matrix run.
