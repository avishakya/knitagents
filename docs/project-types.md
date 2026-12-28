# Project Types Log & Pipeline

This document tracks all project types currently available in KnitAgents (with the date each was added) and candidate project types planned for future additions.

> **Maintenance rule:** When a new project type is implemented under `project-types/<name>/`, remove it from **In-Pipeline / Future Plan** and record it under **Current Project Types (Log)** with the date it was added.

Every project type includes the 6 shared core roles: `project-manager`, `researcher`, `architect`, `qa`, `documenter`, and `release-manager`.

---

## Current Project Types (Log)

| Project Type | Title | Added | Source | Specialist Roles | Notes |
| --- | --- | --- | --- | --- | --- |
| `web-dev` | Web development | 2026-12-23 (Initiation) | `914a85d` | `designer`, `frontend`, `backend` | Included at repository initiation (`project-types/web-dev/project.json`). |
| `mobile-dev` | Mobile development | 2026-12-23 (Initiation) | `914a85d` | `designer`, `mobile-developer`, `backend` | Included at repository initiation (`project-types/mobile-dev/project.json`). |
| `content-writing` | Content writing | 2026-12-23 (Initiation) | `914a85d` | `content-strategist`, `writer`, `editor`, `fact-checker` | Included at repository initiation (`project-types/content-writing/project.json`). |
| `digital-marketing` | Digital marketing | 2026-12-23 (Initiation) | `914a85d` | `marketing-strategist`, `copywriter`, `seo-specialist`, `analytics-specialist`, `designer` | Included at repository initiation (`project-types/digital-marketing/project.json`). |
| `desktop-dev` | Desktop development | 2026-12-28 | `project-types/desktop-dev/` | `designer`, `desktop-developer`, `backend` | Added `desktop-developer` role (`desktop-platform-delivery` skill), `project-types/desktop-dev/`, offline config-store acceptance fixture, and Claude Code (GLM API) runtime validation. |

---

## In-Pipeline / Future Plan

Candidate project types under consideration. Roles marked *(reused)* already exist in `global-agents/`.

### Software & Engineering

| Candidate | Scope | Proposed Specialists | Why It Fits |
| --- | --- | --- | --- |
| `backend-api` | Services, REST/GraphQL/gRPC APIs, SDKs, CLIs, libraries | `backend` *(reused)*, `api-designer` / `sdk-developer`, `security-reviewer` | Contract/schema tests, versioning, and publishing without frontend/designer overhead. |
| `data-ml` | ETL pipelines, analytics models, ML workflows, LLM evals | `data-engineer`, `ml-engineer`, `eval-specialist` / `data-analyst` | Strong fit for evidence-based QA (dataset checks, reproducibility, eval baselines). |
| `devops-infra` | IaC (Terraform/OpenTofu), CI/CD, Kubernetes, cloud ops | `infra-engineer`, `sre` / `observability-specialist`, `security-engineer` | High-stakes plan/dry-run and rollback gates align with phase authorization. |
| `game-dev` | Godot, Unity, Unreal, browser games | `game-designer`, `gameplay-programmer`, `technical-artist` / `level-designer` | Clear handoff across design spec, implementation, playtest QA, and build release. |

### Security & Quality

| Candidate | Scope | Proposed Specialists | Why It Fits |
| --- | --- | --- | --- |
| `security-audit` | Codebase hardening, threat modeling, dependency/compliance reviews | `threat-modeler`, `appsec-reviewer`, `remediation-engineer` (or `backend` / `frontend` *(reused)*) | Findings require reproducible evidence, severity grading, and independent re-verification. |

### Product, Design & Business

| Candidate | Scope | Proposed Specialists | Why It Fits |
| --- | --- | --- | --- |
| `product-discovery` | PRDs, user research synthesis, roadmaps, pre-engineering UX specs | `product-manager`, `ux-researcher`, `designer` *(reused)*, `analytics-specialist` *(reused)* | Separates discovery and prioritization cleanly before engineering phases. |
| `technical-docs` | Developer portals, API references, tutorials, migration guides | `information-architect`, `technical-writer`, `editor` *(reused)*, `fact-checker` *(reused)* | Executable code-snippet checks plus link/accuracy verification by `qa` and `fact-checker`. |
| `design-system` | Component libraries, design tokens, accessibility specs | `designer` *(reused)*, `frontend` *(reused)*, `accessibility-specialist` | Tight token/spec parity, contrast/a11y audits, and versioned package releases. |
| `business-strategy` | Market analysis, competitive briefs, grant/RFP proposals | `analyst`, `writer` *(reused)*, `editor` *(reused)*, `fact-checker` *(reused)* | Strict separation of observed facts, assumptions, and forecasts with source verification. |
