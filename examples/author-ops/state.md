# Author ops state — The Glass Meridian

Fictional sample data. "Maren Vale" and *The Glass Meridian* are invented for
this demo; no real author, serial, or platform account is involved.

This file is the record: release calendar, tier promises, and perk
obligations live here in plain markdown, not in the author's head or in a
chat transcript. If the author is sick, traveling, or handing the serial to
an assistant for a month, this file plus the runbook is the handoff.

## Tiers

Each advance tier is promised a fixed number of chapters ahead of the free
release. That offset is the product patrons are paying for, so it is an
invariant the release run checks, not a number anyone retypes from memory.

| Tier | Platform | Offset chapters | Latest chapter posted |
|---|---|---|---|
| Free | Royal Road | 0 | 40 |
| Advance | Patreon | 5 | 45 |
| Advance+ | Ream | 8 | 48 |

## Release calendar

One row per free-release day. Advance tiers post the same day, at their
offset. Status moves `scheduled` → `done` only when the output guard
passes for every platform.

| Date | Free chapter | Status |
|---|---|---|
| 2026-12-14 | 40 | done |
| 2026-12-21 | 41 | scheduled |
| 2026-12-28 | 42 | scheduled |
| 2027-01-04 | 43 | scheduled |

## Perk obligations

- [x] December side story posted to Advance+ (required) -- posted 2026-12-07
- [ ] Signed bookplate batch mailed (required) -- due 2027-01-15
- [ ] Volume 2 cover reveal post (optional) -- when art lands

## Notes

- Volume 1 (chapters 1–38) is stubbed on Royal Road ahead of the Kindle
  release; see the `stub-volume-for-kindle` OpenSpec change.
- Hiatus rule: if a release day will be missed, patrons hear about it
  before the free readers do, and the calendar row is edited, not deleted.
