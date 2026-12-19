import importlib.util
import shutil
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EXAMPLE = REPO / "examples" / "author-ops"

_spec = importlib.util.spec_from_file_location("author_ops_release", EXAMPLE / "release.py")
release = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = release
_spec.loader.exec_module(release)

RELEASE_DAY = date(2026, 12, 21)


class AuthorOpsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.state = self.root / "state.md"
        shutil.copy(EXAMPLE / "state.md", self.state)
        self.chapters = self.root / "chapters"
        shutil.copytree(EXAMPLE / "chapters", self.chapters)
        self.out = self.root / "out"
        self.quarantine = self.root / "quarantine"

    def tearDown(self):
        self.tmp.cleanup()

    def run_demo(self):
        return release.run_release(
            self.state, self.chapters, self.out, self.quarantine, RELEASE_DAY
        )

    def test_state_parses_tiers_and_calendar(self):
        state = release.load_state(self.state)
        self.assertEqual([t.offset for t in state.tiers], [0, 5, 8])
        self.assertEqual(state.free_tier.latest_posted, 40)
        self.assertEqual(len(state.calendar), 4)

    def test_release_packages_every_platform_at_promised_offset(self):
        report = self.run_demo()
        self.assertTrue(report.guard_passed, report.failures)
        self.assertEqual(report.free_chapter, 41)
        self.assertEqual(
            {p.name for p in report.packets.values()},
            {"chapter-041.md", "chapter-046.md", "chapter-049.md"},
        )
        for packet in report.packets.values():
            self.assertIn("simulated=true", packet.read_text(encoding="utf-8"))

    def test_offset_drift_stops_preflight(self):
        # Deliberate failure: Patreon latest posted drifts one chapter
        # behind the promised +5 offset. Nothing may be packaged.
        text = self.state.read_text(encoding="utf-8").replace(
            "| Advance | Patreon | 5 | 45 |", "| Advance | Patreon | 5 | 44 |"
        )
        self.state.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "tier offset drift"):
            self.run_demo()
        self.assertFalse(self.out.exists())

    def test_missing_chapter_file_stops_preflight(self):
        (self.chapters / "chapter-049.md").unlink()
        with self.assertRaisesRegex(ValueError, "missing chapter file for Ream"):
            self.run_demo()
        self.assertFalse(self.out.exists())

    def test_misnumbered_chapter_heading_stops_preflight(self):
        path = self.chapters / "chapter-046.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "# Chapter 46", "# Chapter 45"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "heading does not say Chapter 46"):
            self.run_demo()

    def test_no_release_due_is_a_clean_preflight_stop(self):
        with self.assertRaisesRegex(ValueError, "no scheduled release due"):
            release.run_release(
                self.state, self.chapters, self.out, self.quarantine,
                date(2026, 12, 20),
            )

    def test_guard_catches_wrong_chapter_and_quarantines(self):
        state = release.load_state(self.state)
        row = release.preflight(state, self.chapters, RELEASE_DAY)
        packets = release.build_packets(state, row, self.chapters, self.out)
        # Tamper: Patreon packet now carries the free chapter.
        packets["Patreon"].write_text(
            packets["Patreon"].read_text(encoding="utf-8").replace(
                "# Chapter 46", "# Chapter 41"),
            encoding="utf-8",
        )
        failures = release.evaluate_guard(state, row, packets)
        self.assertTrue(any("wrong chapter" in f for f in failures), failures)
        dest = release.quarantine(self.out, self.quarantine, "; ".join(failures))
        self.assertTrue((dest / "REASON.txt").is_file())
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
