---
name: Recurring workflow run
about: One run of a recurring workflow (the work-in-flight record)
title: "Run: "
labels: workflow-run
---

## Goal

<!-- One sentence: the outcome, not the steps. -->

## Context

<!-- Link the spec (openspec/specs/…), ADR, and runbook that apply. -->

## Constraints

<!-- What must not change: paths, files, secrets, running jobs. -->

## Definition of done

- [ ] Preflight passes (`python tools/preflight.py`)
- [ ] Output guard passes; verdict recorded below with evidence
- [ ] Tests green (`python -m unittest discover -s tests -v`)
- [ ] Evidence attached: commands, exit codes, hashes — not just "it ran"

## Evidence

<!-- Paste command output / guard verdict here as the run progresses.
     Edits are state changes; comments are work history. -->
