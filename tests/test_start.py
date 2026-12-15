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


class StarterTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name)
        self.project = self.base / "two words"

    def command(self, *args, cwd=None, fails=False):
        # Git in a hook can otherwise target the caller's repository and index.
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        for key in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL", "GNUMAKEFLAGS"):
            env.pop(key, None)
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
        self.assertTrue((self.project / ".agents/skills/verify-change/SKILL.md").is_file())
        for path in self.project.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                target = (path.parent / link).resolve()
                self.assertTrue(target.is_relative_to(self.project.resolve()), link)
                self.assertTrue(target.is_file(), link)
        self.assertFalse((self.project / ".git").exists())
        self.assertFalse((self.project / "start.py").exists())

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
        self.assertIn(".github/workflows/check.yml", files)
        self.assertFalse(set(files) & ignored)

    def test_unwired_project_cannot_pass(self):
        self.generate()
        self.assertIn("# two words\n", (self.project / "README.md").read_text())
        self.assertIn("make check", self.make("help"))
        for target in ("setup", "run", "build", "test", "check"):
            with self.subTest(target=target):
                self.assertIn("not configured", self.make(target, fails=True))

    def test_working_example_detects_a_regression(self):
        self.generate()
        example = ROOT / "examples/python-cli"
        for name in ("Makefile", "src/__main__.py", "test_cli.py"):
            (self.project / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(example / name, self.project / name)
        self.make("setup")
        self.assertEqual(self.make("run").strip(), "2")
        self.assertIn("Ran 2 tests", self.make("check"))
        source = self.project / "src/__main__.py"
        source.write_text("print(0)\n")
        output = self.make("check", fails=True)
        self.assertIn("FAIL: test_repeated_whitespace", output)
        self.assertIn("AssertionError", output)
