# {name}

{purpose}

## First delivery

This is a new project. Start with one observable user outcome. Read
[AGENTS.md](AGENTS.md) and run `make help` for the command list. The starter
needs Make and a POSIX shell. No application stack has been selected.

For an app, begin with [the UI workflow](.agents/skills/ui-craft/SKILL.md).
Deliver the requested journey end to end, including visual design, recovery
and repeat use. Resolve routine design questions yourself. Finish your own
rendered review and corrections before presenting the result.

1. Choose the smallest suitable toolchain. Record its versions and install steps
   here, commit the appropriate lockfile and provision the same tools in
   [CI](.github/workflows/check.yml). Extend `.gitignore` for generated files.
2. Replace the failing rule in [Makefile](Makefile) with separate recipes.
   Make setup repeatable. Give run a safe local default. Build before testing
   built outputs. Remove irrelevant targets and update help. Include applicable
   formatting, lint, type checks and real boundary or smoke checks (not only
   mocked unit tests) in `make check` without modifying files.
3. Exercise one success and one meaningful failure through the real entry point.
   Verify the test catches a deliberate break in a disposable copy. Run
   `make setup && make check` from a fresh checkout of the change. Before the
   first commit, use a clean temporary copy of all intended files, including
   new ones, without build outputs or local settings. Both local and hosted
   checks fail deliberately until the commands are wired.
4. Replace this section with prerequisites, a runnable example, expected output,
   a focused test command and any platform limits. Update the
   [architecture map](docs/architecture.md) and record significant
   [decisions](docs/decisions.md).

## Maintaining behavior

Use `make compare` for behavior-preserving changes. For a recurring failure,
keep a [reviewed example](docs/hardening.md) in `make check`. Use the
[readiness assessment](docs/readiness.md) when deciding which workflows
agents can handle independently.
