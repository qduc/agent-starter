# Adopt Agent Starter in an existing repository

Give your coding agent this request from the repository you want to keep:

> Adopt Agent Starter in this repository. Clone https://github.com/qduc/agent-starter into a temporary directory outside this checkout and follow its docs/adopt.md. Use start.py FILES and the matching files under template/ as the only source list. Do not copy starter-only paths such as docs/ui-study/, examples/, tools/ or tests/. Do not overwrite existing files blindly. Skip template/README.md. Keep this repository's current behavior. Run its real check command. Report what you added, merged, skipped and verified.

`start.py` creates a new directory and refuses an existing path, including
an empty directory or a symlink. Adoption copies reviewed files from
[template/](../template/) into a repository that already exists.

## Source list

Read `FILES` in [start.py](../start.py). Copy only those paths, taken from
`template/`. The allowlist is:

- `.agents/skills/ui-craft/SKILL.md`
- `.agents/skills/verify-change/SKILL.md`
- `.editorconfig`
- `.gitattributes`
- `.githooks/pre-commit`
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/workflows/check.yml`
- `.gitignore`
- `AGENTS.md`
- `CLAUDE.md`
- `Makefile`
- `README.md`
- `docs/architecture.md`
- `docs/decisions.md`
- `docs/hardening.md`
- `docs/readiness.md`
- `docs/ui-judgment.md`
- `scripts/compare.sh`
- `scripts/evidence.sh`
- `scripts/guard.sh`
- `scripts/receipt.sh`
- `scripts/release.sh`
- `scripts/replay.sh`

Leave starter-only files out of the project: `start.py`, the starter
[README.md](../README.md), [docs/practices.md](practices.md),
[docs/ui-study/](ui-study/README.md), [examples/](../examples/python-cli/),
[tools/](../tools/README.md) and [tests/](../tests/test_start.py). Skip
`template/README.md`. That file is the greenfield stub with `{name}` and
`{purpose}` placeholders.

If a destination path already exists, stop and reconcile it. Do not replace
it with the template copy.

## Mechanical steps

Copy these files when the destination path is missing:

- `.agents/skills/ui-craft/SKILL.md`
- `.agents/skills/verify-change/SKILL.md`
- `.githooks/pre-commit`
- `.github/PULL_REQUEST_TEMPLATE.md`
- `scripts/compare.sh`
- `scripts/evidence.sh`
- `scripts/guard.sh`
- `scripts/receipt.sh`
- `scripts/release.sh`
- `scripts/replay.sh`
- `docs/hardening.md`
- `docs/readiness.md`
- `docs/ui-judgment.md`

If `.gitignore` exists, append any missing `.handoff/` and `.worktrees/`
lines from [template/.gitignore](../template/.gitignore). Keep the
repository's existing ignore rules. If `.gitignore` is missing, copy
`template/.gitignore`.

## Judgment steps

- Wire `scripts/replay.sh`, `scripts/guard.sh`, `scripts/receipt.sh`,
  `scripts/evidence.sh`, `scripts/release.sh` and this repository's real check
  commands into the existing task runner and CI. Do not add a conflicting
  `Makefile` or a duplicate failing workflow when those files already exist. The
  template [Makefile](../template/Makefile) and
  [workflow](../template/.github/workflows/check.yml) fail on purpose until
  a new project is configured. Copy them only when the repository has no
  equivalent, then replace the failing recipes with the real commands.
- If `AGENTS.md` or `CLAUDE.md` already exists, merge the starter guidance
  without dropping project rules. Keep `AGENTS.md` as the single canonical
  instruction file and point or symlink any tool-specific instruction files to
  it instead of maintaining separate copies that drift apart. The template
  [CLAUDE.md](../template/CLAUDE.md) is a one-line import of `AGENTS.md`; keep
  that import only when it does not discard an existing Claude guide.
- Write [docs/architecture.md](../template/docs/architecture.md) and
  [docs/decisions.md](../template/docs/decisions.md) from the real codebase.
  Do not commit the empty-repo stubs. The architecture stub currently says
  the repository has no application code.
- For a repository with no user interface, skip
  `.agents/skills/ui-craft/SKILL.md` and `docs/ui-judgment.md`. Keep
  `.agents/skills/verify-change/SKILL.md`.
- Keep an existing `.editorconfig` or `.gitattributes`. Copy
  [template/.editorconfig](../template/.editorconfig) or
  [template/.gitattributes](../template/.gitattributes) only when those
  paths are missing.

## Verify and hand off

Run the repository's existing check command. Confirm that current behavior
still holds. Report:

- files added
- files merged
- files skipped, with the reason
- commands run and their results
- remaining gaps, such as replay not yet wired or UI files left out
