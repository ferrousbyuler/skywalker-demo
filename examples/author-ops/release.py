"""Author-ops chapter release run: preflight, packets, guard, quarantine.

The recurring job behind a serial: on release day the free chapter posts,
and every advance tier posts exactly its promised offset ahead. This run
checks that invariant before packaging anything, writes one posting packet
per platform as a local file (simulated — nothing leaves the machine, no
credentials, no real posting), and lets an output guard decide "done".

Usage:
    python examples/author-ops/release.py \
        --state examples/author-ops/state.md \
        --chapters examples/author-ops/chapters \
        --out examples/author-ops/out \
        --date 2026-12-21
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path

MIN_PACKET_BYTES = 64


@dataclass
class Tier:
    name: str
    platform: str
    offset: int
    latest_posted: int

    @property
    def slug(self) -> str:
        return re.sub(r"[^a-z0-9]+", "-", self.platform.lower()).strip("-")


@dataclass
class CalendarRow:
    day: date
    free_chapter: int
    status: str


@dataclass
class AuthorState:
    tiers: list[Tier] = field(default_factory=list)
    calendar: list[CalendarRow] = field(default_factory=list)

    @property
    def free_tier(self) -> Tier:
        for tier in self.tiers:
            if tier.offset == 0:
                return tier
        raise ValueError("state has no free tier (offset 0)")


@dataclass
class ReleaseReport:
    free_chapter: int | None = None
    packets: dict[str, Path] = field(default_factory=dict)
    guard_passed: bool = False
    failures: list[str] = field(default_factory=list)
    quarantined_to: str | None = None


_TIER_ROW = re.compile(
    r"^\|\s*(?P<name>[^|]+?)\s*\|\s*(?P<platform>[^|]+?)\s*\|"
    r"\s*(?P<offset>\d+)\s*\|\s*(?P<latest>\d+)\s*\|$"
)
_CAL_ROW = re.compile(
    r"^\|\s*(?P<day>\d{4}-\d{2}-\d{2})\s*\|\s*(?P<chapter>\d+)\s*\|"
    r"\s*(?P<status>scheduled|done)\s*\|$"
)
_CHAPTER_HEADING = re.compile(r"^#\s+Chapter\s+(?P<number>\d+)\b", re.MULTILINE)


def parse_state(text: str) -> AuthorState:
    """Parse tier and calendar tables from markdown state; reject ambiguity."""
    state = AuthorState()
    for lineno, line in enumerate(text.splitlines(), start=1):
        tier = _TIER_ROW.match(line)
        if tier:
            state.tiers.append(
                Tier(
                    name=tier.group("name"),
                    platform=tier.group("platform"),
                    offset=int(tier.group("offset")),
                    latest_posted=int(tier.group("latest")),
                )
            )
            continue
        row = _CAL_ROW.match(line)
        if row:
            state.calendar.append(
                CalendarRow(
                    day=date.fromisoformat(row.group("day")),
                    free_chapter=int(row.group("chapter")),
                    status=row.group("status"),
                )
            )
            continue
        if line.startswith("|") and "---" not in line and "Tier" not in line \
                and "Date" not in line:
            # EARS: WHEN state contains a table row that does not parse, THE
            # SYSTEM SHALL stop naming the line, not guess at tier promises.
            raise ValueError(f"malformed state table line {lineno}: {line!r}")
    if not state.tiers:
        raise ValueError("state has no tier table")
    if not state.calendar:
        raise ValueError("state has no release calendar")
    return state


def load_state(path: Path) -> AuthorState:
    return parse_state(path.read_text(encoding="utf-8"))


def chapter_path(chapters_dir: Path, number: int) -> Path:
    return chapters_dir / f"chapter-{number:03d}.md"


def preflight(state: AuthorState, chapters_dir: Path, run_date: date) -> CalendarRow:
    """Verify the release is due and every tier promise still holds.

    Returns the calendar row being released. Raises ValueError naming the
    gap; nothing is packaged when preflight fails.
    """
    due = [r for r in state.calendar if r.status == "scheduled" and r.day <= run_date]
    if not due:
        raise ValueError(f"no scheduled release due on or before {run_date}")
    row = min(due, key=lambda r: r.day)

    free = state.free_tier
    # EARS: WHEN a release run starts, THE SYSTEM SHALL verify every advance
    # tier's latest posted chapter equals the free latest plus its promised
    # offset, and SHALL stop on drift instead of compounding it.
    for tier in state.tiers:
        expected = free.latest_posted + tier.offset
        if tier.latest_posted != expected:
            raise ValueError(
                f"tier offset drift: {tier.name} ({tier.platform}) latest posted "
                f"is {tier.latest_posted}, expected {expected} "
                f"(free {free.latest_posted} + offset {tier.offset})"
            )
    if row.free_chapter != free.latest_posted + 1:
        raise ValueError(
            f"calendar says free chapter {row.free_chapter} is next, but free "
            f"latest posted is {free.latest_posted}"
        )

    # EARS: WHEN a release run starts, THE SYSTEM SHALL verify the chapter
    # file for every platform exists and its heading number matches the
    # chapter that platform is promised.
    for tier in state.tiers:
        number = row.free_chapter + tier.offset
        path = chapter_path(chapters_dir, number)
        if not path.is_file():
            raise ValueError(f"missing chapter file for {tier.platform}: {path}")
        heading = _CHAPTER_HEADING.search(path.read_text(encoding="utf-8"))
        if heading is None or int(heading.group("number")) != number:
            raise ValueError(
                f"chapter file {path} heading does not say Chapter {number}"
            )
    return row


def build_packets(
    state: AuthorState, row: CalendarRow, chapters_dir: Path, out_dir: Path
) -> dict[str, Path]:
    """Write one simulated posting packet per platform. Local files only."""
    packets: dict[str, Path] = {}
    for tier in state.tiers:
        number = row.free_chapter + tier.offset
        body = chapter_path(chapters_dir, number).read_text(encoding="utf-8")
        packet_dir = out_dir / tier.slug
        packet_dir.mkdir(parents=True, exist_ok=True)
        packet = packet_dir / f"chapter-{number:03d}.md"
        packet.write_text(
            f"<!-- posting packet: platform={tier.platform} tier={tier.name} "
            f"chapter={number} release-date={row.day.isoformat()} "
            f"simulated=true -->\n\n{body}",
            encoding="utf-8",
        )
        packets[tier.platform] = packet
    return packets


def evaluate_guard(
    state: AuthorState, row: CalendarRow, packets: dict[str, Path]
) -> list[str]:
    """Return guard failures; empty means every platform is genuinely ready."""
    failures: list[str] = []
    for tier in state.tiers:
        number = row.free_chapter + tier.offset
        packet = packets.get(tier.platform)
        # EARS: WHEN a release run completes, THE SYSTEM SHALL pass only if
        # every platform packet exists carrying the exact chapter that
        # platform was promised. A zero exit code alone SHALL NOT count.
        if packet is None or not packet.is_file():
            failures.append(f"packet missing for {tier.platform} chapter {number}")
            continue
        text = packet.read_text(encoding="utf-8")
        heading = _CHAPTER_HEADING.search(text)
        if heading is None or int(heading.group("number")) != number:
            failures.append(
                f"packet for {tier.platform} carries the wrong chapter "
                f"(expected {number}): {packet}"
            )
        if packet.stat().st_size < MIN_PACKET_BYTES:
            failures.append(f"packet below size floor for {tier.platform}: {packet}")
    return failures


def quarantine(out_dir: Path, quarantine_dir: Path, reason: str) -> Path:
    """Move a failed release aside with a reason file; never delete it."""
    quarantine_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = quarantine_dir / f"author-ops-release-{stamp}"
    shutil.move(str(out_dir), str(dest))
    (dest / "REASON.txt").write_text(reason + "\n", encoding="utf-8")
    return dest


def run_release(
    state_path: Path,
    chapters_dir: Path,
    out_dir: Path,
    quarantine_dir: Path,
    run_date: date,
) -> ReleaseReport:
    """Preflight, package, guard. Quarantine the packets on guard failure."""
    if not state_path.is_file():
        raise FileNotFoundError(f"state file not found: {state_path}")
    state = load_state(state_path)
    row = preflight(state, chapters_dir, run_date)
    packets = build_packets(state, row, chapters_dir, out_dir)
    failures = evaluate_guard(state, row, packets)
    report = ReleaseReport(
        free_chapter=row.free_chapter,
        packets=packets,
        guard_passed=not failures,
        failures=failures,
    )
    if failures and out_dir.is_dir():
        # EARS: WHEN the guard fails, THE SYSTEM SHALL quarantine the
        # packets with a reason file instead of silently skipping a
        # platform or deleting the evidence.
        report.quarantined_to = str(
            quarantine(out_dir, quarantine_dir, "; ".join(failures))
        )
    return report


def main(argv: list[str] | None = None) -> int:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Run the author-ops release guard.")
    parser.add_argument("--state", type=Path, default=here / "state.md")
    parser.add_argument("--chapters", type=Path, default=here / "chapters")
    parser.add_argument("--out", type=Path, default=here / "out")
    parser.add_argument("--quarantine-dir", type=Path, default=Path("quarantine"))
    parser.add_argument(
        "--date", type=date.fromisoformat, default=date.today(),
        help="release date to run for (default: today)",
    )
    args = parser.parse_args(argv)

    try:
        report = run_release(
            args.state, args.chapters, args.out, args.quarantine_dir, args.date
        )
    except (FileNotFoundError, ValueError) as exc:
        print(f"preflight failed: {exc}", file=sys.stderr)
        return 2

    for platform, packet in sorted(report.packets.items()):
        print(f"packet  {platform}: {packet}")
    if report.guard_passed:
        print(f"guard: PASS (free chapter {report.free_chapter}, "
              f"{len(report.packets)} platforms)")
        return 0
    print("guard: FAIL")
    for failure in report.failures:
        print(f"  - {failure}")
    if report.quarantined_to:
        print(f"quarantined to: {report.quarantined_to}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
