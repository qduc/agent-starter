"""Keep command-line dependencies at the entry point."""

import ast
from pathlib import Path
import unittest


class BoundaryTest(unittest.TestCase):
    def test_counting_has_no_cli_imports(self):
        source = Path("src/words.py")
        for node in ast.walk(ast.parse(source.read_text(), filename=str(source))):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                modules = [node.module or ""]
            else:
                continue
            for module in modules:
                if module.split(".")[0] in {"argparse", "sys", "__main__"}:
                    self.fail(
                        f"{source}:{node.lineno} imports {module}. "
                        "Keep CLI access in __main__.py and pass text to count()."
                    )
