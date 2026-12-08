# Quest Item Tooltip: design details and technical notes

Moved from `CLAUDE.md` on 2026-12-08. Read only the section the task needs; the current state stays in `CLAUDE.md`.

## Crafting Info caption history with DOGMA weapon tooltips (found 2026-11-26)
- **Seen** (autotest `craft_layout`, real `UIInfoItem` with Crafting Info icons): caption `recipes_txt` at y 267 while
  its icon grid spans 217-497 (prt_i_copper) and 201 vs 189-389 (prt_i_transistors): the caption sits inside the icons.
  Third item: caption 173, grid 189 (box 173 + prof offset 16) = correct. Caption and box are both children of
  `self.dialog` (same parent; **verified** in `zzz_craft_use_in_tooltip_mcm.script` `__init`).
- **Cause (verified in code, consistent with the numbers)**: DOGMA (`zzzz_dogma_gui_weapon_tooltips_main.script`,
  `F.layout_stack`) runs after Crafting Info on every new item (`uiinfo_update_hook`) and on every `Show(true)`
  (`uiinfo_show_hook`; Crafting Info's Update ends with `self:Show(true)`). It restacks `info.recipes` / `info.cooking`
  with `info:Sync_Y(tail, wnd, gap)` but never moves `recipes_txt` / `cooking_txt`. Crafting Info places the caption at
  the box's y (`SyncRecipesText`), so after DOGMA moves the box the caption stays at the old y. Correct only when
  DOGMA's stack position equals Crafting Info's. Our `SyncRecipesText` hook (caption one line high) can't help: it
  runs before DOGMA. Explains the 1.0.1 report (Zuda caption below icons) better than "DOGMA drops our Update wrapper"
  alone. Not a bug in our code; a gap in the fix.
- **Fix in 1.0.3 (built 2026-11-26, confirmed working in game by Expand 2026-11-26, released)**: `sync_y` wraps `UIInfoItem.Sync_Y` in
  `quest_item_tooltip_craft_layout.script` (installed with the other hooks): after the original,
  when `rawequal(child, self.recipes)` / `self.cooking`, the fix is on and the caption is shown, move
  `self[cont .. "_txt"]` to `(its x, child's new y)`. DOGMA calls `info:Sync_Y` (class lookup at call time, DOGMA never reclaims `Sync_Y`), and
  Crafting Info's own `Sync_Finale` uses `Sync_Y` too, so both stackers keep the caption with its box. Cheap (two
  rawequal checks per call). Regression check: `craft_layout` (`caption_above_*`); the runner now logs box y and prof
  offset per round.

  In 1.0.5 the final direct `Sync_H` call can fit crafting grids beside the stats when DOGMA owns
  `Update`. `Sync_Y` preserves that column and only moves captions when their Y changes.
