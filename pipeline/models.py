"""Data model for one recurring publish checklist run."""

from __future__ import annotations

from dataclasses import dataclass, field

VALID_STATUSES = ("pending", "done", "skipped", "failed")


@dataclass
class ChecklistItem:
    """One step of the recurring workflow, tracked in markdown state."""

    name: str
    required: bool = True
    status: str = "pending"
    note: str = ""

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("checklist item name must not be empty")
        if self.status not in VALID_STATUSES:
            raise ValueError(f"unknown status {self.status!r}; expected one of {VALID_STATUSES}")

    @property
    def is_complete(self) -> bool:
        return self.status in ("done", "skipped")


@dataclass
class RunReport:
    """Result of a checklist run, including the output-guard verdict."""

    items: list[ChecklistItem] = field(default_factory=list)
    guard_passed: bool = False
    guard_failures: list[str] = field(default_factory=list)
    quarantined_to: str | None = None

    @property
    def required_incomplete(self) -> list[ChecklistItem]:
        return [i for i in self.items if i.required and not i.is_complete]
