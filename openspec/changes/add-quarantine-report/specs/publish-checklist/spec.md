# publish-checklist Specification (delta)

## ADDED Requirements

### Requirement: Quarantine is reportable

WHEN an operator asks for a quarantine report, THE SYSTEM SHALL list every
quarantined artifact newest first with its recorded reason, and SHALL NOT
move, modify, or delete anything in the quarantine folder.

#### Scenario: Artifact without a reason file

- **WHEN** a quarantined artifact has no reason file beside it
- **THEN** the report lists it with `reason: missing` instead of skipping it

#### Scenario: Empty quarantine

- **WHEN** the quarantine folder is empty or does not exist
- **THEN** the report states that plainly and exits successfully
