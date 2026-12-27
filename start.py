"""Create a standalone project without copying local state or starter history."""

import argparse
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / "template"
# Only ship reviewed files. A local .env or a maintainer's notes must stay local.
FILES = (
    ".agents/skills/ui-craft/SKILL.md",
    ".agents/skills/verify-change/SKILL.md",
    ".editorconfig",
    ".gitattributes",
    ".githooks/pre-commit",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/check.yml",
    ".gitignore",
    "AGENTS.md",
    "CLAUDE.md",
    "Makefile",
    "README.md",
    "docs/architecture.md",
    "docs/decisions.md",
    "docs/hardening.md",
    "docs/readiness.md",
    "docs/ui-judgment.md",
    "scripts/compare.sh",
    "scripts/evidence.sh",
    "scripts/guard.sh",
    "scripts/receipt.sh",
    "scripts/release.sh",
    "scripts/replay.sh",
)


def line(value):
    """Accept a single nonempty line of project Markdown."""
    value = value.strip()
    if not value or not value.isprintable():
        raise argparse.ArgumentTypeError("expected one nonempty line")
    return value


def create(destination, name, purpose):
    """Render before creating anything and never merge into an existing path."""
    files = {path: (TEMPLATE / path).read_bytes() for path in FILES}
    readme = files["README.md"].decode("utf-8")
    files["README.md"] = readme.format(name=name, purpose=purpose).encode("utf-8")

    destination.mkdir()
    for path, content in files.items():
        output = destination / path
        output.parent.mkdir(exist_ok=True, parents=True)
        with output.open("xb") as stream:
            stream.write(content)
        if (TEMPLATE / path).stat().st_mode & 0o111:
            output.chmod(0o755)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new directory in an existing parent")
    parser.add_argument("--name", type=line, help="project title (defaults to directory name)")
    parser.add_argument("--purpose", required=True, type=line, help="who it helps and how")
    args = parser.parse_args()
    try:
        create(args.destination, args.name or line(args.destination.name), args.purpose)
    except FileExistsError as error:
        parser.error(f"refusing to overwrite {error.filename}")
    except (OSError, argparse.ArgumentTypeError) as error:
        parser.error(str(error))
    print(f"Created {args.destination}. Read README.md and AGENTS.md there.")
    print("Wire the Makefile before expecting make check to pass. Git history is untouched.")


if __name__ == "__main__":
    main()
