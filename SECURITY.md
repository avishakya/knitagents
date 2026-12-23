# KnitAgents security policy

## Supported versions

The project is preparing its first alpha release. There are no published stable
versions or promised long-term-support branches. Security fixes are currently
prepared on the latest maintained source. Once releases exist, this policy will
identify any supported release series explicitly.

## Report vulnerabilities privately through GitHub

Use this repository's **Security -> Advisories -> Report a vulnerability** form
when available. This is GitHub private vulnerability reporting and requires
repository administrators to enable it. Do not open public issues or PRs with
exploit details, credentials or private project information.

Include affected versions/commits, the impacted CLI/platform if relevant,
reproduction steps, expected/observed behavior and the potential impact. Redact
tokens, personal data and private transcripts. Avoid accessing or changing other
people's systems/data to demonstrate an issue.

If the private reporting button is missing, withhold sensitive details. You may
open a non-sensitive issue requesting that administrators enable private reporting.
No separate security email is configured. The private channel must be enabled
and verified before public release. See
the [GitHub setup instructions](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)
and the [release readiness report](dev-docs/dev/release-readiness.md).

Maintainers will assess reports and coordinate a fix/disclosure where appropriate.
No response-time SLA, bounty or guarantee of remediation is offered.

## Scope and operational limits

Relevant issues include unsafe generator writes, unintended source/credential
disclosure, dangerous bundled automation, and defects that compromise installed
project files. Native CLI/model services have their own reporting channels for
issues in those products. Ordinary feature requests belong in public issues.

Agent roles and skills are instructions, not a security boundary. Native approval,
sandbox, provider and account controls remain in effect. Review copied files,
third-party skills and scripts before execution. Preserve existing project config,
populated development records and uncommitted changes.

Keep real credentials in appropriate secret stores or local environment settings,
not in source, skills, issues, prompts or public development records. If a secret
is exposed, revoke/rotate it through its provider and coordinate repository cleanup;
deleting a file alone does not invalidate a leaked credential.
