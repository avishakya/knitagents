# Public-repository release checklist

Use the deliverable and its distribution channel to determine applicability.
For a service, check deployment and rollback. For a library or template, inspect
the published package. For editorial and campaign assets, verify attribution,
claim approval and the delivery format. Apply CLI, skill and handoff checks only
to projects offering them. Use the repository host's actual reporting routes. Record each item's status and evidence in
the readiness report: complete, pending-decision, blocked, unverified, or
not-applicable with a rationale. Do not mark an item complete because a file with
the expected name exists.

| Area | Concrete preparation | Completion evidence |
|---|---|---|
| Identity | Confirm final name, purpose, description, maintainer and intended audience; update affected project references consistently | Confirmed decision and reviewed changed references |
| Naming/domain, if requested | Check matching projects and products; inspect registry/registrar evidence for requested domains; record date and uncertainty | Linked observations, not an availability guarantee or trademark clearance |
| Rights and license | Confirm ownership/provenance and user license choice; add exact standard license with appropriate attribution; retain third-party notices | License text, confirmed holder, provenance findings and notice inventory |
| Copyable output | Include applicable license/attribution in copied templates, prompts and packs; clarify that unrelated application code may use its own license as permitted by the chosen terms | Generated/copied artifact inspection and a meaningful license-propagation check |
| User prerequisites | State applicable runtime, tools, version and account prerequisites | Actual setup and generation commands plus documented access limits |
| Getting started | Demonstrate first use, adoption and safe updates for this deliverable | Reproducible example and reviewed links; no destructive blanket copy instructions |
| Contributions | Add CONTRIBUTING.md explaining source ownership, checks, build or editorial review, PR expectations and contribution licensing | Instructions match repository behavior and commands actually checked |
| Community | Add CODE_OF_CONDUCT.md using a suitable attributed policy and a real reporting route | User-confirmed or existing reporting route; no invented contact identity |
| Security | Add SECURITY.md with supported versions and private reporting instructions; inspect source and available history for secrets/private material | Documented actual route, scan scope/results, and redacted actionable findings |
| Issues/PRs | Add focused bug and feature forms plus a PR checklist covering versions and relevant context and verification evidence | Valid template structure and required context without requesting secret values |
| Compatibility | Separate static and end-to-end evidence by supported platform or format | Dated evidence matrix with explicit unverified cells |
| CI | Review automation and run appropriate local checks; inspect hosted results when a remote/run exists | Local results plus actual hosted run links, or explicit hosted-CI limitation |
| Versioning | Propose an initial version consistent with maturity; prepare changelog and release notes without overstating support | Reviewed draft tied to actual changes and known limitations |
| Publishing | Prepare the destination, file list, version, visibility and exact external actions for review | Existing applicable authorization or a concrete final authorization request |

For this scaffold, a straightforward permissive license such as MIT can be
recommended when it fits the user's goals. Recommendation is not license
selection. Do not invent an initial copyright holder or strip existing notices.

Check authoritative references when making current or legal/licensing claims:

- [GitHub repository licensing](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [MIT license](https://choosealicense.com/licenses/mit/)
- [Apache-2.0 license](https://choosealicense.com/licenses/apache-2.0/)
- [GitHub community profiles](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories)
- [GitHub private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository)
- [Contributor Covenant](https://www.contributor-covenant.org/)
- [ICANN registration lookup](https://lookup.icann.org/)

A custom domain is optional for a public repository. If researching domains,
registry no-record responses can still require registrar confirmation because
names may be reserved, premium, or subject to registration restrictions. Domain
registration and trademark rights are separate questions.
