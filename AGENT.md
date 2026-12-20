# Agent charter

Standing procedure for any agent working in this repo. Short on purpose:
build/test/verify commands, hard rules, pointers. Review it like code.

## Before you touch code

1. Read the spec: `openspec/specs/` is current behavior. If your change
   alters behavior, open a change under `openspec/changes/<name>/`
   (proposal, delta specs, design, tasks) before implementing.
2. Read the decision record if one exists: `docs/adr/`.
3. Check the issue. Work in flight lives in GitHub Issues; the issue states
   the goal, constraints, and definition of done.

## Navigating the codebase (Skywalker Stack)

- **Graphify first, grep last.** Query `graphify-out/` for how subsystems
  connect. Rebuild with `graphify update .` after large refactors. The graph
  is a map, not the source of truth for behavior — specs are.
- **CodeReviewGraph for scope.** Before reviewing or changing code, check
  blast radius / impact (`code-review-graph detect-changes`, or its MCP
  tools) so you read the files the change actually touches.
- **Jedi for exact Python symbols.** Definitions and references come from
  `tools/jedi_lookup.py` (or the Jedi API), not from text search.
- **OpenSpec for behavior.** Requirements are EARS:
  `WHEN <condition>, THE SYSTEM SHALL <behavior>.` Quote the requirement in a
  comment at the implementation hook; the check enforces it, the comment
  points at it.
- **AEL for invariants (optional trial layer).** `.ael/` binds the
  author-ops invariants to their tests and forbids `pipeline` importing
  `tools`. If `ael` is installed, `ael check` must pass before commit;
  if it is not, preflight SKIPs it and nothing else changes. Changing
  `.ael/` is changing the contract — flag it for human review, then
  re-run `ael lock`.

## Rules that must not slip

- **Issues are memory.** Update the issue as state changes; comment with
  evidence. Nothing important lives only in a chat transcript.
- **Done needs evidence.** Commands run, exit codes, hashes, test results.
  A zero exit code plus a file on disk is not success — the output guard is
  the definition of done.
- **Preflight before the expensive step.** `python tools/preflight.py` must
  pass before a run. Fail loud, with the gap named.
- **Quarantine, never delete.** Bad or partial output moves to a dated
  quarantine folder with a reason file. Never overwrite output that passes
  the guard. Never `git clean`.
- **Secrets never land here.** No keys in files, prompts, or commits.
  Credentials are fetched at startup from a secrets manager
  (`docs/credential-setup.md`). Run a secret scan before every commit.
- **One change at a time.** Scale ceremony to the size of the change.
  Validate before archiving: `openspec validate --all`.

## Verify

```bash
python -m unittest discover -s tests -v
python tools/preflight.py
openspec validate --all
```
