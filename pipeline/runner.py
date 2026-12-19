"""Preflight, output guard, and quarantine for a checklist run.

The guard is the definition of done: a zero exit code is not success.
Bad output is quarantined, never deleted and never overwritten.
"""

from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path

from pipeline.models import ChecklistItem, RunReport
from pipeline.store import load_state

MIN_OUTPUT_BYTES = 64


def preflight(state_path: Path) -> list[ChecklistItem]:
    """Verify inputs exist and parse before any work starts."""
    # EARS: WHEN a run starts, THE SYSTEM SHALL verify the state file exists
    # and parses, and otherwise stop before producing output.
    if not state_path.is_file():
        raise FileNotFoundError(f"state file not found: {state_path}")
    items = load_state(state_path)
    if not items:
        raise ValueError(f"state file has no checklist items: {state_path}")
    return items


def evaluate_guard(items: list[ChecklistItem], output_path: Path) -> list[str]:
    """Return guard failures; empty list means the run is genuinely done."""
    failures: list[str] = []
    for item in items:
        if item.required and not item.is_complete:
            failures.append(f"required item not complete: {item.name} ({item.status})")
    if not output_path.is_file():
        failures.append(f"output missing: {output_path}")
    elif output_path.stat().st_size < MIN_OUTPUT_BYTES:
        failures.append(
            f"output below size floor ({output_path.stat().st_size} < {MIN_OUTPUT_BYTES} bytes)"
        )
    return failures


def quarantine(output_path: Path, quarantine_dir: Path, reason: str) -> Path:
    """Move a failed output aside with a reason file; never delete it."""
    quarantine_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = quarantine_dir / f"{output_path.stem}-{stamp}{output_path.suffix}"
    shutil.move(str(output_path), str(dest))
    dest.with_suffix(dest.suffix + ".reason.txt").write_text(reason + "\n", encoding="utf-8")
    return dest


def run_checklist(state_path: Path, output_path: Path, quarantine_dir: Path) -> RunReport:
    """Run preflight + guard over existing state/output; quarantine on guard failure."""
    items = preflight(state_path)
    failures = evaluate_guard(items, output_path)
    report = RunReport(items=items, guard_passed=not failures, guard_failures=failures)
    if failures and output_path.is_file():
        report.quarantined_to = str(
            quarantine(output_path, quarantine_dir, "; ".join(failures))
        )
    return report
