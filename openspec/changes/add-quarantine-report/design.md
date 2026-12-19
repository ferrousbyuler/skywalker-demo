# Design: quarantine report

## Context

Quarantine already writes a `.reason.txt` beside every moved artifact
(see `pipeline/runner.py`). The report is a read-only view over that folder;
it must never move, delete, or "clean up" anything — quarantine is evidence.

## Decisions

- Read-only by construction: the command opens files for reading only, so it
  is safe to run against a live quarantine folder.
- Sort by the timestamp embedded in the quarantined filename, falling back
  to file mtime, so the report is stable across copies.
- An artifact without a reason file is reported as `reason: missing` rather
  than skipped — a gap in evidence is itself a finding.

## Risks

- Large quarantine folders: listing is O(n) with no content reads beyond the
  small reason files; acceptable at demo scale.
