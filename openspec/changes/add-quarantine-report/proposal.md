# Add a quarantine report

## Why

Quarantined output currently accumulates silently. An operator returning
after a week cannot tell whether the quarantine folder holds one stale
failure or a pattern. This change is also the worked example of the
propose → apply → archive shape in this demo repo.

## What Changes

- Add a `quarantine-report` command that lists quarantined artifacts with
  their reason files, newest first.
- No change to guard or quarantine behavior itself.

## Impact

- Affected specs: `publish-checklist` (one added requirement)
- Affected code: `pipeline/cli.py` (new subcommand), `tests/`
