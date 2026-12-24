# KnitAgents attribution and third-party material

KnitAgents' maintained generator, agent instructions, bundled workflow skills,
templates and documentation are distributed under the accompanying MIT license,
copyright 2026 Avista Shakya. They were developed with AI assistance. This notice
records the current inventory; it does not establish exclusive rights in AI output
or replace review of future contributions.

No third-party Python packages, external skill implementations, or external
runtime services are bundled in the current source tree. Generation and website
staging use the Python standard library. Documentation links to external manuals;
those manuals are not redistributed by this scaffold. The MIT license text is the
standard published license, with the confirmed holder and year substituted.

The static website under `site/` self-hosts two unmodified Latin variable WOFF2
fonts from Google Fonts under the SIL Open Font License 1.1 (not copied into
generated agent packs):

- Plus Jakarta Sans, copyright 2020 The Plus Jakarta Sans Project Authors
  (`site/assets/fonts/plus-jakarta-sans-latin.woff2`, license in
  `site/assets/fonts/plusjakartasans-OFL.txt`)
- Inter, copyright 2020 The Inter Project Authors
  (`site/assets/fonts/inter-latin.woff2`, license in
  `site/assets/fonts/inter-OFL.txt`)

Download and license URLs are recorded in `site/assets/fonts/sources.json`, and
both full OFL 1.1 license files are copied into the published website artifact.

Optional dependency metadata references UI UX Pro Max
(https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), declared MIT upstream,
and the user-run helper invokes the separately downloaded skills CLI
(https://github.com/vercel-labs/skills). Their implementations are not bundled
in this source tree. Installed third-party skills retain their original terms;
the helper saves the pinned upstream license inside each newly installed skill.

The CI and GitHub Pages workflows reference GitHub's official Actions
(`actions/checkout`, `actions/setup-python`, `actions/upload-pages-artifact`,
`actions/configure-pages`, and `actions/deploy-pages`). Those actions run through
GitHub Actions and are not copied into generated packs or the website artifact.
Their source and terms remain with their respective upstream repositories:

- https://github.com/actions/checkout
- https://github.com/actions/setup-python
- https://github.com/actions/upload-pages-artifact
- https://github.com/actions/configure-pages
- https://github.com/actions/deploy-pages

Claude Code, Codex, Grok Build and their models/services are separate products.
Their names identify compatibility targets; their software, credentials and
subscriptions are not included. No vendor affiliation or endorsement is claimed.

When adding third-party code, skills or assets, record the source, revision,
license, attribution and redistribution obligations here, and retain the required
notices alongside the material. This project's license does not relicense
third-party material.

The generator copies this notice and LICENSE into each pack's `.agent-team/`
directory. Preserve applicable notices when redistributing copied scaffold
material. Your independently authored application or content can have its own
license; copying this scaffold does not require licensing that separate work MIT.
