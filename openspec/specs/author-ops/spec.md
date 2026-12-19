# author-ops Specification

## Purpose

Operations and continuity for a serial author running advance-chapter
tiers: release calendar, tier promises, and perk obligations in markdown
state; a release run that checks the promises before packaging anything;
an output guard as the definition of "posted"; quarantine instead of a
silently skipped platform. No prose is generated or edited, and nothing
is posted anywhere by this system.

## Requirements

### Requirement: Tier offset is an invariant

WHEN a release run starts, THE SYSTEM SHALL verify every advance tier's
latest posted chapter equals the free tier's latest posted chapter plus
that tier's promised offset, and SHALL stop before packaging anything if
any tier has drifted.

#### Scenario: Advance tier drifted one chapter behind

- **WHEN** the free latest is 40, a tier promises offset 5, and its
  latest posted chapter is 44
- **THEN** preflight fails naming the tier, the actual latest, and the
  expected latest, and no packets are produced

### Requirement: Chapter files are verified before packaging

WHEN a release run starts, THE SYSTEM SHALL verify the chapter file for
every platform exists and its heading number matches the chapter that
platform is promised for this release.

#### Scenario: Advance chapter file missing

- **WHEN** a platform's promised chapter file does not exist
- **THEN** preflight fails naming the platform and the missing file

#### Scenario: Chapter file misnumbered

- **WHEN** a chapter file's heading number differs from the chapter the
  platform is promised
- **THEN** preflight fails naming the file and the expected chapter

### Requirement: The guard defines "posted"

WHEN a release run completes, THE SYSTEM SHALL pass only if every
platform packet exists above the size floor and carries the exact
chapter that platform was promised. A zero exit code alone SHALL NOT
count as success, and a missing platform SHALL NOT be skipped silently.

#### Scenario: Packet carries the wrong chapter

- **WHEN** a platform packet's chapter heading differs from the promised
  chapter
- **THEN** the guard fails naming the platform and the expected chapter

### Requirement: Quarantine, never delete

WHEN the guard fails, THE SYSTEM SHALL move the release packets to a
quarantine folder with a reason file naming every guard failure. The
system SHALL NOT delete failed packets and SHALL NOT overwrite packets
that pass the guard.

#### Scenario: Failed release is quarantined with reasons

- **WHEN** the guard fails after packets were built
- **THEN** the packets are moved to quarantine and a reason file lists
  the failures

### Requirement: State is the record, prose is untouched

The system SHALL keep the release calendar, tier table, and perk
obligations in plain markdown a human can read and edit, and SHALL NOT
generate, rewrite, or edit chapter prose.

#### Scenario: Handoff to a stand-in

- **WHEN** someone other than the author picks up the repo
- **THEN** the state file alone tells them what posts next, where, and
  what is owed to patrons
