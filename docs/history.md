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

## Crafting Info layout fix: version notes (moved from CLAUDE.md 2026-12-09)
- 0.1.2: first fix. Reported by Expand 2026-11-15 (blind dog meat tooltip; our 3 lines pushed it over 768).
  Confirmed fixing that tooltip in game.
- 0.1.3: caption height fixed (artefact "Zuda"). The first tooltip after loading a save still showed Crafting Info's
  own layout (cause unknown; screenshots 2026-11-15).
- 0.1.4: layout triggers on new `self.CC.recipes/cooking` objects (identity, not our add wrapper) and once per built
  block when the frame height changed after us; below-layout only moves the grid. Tested in game by Expand
  (2026-11-15), released unchanged as 1.0.0.
- 1.0.1 (2026-11-17, profile `v31.1 - radiation rework`): caption below its icons again (Zuda, screenshot). Cause
  from code: DOGMA re-installs `UIInfoItem.Update`/`Show` and drops our Update wrapper. Hooks that survive:
  `SyncRecipesText`, `Sync_Finale`. The winning Crafting Info copy in that profile was `UI Rework G.A.M.M.A. Style`
  (offsets 30, same method names).
- 1.0.2 (2026-11-18): crash `No such operator [__eq] defined in class [UICellContainer]` at `update` (1.0.0 line 234);
  all UI comparisons switched to `rawequal`.
- 1.0.3 / 1.0.5: `Sync_Y` and `Sync_H` hooks (`docs/notes.md`).

## Code review 2026-12-09 (1.0.5)
No crash, save or gameplay bugs found. Cleanups made after it, built as 1.0.6: one defaults table in
the main script (`setting`, `get_default`), read by the MCM and layout scripts; layout script's `debug` local renamed
to `debug_log`; layout history moved here from `CLAUDE.md`.

1.0.6 tested in game by Expand 2026-12-09 and released.
