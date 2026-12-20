"""Skywalker Stack preflight: verify tools, versions, and artifact freshness.

A check enforces anything that must not slip; prose alone is not a control.
Exit code 0 only if every required check passes. Use --json for evidence.

Usage:
    python tools/preflight.py [--repo PATH] [--json]
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Check:
    name: str
    ok: bool
    detail: str
    skipped: bool = False


def _cli_version(binary: str, *args: str) -> Check:
    path = shutil.which(binary)
    if path is None:
        return Check(binary, False, "not on PATH")
    try:
        proc = subprocess.run(
            [path, *args], capture_output=True, text=True, timeout=30, check=False
        )
        first = (proc.stdout or proc.stderr).strip().splitlines()
        detail = first[0] if first else f"exit {proc.returncode}, no output"
        return Check(binary, proc.returncode == 0, detail)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return Check(binary, False, str(exc))


def _package_version(distribution: str) -> Check:
    try:
        return Check(distribution, True, importlib.metadata.version(distribution))
    except importlib.metadata.PackageNotFoundError:
        return Check(distribution, False, "not installed in this Python environment")


def _freshness(repo: Path, artifact: Path, sources: list[Path]) -> Check:
    target = repo / artifact
    if not target.exists():
        return Check(str(artifact), False, "missing — rebuild required")
    newest_source = max((p.stat().st_mtime for p in sources if p.exists()), default=0)
    fresh = target.stat().st_mtime >= newest_source
    return Check(str(artifact), fresh, "fresh" if fresh else "stale — rebuild required")


def _ael_check(repo: Path) -> Check:
    """Optional AEL layer: SKIP when ael is absent, enforce when present.

    Clones without AEL must not break; clones with it get the
    machine-checked invariants in .ael/ verified like everything else.
    """
    path = shutil.which("ael")
    if path is None:
        return Check("ael check (optional)", True,
                     "ael not on PATH — optional layer skipped", skipped=True)
    try:
        proc = subprocess.run(
            [path, "check"], cwd=repo, capture_output=True, text=True,
            timeout=120, check=False,
        )
        first = (proc.stdout or proc.stderr).strip().splitlines()
        detail = first[0] if first else f"exit {proc.returncode}, no output"
        return Check("ael check (optional)", proc.returncode == 0, detail)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return Check("ael check (optional)", False, str(exc))


def run_checks(repo: Path) -> list[Check]:
    py_sources = (
        sorted(repo.glob("pipeline/*.py"))
        + sorted(repo.glob("tools/*.py"))
        + sorted(repo.glob("examples/author-ops/*.py"))
    )
    checks = [
        _cli_version("graphify", "--version"),
        _cli_version("code-review-graph", "--version"),
        _cli_version("openspec", "--version"),
        _package_version("jedi"),
        _freshness(repo, Path("graphify-out/graph.json"), py_sources),
        _freshness(repo, Path(".code-review-graph/graph.db"), py_sources),
        Check(
            "openspec/specs",
            any((repo / "openspec" / "specs").glob("*/spec.md")),
            "spec present" if any((repo / "openspec" / "specs").glob("*/spec.md")) else "no spec",
        ),
        _ael_check(repo),
    ]
    return checks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify the Skywalker Stack in this repo.")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--json", action="store_true", help="emit JSON evidence")
    args = parser.parse_args(argv)

    checks = run_checks(args.repo)
    passed = all(c.ok for c in checks)
    if args.json:
        print(json.dumps({"passed": passed, "checks": [asdict(c) for c in checks]}, indent=2))
    else:
        for check in checks:
            label = "SKIP" if check.skipped else ("PASS" if check.ok else "FAIL")
            print(f"{label}  {check.name}: {check.detail}")
        print("preflight:", "PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
