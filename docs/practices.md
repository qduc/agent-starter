# What carries over from Term2 and Branchwork

These are source paths in the local repositories. The review used Term2 at
`c9162109f` and Branchwork at `c61662a` as reference points. Branchwork had
local edits to its Makefile and README. The starter has no runtime dependency
on either repository.

| Practice | Evidence in the source repositories | Adaptation |
| --- | --- | --- |
| Give agents a short route into the code | Term2’s `CLAUDE.md` imports `AGENTS.md`. Its `docs/architecture/layers.md` follows a message across owners. Branchwork’s `AGENTS.md` routes interaction changes to `DESIGN.md`. | [One instruction file](../template/AGENTS.md) links to a map of one real user path. Grow domain guides as the product grows. |
| Protect decisions users depend on | Branchwork’s `DECISIONS.md` explains which actions need a review dialog. `ui/src/design.test.ts` exercises interactions and prints a focused reproduction command. | Record confirmed trade-offs with a reason and a check. Review cancellation, recovery and saved state along with success. |
| Verify the claim at the right boundary | Term2’s `.agents/skills/verification/SKILL.md` asks what would disprove a claim. Branchwork’s `.agents/skills/verify-branchwork/SKILL.md` separates browser and desktop evidence. | [Verification guide](../template/.agents/skills/verify-change/SKILL.md) pairs each kind of change with a concrete probe and a blind spot. |
| Separate concurrent writers and test data | Term2’s `AGENTS.md` describes builds replacing artifacts while tests read them. Branchwork’s `tests/native_linux_smoke.py` isolates settings. | Give writers independent outputs, build before testing and run destructive scenarios only on disposable fixtures. |
| Keep checks reproducible | Term2’s `scripts/run-ci-lane.mjs` exposes CI locally. Branchwork’s `Makefile` and `.github/workflows/desktop.yml` cover different scopes. | [CI](../template/.github/workflows/check.yml) calls the same setup and check targets as developers. Document extra platform requirements. |
| Test the checks | Term2’s `scripts/prove-checks.sh` expects a specific failure. `scripts/gates/rules.mjs` explains remedies. | The [starter tests](../tests/test_start.py) deliberately break an example in a disposable directory and check the reason. |

## Defaults we left out

- **One universal test policy.** Term2’s evidence experiment excludes permanent
  unit tests. Branchwork relies on long-lived interaction tests. Choose coverage
  by failure cost, reproducibility and the actual boundary.
- **A prescribed architecture.** Term2’s layer allowlists and Branchwork’s
  action inventory protect mature products. An empty repo has no such boundary.
- **Automatic delivery.** Term2’s auto-merge depends on repository settings.
  Branchwork has a dedicated installer workflow. The starter only reads source
  and runs checks. Publishing and merge policy belong to the project owner.
- **Routine work logs.** Durable rationale belongs with the contract. Temporary
  evidence stays local, avoiding a growing reading burden for each new agent.
