# Working in this repository

**Design the system so that reality can correct the agent.**
Put repeatable safeguards in the usual workflow so they run even when the
agent forgets.

Start with [README.md](README.md) for the user outcome and local setup.
Run `make help`. Reuse commands, tests and skills when their assumptions
still hold. For an empty project, follow the first delivery instructions
as part of the first feature.

## Before editing

- For a user interface, use [ui-craft](.agents/skills/ui-craft/SKILL.md)
  before choosing the layout or data model. Own the design and refinement.
  Aim for release quality within the requested scope on the first delivery.
- State what the user should be able to do and what must stay unchanged.
  Check the [architecture map](docs/architecture.md), relevant
  [decisions](docs/decisions.md), callers and tests. Verify current behavior
  in the implementation. Flag conflicts between observed and intended behavior.
- Inspect Git status and existing edits. Preserve unrelated work. Resolve
  reversible details independently. Escalate consequential choices with a
  recommendation and the trade-off.

## Implement

- Fix the cause at the boundary that owns it. Keep adjacent cleanup scoped to
  what the change makes obsolete. Prefer the project's existing abstractions.
- Walk the user's path through success, interruption, failure and recovery.
  Preserve saved data, defaults and preferences unless the change requires
  migration. For UI work, inspect the actual render, fix visible problems
  and verify keyboard access and where focus returns before handoff.
- Use disposable data for writes during verification. Keep secrets, local
  settings and private evidence out of version control. Confirm authority
  before destructive changes, external publication or deployment.
- Split parallel work only across independent boundaries. Agree on ownership,
  base revision and integration order. Give each writer a separate checkout,
  dependencies and outputs. Never switch or stash another worker's checkout.
  One integrator reviews the combined diff and reruns the checks.

## Verify and hand off

- Follow [verify-change](.agents/skills/verify-change/SKILL.md) for behavior
  changes. Run focused checks while iterating, then `make check`. Diagnose
  failures before modifying a guard. Never weaken or omit a valid check
  just to pass. If a guarantee changes, update its rationale and test together.
- If a confirmed defect is outside scope, report it and preserve the smallest
  safe reproducer in a test or documented steps with expected and actual
  results. Reuse existing coverage when it already demonstrates the failure.
- After a serious miss or repeated correction, [prevent a repeat](docs/hardening.md).
  Prove the change catches the mistake and accepts a valid alternative.
  [Assess readiness](docs/readiness.md) before reducing review.
- Automate recurring work when the likely savings justify upkeep. Extend
  existing tests or commands first. List new commands in `make help`.
  For recurring judgment calls, record conditions and exceptions in the
  relevant skill or decision. Retire obsolete steps while preserving
  current guarantees.
- Keep entry points, public contracts and user instructions current. Record
  durable trade-offs and useful failure lessons near the affected area. Keep
  temporary evidence in ignored `.handoff/` and skip routine success logs.
- Review staged, unstaged and new files. Report the outcome, evidence and
  gaps, including any compromise, its risk and when it can be removed.
