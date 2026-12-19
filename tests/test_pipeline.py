import tempfile
import unittest
from pathlib import Path

from pipeline.models import ChecklistItem
from pipeline.runner import evaluate_guard, preflight, run_checklist
from pipeline.store import parse_state, render_state

GOOD_STATE = """# Publish checklist state

- [x] Draft reviewed (required)
- [x] Links checked (required)
- [-] Social post queued (optional) -- skipped this week
"""


class StoreTests(unittest.TestCase):
    def test_round_trip(self):
        items = parse_state(GOOD_STATE)
        self.assertEqual(len(items), 3)
        self.assertEqual(parse_state(render_state(items))[2].note, "skipped this week")

    def test_malformed_line_rejected(self):
        with self.assertRaises(ValueError):
            parse_state("- [?] Draft reviewed (required)\n")

    def test_bad_status_rejected(self):
        with self.assertRaises(ValueError):
            ChecklistItem(name="x", status="maybe")


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.state = self.root / "state.md"
        self.output = self.root / "report.md"
        self.quarantine = self.root / "quarantine"

    def tearDown(self):
        self.tmp.cleanup()

    def test_preflight_missing_state(self):
        with self.assertRaises(FileNotFoundError):
            preflight(self.root / "nope.md")

    def test_guard_passes_when_complete_and_output_sized(self):
        self.state.write_text(GOOD_STATE)
        self.output.write_text("x" * 200)
        report = run_checklist(self.state, self.output, self.quarantine)
        self.assertTrue(report.guard_passed)
        self.assertTrue(self.output.exists())

    def test_guard_fails_and_quarantines_incomplete(self):
        self.state.write_text("- [ ] Draft reviewed (required)\n")
        self.output.write_text("x" * 200)
        report = run_checklist(self.state, self.output, self.quarantine)
        self.assertFalse(report.guard_passed)
        self.assertFalse(self.output.exists())
        self.assertTrue(Path(report.quarantined_to).exists())
        self.assertTrue(Path(report.quarantined_to + ".reason.txt").exists())

    def test_guard_size_floor(self):
        items = parse_state(GOOD_STATE)
        self.output.write_text("tiny")
        self.assertTrue(any("size floor" in f for f in evaluate_guard(items, self.output)))


if __name__ == "__main__":
    unittest.main()
