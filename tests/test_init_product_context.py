from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parent.parent
SCRIPT = (
    ROOT
    / "plugins"
    / "product-launch-os"
    / "skills"
    / "initialize-product"
    / "scripts"
    / "init_product_context.py"
)


class InitProductContextTests(unittest.TestCase):
    def run_initializer(self, repository: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(repository)],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_creates_expected_context_files(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            repository = Path(temporary_directory)
            result = self.run_initializer(repository)

            self.assertEqual(result.returncode, 0, result.stderr)
            files = sorted(
                path.name for path in (repository / "docs" / "product").glob("*.md")
            )
            self.assertEqual(len(files), 12)
            self.assertIn("Created: 12; skipped: 0", result.stdout)

    def test_preserves_existing_files(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            repository = Path(temporary_directory)
            first_result = self.run_initializer(repository)
            self.assertEqual(first_result.returncode, 0, first_result.stderr)

            brief = repository / "docs" / "product" / "brief.md"
            brief.write_text("# User-authored brief\n", encoding="utf-8")
            second_result = self.run_initializer(repository)

            self.assertEqual(second_result.returncode, 0, second_result.stderr)
            self.assertEqual(brief.read_text(encoding="utf-8"), "# User-authored brief\n")
            self.assertIn("Created: 0; skipped: 12", second_result.stdout)

    def test_rejects_nonexistent_repository(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            repository = Path(temporary_directory) / "missing"
            result = self.run_initializer(repository)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("repository directory does not exist", result.stderr)
            self.assertFalse(repository.exists())


if __name__ == "__main__":
    unittest.main()
