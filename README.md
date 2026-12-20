# Agent Starter

Give a coding agent the outcome you want. Agent Starter gives it a workflow
for making design decisions, building the feature and catching problems
before you try it. Bring your own language, framework and coding agent.

**[Start a project](#start-a-project)** ·
[Compare seven first deliveries](https://qduc.github.io/agent-starter/first-delivery.html) ·
[Explore the design history](https://qduc.github.io/agent-starter/)

Suppose you want to switch screenings at a film festival. Which films
will you have to give up? Two agents built the same planner independently.
Both identified conflicts. One let you review and replace both films in a single step.

| Earlier guide | Revised guide |
| --- | --- |
| <img width="210" src="docs/ui-study/delivery/conflict-earlier.png" alt="Inline conflicts with individual Remove buttons"> | <img width="210" src="docs/ui-study/delivery/conflict-revised.png" alt="Confirmation listing the two films with a Replace both action"> |

The revised guide asks the agent to anticipate that decision before
choosing a layout or data model. [Read the trial and its limits](docs/ui-study/README.md#first-delivery-trial--december-15-2026),
including where the simpler starter worked better.

| When | Start here |
| --- | --- |
| Starting a project | [Generate a repository](#start-a-project) |
| Adopting an existing repository | [Adoption guide](docs/adopt.md) |
| Building an interface | [First delivery](#first-ui-delivery) · [UI skill](template/.agents/skills/ui-craft/SKILL.md) · [Design history](docs/ui-study/README.md) |
| An agent missed a requirement or repeated a mistake | [Prevent the next failure](template/docs/hardening.md) |
| A refactor must preserve behavior | [Compare two builds](#compare-two-builds) · [Keep a probe running](template/docs/hardening.md#keep-a-probe-running) |
| Deciding whether to reduce review | [Readiness assessment](template/docs/readiness.md) and [paired trial tool](tools/README.md) |

## Start a project

With Python 3.9+, Git, Make and a POSIX shell, run

```sh
git clone https://github.com/qduc/agent-starter.git
cd agent-starter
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

> Build a field notebook I can use on my phone without a network. I need to
> save an observation while walking, reopen it tomorrow and tell apart two
> notes from the same place. Reject a blank note without losing earlier work.

Generated projects use Make and a POSIX shell. Choose the application stack
with the first feature. **Setup, run, build, test and check deliberately fail
until configured.** The generated README walks through that step. If you use
GitHub Actions, wire the commands before the first push to avoid a red run.

## Adopt in an existing repository

`start.py` refuses an existing path. To bring the workflow into a repository
you already have, open that repository and give your coding agent:

> Adopt Agent Starter in this repository. Clone https://github.com/qduc/agent-starter into a temporary directory outside this checkout and follow its docs/adopt.md. Use start.py FILES and the matching files under template/ as the only source list. Do not copy starter-only paths such as docs/ui-study/, examples/, tools/ or tests/. Do not overwrite existing files blindly. Skip template/README.md. Keep this repository's current behavior. Run its real check command. Report what you added, merged, skipped and verified.

The [adoption guide](docs/adopt.md) separates copies that are safe when a
path is missing from the merges that need judgment.

## First UI delivery

Give the agent the audience, outcome and constraints. Include any references
or strong preferences you already have. The generated project supplies the
[design workflow](template/.agents/skills/ui-craft/SKILL.md) by default.

For the notebook above, the agent should decide how a researcher recognizes
the right note before designing storage or choosing a layout. It should try
the first capture, a list with similar entries, a failed save and reopening
with no network. It should inspect the actual phone layout and fix anything
that gets in the way. Expect a working path, visual evidence and explicit
gaps at handoff. A sketch or prototype is still appropriate when requested.

Release quality describes the requested work. Publishing, deployment and
changes to real user data require their own authority.

For offline comparisons, open [first-delivery.html](docs/ui-study/first-delivery.html)
in a browser from your clone.

## What the agent sees

| File | Role |
| --- | --- |
| [README.md](template/README.md) | Project name, purpose and instructions for the first delivery |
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

Open [The first screens](docs/ui-study/first-screens.html) locally to see
the earliest Term2 Web and Branchwork interfaces. Then use
[Where should my eye focus?](docs/ui-study/index.html) to compare four
later decisions, including three visual directions and the owner's final
combination.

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

For a workflow worth checking on every change, keep a small executable
`checks/NAME.probe` beside its reviewed `checks/NAME.expected` results.
Generated projects run them through `make check`. If a pull request changes
an established result along with files outside `checks/`, CI also checks
the previous behavior on the base revision. No label or extra command is
needed. [See when to use replay](template/docs/hardening.md#keep-a-probe-running).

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

## License and credits

The generator, guides and template are available under the [MIT License](LICENSE).
The generator leaves the license for your own application up to you. When
redistributing copies or substantial portions of Agent Starter, including
template material, keep the copyright and permission notice with them.

The [design study](docs/ui-study/README.md) credits the original
[Term2](https://github.com/qduc/term2) and
[Branchwork](https://github.com/qduc/branchwork) interfaces. Screenshots
illustrate the research and stay out of generated projects. The license
above does not cover third-party artwork, product marks or source repositories.
