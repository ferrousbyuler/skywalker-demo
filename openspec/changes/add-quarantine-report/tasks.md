# Tasks

Acceptance checks are written first and run without live side effects.

- [ ] 1.1 Test: report lists quarantined artifacts newest first with reasons
- [ ] 1.2 Test: artifact without a reason file reports `reason: missing`
- [ ] 1.3 Test: empty quarantine folder reports cleanly, exit 0
- [ ] 2.1 Implement `quarantine-report` in `pipeline/cli.py` (read-only)
- [ ] 2.2 Run `python -m unittest discover -s tests -v` — all green
- [ ] 3.1 Run `openspec validate add-quarantine-report`
- [ ] 3.2 Archive: `openspec archive add-quarantine-report` folds the delta
      into `openspec/specs/publish-checklist/spec.md`
