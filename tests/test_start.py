"""Black-box tests of the generator and the commands an agent sees."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/python-cli"


class StarterTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name)
        self.project = self.base / "two words"

    def command(self, *args, cwd=None, fails=False, settings=None):
        # Git in a hook can otherwise target the caller's repository and index.
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        for key in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL", "GNUMAKEFLAGS",
                    "BASE", "CANDIDATE", "PROBE", "REPLAY_BASE", "REPLAY_SEPARATELY"):
            env.pop(key, None)
        env.update(settings or {})
        result = subprocess.run(
            args, cwd=cwd or self.base, env=env, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30,
        )
        self.assertEqual(result.returncode != 0, fails, result.stdout)
        return result.stdout

    def generate(self, *args, purpose="Count words.", fails=False):
        return self.command(
            sys.executable, ROOT / "start.py", self.project.name,
            "--purpose", purpose, *args, fails=fails,
        )

    def make(self, target, fails=False):
        return self.command("make", target, cwd=self.project, fails=fails)

    def test_standalone_project(self):
        self.generate("--name", "Từ {name}", purpose="Read {purpose} & $HOME.")
        readme = (self.project / "README.md").read_text(encoding="utf-8")
        self.assertTrue(readme.startswith("# Từ {name}\n\nRead {purpose} & $HOME.\n"))
        self.assertEqual((self.project / "CLAUDE.md").read_text().strip(), "@AGENTS.md")
        instructions = (self.project / "AGENTS.md").read_text(encoding="utf-8")
        for skill in ("verify-change", "ui-craft"):
            guide = self.project / ".agents/skills" / skill / "SKILL.md"
            self.assertTrue(guide.is_file(), guide)
            self.assertIn(f"name: {skill}\n", guide.read_text(encoding="utf-8"))
            self.assertIn(guide.relative_to(self.project).as_posix(), instructions)
        notes = self.project / "docs/ui-judgment.md"
        self.assertTrue(notes.is_file(), notes)
        self.assertFalse((self.project / "docs/ui-study").exists())
        for path in self.project.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                target = (path.parent / link).resolve()
                self.assertTrue(target.is_relative_to(self.project.resolve()), link)
                self.assertTrue(target.is_file(), link)
        self.assertFalse((self.project / ".git").exists())
        self.assertFalse((self.project / "start.py").exists())
        self.assertFalse((self.project / "tools").exists())

    def test_real_boundary_evidence_contract_and_adopt_list(self):
        self.generate()
        agents = (self.project / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Never mock failure boundaries", agents)
        self.assertIn("real boundary evidence", agents)
        skill = (self.project / ".agents/skills/verify-change/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("negative control", skill)
        self.assertIn("Mocked unit tests never earn `VERIFIED`", skill)
        pr_template = (self.project / ".github/PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertIn("## Evidence", pr_template)
        self.assertIn("Negative control", pr_template)

        # Keep docs/adopt.md allowlist synchronized with start.py FILES.
        import start
        adopt = (ROOT / "docs/adopt.md").read_text(encoding="utf-8")
        for exported in start.FILES:
            self.assertIn(f"- `{exported}`", adopt)

    def test_ui_workflow_is_discoverable_before_implementation(self):
        self.generate(purpose="Arrange an exhibition on a phone.")
        for name in ("AGENTS.md", "README.md"):
            with self.subTest(entry=name):
                guide = (self.project / name).read_text(encoding="utf-8")
                # The first section is read before any implementation steps.
                first_section = guide.partition("\n## ")[2].partition("\n## ")[0]
                self.assertIn("(.agents/skills/ui-craft/SKILL.md)", first_section)

    def test_refuses_existing_destination(self):
        self.generate()
        readme = self.project / "README.md"
        readme.write_text("user edits")
        self.assertIn("refusing to overwrite", self.generate(fails=True))
        self.assertEqual(readme.read_text(), "user edits")

    def test_local_files_are_never_exported(self):
        starter = self.base / "starter"
        shutil.copytree(ROOT / "template", starter / "template")
        shutil.copyfile(ROOT / "start.py", starter / "start.py")
        (starter / "template/.env").write_text("local setting")
        (starter / "template/docs/draft.md").write_text("private notes")
        self.command(sys.executable, starter / "start.py", self.project, "--purpose", "Test.")
        self.assertFalse((self.project / ".env").exists())
        self.assertFalse((self.project / "docs/draft.md").exists())

    def test_refuses_directory_symlink(self):
        original = self.base / "existing"
        original.mkdir()
        self.project.symlink_to(original, target_is_directory=True)
        self.assertIn("refusing to overwrite", self.generate(fails=True))
        self.assertEqual(list(original.iterdir()), [])

    def test_invalid_input_leaves_no_project(self):
        for purpose in ("  ", "one\ntwo"):
            with self.subTest(purpose=purpose):
                self.assertIn("one nonempty line", self.generate(purpose=purpose, fails=True))
                self.assertFalse(self.project.exists())

    def test_git_includes_guidance_and_excludes_local_state(self):
        self.generate()
        self.command("git", "init", "-q", cwd=self.project)
        ignored = {".env", ".env.local", ".handoff/log", ".worktrees/task/file"}
        for path in ignored | {".env.example"}:
            file = self.project / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.touch()
        files = self.command(
            "git", "ls-files", "--others", "--exclude-standard", cwd=self.project,
        ).splitlines()
        self.assertIn(".env.example", files)
        self.assertIn(".agents/skills/verify-change/SKILL.md", files)
        self.assertIn(".github/PULL_REQUEST_TEMPLATE.md", files)
        self.assertIn(".github/workflows/check.yml", files)
        self.assertFalse(set(files) & ignored)

    def test_unwired_project_cannot_pass(self):
        self.generate()
        self.assertIn("# two words\n", (self.project / "README.md").read_text())
        self.assertIn("make check", self.make("help"))
        for target in ("setup", "run", "build", "test", "check"):
            with self.subTest(target=target):
                self.assertIn("not configured", self.make(target, fails=True))

    def install_example(self, directory):
        for name in ("Makefile", "src/__main__.py", "src/words.py",
                     "test_cli.py", "test_boundary.py"):
            (directory / name).parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(EXAMPLE / name, directory / name)

    def test_working_example_detects_a_regression(self):
        self.generate()
        self.install_example(self.project)
        self.make("setup")
        self.assertEqual(self.make("run").strip(), "2")
        self.assertIn("Ran 2 tests", self.make("check"))
        source = self.project / "src/__main__.py"
        source.write_text("print(0)\n")
        output = self.make("check", fails=True)
        self.assertIn("FAIL: test_repeated_whitespace", output)
        self.assertIn("AssertionError", output)

    def test_import_guard_rejects_a_cli_dependency_even_when_behavior_passes(self):
        self.generate()
        self.install_example(self.project)
        source = self.project / "src/words.py"
        source.write_text("import argparse as cli\n" + source.read_text())
        self.make("test")
        output = self.make("check", fails=True)
        self.assertIn("src/words.py:1 imports argparse", output)

    def test_compare_catches_a_change_that_passes_both_local_checks(self):
        self.generate()
        before = self.base / "old build"
        after = self.base / "new build"
        for tree in (before, after):
            self.install_example(tree)
            self.command("make", "check", cwd=tree)
        compare = (
            "make", "compare", f"PROBE={EXAMPLE / 'probe'}",
            f"BASE={before}", f"CANDIDATE={after}",
        )
        self.assertIn("behavior matched", self.command(*compare, cwd=self.project))
        # Model a refactor that recognizes only ASCII whitespace.
        source = after / "src/words.py"
        source.write_text(
            'import re\ndef count(text):\n    return len(re.findall(r"\\S+", text, re.ASCII))\n'
        )
        self.command("make", "check", cwd=after)
        output = self.command(*compare, cwd=self.project, fails=True)
        self.assertIn(r'-["a\u00a0b", "2\n"', output)
        self.assertIn(r'+["a\u00a0b", "1\n"', output)

    def test_compare_rejects_invalid_evidence_and_isolates_state(self):
        self.generate()
        probe = self.project / "my probe"
        before = self.base / "before"
        before.mkdir()
        scratch = self.base / "scratch"
        scratch.mkdir()
        args = ("make", "compare", "PROBE=my probe", f"TMPDIR={scratch}")
        self.assertIn("Usage: make compare", self.make("compare", fails=True))
        probe.write_text('#!/bin/sh\nset -eu\ntest ! -f "$HOME/seen"\ntouch "$HOME/seen"\necho ok\n')
        probe.chmod(0o755)
        same = self.command(*args, "BASE=.", cwd=self.project, fails=True)
        self.assertIn("distinct build directories", same)
        self.command(*args, "BASE=../before", cwd=self.project)
        for command, reason in [
            ("echo ' '", "baseline probe produced no observations"),
            ("echo partial; exit 1", "baseline probe failed"),
            ('echo ok; test ! -f "$1/AGENTS.md"', "candidate probe failed"),
        ]:
            with self.subTest(command=command):
                probe.write_text("#!/bin/sh\n" + command + "\n")
                result = self.command(*args, "BASE=../before", cwd=self.project, fails=True)
                self.assertIn(reason, result)
                self.assertEqual(list(scratch.iterdir()), [])

    def test_probe_reports_child_diagnostics_and_preserves_line_endings(self):
        self.generate()
        before = self.base / "before"
        after = self.base / "after"
        for tree in (before, after):
            (tree / "dist").mkdir(parents=True)
        (before / "dist/words.pyz").write_text("print(2)\n")
        artifact = after / "dist/words.pyz"
        compare = (
            "make", "compare", f"PROBE={EXAMPLE / 'probe'}",
            f"BASE={before}", f"CANDIDATE={after}",
        )
        artifact.write_text("raise SystemExit('cannot read input')\n")
        output = self.command(*compare, cwd=self.project, fails=True)
        self.assertIn("failed for '' (exit 1): cannot read input", output)
        self.assertIn("candidate probe failed", output)
        artifact.write_text("print(2, end='\\r\\n')\n")
        output = self.command(*compare, cwd=self.project, fails=True)
        self.assertIn(r'+["", "2\r\n"', output)

    def wire_checks(self):
        self.generate()
        makefile = self.project / "Makefile"
        rules = makefile.read_text()
        makefile.write_text(
            rules[:rules.index("# Replace")]
            + "setup:\n\t@mkdir -p .handoff\n"
              "build:\n\t@cp price .handoff/price\n"
              "test:\n\t@test -s .handoff/price\n\n"
            + rules[rules.index("# Keep"):]
        )
        self.price = self.project / "price"
        self.price.write_text("standard 10\nchild 5\n")
        self.make("setup")
        self.make("check")  # No Git or probe needed to get started.
        directory = self.project / "checks"
        directory.mkdir()
        self.probe = directory / "tickets.probe"
        self.probe.write_text('#!/bin/sh\ncat "$1/.handoff/price"\n')
        self.probe.chmod(0o755)
        self.expected = directory / "tickets.expected"
        self.expected.write_text(self.price.read_text())

    def accept_checks(self):
        self.command("git", "init", "-q", cwd=self.project)
        self.command("git", "add", ".", cwd=self.project)
        self.command("git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                     "commit", "-qm", "Accepted prices", cwd=self.project)

    def pr_check(self, fails=False, base="HEAD"):
        scratch = self.base / "scratch directory"
        scratch.mkdir(exist_ok=True)
        workflow = (self.project / ".github/workflows/check.yml").read_text()
        self.assertIn("REPLAY_BASE: ${{ github.event.pull_request.base.sha }}", workflow)
        steps = re.findall(r"^      - run: (.+)$", workflow, re.MULTILINE)
        result = self.command(
            "sh", "-ec", "\n".join(steps), cwd=self.project, fails=fails,
            settings={"REPLAY_BASE": base, "TMPDIR": str(scratch)},
        )
        self.assertEqual(list(scratch.iterdir()), [])
        trees = self.command("git", "worktree", "list", "--porcelain", cwd=self.project)
        self.assertEqual(trees.count("worktree "), 1, trees)
        return result

    def test_check_discovers_examples_and_exposes_a_missed_change(self):
        self.wire_checks()
        self.make("check")
        self.price.write_text("standard 10\nchild 4\n")
        self.make("test")
        output = self.make("check", fails=True)
        self.assertIn("-child 5", output)
        self.assertIn("+child 4", output)
        self.assertIn("child 5", self.expected.read_text())

    def test_check_rejects_invalid_or_orphaned_cases(self):
        self.wire_checks()
        for text in ("blank\n", "same 1\nsame 2\n"):
            with self.subTest(text=text):
                self.price.write_text(text)
                self.expected.write_text(text)
                self.assertIn("Invalid or duplicate case", self.make("check", fails=True))
        self.probe.chmod(0o644)
        self.assertIn("executable probe", self.make("check", fails=True))
        self.expected.unlink()
        self.assertIn("tickets.expected", self.make("check", fails=True))
        self.expected.symlink_to(self.price)
        self.assertIn("regular file", self.make("check", fails=True))
        self.probe.unlink()
        self.expected.unlink()
        self.expected.write_text("only 1\n")
        self.assertIn("tickets.probe", self.make("check", fails=True))
        self.expected.unlink()
        self.expected.parent.rmdir()
        self.expected.parent.symlink_to("missing")
        self.assertIn("readable checks directory", self.make("check", fails=True))

    def test_pr_replays_changed_prices_once_and_allows_more_cases(self):
        self.wire_checks()
        self.accept_checks()
        (self.project / "README.md").write_text("Prices include tax.\n")
        self.assertNotIn("Replay ", self.pr_check())
        self.probe.write_text(self.probe.read_text() + 'echo "infant 0"\n')
        self.expected.write_text(self.expected.read_text() + "infant 0\n")
        self.assertNotIn("Replay ", self.pr_check())
        self.price.write_text("standard 10\nchild 4\n")
        self.expected.write_text(self.price.read_text() + "infant 0\n")
        result = self.pr_check()
        self.assertEqual(result.count("Check checks/tickets.expected"), 1, result)
        self.assertIn("Replay checks/tickets.probe", result)
        self.assertIn("base unavailable", self.pr_check(fails=True, base="missing"))

    def test_pr_rejects_deleted_cases_and_false_evidence(self):
        self.wire_checks()
        self.accept_checks()
        self.price.write_text("standard 10\nchild 4\n")
        self.probe.write_text('#!/bin/sh\necho "standard 10"\n')
        self.expected.write_text("standard 10\n")
        self.assertIn("Missing case: child", self.pr_check(fails=True))
        self.expected.write_text(self.price.read_text())
        self.probe.write_text('#!/bin/sh\necho "standard 10"\necho "child 4"\n')
        self.assertIn("Could not reproduce", self.pr_check(fails=True))
        self.probe.write_text('#!/bin/sh\ngrep -q "child 4" "$1/price" || exit 3\n'
                              'cat "$1/price"\n')
        failure = self.pr_check(fails=True)
        self.assertIn("baseline probe failed", failure)
        self.assertIn("Give new inputs new case IDs", failure)
        self.probe.unlink()
        self.expected.unlink()
        self.assertIn("Retire checks separately", self.pr_check(fails=True))
        self.price.write_text("standard 10\nchild 5\n")
        self.pr_check()

    def test_ci_checks_examples_even_if_the_project_replaces_its_makefile(self):
        self.wire_checks()
        self.accept_checks()
        (self.project / "Makefile").write_text(
            "setup:\n\t@mkdir -p .handoff\ncheck:\n\t@cp price .handoff/price\n"
        )
        self.price.write_text("standard 10\nchild 4\n")
        self.make("check")
        self.assertIn("+child 4", self.pr_check(fails=True))

    def test_pr_rechecks_inputs_when_only_a_shared_helper_was_weakened(self):
        self.wire_checks()
        helper = self.probe.parent / "read-price"
        helper.write_text(self.probe.read_text())
        self.probe.write_text('#!/bin/sh\nsh "$(dirname "$0")/read-price" "$1"\n')
        self.accept_checks()
        self.price.write_text("standard 10\nchild 4\n")
        helper.write_text('echo "standard 10"\necho "child 5"\n')
        self.make("check")
        self.assertIn("Original probe disagrees", self.pr_check(fails=True))

    def test_guard_blocks_private_paths_secrets_and_markers_without_echoing_secret(self):
        self.generate()
        self.command("git", "init", "-q", cwd=self.project)
        (self.project / ".env.example").write_text("API_KEY=replace-me\n")
        self.command("git", "add", ".", cwd=self.project)
        self.make("guard")

        # Private paths
        for bad_path in (".env", ".handoff/notes.txt", "cert.pem"):
            with self.subTest(bad_path=bad_path):
                target = self.project / bad_path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("private\n")
                self.command("git", "add", "-f", bad_path, cwd=self.project)
                output = self.make("guard", fails=True)
                self.assertIn("Private or generated path", output)
                self.command("git", "rm", "-qf", "--cached", bad_path, cwd=self.project)
                target.unlink()

        # Secret content (must not echo the secret value)
        secret = "sk-" + "A1b2C3d4" * 5
        leaked = self.project / "leaked.txt"
        leaked.write_text(f"token={secret}\n")
        self.command("git", "add", "leaked.txt", cwd=self.project)
        output = self.make("guard", fails=True)
        self.assertIn("Possible credential", output)
        self.assertNotIn(secret, output)
        self.command("git", "rm", "-qf", "--cached", "leaked.txt", cwd=self.project)
        leaked.unlink()

        # Conflict marker
        conflict = self.project / "conflict.txt"
        conflict.write_text("<<<<<<< HEAD\na\n=======\nb\n>>>>>>> other\n")
        self.command("git", "add", "conflict.txt", cwd=self.project)
        self.assertIn("Whitespace or conflict markers", self.make("guard", fails=True))
        self.command("git", "rm", "-qf", "--cached", "conflict.txt", cwd=self.project)
        conflict.unlink()

        # Oversized staged blob (> 5 MiB)
        large = self.project / "large.bin"
        large.write_bytes(b"x" * (5 * 1024 * 1024 + 1))
        self.command("git", "add", "large.bin", cwd=self.project)
        self.assertIn("exceeds 5 MiB", self.make("guard", fails=True))

    def test_hooks_installs_safely_and_runs_staged_guard_on_commit(self):
        self.generate()
        self.command("git", "init", "-q", cwd=self.project)

        # Refuses to clobber an existing executable hook
        existing = self.project / ".git/hooks/pre-commit"
        existing.write_text("#!/bin/sh\nexit 0\n")
        existing.chmod(0o755)
        self.assertIn("Existing hooks found", self.make("hooks", fails=True))
        existing.unlink()

        self.make("hooks")
        self.assertEqual(
            self.command("git", "config", "--get", "core.hooksPath", cwd=self.project).strip(),
            ".githooks",
        )
        self.command("git", "add", ".", cwd=self.project)
        self.command(
            "git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
            "commit", "-qm", "Initial", cwd=self.project,
        )

        # Even if unstaged guard.sh is weakened, pre-commit runs the staged copy
        (self.project / "scripts/guard.sh").write_text("#!/bin/sh\nexit 0\n")
        (self.project / "secret.txt").write_text("-----BEGIN RSA PRIVATE KEY-----\nabc\n")
        self.command("git", "add", "secret.txt", cwd=self.project)
        output = self.command(
            "git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
            "commit", "-qm", "Leak", cwd=self.project, fails=True,
        )
        self.assertIn("Possible credential", output)

    def test_check_receipt_detects_stale_source_and_mid_run_mutation(self):
        self.wire_checks()
        self.accept_checks()
        self.make("check")
        self.assertIn(
            "matches current source",
            self.command("sh", "scripts/receipt.sh", "verify", cwd=self.project),
        )

        # Editing source after make check invalidates the receipt
        self.price.write_text("standard 10\nchild 6\n")
        output = self.command("sh", "scripts/receipt.sh", "verify", cwd=self.project, fails=True)
        self.assertIn("Stale check receipt", output)

        # Re-running make check and committing the exact checked tree keeps receipt valid
        self.expected.write_text("standard 10\nchild 6\n")
        self.make("check")
        self.command("git", "add", "price", "checks/tickets.expected", cwd=self.project)
        self.command(
            "git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
            "commit", "-qm", "Update child price", cwd=self.project,
        )
        self.assertIn(
            "matches current source",
            self.command("sh", "scripts/receipt.sh", "verify", cwd=self.project),
        )

        # Mutating a tracked file during check fails with STALE and leaves no receipt
        makefile = self.project / "Makefile"
        makefile.write_text(
            makefile.read_text().replace(
                "@cp price .handoff/price",
                "@cp price .handoff/price && echo mut >> README.md",
            )
        )
        output = self.make("check", fails=True)
        self.assertIn("STALE: checkout changed during check", output)
        self.assertFalse((self.project / ".handoff/check.receipt").exists())

    def test_release_check_rehearses_clean_archive_and_scrubs_environment(self):
        self.wire_checks()
        # Require clean env (no caller PERSONAL_TOKEN and no untracked .env)
        makefile = self.project / "Makefile"
        makefile.write_text(
            makefile.read_text().replace(
                "@test -s .handoff/price",
                "@test -s .handoff/price && test -z \"$$PERSONAL_TOKEN\" && test ! -f .env",
            )
        )
        self.accept_checks()

        # Ignored local .env and caller env var must not leak into clean archive
        (self.project / ".env").write_text("SECRET=local\n")
        output = self.command(
            "make", "release-check", cwd=self.project,
            settings={"PERSONAL_TOKEN": "should-be-scrubbed"},
        )
        self.assertIn("Clean-HEAD release check passed", output)

        # Dirty working tree is rejected
        self.price.write_text("standard 10\nchild 9\n")
        output = self.make("release-check", fails=True)
        self.assertIn("clean HEAD", output)

    def test_evidence_enforces_contract_order_checksums_and_source_freshness(self):
        self.wire_checks()
        self.accept_checks()
        self.assertIn("No completed evidence run", self.make("evidence", fails=True))

        contract = self.project / "checks/acceptance.txt"
        contract.write_text("# Ordered user outcomes\nopen User opens the app\nsave User saves a change\n")
        shot = self.base / "saved.txt"
        shot.write_text("saved ok\n")

        # Out-of-order step is rejected; incomplete finish is marked FAILED
        run_dir = self.command(
            "sh", "scripts/evidence.sh", "start", "checks/acceptance.txt", cwd=self.project
        ).strip()
        bad_order = self.command(
            "sh", "scripts/evidence.sh", "pass", run_dir, "save", cwd=self.project, fails=True
        )
        self.assertIn("Unexpected acceptance step", bad_order)
        self.command("sh", "scripts/evidence.sh", "pass", run_dir, "open", cwd=self.project)
        self.command("sh", "scripts/evidence.sh", "finish", run_dir, cwd=self.project, fails=True)
        self.assertIn("FAILED", self.make("evidence", fails=True))

        # Full run with artifact verifies cleanly
        run_dir = self.command(
            "sh", "scripts/evidence.sh", "start", "checks/acceptance.txt", cwd=self.project
        ).strip()
        self.command("sh", "scripts/evidence.sh", "pass", run_dir, "open", cwd=self.project)
        self.command(
            "sh", "scripts/evidence.sh", "pass", run_dir, "save", str(shot), cwd=self.project
        )
        self.assertIn(
            "VERIFIED: 2/2 outcomes",
            self.command("sh", "scripts/evidence.sh", "finish", run_dir, cwd=self.project),
        )
        self.assertIn("VERIFIED: 2 outcomes", self.make("evidence"))

        # Tampering with an artifact is caught by manifest verification
        artifact = self.project / run_dir / "saved.txt"
        artifact.write_text("tampered\n")
        self.assertIn("Changed evidence: saved.txt", self.make("evidence", fails=True))
        artifact.write_text("saved ok\n")
        self.make("evidence")

        # Editing source after evidence run marks evidence STALE
        self.price.write_text("standard 10\nchild 8\n")
        self.assertIn("STALE: checkout changed", self.make("evidence", fails=True))
