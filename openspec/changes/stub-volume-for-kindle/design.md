# Design: stubbing a volume

## Context

The release run's invariants are all relative to the free tier's latest
posted chapter. Stubbing touches old chapters only, so the safe shape is:
prove the offsets are untouched before and after, and never let the stub
operation share a run with a normal release day.

## Decisions

- Stub on a non-release day, so a mistake cannot compound with a posting.
- Keep a local archive of the stubbed chapters in the repo history;
  "removed from the platform" never means "deleted everywhere."
- Announce to patrons first, free readers second, with the calendar and
  state notes edited in the same commit as the announcement draft.

## Risks

- Platform rules change; re-check the current stubbing policy before
  applying, and record what was checked in the issue.
- Readers mid-volume lose their place; the stub names the exact chapter
  where the free serial resumes.
