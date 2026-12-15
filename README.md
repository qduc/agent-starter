# Agent Starter

Create a project where a new coding agent can find the user goal, follow a
request through the code, run the same checks as CI and explain what it verified.
Use the hardening guide as real failures emerge. Measure agent performance
when deciding how much work to delegate.

| When | Start here |
| --- | --- |
| Starting a project | [Generate a repository](#start-a-project) |
| Designing or reviewing an interface | [Interactive comparisons](docs/ui-study/index.html) · [Design history](docs/ui-study/README.md) · [UI skill](template/.agents/skills/ui-craft/SKILL.md) |
| An agent missed a requirement or repeated a mistake | [Prevent the next failure](template/docs/hardening.md) |
| A refactor must preserve behavior | [Compare two builds](#compare-two-builds) |
| Deciding whether to reduce review | [Readiness assessment](template/docs/readiness.md) and [paired trial tool](tools/README.md) |

## Start a project

From this repository, with Python 3.9+ and an existing parent directory, run

```sh
python3 start.py ../field-notes --name "Field Notes" \
  --purpose "Help field researchers capture observations offline."
cd ../field-notes
git init -b main
make help
```

Choose a **new** directory. The generator refuses existing paths, including
empty directories. Omit `--name` to use the directory name. It copies a
reviewed set of files and leaves Git initialization to you. There is no
runtime link to this starter, no dependency install and no remote setup.

Without Python, copy the entire [template/](template/) directory, including
dotfiles, into a **new** folder and replace `{name}` and `{purpose}` in its
README. Use a clean source tree so you only copy the intended files.

Open the new folder as the agent's workspace. A first request could be

> Build the first offline capture workflow. A researcher can save a note,
> restart the app and read it back. Reject a blank note without losing prior
> entries. Use the simplest local implementation. Follow AGENTS.md, wire
> the project commands and verify in a clean temporary copy that includes
> all intended files, including new ones.

Generated projects use Make and a POSIX shell. Choose the application stack
with the first feature. **Setup, run, build, test and check deliberately fail
until configured.** The generated README walks through that step. If you use
GitHub Actions, wire the commands before the first push to avoid a red run.

## What the agent sees

| File | Role |
| --- | --- |
| [README.md](template/README.md) | Project name, purpose and instructions for the first working version |
| [AGENTS.md](template/AGENTS.md) | Scope, ownership, parallel work, verification and handoff. [CLAUDE.md](template/CLAUDE.md) imports it. |
| [Makefile](template/Makefile) and [workflow](template/.github/workflows/check.yml) | Local command names and the exact sequence CI runs |
| [Architecture](template/docs/architecture.md) and [decisions](template/docs/decisions.md) | Where behavior lives and why important trade-offs were made |
| [ui-craft](template/.agents/skills/ui-craft/SKILL.md) and [case notes](template/docs/ui-judgment.md) | How to prioritize content, compare visual directions, interpret feedback and check the real workflow |
| [verify-change](template/.agents/skills/verify-change/SKILL.md) | A task-specific skill, also readable as plain Markdown |
| [Hardening](template/docs/hardening.md) and [readiness](template/docs/readiness.md) | How to prevent a repeat failure, [compare builds](template/scripts/compare.sh) and assess independent delivery |
| [.gitignore](template/.gitignore) | Local environment files, scratch handoffs and worktrees |

[How Term2, Branchwork and Legacis informed these defaults](docs/practices.md)
explains which conventions carried over and which remain project-specific.

## Study a design decision

Open [Where should my eye focus?](docs/ui-study/index.html) locally in a
browser. Compare four decisions from Term2 Web and Branchwork. Try finding
the active model, resolving a blocked merge and identifying what a commit
covers. Then compare three visual directions with the owner's final choice.

The [research notes](docs/ui-study/README.md) trace the decisions to the
original revisions and distinguish owner feedback from interpretation. New
projects get the UI skill and short case notes. The historical screenshots
stay in this starter.

## Compare two builds

Generated projects include `make compare`. Give it two built directories and
one trusted executable that observes each through the same public interface.
The [probe contract](template/docs/hardening.md) works across languages.

Try the [word-count CLI](examples/python-cli/) from the starter root.
This example keeps CLI dependencies out of the word counter. It exercises
the packaged artifact and checks the import rule independently.

```sh
make -C examples/python-cli setup
make -C examples/python-cli run
make -C examples/python-cli check
```

The run prints `2`. To exercise a regression that passes both checks, run

```sh
python3 -m unittest discover -v -s tests -k test_compare_catches
```

This test builds two disposable copies. One mishandles nonbreaking spaces.
The [independent probe](examples/python-cli/probe) reports two words in the
original and one in the modified copy. The test passes only if the comparison
fails with that specific difference. The example stays outside new projects.

## Measure agent performance

For consequential changes to how agents work, use the generated
[readiness guide](template/docs/readiness.md) to plan a small paired trial.
Have a separate evaluator record outcomes, then from the starter run

```sh
python3 tools/assess.py trial.csv
```

The [CSV example and field definitions](tools/README.md) show how to track
behavior, regressions, constraints, assistance and review time separately.
The tool summarizes recorded evidence. It cannot run agents or verify who
graded them. Keep the evaluator and withheld cases outside the worker's
checkout. Ordinary feature work needs no trial log or Python dependency.

## Maintain this starter

Run `make setup && make check` with Python 3.9+, Git, Make, a POSIX shell,
`mktemp`, `grep` and `diff`.
The standard-library tests create temporary projects, exercise the CLI and
Git ignore rules, and prove that a broken example fails verification.
Run one test with
`python3 -m unittest discover -s tests -k test_unwired_project`.

Edit the `FILES` list in [start.py](start.py) when adding exported files
to [template/](template/). Only the project README uses Python format fields.
Double literal braces there. The root workflow tests the generator. The
workflow under `template/` belongs to generated projects.
