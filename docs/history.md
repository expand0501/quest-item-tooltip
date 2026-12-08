# Quest Item Tooltip: history

Version notes, build progress, test runs and regression plans, moved from `CLAUDE.md` on 2026-12-08.
New entries: a dated section at the end. Read only when a task needs the past.

## Tests
1.0.4 isolated live-link run `20261205-023111` in `Claude Test` passed all six scenarios (74 checks).
See `tests.md` for engine, save, and coverage.

In-game suite `run.ps1 -Suite qit` (13 scenarios, one launch): plan, method and what stays manual in `tests.md`.
First run 2026-11-26 (1.0.2 installed zip, profile `Claude Test`, save `claude_test`, run ids `20261126-205154` +
`-205257`; launches made by the coordinating session with Expand's OK): 11 PASS, `delivery` UNCLEAR (no far story NPC
found, runner widened), `craft_layout` FAIL = real layout bug with DOGMA (below); reproduced identically in the rerun
`20261126-210512`. No Lua errors from the mod; the
1.0.2 `__eq` path (4 info-box updates in a row with new containers) ran without error.
