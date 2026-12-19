---
name: Change proposal
about: A behavior change — becomes an OpenSpec change before code
title: "Change: "
labels: change
---

## Why

<!-- The problem or opportunity, in plain language. -->

## What changes

<!-- Behavior, in EARS form where possible:
     WHEN <condition>, THE SYSTEM SHALL <behavior>. -->

## Impact

- Affected specs:
- Affected code (check blast radius with CodeReviewGraph):

## Definition of done

- [ ] OpenSpec change created under `openspec/changes/<name>/`
- [ ] Acceptance checks written first in `tasks.md`
- [ ] `openspec validate --all` passes
- [ ] Tests green; evidence recorded on this issue
- [ ] Change archived so `openspec/specs/` stays current truth
