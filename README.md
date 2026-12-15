# Agent Starter

Create a project where a new coding agent can find the user goal, follow a
request through the code, run the same checks as CI and explain what it verified.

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
| [verify-change](template/.agents/skills/verify-change/SKILL.md) | A task-specific skill, also readable as plain Markdown |
| [.gitignore](template/.gitignore) | Local environment files, scratch handoffs and worktrees |

[How Term2 and Branchwork informed these defaults](docs/practices.md)
explains which conventions carried over and which remain project-specific.

## Try the commands on a working example

The [Python CLI](examples/python-cli/) counts words in a single argument.
It illustrates building an artifact and testing its public behavior. It stays
out of generated projects. From the starter root run

```sh
make -C examples/python-cli setup
make -C examples/python-cli run
make -C examples/python-cli check
```

The run prints `2`. The tests check repeated whitespace and a missing argument.
For a Python project adapting this example, ignore `dist/` and `__pycache__/`
and document the supported interpreter in the generated README.

## Maintain this starter

Run `make setup && make check` with Python 3.9+, Git, Make and a POSIX shell.
The standard-library tests create temporary projects, exercise the CLI and
Git ignore rules, and prove that a broken example fails verification.
Run one test with
`python3 -m unittest discover -s tests -k test_unwired_project`.

Edit the `FILES` list in [start.py](start.py) when adding exported files
to [template/](template/). Only the project README uses Python format fields.
Double literal braces there. The root workflow tests the generator. The
workflow under `template/` belongs to generated projects.
