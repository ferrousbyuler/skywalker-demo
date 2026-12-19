# author-ops Specification (delta)

## ADDED Requirements

### Requirement: Stubbing never moves a tier promise

WHEN a completed volume is stubbed ahead of a store release, THE SYSTEM
SHALL keep every tier's promised offset and latest posted chapter
unchanged, SHALL archive the stubbed chapters locally before removal,
and SHALL NOT stub on a scheduled release day.

#### Scenario: Offsets verified around the stub

- **WHEN** stubbing completes and the next release run starts
- **THEN** preflight passes with the same tier offsets as before stubbing

#### Scenario: Stub attempted on release day

- **WHEN** the stub date equals a scheduled release date
- **THEN** the operation is refused and rescheduled, not combined with
  the release
