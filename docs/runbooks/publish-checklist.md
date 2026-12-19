# Runbook: publish checklist

The recurring workflow this demo operates: confirm every required publish
step is done and the output artifact is real, before anything ships.

## Inputs

- Markdown state file (see `examples/state.md`): one checklist item per
  line, `- [x] Name (required)`, with an optional `-- note`.
- Output artifact to guard (see `examples/report.md`).

## Run

```bash
python tools/preflight.py
python -m pipeline.cli --state examples/state.md --output examples/report.md
```

## What happens

1. **Preflight** verifies the state file exists, parses, and has items.
   A malformed line stops the run with the line named — no guessing.
2. **Guard** checks every required item is complete and the output exists
   above the size floor. The guard, not the exit code, decides "done".
3. **Quarantine**: on guard failure, the output moves to `quarantine/` with
   a `.reason.txt` naming every failure. Nothing is deleted; a passing
   output is never overwritten.

## Failure handling

| Symptom | Meaning | Action |
|---|---|---|
| `preflight failed: state file not found` | Wrong path or state not created | Create/fix the state file; do not fabricate state |
| `malformed checklist line N` | State drifted from the format | Fix line N by hand; the parser will not guess |
| `guard: FAIL` + quarantined path | Required item incomplete or output too small | Read the `.reason.txt`, fix the cause, re-run |
| Preflight tool check fails | A Skywalker Stack tool is missing/stale | Install/rebuild per `README.md`, then re-run |

## Evidence

Record the command, exit code, and guard verdict on the issue. "It ran" is
not evidence; the guard verdict plus test results are.
