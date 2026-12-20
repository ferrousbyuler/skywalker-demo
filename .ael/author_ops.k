# AEL trial layer (optional): machine-checked invariants for author ops.
#
# OpenSpec (openspec/specs/author-ops/spec.md) states what the system
# shall do; this file binds the invariants that must not slip to the
# tests that uphold them, so `ael check` fails on drift. Nothing else
# in the repo depends on AEL being installed.
#
# Trial note (AEL 0.2.0): `examples/**` is excluded from AEL's
# production indexing with no un-ignore, so the author-ops component
# cannot own examples/author-ops/** or anchor its symbols. Its
# invariants bind through `verified_by` test anchors instead, which
# resolve repo-wide. The forbidden-dependency rule therefore sits on
# the production components, where import checking applies.

import ael
import ael.impl
import ael.ref

ael.Component("pipeline") {
    title = "Publish-checklist pipeline"
    statement = "Sample workflow: markdown state, preflight, output guard, quarantine."
    forbids = [
        ael.Forbid(ref.component("tools")) {
            reason = "The sample workflow stays standalone and stdlib-only; stack tooling wraps it, never the reverse."
        }
    ]
}

ael.Component("tools") {
    title = "Stack tools"
    statement = "Preflight checker and Jedi lookup: verification around the workflow, not part of it."
}

ael.Component("author_ops") {
    title = "Author-ops release run"
    statement = "Serial author's release day: tier-offset preflight, per-platform packets, guard, quarantine. No prose generation, no real posting."
    preserves = [
        ref.invariant("tier_offset_invariant"),
        ref.invariant("guard_defines_posted"),
        ref.invariant("quarantine_never_delete"),
        ref.invariant("prose_untouched"),
    ]
}

ael.Invariant("tier_offset_invariant") {
    category = "consistency"
    title = "Tier offset is an invariant"
    statement = "Every advance tier's latest posted chapter equals the free tier's latest plus its promised offset; a release run stops before packaging anything if any tier has drifted."
    scope = [ref.component("author_ops")]
}

ael.Invariant("guard_defines_posted") {
    category = "safety"
    title = "The guard defines posted"
    statement = "A release passes only if every platform packet exists above the size floor carrying the exact chapter that platform was promised; a zero exit code alone never counts, and a missing platform is never skipped silently."
    scope = [ref.component("author_ops")]
}

ael.Invariant("quarantine_never_delete") {
    category = "safety"
    title = "Quarantine, never delete"
    statement = "When the guard fails, packets move to a quarantine folder with a reason file; failed packets are never deleted and passing packets are never overwritten."
    scope = [ref.component("author_ops")]
}

ael.Invariant("prose_untouched") {
    category = "consistency"
    title = "State is the record, prose is untouched"
    statement = "Release calendar, tier table, and perk obligations live in plain markdown; the system never generates, rewrites, or edits chapter prose and never posts anywhere."
    scope = [ref.component("author_ops")]
}

impl.Bind(ref.component("pipeline")) {
    owns = [impl.glob("pipeline/**")]
    code = [
        impl.symbol("preflight", file = "pipeline/runner.py"),
        impl.symbol("evaluate_guard", file = "pipeline/runner.py"),
        impl.symbol("quarantine", file = "pipeline/runner.py"),
    ]
}

impl.Bind(ref.component("tools")) {
    owns = [impl.glob("tools/**")]
}

impl.Bind(ref.invariant("tier_offset_invariant")) {
    verified_by = [
        impl.symbol("AuthorOpsTests::test_offset_drift_stops_preflight"),
        impl.symbol("AuthorOpsTests::test_release_packages_every_platform_at_promised_offset"),
    ]
}

impl.Bind(ref.invariant("guard_defines_posted")) {
    verified_by = [impl.symbol("AuthorOpsTests::test_guard_catches_wrong_chapter_and_quarantines")]
}

impl.Bind(ref.invariant("quarantine_never_delete")) {
    verified_by = [impl.symbol("AuthorOpsTests::test_guard_catches_wrong_chapter_and_quarantines")]
}

impl.Bind(ref.invariant("prose_untouched")) {
    verified_by = [impl.file("examples/author-ops/state.md")]
}
