# publish-checklist Specification

## Purpose

The demo recurring workflow: state in markdown, preflight before work, an
output guard as the definition of done, and quarantine instead of deletion.

## Requirements

### Requirement: Markdown state is the record

The system SHALL store checklist state in a plain markdown file that a human
can read and edit, one item per line with status, required/optional kind, and
an optional note.

#### Scenario: State round-trips

- **WHEN** state is parsed and rendered back to markdown
- **THEN** every item's name, kind, status, and note are preserved

#### Scenario: Malformed state is rejected, not guessed

- **WHEN** the state file contains a line that looks like a checklist item
  but does not parse
- **THEN** the system SHALL stop with an error naming the line number

### Requirement: Preflight before work

WHEN a run starts, THE SYSTEM SHALL verify the state file exists, parses, and
contains at least one item, and otherwise stop before producing output.

#### Scenario: Missing state file

- **WHEN** a run starts and the state file does not exist
- **THEN** the run fails at preflight and no output is produced or moved

### Requirement: The output guard defines done

WHEN a run completes, THE SYSTEM SHALL pass only if every required item is
complete and the output artifact exists above the size floor. A zero exit
code alone SHALL NOT count as success.

#### Scenario: Required item incomplete

- **WHEN** a required item is still pending
- **THEN** the guard fails and names the incomplete item

#### Scenario: Output below the size floor

- **WHEN** the output artifact exists but is smaller than the size floor
- **THEN** the guard fails, even if every item is complete

### Requirement: Quarantine, never delete

WHEN the guard fails and an output artifact exists, THE SYSTEM SHALL move it
to a quarantine folder with a reason file naming every guard failure. The
system SHALL NOT delete failed output and SHALL NOT overwrite output that
passes the guard.

#### Scenario: Failed output is quarantined with reasons

- **WHEN** the guard fails with an existing output artifact
- **THEN** the artifact is moved to quarantine and a reason file lists the
  failures
