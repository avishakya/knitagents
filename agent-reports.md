# KnitAgents Full Agent Audit Report

- **Date:** 2026-12-24
- **Scope:** All 18 agents in `global-agents/`, their skills, bundled references, `external-skills.json`, `model-policies/default.json`, `project-types/*/project.json`, and alignment with `templates/workflow.md` and `templates/worker-contract.md`.
- **Automated Validation:** `python3 -m unittest discover -s tests` — **69 tests run (68 passed, 1 skipped, 0 failures)**.

---

## Executive Summary

The KnitAgents roster is cohesive, token-efficient, and disciplined about **authorization boundaries, evidence-over-claims, and role separation**. Every agent conforms to the repository schema (`agent.json`, `instructions.md`, and `skills/<skill>/SKILL.md`), maps to a valid policy tier in `model-policies/default.json`, and is wired into at least one pack in `project-types/`.

### Key Systemic Findings

1. **High baseline quality across all 18 agents:** Strong anti-hallucination rules (separating observed facts, assumptions, forecasts, and unverified checks), explicit non-authorization clauses for planning/drafting/release-prep, and crisp boundaries against self-approving QA.
2. **Low-tier (`routine`) model escalation gap:** Four agents (`researcher`, `documenter`, `writer`, `copywriter`) run on the `routine` policy (`haiku`/`low` on Claude, `gpt-6.1-terra`/`low` on Codex). Only `researcher` includes a guardrail to escalate complex synthesis when the economical model is insufficient; `writer`, `copywriter`, and `documenter` do not.
3. **`release-manager` verbosity & duplication outlier:** While 16 of 18 agents have 17-line `instructions.md` files (and `project-manager` has 28), `release-manager/instructions.md` is **73 lines** and repeats substantial guidance already in `release-manager-public-release/SKILL.md` (210 total lines across its 4 markdown files).
4. **Reference path inconsistency:** Role-level references are cited as relative paths in `instructions.md` (`references/...`), hardcoded as `.agent-team/roles/<role>/references/...` inside skills (`pm-project-intake`, `release-manager-public-release`), while skill-level references use relative markdown links (`references/...`).
5. **Minor workflow & pack-boundary gaps:**
   - `pm-project-intake` omits the 4th startup classification (`Partial records: assess and repair`) defined in `templates/workflow.md`.
   - `digital-marketing` includes `seo-specialist` and `analytics-specialist`, both of which instruct routing code/tracking changes to implementation roles, though `digital-marketing/project.json` contains no `frontend`/`backend` role.
   - `mobile-developer` does not declare optional external skill `ui-ux-pro-max`, whereas `designer` and `frontend` do.
   - `qa` has a structured `references/report-format.md` template, while `fact-checker` (also a `verification` role with a structured claim-level disposition format) does not.
   - Acronym casing typos in two headings: `# Qa` (`global-agents/qa/instructions.md`) and `# Seo Specialist` (`global-agents/seo-specialist/instructions.md`).

---

## Roster Overview Matrix

| Agent | Policy Tier | Project Types | Skills | External Skills | References | `instructions.md` Lines | Health |
|---|---|---|---|---|---|---:|---|
| `project-manager` | `coordination` | All 4 | `pm-project-intake`, `pm-phase-delivery` | — | `references/handoff-checklist.md` | 28 | Strong (minor gaps) |
| `researcher` | `routine` | All 4 | `researcher-project-discovery`, `pm-project-intake` (shared) | — | — | 17 | Strong |
| `architect` | `architecture` | All 4 | `architect-system-design` | — | — | 17 | Strong |
| `qa` | `verification` | All 4 | `qa-acceptance-review` | — | `skills/.../references/report-format.md` | 17 | Strong (minor typo) |
| `documenter` | `routine` | All 4 | `documenter-reconcile-docs` | — | — | 17 | Strong |
| `release-manager` | `execution` | All 4 | `release-manager-public-release` | — | `references/release-checklist.md`, `skills/.../references/readiness-report.md` | 73 | Thorough (duplication) |
| `designer` | `execution` | `web-dev`, `mobile-dev`, `digital-marketing` | `designer-experience-spec` | `ui-ux-pro-max` (owner) | — | 17 | Strong |
| `frontend` | `execution` | `web-dev` | `frontend-interface-delivery` | `ui-ux-pro-max` | — | 17 | Strong |
| `backend` | `execution` | `web-dev`, `mobile-dev` | `backend-contract-delivery` | — | — | 17 | Strong |
| `mobile-developer` | `execution` | `mobile-dev` | `mobile-platform-delivery` | — | — | 17 | Strong |
| `content-strategist` | `execution` | `content-writing` | `content-editorial-planning` | — | — | 17 | Strong |
| `writer` | `routine` | `content-writing` | `writer-evidence-based-drafting` | — | — | 17 | Good (policy note) |
| `editor` | `verification` | `content-writing` | `editor-structural-review` | — | — | 17 | Strong |
| `fact-checker` | `verification` | `content-writing` | `fact-checker-claim-verification` | — | — | 17 | Strong (no template) |
| `marketing-strategist` | `execution` | `digital-marketing` | `marketing-campaign-planning` | — | — | 17 | Strong |
| `copywriter` | `routine` | `digital-marketing` | `copywriter-channel-copy` | — | — | 17 | Good (policy note) |
| `seo-specialist` | `execution` | `digital-marketing` | `seo-discoverability-review` | — | — | 17 | Strong (pack/typo note) |
| `analytics-specialist` | `execution` | `digital-marketing` | `analytics-measurement-plan` | — | — | 17 | Strong (pack note) |

---

## Detailed Per-Agent Audit

### Core Agents (Included in All 4 Project Types)

#### 1. `project-manager`
- **Files:** `global-agents/project-manager/agent.json`, `instructions.md`, `references/handoff-checklist.md`, `skills/pm-project-intake/SKILL.md`, `skills/pm-phase-delivery/SKILL.md`
- **Policy:** `coordination`
- **Strengths:**
  - Clean two-skill split enforces the core boundary between intake/planning (`pm-project-intake`) and authorized execution (`pm-phase-delivery`).
  - Handles dirty working trees, interrupted phases, CLI switches, missing native delegation (sequential fallback + explicit self-review labeling), and safe skill reuse when `researcher` loads `pm-project-intake`.
  - Strong anti-hallucination guardrails (ignores `Status: uninitialized` templates and worker summaries as proof of completion).
- **Findings / Gaps:**
  - `pm-project-intake` omits the 4th startup state (`Partial records: assess and repair`) defined in `templates/workflow.md`.
  - Path to `handoff-checklist.md` is relative in `instructions.md` (`references/handoff-checklist.md`) but hardcoded as `.agent-team/roles/project-manager/references/handoff-checklist.md` in `pm-project-intake`.
  - `pm-phase-delivery` pairs *"collect the result before dispatching the next worker by default"* with *"Keep independent authorized work moving where possible"*, which could be misread as encouraging parallel fan-out instead of sequential pivoting to another unblocked task.
  - No concrete retry threshold before escalating repeated QA failures (e.g., to `architect` or the user).
  - `release-manager` delegation rules appear only in `instructions.md`, not in `pm-phase-delivery`.

#### 2. `researcher`
- **Files:** `global-agents/researcher/agent.json`, `instructions.md`, `skills/researcher-project-discovery/SKILL.md` (+ shared `pm-project-intake`)
- **Policy:** `routine`
- **Strengths:**
  - Explicitly distinguishes observed current behavior from desired changes, user requirements from recommendations, and confirmed vs. unconfirmed status.
  - Requires dated source citations for time-sensitive external claims.
  - The **only** `routine`-tier agent with an explicit model-capability escalation rule (*"Escalate complex synthesis when the economical model cannot support it rather than pretending confidence"*).
- **Findings / Gaps:**
  - No defects found. Sharing `pm-project-intake` works cleanly thanks to the researcher-specific boundary note at the end of `pm-project-intake/SKILL.md`.

#### 3. `architect`
- **Files:** `global-agents/architect/agent.json`, `instructions.md`, `skills/architect-system-design/SKILL.md`
- **Policy:** `architecture`
- **Strengths:**
  - Adapts cleanly across software and non-software domains (*"For writing or marketing, design the editorial or channel workflow rather than inventing application infrastructure"*).
  - Pragmatic ADR discipline: requires decision records for consequential choices with alternatives/rationale without forcing ADRs for trivial local details.
  - Distinguishes designing a migration or paid integration from authorization to execute it.
- **Findings / Gaps:**
  - No significant gaps. Could optionally mention reviewing contract-change proposals escalated by `backend`/`frontend` (already implied by *"specialist proposals"* in `Inputs`).

#### 4. `qa`
- **Files:** `global-agents/qa/agent.json`, `instructions.md`, `skills/qa-acceptance-review/SKILL.md`, `skills/qa-acceptance-review/references/report-format.md`
- **Policy:** `verification`
- **Strengths:**
  - High rigor: ties evidence to artifact revision + uncommitted file hashes, distinguishes parse/build checks from runtime behavior and live integrations, forbids marking skipped/unavailable checks as passes, and requires evidence before labeling a failure "pre-existing".
  - Includes a crisp, structured `references/report-format.md` with clear dispositions (`pass | fail | blocked`).
  - Explicitly forbids quietly fixing the work under review.
- **Findings / Gaps:**
  - Minor heading typo: `# Qa` in `instructions.md` (should be `# QA`).

#### 5. `documenter`
- **Files:** `global-agents/documenter/agent.json`, `instructions.md`, `skills/documenter-reconcile-docs/SKILL.md`
- **Policy:** `routine`
- **Strengths:**
  - Enforces single-source-of-truth discipline (*"Avoid copying implementation details into several documents that would need parallel updates"*).
  - Safely bounds command verification (forbids running deploy/destructive commands just to validate docs; requires labeling unexecuted instructions).
  - Explicitly supports justified `no-documentation-needed` outcomes and defers task-board/phase closure to PM.
- **Findings / Gaps:**
  - Runs on `routine` tier without a model-escalation note for complex multi-document architecture reconciliations.

#### 6. `release-manager`
- **Files:** `global-agents/release-manager/agent.json`, `instructions.md`, `references/release-checklist.md`, `skills/release-manager-public-release/SKILL.md`, `skills/release-manager-public-release/references/readiness-report.md`
- **Policy:** `execution`
- **Strengths:**
  - Exceptionally thorough governance for public releases: provenance/licensing verification, copyable-pack license propagation, secret redaction, authoritative external links in `release-checklist.md`, and clear separation between local preparation and external publication/tagging/pushing.
  - Handles both delegated (via PM) and direct-invocation modes cleanly, including unambiguous handling of ambiguous remote failures.
- **Findings / Gaps:**
  - **Size & duplication outlier:** `instructions.md` is 73 lines (4.3× the 17-line standard) and duplicates large portions of `SKILL.md` (naming research, license/attribution, direct vs. delegated coordination, publication boundaries, and readiness-report path). Trimming `instructions.md` to ~25 lines and letting `SKILL.md` + `references/` carry the procedural detail would reduce prompt bloat across all 4 project types (where `release-manager` is always bundled).
  - Hardcoded path `.agent-team/roles/release-manager/references/release-checklist.md` in `SKILL.md` vs. relative `references/release-checklist.md` in `instructions.md`.

---

### Engineering & Design Agents

#### 7. `designer`
- **Files:** `global-agents/designer/agent.json`, `external-skills.json`, `instructions.md`, `skills/designer-experience-spec/SKILL.md`
- **Policy:** `execution` | **External Skills:** `ui-ux-pro-max` (pinned to commit `d18aea91eae076fc7259ac546a4774b6c2f25752`, MIT)
- **Strengths:**
  - Covers full interaction states (entry, loading, empty, success, validation failure, recovery), accessibility (keyboard/focus, labels, contrast, reduced-motion), and gracefully adapts to static marketing/content assets without forcing interface states.
  - Clean optional external-skill integration: never auto-installs `ui-ux-pro-max` and continues smoothly if absent.
- **Findings / Gaps:**
  - No major gaps. Strong alignment with `web-dev`, `mobile-dev`, and `digital-marketing`.

#### 8. `frontend`
- **Files:** `global-agents/frontend/agent.json`, `instructions.md`, `skills/frontend-interface-delivery/SKILL.md`
- **Policy:** `execution` | **External Skills:** `ui-ux-pro-max`
- **Strengths:**
  - Catches real-world UI bugs: preserving in-progress user input, stale async responses, repeated submissions, semantic controls, keyboard/focus handling.
  - Explicitly distinguishes mocked/fixture verification from live integration verification and routes API/design discrepancies through PM.
- **Findings / Gaps:**
  - No major gaps. Well-aligned with `designer`, `backend`, and `qa`.

#### 9. `backend`
- **Files:** `global-agents/backend/agent.json`, `instructions.md`, `skills/backend-contract-delivery/SKILL.md`
- **Policy:** `execution`
- **Strengths:**
  - High engineering depth for a 26-line skill: covers validation, authorization, retries/concurrency, idempotency key persistence semantics, old/new reader schema compatibility, rollout order, recovery limits, and ambiguous external writes.
  - Strong security/authorization guardrails (no secrets in code/dev-docs; authorization required for destructive/live-data ops or paid integrations).
- **Findings / Gaps:**
  - No gaps found; arguably the tightest engineering skill in the repository.

#### 10. `mobile-developer`
- **Files:** `global-agents/mobile-developer/agent.json`, `instructions.md`, `skills/mobile-platform-delivery/SKILL.md`
- **Policy:** `execution`
- **Strengths:**
  - Mobile-specific rigor: lifecycle transitions (background/resume, process recreation), permission denial, offline/connectivity loss, distinguishing unsent vs. unknown-outcome remote actions, and explicit OS/device/simulator labeling.
  - Protects signing credentials and separates local implementation from store submission.
- **Findings / Gaps:**
  - Does not declare `"external_skills": ["ui-ux-pro-max"]` even though `designer` (in `mobile-dev`) and `frontend` (in `web-dev`) both use it for stack-specific UI/UX guidance (e.g., Flutter/React Native/SwiftUI). Worth evaluating whether `mobile-developer` should also reference it optionally.

---

### Content Writing Agents

#### 11. `content-strategist`
- **Files:** `global-agents/content-strategist/agent.json`, `instructions.md`, `skills/content-editorial-planning/SKILL.md`
- **Policy:** `execution`
- **Strengths:**
  - Task-oriented outlining (each section states the question it answers and evidence needed), distinguishes necessary vs. optional coverage for length control, and defines deliverable-specific review criteria.
- **Findings / Gaps:**
  - Clean and well-scoped. No structural defects.

#### 12. `writer`
- **Files:** `global-agents/writer/agent.json`, `instructions.md`, `skills/writer-evidence-based-drafting/SKILL.md`
- **Policy:** `routine`
- **Strengths:**
  - Strong attribution discipline: separates paraphrase, quotation, inference, and opinion; forbids fabricating citations, stats, or testimonials; flags evidence gaps in draft notes rather than disguising them as finished copy.
- **Findings / Gaps:**
  - Assigned to `routine` (`haiku`/`low` on Claude, `gpt-6.1-terra`/`low` on Codex) with no escalation guidance for complex long-form or technical writing where `routine` models may degrade in coherence or voice fidelity.

#### 13. `editor`
- **Files:** `global-agents/editor/agent.json`, `instructions.md`, `skills/editor-structural-review/SKILL.md`
- **Policy:** `verification`
- **Strengths:**
  - Distinguishes structural editing from narrow copyediting; protects citations, quotation boundaries, and qualifications during condensation; flags edits that alter factual meaning for re-verification.
  - Clearly separates editorial review from independent fact-checking and final QA.
- **Findings / Gaps:**
  - No gaps found.

#### 14. `fact-checker`
- **Files:** `global-agents/fact-checker/agent.json`, `instructions.md`, `skills/fact-checker-claim-verification/SKILL.md`
- **Policy:** `verification`
- **Strengths:**
  - Decomposes compound claims, insists on inspecting actual sources (not search snippets or secondary draft citations), checks units/population/time-period/context, and distinguishes `unverified` (inaccessible) from `unsupported`/`disputed`.
- **Findings / Gaps:**
  - Unlike `qa` (which has `references/report-format.md`), `fact-checker` specifies a structured claim-level report (`location`, `source/passage location`, `disposition`, `recommended correction`) in prose without a reusable reference template. Adding a short `references/claim-report.md` would make outputs more uniform for `pm` and `qa`.

---

### Digital Marketing Agents

#### 15. `marketing-strategist`
- **Files:** `global-agents/marketing-strategist/agent.json`, `instructions.md`, `skills/marketing-campaign-planning/SKILL.md`
- **Policy:** `execution`
- **Strengths:**
  - Outcome-first channel selection, explicit experiment design (hypothesis, comparison, primary metric, window, decision rule), attribution/sample-size honesty, and mandatory spend caps / stopping conditions for proposed paid activity.
- **Findings / Gaps:**
  - No gaps found.

#### 16. `copywriter`
- **Files:** `global-agents/copywriter/agent.json`, `instructions.md`, `skills/copywriter-channel-copy/SKILL.md`
- **Policy:** `routine`
- **Strengths:**
  - Ties copy promises to actual landing-page/product reality, requires hypothesis-driven test variants (not superficial word swaps), preserves claim qualifications when shortening, and forbids invented urgency/scarcity/testimonials.
- **Findings / Gaps:**
  - Assigned to `routine` policy without an escalation rule for nuanced brand-voice or regulated-claims copywriting.

#### 17. `seo-specialist`
- **Files:** `global-agents/seo-specialist/agent.json`, `instructions.md`, `skills/seo-discoverability-review/SKILL.md`
- **Policy:** `execution`
- **Strengths:**
  - Sharp technical distinctions: source markup vs. rendered behavior vs. search-engine canonical selection; forbids inventing keyword volumes or promising rankings; scopes structured data to visible content.
- **Findings / Gaps:**
  - Minor heading typo: `# Seo Specialist` in `instructions.md` (should be `# SEO Specialist`).
  - **Pack boundary note:** Routes code/configuration changes *"through PM and the responsible role"*, but `digital-marketing/project.json` does not include `frontend` or `backend`. In standalone `digital-marketing` packs, code changes must be documented as external implementation handoffs.

#### 18. `analytics-specialist`
- **Files:** `global-agents/analytics-specialist/agent.json`, `instructions.md`, `skills/analytics-measurement-plan/SKILL.md`
- **Policy:** `execution`
- **Strengths:**
  - Rigorous metric definitions (population, numerator/denominator, time window, source, segments), event contracts (trigger, properties, deduplication, consent/PII minimization), data-quality checks (duplicates, time zones, filtering, sample coverage), and explicit caution against confusing before/after with causation.
- **Findings / Gaps:**
  - **Pack boundary note:** Same as `seo-specialist` — outputs event validation cases and instrumentation proposals for implementation roles, which do not exist in the standalone `digital-marketing` pack.

---

## Prioritized Recommendations

| Priority | Target | Recommendation |
|---|---|---|
| **P1** | `project-manager` | Add `Partial records: assess and repair` to `pm-project-intake/SKILL.md` to match `templates/workflow.md`; clarify sequential pivoting on blockers and add a QA retry escalation rule in `pm-phase-delivery/SKILL.md`. |
| **P2** | `release-manager` | Trim `release-manager/instructions.md` (73 lines → ~25 lines) by removing procedural guidance duplicated in `release-manager-public-release/SKILL.md`. |
| **P2** | `writer`, `copywriter`, `documenter` | Add a one-line `routine`-tier escalation guardrail (matching `researcher/instructions.md`) for complex synthesis/drafting, or consider promoting `writer`/`copywriter` to `execution` where brand voice or long-form quality is primary. |
| **P3** | `qa`, `seo-specialist` | Fix heading capitalization: `# Qa` → `# QA` and `# Seo Specialist` → `# SEO Specialist`. |
| **P3** | `project-manager`, `release-manager` | Standardize how role-level `references/*.md` paths are referenced between `instructions.md` and `SKILL.md`. |
| **P3** | `fact-checker` | Add a compact `skills/fact-checker-claim-verification/references/claim-report.md` template mirroring `qa`'s `report-format.md`. |
| **P3** | `mobile-developer` | Decide whether `mobile-developer` should optionally declare `"external_skills": ["ui-ux-pro-max"]` for parity with `designer` and `frontend`. |
| **P3** | `seo-specialist`, `analytics-specialist` | Clarify that when no engineering implementation role is present in the active pack (e.g., standalone `digital-marketing`), code/tracking changes are delivered as external implementation specs through PM. |

---

## Addendum 2026-12-28: `desktop-developer`

Added after the 18-agent audit above (roster is now 19 agents and 20 skills). Audit details are in the desktop-dev skills audit; summary below.

| Agent | Policy Tier | Project Types | Skills | External Skills | References | `instructions.md` Lines | Health |
|---|---|---|---|---|---|---:|---|
| `desktop-developer` | `execution` | `desktop-dev` | `desktop-platform-delivery` | `ui-ux-pro-max` | — | 17 | Strong (runtime-tested on Claude Code GLM API) |
