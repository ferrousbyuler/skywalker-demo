# Author ops — operations and continuity for serial authors

The flagship use case for this workflow. Not writing help: the business
layer around the writing.

## The problem, in author terms

A serial author running advance-chapter tiers is running a small
subscription business on memory:

- **Tier offsets are the product.** Patrons pay to be exactly N chapters
  ahead of the free release, on every platform, every release day. Drift
  by one chapter and you have either shorted paying readers or given away
  the thing they paid for — and drift compounds silently.
- **Posting is multi-platform and manual.** Royal Road, Patreon, Ream,
  each with its own chapter number for the same release day, plus perk
  obligations (side stories, bookplates, cover reveals) tracked nowhere.
- **Continuity lives in one head.** Hundreds of chapters of characters,
  arcs, and timeline anchors; "when did she learn that secret?" means
  re-reading your own backlist.
- **Bus factor is one.** Sick week, family emergency, a month off — the
  release calendar, tier promises, and perk debts exist only in the
  author's memory and scattered chat threads. Platforms sell distribution
  and AI tools sell generation; nobody sells this operations layer.

## How the workflow maps onto it

- **Markdown state is the record.** [`state.md`](state.md) holds the
  release calendar, the tier table with promised offsets, and perk
  obligations. [`continuity.md`](continuity.md) is the bible. Plain files
  the author can read and edit; anything a human can read, an agent (or a
  stand-in assistant) can resume.
- **Issues are the memory.** Each volume, stubbing job, or perk batch is
  an issue with a definition of done; comments are the work history.
- **OpenSpec treats each volume as a change.** Proposal, patron promises
  as specs, tasks, archive on publication. The release rules themselves
  are a spec: [`openspec/specs/author-ops/spec.md`](../../openspec/specs/author-ops/spec.md),
  with a worked change for stubbing a volume ahead of a Kindle release in
  [`openspec/changes/stub-volume-for-kindle/`](../../openspec/changes/stub-volume-for-kindle/).
- **Graphify maps the backlist.** Characters, places, arcs, and timeline
  anchors in the continuity bible become a queryable graph instead of a
  wiki nobody updates — the same map the stack builds over code.
- **The guard decides "posted."** A release run packages one packet per
  platform and passes only if every packet exists carrying the exact
  chapter that platform was promised. Failure quarantines the packets
  with a reason file instead of silently skipping a platform.

The sample data is fictional: "Maren Vale" and *The Glass Meridian* are
invented for this demo. **No AI writing, no real posting, no credentials**
— the pipeline never generates or edits prose, packets are local files,
and nothing leaves the machine.

## Quickstart

From the repo root:

```bash
# Release day 2026-12-21: free chapter 41, Patreon 46, Ream 49
python examples/author-ops/release.py --date 2026-12-21

# The guard verdict and the three packets it checked
ls examples/author-ops/out/*/   # royal-road/ patreon/ ream/

# Tests, including the deliberate failure cases (offset drift, missing
# chapter) that prove preflight and the guard catch them
python -m unittest discover -s tests -v
```

Try breaking it: edit `state.md` so Patreon's latest posted chapter is 44
instead of 45, and re-run. Preflight stops with
`tier offset drift: Advance (Patreon) latest posted is 44, expected 45`
before anything is packaged. That is the whole pitch in one error message:
the promise patrons paid for is checked by a program, not remembered by a
tired author at midnight.
