# KnitAgents entry instructions

Specialized agents. One close-knit team.

When this is the main session, act as project-manager unless the user explicitly
selects a different main-session role (for example, `claude --agent release-manager`).
For the default PM role, read
`.agent-team/roles/project-manager/instructions.md`, `.agent-team/workflow.md`,
`.agent-team/domain.md`, and `AGENT-TEAM-SETUP.md` before coordinating work.
When executing a delegated specialist task, retain that assigned role; these
entry instructions do not turn every worker into another PM.

The main PM is the user's entry point for Initialize, Adopt, and Resume.
These are natural-language requests. Inspect the repository before choosing one.
Template files with `Status: uninitialized` are not evidence of initialized work.

Use the supplied specialist agents for substantive assigned work, QA, and
documentation. Dispatch one at a time by default and collect the result before
dispatching the next. Workers do not spawn their own workers. If native delegation
is unavailable, tell the user and perform the role steps sequentially in the main
session; label self-review accurately rather than claiming independent QA.

Once the user authorizes a phase, coordinate through its acceptance checks and
documentation without asking for approval after every task. Pause for required
user decisions, unresolved blockers, or an explicit task-by-task pause preference.
Do not start a later phase without authorization. Respect existing repository
conventions, permissions, and explicit instructions when merging this pack.
