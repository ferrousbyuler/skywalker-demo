# Graph Report - skywalker-stack-demo  (2026-12-19)

## Corpus Check
- 25 files · ~4,628 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 2)

## Summary
- 157 nodes · 222 edges · 20 communities (15 shown, 5 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ChecklistItem
- runner.py
- Requirements
- jedi_lookup.py
- preflight.py
- Runbook: publish checklist
- skywalker-demo — the Skywalker Stack, working
- Agent charter
- recurring-workflow-run.md
- Requirement: Quarantine is reportable
- RunnerTests
- ADR 0001: Which graph artifacts are committed
- Credential setup
- change-proposal.md
- Design: quarantine report
- Add a quarantine report
- PreflightTests
- report.md
- state.md
- tasks.md

## God Nodes (most connected - your core abstractions)
1. `ChecklistItem` - 17 edges
2. `run_checklist()` - 13 edges
3. `preflight()` - 8 edges
4. `parse_state()` - 8 edges
5. `evaluate_guard()` - 7 edges
6. `RunnerTests` - 7 edges
7. `run_checks()` - 7 edges
8. `RunReport` - 6 edges
9. `load_state()` - 6 edges
10. `skywalker-demo — the Skywalker Stack, working` - 6 edges

## Surprising Connections (you probably didn't know these)
- `StoreTests` --uses--> `ChecklistItem`  [INFERRED]
  tests/test_pipeline.py → pipeline/models.py
- `evaluate_guard()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/runner.py → pipeline/models.py
- `preflight()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/runner.py → pipeline/models.py
- `load_state()` --uses--> `ChecklistItem`  [INFERRED]
  pipeline/store.py → pipeline/models.py
- `main()` --calls--> `run_checklist()`  [EXTRACTED]
  pipeline/cli.py → pipeline/runner.py

## Import Cycles
- None detected.

## Communities (20 total, 5 thin omitted)

### Community 0 - "ChecklistItem"
Cohesion: 0.15
Nodes (5): ChecklistItem, parse_state(), render_state(), save_state(), StoreTests

### Community 1 - "runner.py"
Cohesion: 0.16
Nodes (6): RunReport, evaluate_guard(), preflight(), quarantine(), run_checklist(), load_state()

### Community 2 - "Requirements"
Cohesion: 0.14
Nodes (13): publish-checklist Specification, Purpose, Requirement: Markdown state is the record, Requirement: Preflight before work, Requirement: Quarantine, never delete, Requirement: The output guard defines done, Requirements, Scenario: Failed output is quarantined with reasons (+5 more)

### Community 3 - "jedi_lookup.py"
Cohesion: 0.24
Nodes (4): main(), find_symbol(), lookup(), main()

### Community 4 - "preflight.py"
Cohesion: 0.31
Nodes (6): Check, _cli_version(), _freshness(), main(), _package_version(), run_checks()

### Community 5 - "Runbook: publish checklist"
Cohesion: 0.29
Nodes (6): Evidence, Failure handling, Inputs, Run, Runbook: publish checklist, What happens

### Community 6 - "skywalker-demo — the Skywalker Stack, working"
Cohesion: 0.29
Nodes (6): Proof points, Quickstart, skywalker-demo — the Skywalker Stack, working, The Skywalker Stack, What it replaces, What's in this repo

### Community 7 - "Agent charter"
Cohesion: 0.33
Nodes (5): Agent charter, Before you touch code, Navigating the codebase (Skywalker Stack), Rules that must not slip, Verify

### Community 8 - "recurring-workflow-run.md"
Cohesion: 0.33
Nodes (5): Constraints, Context, Definition of done, Evidence, Goal

### Community 9 - "Requirement: Quarantine is reportable"
Cohesion: 0.33
Nodes (5): ADDED Requirements, publish-checklist Specification (delta), Requirement: Quarantine is reportable, Scenario: Artifact without a reason file, Scenario: Empty quarantine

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

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChecklistItem` connect `ChecklistItem` to `runner.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `ChecklistItem` (e.g. with `evaluate_guard()` and `preflight()`) actually correct?**
  _`ChecklistItem` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `ChecklistItem` be split into smaller, more focused modules?**
  _Cohesion score 0.14624505928853754 - nodes in this community are weakly interconnected._
- **Why does `run_checklist()` connect `runner.py` to `ChecklistItem`, `jedi_lookup.py`, `RunnerTests`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Should `Requirements` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `PreflightTests` connect `PreflightTests` to `ChecklistItem`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._