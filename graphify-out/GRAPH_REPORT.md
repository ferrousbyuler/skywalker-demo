# Graph Report - skywalker-stack-demo  (2026-12-19)

## Corpus Check
- 38 files · ~8,508 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 2)

## Summary
- 252 nodes · 355 edges · 29 communities (20 shown, 9 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ec6d9d6d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ChecklistItem
- release.py
- Requirements
- jedi_lookup.py
- preflight.py
- Runbook: publish checklist
- skywalker-demo — the Skywalker Stack, working
- Agent charter
- recurring-workflow-run.md
- Requirement: Quarantine is reportable
- Continuity bible — The Glass Meridian
- ADR 0001: Which graph artifacts are committed
- Credential setup
- change-proposal.md
- Design: quarantine report
- Add a quarantine report
- PreflightTests
- report.md
- state.md
- tasks.md
- Requirements
- AuthorOpsTests
- Requirement: Stubbing never moves a tier promise
- Design: stubbing a volume
- Stub Volume 1 for the Kindle release
- chapter-041.md
- chapter-046.md
- chapter-049.md
- stub-volume-for-kindle/tasks.md

## God Nodes (most connected - your core abstractions)
1. `ChecklistItem` - 17 edges
2. `run_checklist()` - 13 edges
3. `run_release()` - 11 edges
4. `AuthorOpsTests` - 11 edges
5. `preflight()` - 9 edges
6. `parse_state()` - 8 edges
7. `preflight()` - 8 edges
8. `AuthorState` - 7 edges
9. `build_packets()` - 7 edges
10. `run_checks()` - 7 edges

## Surprising Connections (you probably didn't know these)
- `StoreTests` --uses--> `ChecklistItem`  [INFERRED]
  tests/test_pipeline.py → pipeline/models.py
- `evaluate_guard()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/runner.py → pipeline/models.py
- `preflight()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/runner.py → pipeline/models.py
- `load_state()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/store.py → pipeline/models.py
- `render_state()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/store.py → pipeline/models.py

## Import Cycles
- None detected.

## Communities (29 total, 9 thin omitted)

### Community 0 - "ChecklistItem"
Cohesion: 0.10
Nodes (12): ChecklistItem, RunReport, evaluate_guard(), preflight(), quarantine(), run_checklist(), load_state(), parse_state() (+4 more)

### Community 1 - "release.py"
Cohesion: 0.17
Nodes (13): AuthorState, build_packets(), CalendarRow, chapter_path(), evaluate_guard(), load_state(), main(), parse_state() (+5 more)

### Community 2 - "Requirements"
Cohesion: 0.14
Nodes (13): publish-checklist Specification, Purpose, Requirement: Markdown state is the record, Requirement: Preflight before work, Requirement: Quarantine, never delete, Requirement: The output guard defines done, Requirements, Scenario: Failed output is quarantined with reasons (+5 more)

### Community 3 - "jedi_lookup.py"
Cohesion: 0.16
Nodes (4): main(), find_symbol(), lookup(), main()

### Community 4 - "preflight.py"
Cohesion: 0.27
Nodes (6): Check, _cli_version(), _freshness(), main(), _package_version(), run_checks()

### Community 5 - "Runbook: publish checklist"
Cohesion: 0.29
Nodes (6): Evidence, Failure handling, Inputs, Run, Runbook: publish checklist, What happens

### Community 6 - "skywalker-demo — the Skywalker Stack, working"
Cohesion: 0.25
Nodes (7): Flagship use case: author ops, Proof points, Quickstart, skywalker-demo — the Skywalker Stack, working, The Skywalker Stack, What it replaces, What's in this repo

### Community 7 - "Agent charter"
Cohesion: 0.33
Nodes (5): Agent charter, Before you touch code, Navigating the codebase (Skywalker Stack), Rules that must not slip, Verify

### Community 8 - "recurring-workflow-run.md"
Cohesion: 0.33
Nodes (5): Constraints, Context, Definition of done, Evidence, Goal

### Community 9 - "Requirement: Quarantine is reportable"
Cohesion: 0.33
Nodes (5): ADDED Requirements, publish-checklist Specification (delta), Requirement: Quarantine is reportable, Scenario: Artifact without a reason file, Scenario: Empty quarantine

### Community 10 - "Continuity bible — The Glass Meridian"
Cohesion: 0.12
Nodes (14): Arcs, Characters, Continuity bible — The Glass Meridian, Places, Timeline anchors, Author ops — operations and continuity for serial authors, How the workflow maps onto it, Quickstart (+6 more)

### Community 11 - "ADR 0001: Which graph artifacts are committed"
Cohesion: 0.40
Nodes (4): ADR 0001: Which graph artifacts are committed, Consequences, Context, Decision

### Community 12 - "Credential setup"
Cohesion: 0.40
Nodes (4): Credential setup, Example shape (no real secrets), Pattern, Rotation

### Community 13 - "change-proposal.md"
Cohesion: 0.40
Nodes (4): Definition of done, Impact, What changes, Why

### Community 14 - "Design: quarantine report"
Cohesion: 0.40
Nodes (4): Context, Decisions, Design: quarantine report, Risks

### Community 15 - "Add a quarantine report"
Cohesion: 0.40
Nodes (4): Add a quarantine report, Impact, What Changes, Why

### Community 20 - "Requirements"
Cohesion: 0.13
Nodes (14): author-ops Specification, Purpose, Requirement: Chapter files are verified before packaging, Requirement: Quarantine, never delete, Requirement: State is the record, prose is untouched, Requirement: The guard defines "posted", Requirement: Tier offset is an invariant, Requirements (+6 more)

### Community 22 - "Requirement: Stubbing never moves a tier promise"
Cohesion: 0.33
Nodes (5): ADDED Requirements, author-ops Specification (delta), Requirement: Stubbing never moves a tier promise, Scenario: Offsets verified around the stub, Scenario: Stub attempted on release day

### Community 23 - "Design: stubbing a volume"
Cohesion: 0.40
Nodes (4): Context, Decisions, Design: stubbing a volume, Risks

### Community 24 - "Stub Volume 1 for the Kindle release"
Cohesion: 0.40
Nodes (4): Impact, Stub Volume 1 for the Kindle release, What Changes, Why

## Knowledge Gaps
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AuthorOpsTests` connect `AuthorOpsTests` to `jedi_lookup.py`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `ChecklistItem` (e.g. with `evaluate_guard()` and `preflight()`) actually correct?**
  _`ChecklistItem` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `ChecklistItem` be split into smaller, more focused modules?**
  _Cohesion score 0.09988385598141696 - nodes in this community are weakly interconnected._
- **Why does `PreflightTests` connect `PreflightTests` to `jedi_lookup.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Should `Requirements` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Should `Continuity bible — The Glass Meridian` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Should `Requirements` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._