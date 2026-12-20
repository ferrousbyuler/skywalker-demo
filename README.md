# skywalker-demo — the Skywalker Stack, working

A working demo of a repo-based AI agent workflow for small teams and creators:
markdown state, issues as memory, secure credentials, runbooks, and a clean
handoff — plus the **Skywalker Stack**, four tools that keep agents oriented
in a codebase instead of grepping blindly and re-explaining the same task to
every fresh session, and one optional fifth layer on trial.

The sample workflow in `pipeline/` is a real, tested publish-checklist tool:
state lives in a markdown file, a preflight verifies inputs before work
starts, an output guard decides "done" (a zero exit code does not), and
failed output is quarantined — never deleted, never overwritten.

## Flagship use case: author ops

**[examples/author-ops/](examples/author-ops/)** — operations and
continuity for serial/indie authors, the layer nobody sells them:
platforms sell distribution, AI tools sell generation, and the author is
left running advance-chapter tiers, a release calendar, perk obligations,
and a continuity bible from memory. The demo runs a release day end to
end: markdown state holds the tier promises, preflight verifies every
advance tier is exactly its promised offset ahead of the free chapter,
packets are built per platform, and the guard passes only if every
platform carries the exact chapter it was promised. Drift stops the run
with the gap named, before anything is packaged. No AI writing, no real
posting, no credentials — packets are local files.

## The Skywalker Stack

| Tool | Role in the stack | Install |
|---|---|---|
| [Graphify](https://github.com/Graphify-Labs/graphify) | Codebase knowledge graph agents query instead of grepping. Parses code locally with tree-sitter; writes `graphify-out/` (`graph.html`, `GRAPH_REPORT.md`, `graph.json`). The map. | `uv tool install graphifyy` |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Spec-driven development. `openspec/specs/` is current behavior; each change is a proposal + delta specs + design + tasks, folded in on archive. The truth. | `npm install -g @fission-ai/openspec` |
| [CodeReviewGraph](https://github.com/tirth8205/code-review-graph) | Local tree-sitter code graph served over MCP. Blast radius, detect-changes, and impact analysis so review context is scoped, not guessed. The scope. | `pip install code-review-graph` |
| [Jedi](https://github.com/davidhalter/jedi) | Deterministic Python symbol resolution: definitions, references, refactoring APIs. Exact answers for Python symbols. The precision layer. | `pip install jedi` |
| [AEL](https://github.com/0xff-ai/ael) *(optional, on trial)* | Machine-checked invariants bound to code and tests: `.ael/` declares what must stay true, `ael check` fails on drift — a renamed guard test, a forbidden import, a broken anchor. The law. | `npm install -g @0xff-ai/ael` |

How the layers fit the workflow:

- **Markdown is the state.** Plans, checklists, and notes live in plain files
  a human can read and edit. Anything a human can read, an agent can resume.
- **Issues are the memory.** Tasks live in GitHub issues; edits are state
  changes, comments are work history. Nothing disappears when a session ends.
- **Specs are the behavior.** OpenSpec holds what the system *shall* do, in
  EARS form (`WHEN <condition>, THE SYSTEM SHALL <behavior>`). Code comments
  quote the requirement at the implementation hook; a check enforces it.
- **Graphs are the map and the scope.** Graphify answers "how does this
  connect?"; CodeReviewGraph answers "what does this change touch?"; Jedi
  answers "where exactly is this Python symbol defined and used?"
- **Invariants are the law (optional).** OpenSpec states behavior in prose
  an agent can drift from; `.ael/` binds the author-ops invariants
  (tier offset, guard-before-done, quarantine, prose untouched) to the
  tests that uphold them, and `ael check` fails when a binding breaks.
  Trial layer: delete `.ael/` and nothing else changes — preflight
  reports SKIP when `ael` is not installed.
- **Credentials are never hardcoded.** Secrets are fetched at startup from a
  secrets manager, never pasted into prompts, chats, or files.
  See `docs/credential-setup.md`.
- **Done needs evidence.** Commands, exit codes, hashes, test results. The
  output guard is the real definition of done.

## Quickstart

```bash
# 1. Install the stack
uv tool install graphifyy          # or: pip install graphifyy
pip install code-review-graph jedi
npm install -g @fission-ai/openspec

# 2. Run the sample workflow and its tests
python -m unittest discover -s tests -v
python -m pipeline.cli --state examples/state.md --output examples/report.md

# 3. Build the graphs (Graphify output is committed; the review graph is not)
graphify update .
code-review-graph build

# 4. Ask Jedi an exact question
python tools/jedi_lookup.py pipeline/runner.py run_checklist --references

# 5. Validate specs and run the stack preflight
openspec validate --all
python tools/preflight.py

# 6. Optional trial layer: machine-checked invariants
npm install -g @0xff-ai/ael
ael check
```

## What's in this repo

- `pipeline/` — the sample workflow (models, markdown store, runner with
  preflight/guard/quarantine, CLI), with tests in `tests/`.
- `examples/author-ops/` — the flagship use case: a serial author's
  release run (tier-offset invariant, per-platform packets, guard,
  quarantine) over fictional sample data, with its own spec and change
  under `openspec/`.
- `openspec/` — one real spec (`publish-checklist`) and one example change
  showing the propose → apply → archive shape.
- `.ael/` — optional trial layer: the author-ops invariants as typed,
  machine-checked bindings to their tests, plus a forbidden-dependency
  rule (`pipeline` never imports `tools`). `ael check` enforces them;
  everything works without it.
- `graphify-out/` — committed Graphify output, so the map is visible on
  GitHub without running anything. Rebuild after large refactors.
- `tools/preflight.py` — verifies each stack tool is installed, reports
  versions, and checks graph/spec freshness. A check enforces what prose
  cannot.
- `tools/jedi_lookup.py` — Jedi symbol lookup against the sample code.
- `docs/runbooks/` — how the workflow runs, failure handling included.
- `docs/adr/` — architecture decision records (why, not just what).
- `docs/credential-setup.md` — the secrets-manager pattern.
- `.github/ISSUE_TEMPLATE/` — one template per recurring task type, each
  with a definition of done.
- `examples/mcp-config.example.json` — MCP wiring for CodeReviewGraph.

`.code-review-graph/` is gitignored on purpose: `graph.db` is a binary
SQLite file that churns on every build, so it is rebuilt locally
(`code-review-graph build`) rather than committed. Graphify's output is
text/JSON/HTML and diffs cleanly, so it is committed. See
`docs/adr/0001-graph-artifacts.md`.

## Proof points

This workflow is the same one behind two public repos:

- [agent-project-playbook](https://github.com/ferrousbyuler/agent-project-playbook)
  — the operating brief this demo follows: specs in-repo, ADRs, issues for
  work in flight, evidence-for-done.
- [Defenestrate](https://github.com/jrroop/Defenestrate) — a shipped tool
  built and verified under this workflow, with Graphify and OpenSpec in-repo.

## What it replaces

- Copy-pasting credentials into chats.
- Re-explaining the same task to a fresh session every time.
- Work that vanishes when a window closes.
- A workflow only one person understands.
