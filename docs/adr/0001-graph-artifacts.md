# ADR 0001: Which graph artifacts are committed

Status: accepted

## Context

Two Skywalker Stack tools produce graph artifacts. Graphify writes
`graphify-out/` (JSON, HTML, markdown report). CodeReviewGraph writes
`.code-review-graph/graph.db` (SQLite). Both go stale as code changes.

## Decision

- **Commit `graphify-out/`.** It is text, diffs cleanly, and lets a visitor
  see the codebase map on GitHub without installing anything. Rebuild after
  large refactors; `tools/preflight.py` flags staleness.
- **Gitignore `.code-review-graph/`.** `graph.db` is binary and churns on
  every build; committing it adds noise and merge conflicts for no review
  value. Rebuild locally with `code-review-graph build`; the MCP wiring is
  committed as `examples/mcp-config.example.json` instead.

## Consequences

A fresh clone has the map immediately and rebuilds the review graph in one
command. Neither graph is the source of truth for behavior — OpenSpec is.
