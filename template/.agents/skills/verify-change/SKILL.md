---
name: verify-change
description: Plan and run verification for a behavior change or regression fix, including independent review of high-risk changes. Use before claiming a feature works.
---

# Verify a change

1. Write down the observable result and one thing that must stay unchanged.
   Pick the cheapest check that would fail if each claim were wrong. Run
   targeted unit tests only for changed pure logic (parsers, math, state
   transitions, edge cases) — treat them as local checks, not proof that the
   system works.
2. Exercise the real boundary (integration test, contract check against real
   serialized payloads, or invoking the actual built entry point) using fresh
   fixtures and isolated files, ports and caches. Wait for a readiness signal
   with a timeout and clean up on failure too. Avoid real user data, paid
   services and production writes. Never mock failure boundaries (database,
   network, filesystem, serialization, subprocesses, third-party APIs) just to
   get a green check.
3. Run a negative control: confirm the check actually fails when the bug is
   present (reproduce the symptom before editing, or introduce the regression
   in a disposable copy) so tautological tests cannot slip through. For a
   recurring manual check, run both the manual check and the regular suite
   against the broken copy; if only the manual check catches it, add the
   smallest stable case to the suite when cheap enough to run routinely.
4. Inspect the test diff for brittle change-detector tests that mirror
   implementation internals, assert mock call counts, or mock away the
   boundary under test.

| Change | Useful evidence | Common blind spot |
| --- | --- | --- |
| Command or API | Run the built entry point with valid and rejected input. Check output, status and side effects. | Source-only tests miss packaging errors. |
| UI | [Inspect the running UI](../ui-craft/SKILL.md) at first use and on return. Try the action, cancellation and retry. Verify focus and saved state. Keep the final renders. | A screenshot misses broken interactions. Browser checks miss native integration. |
| Persistence | Load an older fixture, interrupt a write, reopen and compare data. | A successful save can still lose prior state. |
| Refactor | [Compare builds](../../../docs/hardening.md) on identical cases, including defaults and errors. | Both builds can share the same defect. |
| Reusable procedure | Run the documented command on another case from a clean copy. | A script in `.handoff/` disappears on clone. |
| Verification rule | In a disposable copy, break the behavior and check the diagnostic. Restore and rerun. Try another valid solution if the rule could exclude it. | A test can mistake a layout choice for a requirement. |

5. Run the canonical `make check` after the last relevant edit rather than
   relying on a hand-picked unit-test runner. It records a source-freshness
   receipt in `.handoff/check.receipt` and fails if files change mid-run. Run
   `sh scripts/receipt.sh verify` before handoff to confirm no later edit
   invalidated the run. For multi-step acceptance journeys, record contract
   evidence with `scripts/evidence.sh` (`start`/`pass`/`finish`) and verify
   freshness with `make evidence`. Before cutting a candidate or PR, run
   `make release-check` on a clean `HEAD` to rehearse `make setup && make check`
   from an isolated `git archive` with a scrubbed environment. For failures,
   capture the smallest reproducer. Compare the same command and environment on
   the base before calling a failure pre-existing. Record flaky results honestly.
6. For irreversible, high-impact or cross-cutting changes, use an independent
   verifier or fresh reviewer session whose job is to try to break the fix
   across real boundaries and reject claims backed only by mocked unit tests.
   Give the reviewer the revision, constraints and fixture, leaving them free
   to choose the probe. Keep acceptance probes outside the patch. Report
   missing independent coverage.
7. Report requested behavior, regressions and rule compliance separately using
   explicit status labels: `CHECKED` (automated code checks passed on current
   source), `EXERCISED` (a manual path ran on the current build), `VERIFIED`
   (covered user outcomes were proven across real boundaries on the current
   build), `FAILED` or `BLOCKED`. Mocked unit tests never earn `VERIFIED`.
   Never claim an earlier run covers later edits. Include the revision or dirty
   state, raw commands and outputs, skipped checks, and — when an environment
   prevents hitting a real boundary — what was verified, what was not and what
   could still break in production. If work pauses, leave the next action and
   reproduction steps in `.handoff/`.
