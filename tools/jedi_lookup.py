"""Jedi layer: deterministic Python symbol resolution, no grep guessing.

Usage:
    python tools/jedi_lookup.py pipeline/runner.py run_checklist
    python tools/jedi_lookup.py pipeline/store.py parse_state --references

Jedi (https://github.com/davidhalter/jedi) statically resolves definitions,
references, and completions for Python. In the Skywalker Stack it is the
exact-symbol layer: Graphify maps the whole codebase, CodeReviewGraph scopes
review impact, Jedi answers "where is this Python symbol defined and used?"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import jedi


def find_symbol(path: Path, symbol: str) -> tuple[int, int]:
    """Return (line, column) of the first definition/assignment of `symbol`."""
    source = path.read_text(encoding="utf-8")
    for lineno, line in enumerate(source.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith((f"def {symbol}(", f"class {symbol}", f"{symbol} =")):
            return lineno, line.index(symbol)
    raise SystemExit(f"symbol {symbol!r} not found in {path}")


def lookup(path: Path, symbol: str, references: bool = False) -> list[str]:
    line, column = find_symbol(path, symbol)
    script = jedi.Script(path=str(path))
    lines: list[str] = []
    for definition in script.goto(line, column):
        lines.append(
            f"definition: {definition.module_path}:{definition.line} "
            f"{definition.type} {definition.full_name}"
        )
    if references:
        for ref in script.get_references(line, column):
            lines.append(f"reference:  {ref.module_path}:{ref.line} {ref.description}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve a Python symbol with Jedi.")
    parser.add_argument("path", type=Path, help="Python file defining the symbol")
    parser.add_argument("symbol", help="symbol name, e.g. run_checklist")
    parser.add_argument("--references", action="store_true", help="also list references")
    args = parser.parse_args(argv)
    for line in lookup(args.path, args.symbol, references=args.references):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
