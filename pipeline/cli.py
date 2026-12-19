"""CLI: python -m pipeline.cli --state state.md --output out/report.md"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pipeline.runner import run_checklist


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the publish-checklist guard.")
    parser.add_argument("--state", type=Path, required=True, help="markdown checklist state")
    parser.add_argument("--output", type=Path, required=True, help="output artifact to guard")
    parser.add_argument(
        "--quarantine-dir", type=Path, default=Path("quarantine"),
        help="where failed output is moved (default: quarantine/)",
    )
    args = parser.parse_args(argv)

    try:
        report = run_checklist(args.state, args.output, args.quarantine_dir)
    except (FileNotFoundError, ValueError) as exc:
        print(f"preflight failed: {exc}", file=sys.stderr)
        return 2

    for item in report.items:
        print(f"{item.status:>7}  {item.name}")
    if report.guard_passed:
        print("guard: PASS")
        return 0
    print("guard: FAIL")
    for failure in report.guard_failures:
        print(f"  - {failure}")
    if report.quarantined_to:
        print(f"quarantined to: {report.quarantined_to}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
