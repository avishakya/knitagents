# KnitAgents brand identity and logo guidelines

Version 1.0 · December 2026 · Alpha release preparation

**Specialized agents. One close-knit team.**

This is the repository's maintained branding guide. It combines the supplied
“KnitAgents — Brand Identity & Logo Guidelines” (December 2026) with the two
supplied wool-ball logos. Only those two logo variants belong to this identity.
The product descriptions below align with the current [README](../README.md).

| Quick reference | Standard |
| --- | --- |
| Brand name | KnitAgents, with this capitalization and no space |
| Domain | `knitagents.com` |
| Repository | `https://github.com/avishakya/knitagents` |
| Primary mark | Textured wool ball, at 64px and above |
| Compact mark | Simplified wool ball, below 64px; optional at larger UI sizes |
| Core colors | Indigo Ink `#1E293B`, Electric Cobalt `#3B82F6`, Woven Cyan `#06B6D4` |
| Voice | Technical, pragmatic, precise, transparent |
| Assets | [Asset directory and export instructions](../assets/brand/README.md) |

## 1. Positioning and messaging

KnitAgents maintains specialized AI roles in one source library and compiles them
into deterministic, standalone packs for Claude Code, Codex, and Grok Build.
Pack generation uses Python's standard library without external Python packages.
Installed teams share project records that users keep in Git.

The library currently contains 18 specialized agents and 19 focused skills.
It supports web development, mobile development, digital marketing, and content
writing. Common roles include project-manager, researcher, architect, QA,
documenter, and an on-demand release-manager, alongside domain specialists.
These counts describe this version; verify them before repeating them in new copy.

Use this short description:

> Maintain agents once. Generate a specialized team for Claude Code, Codex, or
> Grok Build, with shared project memory and standalone packs.

Use this longer description when implementation detail helps:

> Maintain specialized AI roles once. Compile them into deterministic,
> standalone packs for Claude Code, Codex, or Grok Build, with no external Python
> dependencies for generation and shared Git-backed project records.

Keep claims scoped. Deterministic generation describes pack files; it does not
promise deterministic model behavior. Standalone packs do not require this
checkout after copying, but the chosen CLI still needs separate installation
and authentication. Optional public-skill installation has separate dependencies.
Shared memory means maintained project files, not transferred live sessions.
Use the [compatibility report](compatibility.md) for tested runtime coverage and
the [release-readiness report](../dev-docs/dev/release-readiness.md) for status.

### Voice in practice

Write as a careful developer explaining a tool to another developer. Use direct
verbs, exact commands, concrete outcomes, and observed evidence. Explain trade-offs
and remaining limitations. Keep the craft metaphor in the identity and occasional
headlines; instructions should use ordinary technical language.

| Context | Example |
| --- | --- |
| Product introduction | “Maintain agents once. Generate a team for your CLI.” |
| Setup | “Generate a pack, then copy its project files, including hidden folders.” |
| Phase authorization | “Review the plan, then authorize a phase with `Start P1`.” |
| Verification | “All 12 packs generate locally. See compatibility for tested runtime coverage.” |
| Recovery | “Review the conflicting files, move edits into maintained sources, then regenerate.” |

Avoid unsupported claims such as guaranteed correctness, universal compatibility,
fully autonomous delivery, or enforced spending limits. Update release language
when the documented release state changes. Name the supported CLIs accurately;
do not imply vendor affiliation or endorsement.

## 2. Logo concept and analysis

The mark is a rounded ball of yarn, built from crossing diagonal bands in Indigo
Ink, Electric Cobalt, and Woven Cyan. Negative space separates the wraps. A single
strand exits at the bottom and curves to the right.

The wound ball represents a single maintained library of agents, skills, project
types, adapters, and model policies. The outgoing strand represents compilation
into standalone CLI packs and work proceeding one authorized phase at a time.
The woven bands connect the name to a recognizable craft motif.

| Variant | Supplied image | Visual character | Intended use |
| --- | --- | --- | --- |
| Textured, primary | Image #1 | Repeated braided V-shaped stitches across the colored wraps and trailing strand; dimensional shading | Medium and large placements where the stitch detail survives |
| Simplified, secondary | Image #2 | Smooth bands without internal stitches; the same wrap layout, palette, silhouette, and trailing strand | Small icons and compact UI |

| Textured master | Simplified master |
| --- | --- |
| ![Textured KnitAgents wool-ball logo](../assets/brand/masters/knitagents-logo-textured.png) | ![Simplified KnitAgents wool-ball logo](../assets/brand/masters/knitagents-logo-simplified.png) |

Both supplied files are **1024 × 1024 RGBA PNGs with transparency**. The gray
visible in their previews is not an opaque background. Both retain shading and
partially transparent edge pixels. The simplified image is a raster rendering
with smooth bands; no editable vector master was supplied. Its apparent flatness
does not make it an SVG.

The extra stitch detail gives the primary mark its craft character, but will
merge at small sizes. The simplified variant removes that detail while keeping
the distinctive silhouette. At 16px even its many bands and gaps can soften;
inspect the favicon at native size in its actual background before publishing.
The exports preserve the supplied artwork rather than inventing a new micro mark.

## 3. Logo usage

### Variant selection and placement

Use the textured version at **64px and above**. Use the simplified version
**below 64px**, including sizes between 48px and 64px. A 64px navigation mark may
use either variant when the textured version loses clarity on the actual display.
Select by displayed CSS size, not the number of pixels in a retina asset: a
128px file shown at 32 CSS pixels still needs the simplified artwork.

Place the symbol to the left of the KnitAgents wordmark. Preserve the supplied
orientation so the trailing strand leads toward the text. Keep the whole strand
visible, including in circular avatar crops. Wordmark and symbol remain separate
elements unless a finished lockup is deliberately produced.

### Clear space and scaling

Let **D** be the diameter of the round yarn ball, excluding the trailing strand.
Keep at least **0.25 × D** of empty space outside the complete mark on every side,
including beyond the strand's tip. Measure from the artwork, not the PNG canvas.
For a horizontal lockup, keep that space around the combined symbol and wordmark.

The supplied masters include transparent margins. Square exports retain the full
source canvas and add a 5% inset on each side; this gives the visible mark the
required breathing room without cropping. The listed export sizes describe the
canvas; the visible ball is smaller. Do not add another mandatory 25% padding to
an already padded export. Account for that padding when visually aligning a mark.

The textured version's minimum print width is **0.75in / 19mm**, measured across
the visible mark. Use the simplified version below that and inspect a printed
proof. A 1024px raster source is not resolution-independent: calculate effective
print resolution from the placed artwork size before large-format use.

### Backgrounds and treatments

Use clean backgrounds: Deep Slate `#0F172A`, Indigo Ink `#1E293B`, white `#FFFFFF`,
or Crisp Cloud `#F8FAFC`. Preview the actual artwork on each background. Indigo
strands have limited separation from dark surfaces; prefer a light background
or a white monochrome version when the silhouette becomes unclear.

The supplied guidance permits all-white `#FFFFFF` on dark and all-slate `#0F172A`
on light monochrome artwork. These treatments are permitted specifications;
monochrome source files are not included in the supplied or resized assets.

- Keep proportions locked and scale the mark uniformly.
- Preserve the wrap arrangement, colors, negative spaces, and complete strand.
- Keep nearby text and graphics outside the clear space.
- Avoid rotation, skew, stretching, recoloring, outlines, added heavy shadows,
  neon glow, and busy photographic backgrounds.
- Preserve the supplied shading in raster exports; do not add further effects.

## 4. Digital sizes and available exports

These are project asset targets from the supplied guidelines, not claims about
current platform upload requirements. PNG exports are available now; SVG needs
an actual vector master rather than a raster image wrapped in an SVG container.

| Surface | Canvas / display target | Variant | Available delivery |
| --- | --- | --- | --- |
| Browser favicon | 16 × 16 | Simplified | PNG; 16px frame in ICO |
| Bookmark / tab icon | 32 × 32 | Simplified | PNG; 32px frame in ICO |
| Terminal / compact badge | 48 × 48 | Simplified | PNG; 48px frame in ICO |
| Sidebar / navigation | 64 × 64 | Textured or simplified | Both PNGs |
| Retina UI / documentation | 128 × 128 | Match displayed size | Both PNGs |
| Apple touch icon | 180 × 180 | Textured | Transparent PNG; opaque light and dark PNGs |
| App / launcher icon | 192 × 192 | Match displayed size | Both PNGs; no maskable-icon claim |
| Hero / presentation mark | 256 × 256 | Textured | Both PNGs |
| GitHub avatar | 400 × 400 or 512 × 512 | Textured | Both sizes, both variants |
| README / social canvas | 1280 × 640; 256px logo tile | Textured | Light and dark logo-only PNG canvases |
| Master | 1024 × 1024 | Both | Original PNGs and separately padded exports |

The opaque 180px touch icons place the original source canvas inside a 20px
inset on white or Deep Slate. Existing transparent space adds further room
around the visible yarn. They are separate from the transparent 180px exports.

The social canvases contain a centered logo tile and background only. They are
starting assets for future compositions; add a wordmark and context-specific
copy before treating them as finished promotional cards. No font is baked into
these canvases. Master originals are unchanged; all derived files are separate.

## 5. Color palette

Use these exact values for UI fills, text, borders, and new brand compositions.
The supplied raster logos include lighting and texture, so their individual
pixels naturally vary from the nominal palette. Do not sample shaded logo pixels
to redefine the UI palette.

| Role | Name | Hex | Usage |
| --- | --- | --- | --- |
| Primary dark | Deep Slate | `#0F172A` | Dark backgrounds; primary text on light |
| Brand core | Indigo Ink | `#1E293B` | Secondary dark surfaces; yarn bands |
| Primary accent | Electric Cobalt | `#3B82F6` | Brand accent, actions, active states; yarn bands |
| Highlight accent | Woven Cyan | `#06B6D4` | Highlights, badges, QA indicators; yarn bands |
| Supporting accent | Amethyst Indigo | `#6366F1` | Secondary CLI tags and agent-role pills |
| Neutral light | Crisp Cloud | `#F8FAFC` | Light backgrounds; text on dark |
| Light border | Slate 200 | `#E2E8F0` | Light-mode dividers and 1px card borders |
| Dark border | Slate 700 | `#334155` | Dark-mode dividers and 1px card borders |
| White | White | `#FFFFFF` | Light backgrounds; reversed wordmark |
| Muted text | Slate 500 | `#64748B` | Tagline and secondary copy where legible |

### Readable color combinations

Accent assignment alone does not guarantee readable text. Use Deep Slate on
light surfaces and Crisp Cloud on dark surfaces for body copy. Cobalt and cyan
are suitable accents on Deep Slate. On white, core cobalt and cyan are too light
for normal-size text at a 4.5:1 contrast target. Use dark text with an accent
underline or marker instead. A cobalt or cyan button should use Deep Slate text
when normal-size text needs that target; white button labels need a separately
checked treatment. The accent-colored wordmark is a logo treatment, not a body
text pattern.

Pair QA colors with explicit text such as “Passed” and a recognizable icon.
Distinguish CLI tabs and agent roles through labels and selected-state styling
as well as color. Check muted text, focus indicators, and UI boundaries against
the actual adjacent surface. The slate borders are visual dividers; interactive
controls may need a stronger boundary or additional shape cues.

## 6. Typography and wordmark

| Use | Typeface | Weight / treatment |
| --- | --- | --- |
| Wordmark and headings | Plus Jakarta Sans; Inter alternative | 700 or 600; tracking `-0.02em` |
| Body and documentation | Inter | 400; line-height `1.6` |
| Code, CLI commands, role badges | JetBrains Mono; Geist Mono alternative | Regular or medium; preserve exact identifiers |
| Tagline | Heading/body sans family | Uppercase display option; tracking `0.05em`; Slate 500 where readable |

Set the wordmark as **Knit** in bold, Deep Slate on light or white on dark,
followed immediately by **Agents** in medium weight, Electric Cobalt. Keep the
name as one accessible text string: `KnitAgents`. Do not insert a visible space.
The display tagline may read `SPECIALIZED AGENTS. ONE CLOSE-KNIT TEAM.`;
the normal prose form remains “Specialized agents. One close-knit team.”

Use these fallback stacks when implementing a website:

```css
:root {
  --font-heading: "Plus Jakarta Sans", "Inter", system-ui, sans-serif;
  --font-body: "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", "Geist Mono", ui-monospace, monospace;
}
```

No fonts or completed wordmark files are bundled with the logo exports. Arrange
font loading and applicable font notices when implementing the website. Repository
Markdown can use its renderer's default fonts; do not bake documentation into images.

## 7. Website, documentation, and diagrams

For `knitagents.com`, use a Deep Slate hero with subtle 1px gridlines. Pair the
wordmark with a CLI pack preview showing a real command:

```sh
python3 scripts/generate_agent_files.py --cli codex --project-type web-dev
```

Use clean, flat cards with 1px slate borders, compact agent-role pills, and
pill-style tabs labeled Claude Code, Codex, and Grok Build. Keep interactive
previews keyboard accessible and label illustrative output. In product copy,
connect claims to current documentation rather than implying untested outcomes.

Use readable Mermaid-style diagrams for the source-to-pack workflow:

```mermaid
flowchart LR
    A[Roles and skills] --> V[Validate sources]
    B[Project types and model policies] --> V
    C[CLI adapters and templates] --> R[Render in memory]
    V --> R
    R --> G[Preflight and generate]
    G --> P[Standalone CLI packs]
    P --> M[Git-backed project records]
```

Use `alt="KnitAgents"` when the mark alone identifies the brand. When the same
name appears immediately beside the mark in one link, use empty alt text for the
decorative image to avoid duplicate announcements. Keep commands as selectable
text and provide text equivalents for diagrams.

## 8. Asset maintenance

The [asset README](../assets/brand/README.md) lists paths, regeneration steps,
and export limitations. The [manifest](../assets/brand/manifest.json) records
dimensions, purpose, variant, and SHA-256 for each delivered asset. Original
masters are copied byte-for-byte from the supplied images. Future artwork changes
should update the masters deliberately, regenerate derivatives, and be reviewed
at real display sizes on light and dark backgrounds.

Keep this guide and the asset inventory together. The supplied December 2026
guidelines define the visual direction; this document clarifies the actual raster
asset format, sizes between 48px and 64px, clear-space accounting, readable accent
usage, and the distinction between exports and future vector or wordmark artwork.

Copyright 2026 Avista Shakya. Repository licensing is recorded in [LICENSE](../LICENSE).
