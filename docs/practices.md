# What carries over from Term2, Branchwork and Legacis

These are source paths in the local repositories. The review used Term2 at
`c9162109f` and Branchwork at `c61662a` as reference points. Branchwork had
local edits to its Makefile and README. The Legacis references below use its
two recorded rounds on Numeral.js and accounting.js. Generated projects
run independently of all three repositories.

| Practice | Evidence in the source repositories | Adaptation |
| --- | --- | --- |
| Give agents a short route into the code | Term2’s `CLAUDE.md` imports `AGENTS.md`. Its `docs/architecture/layers.md` follows a message across owners. Branchwork’s `AGENTS.md` routes interaction changes to `DESIGN.md`. | [One instruction file](../template/AGENTS.md) links to a map of one real user path. Grow domain guides as the product grows. |
| Protect decisions users depend on | Branchwork’s `DECISIONS.md` explains which actions need a review dialog. `ui/src/design.test.ts` exercises interactions and prints a focused reproduction command. | Record confirmed trade-offs with a reason and a check. Review cancellation, recovery and saved state along with success. |
| Verify the claim at the right boundary | Term2’s `.agents/skills/verification/SKILL.md` asks what would disprove a claim. Branchwork’s `.agents/skills/verify-branchwork/SKILL.md` separates browser and desktop evidence. | [Verification guide](../template/.agents/skills/verify-change/SKILL.md) pairs each kind of change with a concrete probe and a blind spot. |
| Separate concurrent writers and test data | Term2’s `AGENTS.md` describes builds replacing artifacts while tests read them. Branchwork’s `tests/native_linux_smoke.py` isolates settings. | Give writers independent outputs, build before testing and run destructive scenarios only on disposable fixtures. |
| Keep checks reproducible | Term2’s `scripts/run-ci-lane.mjs` exposes CI locally. Branchwork’s `Makefile` and `.github/workflows/desktop.yml` cover different scopes. | [CI](../template/.github/workflows/check.yml) calls the same setup and check targets as developers. Document extra platform requirements. |
| Test the checks | Term2’s `scripts/prove-checks.sh` expects a specific failure. `scripts/gates/rules.mjs` explains remedies. | The [starter tests](../tests/test_start.py) deliberately break an example in a disposable directory and check the reason. |

## How interface decisions evolved

The [first screens](ui-study/first-screens.html) reveal decisions that
belong before implementation. A list of identical conversation titles
needs better data. A patch squeezed by toolbars needs a different layout.
Neither problem is solved by a consistent palette.

The generated [agent guide](../template/AGENTS.md) and
[README](../template/README.md) route UI work to
[ui-craft](../template/.agents/skills/ui-craft/SKILL.md) before choosing
components or storage. The agent anticipates the owner's likely questions,
builds the full requested journey and reviews the running result before
handoff. [The history](ui-study/README.md) and
[first deliveries from three new briefs](ui-study/first-delivery.html)
show where this judgment helps and what still needs checking.

## What Legacis changes

In `evidence/results.md`, first-round smaller-model attempts passing every
requirement rose from 5/18 to 8/18. Requested behavior fell from 13/18 to
10/18. Architecture violations fell from 10 to 1. The transfer repository
lost two full successes. In `evidence/revision-results.md`, six fresh tickets
produced 3 versus 4 full successes with 5 behavior passes on each side.
These small, mixed results motivate separate measures for correctness and
compliance. They provide no estimate of this starter's effect on new projects.

- **Test compatibility before refactoring.** In `docs/protocol.md`, two
  arithmetic refactors passed upstream tests but each differed on 125 of
  2,898 observations. [Compare builds](../template/scripts/compare.sh) with
  a probe that exercises defaults, errors and caller-visible effects.
- **Learn from concrete failures.** The [hardening guide](../template/docs/hardening.md)
  adapts `docs/playbook.md`. Require a correct alternative and a plausible
  wrong change before enforcing a new rule. The [example](../examples/python-cli/test_boundary.py)
  checks a specific import boundary independently of user behavior.
- **Evaluate the workflow separately.** The [readiness guide](../template/docs/readiness.md)
  adapts `docs/readiness.md`. The [paired trial tool](../tools/README.md)
  summarizes independent judgments. Keep hidden cases and the original
  acceptance criteria outside the worker's control. Replaying past failures
  tests detection. Fresh tasks test transfer.

## What Nekot adds

- **Inspect the staged index before commit.** [scripts/guard.sh](../template/scripts/guard.sh)
  checks staged paths, conflict markers, oversized blobs and common credential
  patterns without echoing matched secrets. [.githooks/pre-commit](../template/.githooks/pre-commit)
  runs the staged copy of the guard via `git checkout-index` so an unstaged
  edit cannot weaken or break it.
- **Bind checks to the exact source tree.** [scripts/receipt.sh](../template/scripts/receipt.sh)
  fingerprints non-ignored files before and after `make check`, fails if the
  tree mutates mid-run and writes `.handoff/check.receipt` so stale runs cannot
  be cited after later edits.
- **Keep parallel worktrees outside the repository.** Prefer a sibling
  directory (such as `../<repo>-tasks/<name>`) over in-repo `.worktrees/` so
  linters, bundlers and test runners do not traverse linked checkouts.
- **Separate claim strength and deferred follow-ups.**
  [verify-change](../template/.agents/skills/verify-change/SKILL.md) uses
  explicit status labels (`CHECKED`, `EXERCISED`, `VERIFIED`, `FAILED`,
  `BLOCKED`), and [hardening](../template/docs/hardening.md) includes a
  trigger-indexed table (`Next time you touch…`) for out-of-scope follow-ups.
- **Bind acceptance evidence to the checkout.**
  [scripts/evidence.sh](../template/scripts/evidence.sh) records ordered
  acceptance-contract steps and artifacts under `.handoff/`, checksums them in
  `manifest.sha256` and verifies via `make evidence` that nothing is missing,
  tampered or stale against the current source tree.
- **Rehearse candidates from a clean archive.**
  [scripts/release.sh](../template/scripts/release.sh) (`make release-check`)
  requires a clean `HEAD`, exports it via `git archive` into a fresh temporary
  directory and runs `make setup && make check` with a scrubbed environment so
  untracked files or personal `.env` settings cannot mask packaging gaps.

## Defaults we left out

- **One universal test policy.** Term2’s evidence experiment excludes permanent
  unit tests. Branchwork relies on long-lived interaction tests. Choose coverage
  by failure cost, reproducibility and the actual boundary. Similarly,
  [scripts/guard.sh](../template/scripts/guard.sh) does not regex-block mock
  helpers because mocking syntax is stack-specific; instead, the starter
  enforces real-boundary evidence across [AGENTS.md](../template/AGENTS.md),
  [verify-change](../template/.agents/skills/verify-change/SKILL.md),
  `make check` and the [PR template](../template/.github/PULL_REQUEST_TEMPLATE.md),
  leaving language-specific mock lints to each project's own checks.
- **A prescribed architecture.** Term2’s layer allowlists and Branchwork’s
  action inventory protect mature products. An empty repo has no such boundary.
- **Automatic delivery.** Term2’s auto-merge depends on repository settings.
  Branchwork has a dedicated installer workflow. The starter only reads source
  and runs checks. Publishing and merge policy belong to the project owner.
- **Routine work logs.** Durable rationale belongs with the contract. Temporary
  evidence stays local, avoiding a growing reading burden for each new agent.
