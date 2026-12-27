# Agent Starter

A stack-agnostic repository scaffold designed so **reality corrects the coding
agent** — even when the agent forgets.

Bring your own language, framework and coding agent. Generated repositories
require only Git, Make and a POSIX shell, with no runtime link back to this
starter.

**[Start a project](#start-a-project)** ·
**[Adopt in an existing repo](#adopt-in-an-existing-repository)** ·
**[Built-in safeguards](#built-in-safeguards)** ·
**[UI craft](#ui-craft-for-projects-with-an-interface)** ·
**[Design history](docs/practices.md)**

## Why this exists

Prompting an agent to "be careful" fails in predictable ways: it commits a
local `.env` or secret, mocks out the database or HTTP client to get a green
unit test, tweaks one line after tests pass and still claims green, weakens a
golden test to make CI pass, or ships a UI that passes unit tests while hiding
the user's main decision.

Agent Starter turns those rules into small, stack-agnostic checks in the
repository itself:

| Safeguard | Command | What it catches |
| --- | --- | --- |
| Staged-index guard | `make guard` (`make hooks`) | Private paths, conflict markers, blobs > 5 MiB and credentials in staged files — run from the staged copy on commit |
| Freshness receipt | `make check` · `sh scripts/receipt.sh verify` | Files mutating mid-check or edited after `make check` before handoff |
| Golden replay & build diff | `make compare` · `scripts/replay.sh` | Behavior regressions across refactors, or PRs that silently weaken `checks/*.expected` |
| Acceptance evidence | `make evidence` · `scripts/evidence.sh` | Skipped/reordered acceptance steps, tampered artifacts or stale evidence runs |
| Clean-HEAD rehearsal | `make release-check` | Builds that secretly depend on untracked files, personal `.env` or caller env vars |
| UI craft *(optional)* | `.agents/skills/ui-craft/SKILL.md` | First-delivery layout, focus, recovery and narrow-screen flaws before handoff |

## Start a project

Requires Python 3.9+ (only for `start.py`), Git, Make and a POSIX shell:

```sh
git clone https://github.com/qduc/agent-starter.git
cd agent-starter
python3 start.py ../my-project --name "My Project" \
  --purpose "One sentence describing who it helps and how."
cd ../my-project
git init -b main
make help
```

`start.py` refuses existing paths (including empty directories and symlinks),
copies only the reviewed allowlist in `FILES` and leaves Git initialization to
you. Without Python, copy [template/](template/) (including dotfiles) into a
new directory and replace `{name}` and `{purpose}` in its `README.md`.

Generated `setup`, `run`, `build`, `test` and `check` targets **fail on
purpose** until you wire your stack's real commands as part of the first
feature.

## Adopt in an existing repository

To bring these files into a repository you already have without overwriting
existing setup, open that repository and give your coding agent:

> Adopt Agent Starter in this repository. Clone https://github.com/qduc/agent-starter into a temporary directory outside this checkout and follow its docs/adopt.md. Use start.py FILES and the matching files under template/ as the only source list. Do not copy starter-only paths such as docs/ui-study/, examples/, tools/ or tests/. Do not overwrite existing files blindly. Skip template/README.md. Keep this repository's current behavior. Run its real check command. Report what you added, merged, skipped and verified.

See [docs/adopt.md](docs/adopt.md) for the exact allowlist, mechanical copies
and judgment-based merges.

## Built-in safeguards

### Staged-index guard and commit hook

`make guard` ([scripts/guard.sh](template/scripts/guard.sh)) inspects the Git
index — never the unstaged working tree — for unmerged paths, conflict markers,
private/generated paths (`.env*` except `*.example`, `.handoff/`, `.worktrees/`,
`.pem`/`.key`, etc.), files over 5 MiB and common credential patterns without
echoing matched secrets.

Run `make hooks` once to point `core.hooksPath` at
[.githooks/](template/.githooks/pre-commit) (refusing to overwrite existing
hooks). The `pre-commit` hook extracts and runs the *staged* `scripts/guard.sh`
via `git checkout-index`, so an unstaged edit cannot weaken it.

### Source-freshness receipts

`make check` runs `build`, `test` and `scripts/replay.sh` inside
[scripts/receipt.sh](template/scripts/receipt.sh). It fingerprints all
non-ignored files before and after the run, fails with `STALE` if the checkout
mutates mid-run and writes `.handoff/check.receipt`. Run
`sh scripts/receipt.sh verify` before handoff to prove no later edit
invalidated the run.

### Build comparison and golden replay

`make compare` ([scripts/compare.sh](template/scripts/compare.sh)) runs one
trusted executable probe against two independently built trees (`BASE` and
`CANDIDATE`) in isolated temporary directories and diffs their stdout. Try it
with the bundled [word-count CLI](examples/python-cli/):

```sh
make -C examples/python-cli setup
make -C examples/python-cli run
make -C examples/python-cli check
python3 -m unittest discover -v -s tests -k test_compare_catches
```

For ongoing regression coverage, commit an executable `checks/NAME.probe`
alongside its reviewed `checks/NAME.expected`. `make check` runs every pair
locally, and [CI](template/.github/workflows/check.yml) runs
[scripts/replay.sh](template/scripts/replay.sh) independently with
`REPLAY_BASE`: if a PR edits both code and an expected result, `replay.sh`
builds the base commit in a temporary worktree and proves the probe still
reproduces the old results on base. See
[docs/hardening.md](template/docs/hardening.md).

### Contract-bound acceptance evidence

For multi-step user journeys (CLI, API or browser), declare ordered outcomes in
a contract file (`step_id description`) and drive
[scripts/evidence.sh](template/scripts/evidence.sh):

```sh
run_dir=$(sh scripts/evidence.sh start checks/acceptance.txt)
sh scripts/evidence.sh pass "$run_dir" open
sh scripts/evidence.sh pass "$run_dir" save path/to/artifact.png
sh scripts/evidence.sh finish "$run_dir"
make evidence
```

`finish` writes `report.md` and `manifest.sha256` under `.handoff/`. `make
evidence` verifies that all contract steps passed in order, every artifact
matches its checksum and the checkout's source fingerprint has not changed
since the run.

### Clean-HEAD archive rehearsal

`make release-check` ([scripts/release.sh](template/scripts/release.sh))
requires a clean Git `HEAD`, exports it via `git archive` into a fresh
temporary directory and runs `make setup && make check` under `env -i`. It
catches missing tracked files and accidental reliance on local `.env` or
personal shell variables before a PR or release.

## What the agent sees

| File | Role |
| --- | --- |
| [README.md](template/README.md) | Project purpose and first-delivery wiring checklist |
| [AGENTS.md](template/AGENTS.md) | Scope, sibling worktrees, verification rules and handoff ([CLAUDE.md](template/CLAUDE.md) imports it) |
| [Makefile](template/Makefile) · [check.yml](template/.github/workflows/check.yml) · [PR template](template/.github/PULL_REQUEST_TEMPLATE.md) | Shared local and CI commands (`setup`, `build`, `test`, `check`, `guard`, `hooks`, `evidence`, `release-check`, `compare`) and PR evidence checklist |
| [.agents/skills/verify-change/SKILL.md](template/.agents/skills/verify-change/SKILL.md) | Real-boundary verification ladder, negative controls, anti-mock checks and status labels (`CHECKED`, `EXERCISED`, `VERIFIED`, `FAILED`, `BLOCKED`) |
| [.agents/skills/ui-craft/SKILL.md](template/.agents/skills/ui-craft/SKILL.md) · [ui-judgment.md](template/docs/ui-judgment.md) | Pre-code UI design, self-review and concrete failure examples (skip for non-UI repos) |
| [architecture.md](template/docs/architecture.md) · [decisions.md](template/docs/decisions.md) | Where behavior lives and why durable trade-offs were made |
| [hardening.md](template/docs/hardening.md) · [readiness.md](template/docs/readiness.md) | Repeat-failure prevention, trigger-indexed follow-ups (`Next time you touch…`) and autonomy evaluation |
| [scripts/](template/scripts/) · [.githooks/pre-commit](template/.githooks/pre-commit) | POSIX `guard.sh`, `receipt.sh`, `compare.sh`, `replay.sh`, `evidence.sh`, `release.sh` and staged commit hook |
| [.gitignore](template/.gitignore) | Excludes `.env*` (except `.env.example`), `.handoff/` and `.worktrees/` |

See [docs/practices.md](docs/practices.md) for how real projects (Term2,
Branchwork, Legacis and Nekot) shaped these defaults and what was deliberately
left out.

## UI craft (for projects with an interface)

If your project has a user interface, generated repositories include
[ui-craft](template/.agents/skills/ui-craft/SKILL.md) and
[ui-judgment.md](template/docs/ui-judgment.md) so the agent plans content
hierarchy, edge cases, focus and recovery *before* picking components — and
inspects the running render before handoff. Non-UI projects can skip both files.

The starter also preserves the research behind those rules (not copied into
generated projects):

- [First-delivery comparisons](https://qduc.github.io/agent-starter/first-delivery.html)
  ([local copy](docs/ui-study/first-delivery.html))
- [Design history and screenshots](https://qduc.github.io/agent-starter/)
  ([notes](docs/ui-study/README.md), [first screens](docs/ui-study/first-screens.html),
  [later decisions](docs/ui-study/index.html))

## Measure agent performance

Before reducing human review on a workflow, use
[docs/readiness.md](template/docs/readiness.md) to run a small paired trial
with an independent evaluator, then summarize the CSV from this starter:

```sh
python3 tools/assess.py trial.csv
```

See [tools/README.md](tools/README.md) for the schema and example data. Keep
withheld grading cases outside the worker's checkout. Ordinary feature work
needs no trial log.

## Maintain this starter

Run `make setup && make check` (requires Python 3.9+, Git, Make, a POSIX shell,
`mktemp`, `grep` and `diff`). Run a single test with:

```sh
python3 -m unittest discover -s tests -k test_unwired_project
```

When adding exported files under [template/](template/), update `FILES` in
[start.py](start.py) and the allowlist in [docs/adopt.md](docs/adopt.md). Only
`template/README.md` uses Python `.format()` placeholders (`{name}`,
`{purpose}`); double literal braces there.

## License and credits

The generator, guides and template are available under the
[MIT License](LICENSE). Generated projects choose their own license; when
redistributing copies or substantial portions of Agent Starter, including
template material, keep the copyright and permission notice with them.

The [design study](docs/ui-study/README.md) credits the original
[Term2](https://github.com/qduc/term2) and
[Branchwork](https://github.com/qduc/branchwork) interfaces. Screenshots stay
in this starter and are not covered by the MIT license above.
