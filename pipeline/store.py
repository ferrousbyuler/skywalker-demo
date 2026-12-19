"""Markdown state: the checklist lives in a plain file a human can read and edit.

Format (one item per line):

    - [x] Draft reviewed (required)
    - [ ] Links checked (required)
    - [-] Social post queued (optional) -- skipped this week

``[x]`` done, ``[ ]`` pending, ``[-]`` skipped, ``[!]`` failed.
"""

from __future__ import annotations

import re
from pathlib import Path

from pipeline.models import ChecklistItem

_MARKERS = {"x": "done", " ": "pending", "-": "skipped", "!": "failed"}
_REVERSE = {v: k for k, v in _MARKERS.items()}
_LINE = re.compile(
    r"^- \[(?P<marker>[ x\-!])\] (?P<name>.+?) \((?P<kind>required|optional)\)"
    r"(?: -- (?P<note>.*))?$"
)


def parse_state(text: str) -> list[ChecklistItem]:
    """Parse markdown checklist state; reject lines that look like items but don't parse."""
    items: list[ChecklistItem] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if not line.startswith("- ["):
            continue
        match = _LINE.match(line)
        if match is None:
            # EARS: WHEN state contains a malformed checklist line, THE SYSTEM
            # SHALL stop with a clear error naming the line, not guess.
            raise ValueError(f"malformed checklist line {lineno}: {line!r}")
        items.append(
            ChecklistItem(
                name=match.group("name"),
                required=match.group("kind") == "required",
                status=_MARKERS[match.group("marker")],
                note=match.group("note") or "",
            )
        )
    return items


def render_state(items: list[ChecklistItem]) -> str:
    lines = ["# Publish checklist state", ""]
    for item in items:
        kind = "required" if item.required else "optional"
        line = f"- [{_REVERSE[item.status]}] {item.name} ({kind})"
        if item.note:
            line += f" -- {item.note}"
        lines.append(line)
    return "\n".join(lines) + "\n"


def load_state(path: Path) -> list[ChecklistItem]:
    return parse_state(path.read_text(encoding="utf-8"))


def save_state(path: Path, items: list[ChecklistItem]) -> None:
    path.write_text(render_state(items), encoding="utf-8")
