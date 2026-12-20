import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import preflight  # noqa: E402


class PreflightTests(unittest.TestCase):
    def test_missing_binary_fails(self):
        check = preflight._cli_version("definitely-not-a-real-binary-xyz", "--version")
        self.assertFalse(check.ok)

    def test_missing_artifact_fails_freshness(self):
        with tempfile.TemporaryDirectory() as tmp:
            check = preflight._freshness(Path(tmp), Path("graphify-out/graph.json"), [])
            self.assertFalse(check.ok)

    def test_fresh_artifact_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "graphify-out").mkdir()
            artifact = root / "graphify-out" / "graph.json"
            artifact.write_text("{}")
            check = preflight._freshness(root, Path("graphify-out/graph.json"), [])
            self.assertTrue(check.ok)

    def test_jedi_package_check_shape(self):
        check = preflight._package_version("jedi")
        self.assertEqual(check.name, "jedi")
        self.assertIsInstance(check.ok, bool)

    def test_ael_check_skips_when_absent(self):
        # Optional layer: no ael on PATH must SKIP, never FAIL, so
        # clones without AEL keep working.
        with unittest.mock.patch.object(
            preflight.shutil, "which", return_value=None
        ):
            check = preflight._ael_check(Path("."))
        self.assertTrue(check.ok)
        self.assertTrue(check.skipped)


if __name__ == "__main__":
    unittest.main()
