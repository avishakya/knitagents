# GitHub Pages website plan

Status: P1–P4 complete locally; P5 (hosted publication) pending · 2026-12-24

Build a branded, single-page introduction to KnitAgents that helps visitors
understand the tool, choose a CLI and project type, and generate their first pack.
Keep the repository's Markdown guides as the detailed documentation for launch.
This plan covers design, implementation, verification, and deployment preparation.
P1–P4 are implemented and locally verified (see [validation](validation.md));
the site has not yet been pushed or published to GitHub Pages.

## 1. Destination and technical approach

Plan the initial URL as `https://avishakya.github.io/knitagents/`, following the
project-site URL pattern in [GitHub's Pages overview](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages).
This is an intended destination, not a verified live deployment. The brand's
`knitagents.com` remains a later domain option; ownership and configuration have
not been established by this work.

Use semantic HTML, CSS, and a small JavaScript module. A standard-library Python
staging script will assemble the publish directory, copy selected brand assets,
and produce roster data from the existing manifests. This suits a small static
site and keeps the project's existing Python tooling useful. Browser automation
and accessibility tooling can remain optional development dependencies.

Keep the website under `site/`, independently of `docs/` and generated CLI packs.
Publish only an assembled `_site/` directory. No backend, browser-side pack
generation, model calls, account login, or paid service is needed for this scope.
The command preview is illustrative; generation happens locally after cloning.

## 2. Audience and launch outcomes

Primary audience: developers evaluating agent teams for their CLI. Also explain
the content-writing and digital-marketing packs without implying every visitor
needs a software project.

A successful first visit should let someone:

1. Explain maintained sources → standalone team packs in one sentence.
2. Choose among Claude Code, Codex, and Grok Build and the four project types.
3. Copy a valid generation command and find prerequisites and copying instructions.
4. Understand the PM's phase authorization and Git-backed project records.
5. Find current runtime evidence, limitations, source code, and contribution routes.

Primary action: **Get started**, linking to the in-page quick start. Secondary
action: **View on GitHub**, linking to the repository. Keep those labels consistent.
Use a release/download action only when a real published release is available.

## 3. Page structure and content

| Order / anchor | Content | Visitor outcome | Maintained source |
| --- | --- | --- | --- |
| Header | Symbol + wordmark; How it works, Team, Get started, GitHub | Recognize brand and navigate | Brand guide |
| Hero | “Specialized agents. One close-knit team.”; short description; two actions; interactive pack preview | Understand the product and try a selection | README + brand guide |
| `#how-it-works` | Maintain roles → generate a pack → copy and review → authorize a phase | See the actual workflow | README + design guide |
| `#team` | Project-type selector; selected roster, role descriptions, and on-demand release-manager distinction | Understand what the team includes | Agent and project manifests |
| `#get-started` | Python prerequisite; clone, generate, copy guidance; first prompt and authorization example | Begin using a pack locally | README + adapter setup guides |
| `#compatibility` | Dated summary distinguishing generated packs, native checks, and observed runtime | Assess alpha limits | Compatibility + validation guides |
| `#documentation` | Setup, existing-project adoption, CLI switching, model policies, public skills, contributing | Reach deeper guidance | Existing Markdown guides |
| Footer | Tagline, repository, MIT license, security reporting, source revision | Find ownership and supporting information | License + repository policies |

Proposed hero description:

> Maintain specialized AI roles once. Generate a standalone team for Claude Code,
> Codex, or Grok Build, with shared project records and one authorized phase at a time.

Show the current alpha state as a short dated note near the quick start and
compatibility summary. Read the latest release/readiness records at implementation
time before choosing that wording. Avoid testimonials, invented adoption numbers,
unverified performance claims, and fake live terminal output.

The README remains the source of truth for setup. Keep the page's example short:

```sh
git clone https://github.com/avishakya/knitagents.git
cd knitagents
python3 scripts/generate_agent_files.py --cli codex --project-type web-dev
```

Explain the next manual step directly: read `codex/web-dev/README.md`, copy the
contents of `project/` including hidden folders, and merge existing configuration
and populated records. Link to the README's full example. Note the documented
Windows Python command alternatives. Show an initialization prompt followed by
`Start P1` only after the user has reviewed a plan with that phase ID.

## 4. Visual direction

Follow the [brand guidelines](brand-guidelines.md). The distinctive element is
the relationship between the wound yarn mark, maintained role sources, and the
single generated pack. Give that relationship one prominent visual treatment;
use a restrained layout around it.

| Token / element | Planned treatment |
| --- | --- |
| Main background | Deep Slate `#0F172A` |
| Preview / secondary surfaces | Indigo Ink `#1E293B` |
| Main text | Crisp Cloud `#F8FAFC` |
| Primary accent | Electric Cobalt `#3B82F6` |
| Highlight | Woven Cyan `#06B6D4` |
| Dividers | Slate 700 `#334155` |
| Headings / wordmark | Plus Jakarta Sans; Inter fallback; brand weights and tracking |
| Body | Inter or system fallback; 16–18px; line-height 1.6 |
| Commands / identifiers | JetBrains Mono or native monospace fallback |
| Layout | Centered container around 1160px; left-aligned copy; readable text columns |
| Type scale | Desktop headline 56–64px; mobile 36–40px; section headings 28–36px |

Use a dark hero with subtle gridlines behind the preview. Put the textured mark
beside the brand introduction and the simplified mark in compact navigation.
Inspect the indigo bands against the dark background; use a light logo panel
where needed. Preserve clear space and the whole trailing strand. Core cobalt
and cyan buttons should use Deep Slate labels for readable normal-size text.

The desktop hero places product copy and a compact brand composition beside the
pack preview. The preview has CLI tabs, a project selector, the resulting command,
and the selected output path. Below it, a clear horizontal workflow leads into
the team and setup sections. Use cards for parallel roles or guide links rather
than enclosing every paragraph in an identical box.

```text
Desktop
+------------------------------------------------------------------+
| KnitAgents              How it works   Team   Get started   GitHub |
+------------------------------------------------------------------+
| Yarn mark + headline         | Choose CLI / project type           |
| Short description            |                                    |
| Get started   View on GitHub  | Real command + output path + Copy  |
+------------------------------------------------------------------+
| Maintain roles  >  Generate  >  Copy and review  >  Authorize phase |
+------------------------------------------------------------------+
| Selected team and role descriptions                               |
| Quick start and first authorized phase                            |
| Compatibility evidence, documentation links, footer               |
+------------------------------------------------------------------+

Mobile: header, hero copy, actions, preview, workflow, team, setup,
compatibility, documentation, footer in one column.
```

Use user-triggered transitions only for selection and copy feedback. Respect
reduced-motion preferences. Allow command blocks to scroll internally instead
of causing page overflow. Avoid an animated typing demo that delays copying.
Self-host any selected font files with their license notices and sensible loading
fallbacks; a system-font version must remain complete if fonts do not load.

Design review before implementation: the page should be recognizable through its
yarn identity and real pack workflow without depending on generic feature grids,
decorative gradients, or a large statistic headline. Check the mobile wireframe
and actual copy before expanding the component set.

## 5. Interactive behavior and content integrity

- Default selection: Codex + Web development. Offer all three named CLIs and
  four project types, using native accessible controls or fully keyboard-operable tabs.
- Generate preview strings from allowlisted identifiers: `claude`, `codex`, `grok`
  and the existing project-type folder names. The command, output path, setup link,
  and selected roster must always agree across all 12 combinations.
- Read the roster from `project-types/*/project.json` and descriptions from
  `global-agents/*/agent.json` during staging. The CLI changes the adapter and
  path, not the project's role roster. Derive counts rather than maintaining
  independent hardcoded role and skill totals.
- Label the release-manager as on demand. Do not imply every role runs concurrently
  or that the PM authorizes future phases automatically.
- Copy only the displayed command. Announce success through an accessible status
  message; when clipboard access fails, keep selectable text and offer manual copy.
- Without JavaScript, retain the default example, complete setup guidance, links,
  and product explanation. Reveal the selector UI only when its handlers are ready.
- Keep compatibility summaries as deliberately reviewed, dated editorial content
  linked to the matrix. Do not infer runtime support from adapter capabilities.

## 6. Proposed files and asset handling

These paths are deliverables for implementation, not existing site files:

```text
site/
  index.html
  404.html
  styles.css
  main.js
  site-config.json             # public URL, title, reviewed evidence date
  assets/                     # site-specific social card; optional licensed fonts
scripts/
  build_site.py               # stages site + selected logos + roster JSON
.github/workflows/
  pages.yml                   # checks, artifact upload, gated production deploy
_site/                        # ignored staging output; sole uploaded directory
```

Copy selected files from `assets/brand/` during staging instead of maintaining a
second set of logo masters. Supply 32/64px simplified navigation assets and
appropriate textured hero sizes with explicit image dimensions. Use the favicon
and touch icons already exported. Design a finished social card from the existing
1280 × 640 canvas by adding wordmark and concise product context; keep it separate
from the reusable logo-only canvas.

Use relative URLs for site assets and in-page anchors so `/knitagents/` works.
Link detailed guides to explicit GitHub `blob/main/` URLs; a browser-relative
`../docs/` link from the deployed site will not reach repository Markdown.
Generate absolute canonical, Open Graph, social-image, sitemap, and robots URLs
from one public-site URL setting. Use explicit final directory URLs when adding
future subpages; a project-level 404 page must not rely on ambiguous relative assets.

## 7. GitHub Pages delivery

Use an Actions-based deployment with a build job and a dependent deploy job.
GitHub's [custom workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
specifies the Pages setup, artifact upload, deployment permissions, and environment.

Planned workflow behavior:

1. On pull requests, stage the site and run checks with read-only repository access.
   Do not deploy previews or production from pull requests.
2. On pushes to `main` affecting website inputs, and manual dispatch for `main`,
   build and check the same artifact. Include branding, source manifests, skill
   inventory, relevant docs, and staging/workflow files in the input filters.
3. Upload `_site/` through the Pages artifact action. Never upload the whole repo
   or generated agent packs as the website artifact.
4. Deploy only successful builds from `main`. Scope `pages: write` and
   `id-token: write` to deployment, use the `github-pages` environment, serialize
   production deployments, and expose the deployment URL in workflow output.
5. Keep the existing generator validation workflow intact. Add focused site checks
   without coupling normal pack generation to browser or font tooling.

At implementation time, verify and pin the chosen official Actions revisions.
Before publication, configure the repository's Pages source to GitHub Actions
and verify deployment environment rules. This plan does not establish the current
hosted settings or publish a site.

For a later `knitagents.com` launch, verify domain ownership, configure the domain
in repository Pages settings before DNS changes, set the appropriate DNS records,
and verify HTTPS and redirects. Update the public-site URL and recheck metadata
and paths. With custom Actions publishing, GitHub does not require or use a
`CNAME` source file for this setting. Follow the current
[custom-domain instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
at that time.

## 8. Implementation phases and acceptance

| Phase | Work and deliverables | Complete when | Status |
| --- | --- | --- | --- |
| P1 — Content and layout | Final copy, section structure, tokens, responsive HTML/CSS, logo integration | Desktop and mobile review matches the brand guide and README; no placeholder claims | Complete locally |
| P2 — Preview and staging | CLI/project controls, derived roster, command copy, asset staging, metadata | All 12 combinations agree with source; default experience works without JS | Complete locally |
| P3 — Verification | Browser checks, accessibility review, nested-path serving, link and content checks | Listed checks below pass with recorded evidence and resolved material issues | Complete locally (see [validation](validation.md)) |
| P4 — Deployment preparation | Pages workflow, artifact inspection, local handoff and launch checklist | Reviewable artifact and deployment configuration are ready | Complete locally |
| P5 — Publication | Enable/configure Pages as needed, deploy, inspect hosted URL | Homepage, assets, copy interaction, metadata, HTTPS, and 404 behavior work on host | Pending push & GitHub Pages setup |

P1–P4 are complete in the local working tree. P5 (pushing to `main`, configuring
GitHub Pages source to GitHub Actions, and verifying the live URL) remains
explicitly pending. Keep completion status tied to actual evidence.

Verification should cover:

- Native viewport widths around 360px, 768px, and 1440px; no page-level overflow;
  readable content at 200% zoom; touch-friendly controls and readable commands.
- Keyboard navigation, visible focus, a skip link, heading order, reduced motion,
  icon alt text, and selection/copy announcements. Manually inspect contrast on
  actual controls in addition to automated accessibility checks.
- All CLI/project combinations, matching rosters and output paths, clipboard
  success and rejection, and the no-JavaScript default. These behavior tests
  should exercise the rendered page rather than mirror string-building internals.
- Local serving under `/knitagents/`, internal anchors, exported asset paths,
  GitHub documentation targets, and meaningful handling of unknown URLs.
- Artifact contents, public URL metadata, real favicon/social assets, current
  alpha wording, evidence dates, and preservation of license/font notices.
- Performance targets: no framework runtime, no font dependency for usable content,
  initial transferred page assets under roughly 500KB, and mobile Lighthouse
  performance/accessibility scores around 90 or better as diagnostic targets.
  Record the tool and conditions; scores do not replace manual acceptance.

## 9. Maintenance and later scope

Update site copy when release state, supported project types, or compatibility
evidence changes. Treat source manifests and brand assets as staging inputs;
review narrative claims manually. Include the site's source revision in the
footer so a deployed page can be traced to a commit.

After the first useful landing page, consider rendered documentation, search,
downloadable release packs with provenance, or richer diagrams based on user
needs. Keep analytics, a custom domain, and extra services out of the initial
launch unless separately chosen. The first page should make the existing tool
easier to understand and start using.
