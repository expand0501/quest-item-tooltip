# Changelog - Quest Item Tooltip by Expand

- 1.2.0: MCM switch for the stash counter: multi-use items by uses (default) or by number of items.

- 1.1.1: With the stash counter or its stash counts switched off, saving no longer reads all your stashes.

- 1.1.0: Stash Item Counter 0.1.1 merged in; the mod is now "Item Tooltips". No gameplay change, MCM settings carry over. Remove the separate Stash Item Counter.

- 1.0.6: Code cleanup, no gameplay change. The main script holds the mod's only defaults table; the MCM menu and
  the Crafting Info layout fix read their defaults and settings from it. Renamed the layout script's `debug` local.

- 1.0.5: Restore quest lines in section previews after DOGMA refreshes its hook. Allow tall
  Crafting Info tooltips to use a side column under DOGMA and skip unchanged caption positions.
  Explain weapon condition for Nimble and Trapper and match multifetch's strict condition cutoff.

- 1.0.4: Delivery tooltips identify the actual quest package. Loose and boxed artefacts report the same
  count for a task, and weapon and artefact fetches use the task's readiness for the green indicator.
  Quest text refreshes when the tooltip is reopened even if GAMMA still has the base description cached.
  The six focused scenarios passed in `Claude Test` on 2026-12-05 (74 checks, run `20261205-023111`).

- 1.0.3: Crafting Info caption drawn over its icons when DOGMA weapon tooltips is installed. DOGMA restacks the
  info box after Crafting Info and moves the icon blocks with `UIInfoItem:Sync_Y`, but not their captions. The layout
  fix now wraps `Sync_Y` and moves the caption with its block (found by the in-game autotest `craft_layout`, 2026-11-26).
- 1.0.2: fix crash "No such operator [__eq] defined in class [UICellContainer]" in the Crafting Info layout
  fix (`UIInfoItem:Update`). Lua-defined luabind classes have no `__eq`, so `==`/`~=` between two different
  container objects is a Lua error. The "new containers?" check, the item-list check and the `Sync_Finale` frame check
  now use `rawequal`. Crashed only when Crafting Info built a new container while the old one was still referenced
  (identity check added in 0.1.4).
- 1.0.1: Crafting Info captions were still below their icons when the DOGMA weapon tooltips mod is installed: DOGMA puts
  its own `UIInfoItem.Update` back on top every frame, which removed our layout wrapper. The caption fix now hooks
  `SyncRecipesText` (caption window one line high, top aligned) and the frame cut in tall tooltips is replaced by
  fitting the frame to all content (`Sync_Finale`); neither can be removed that way. The full layout (column right of
  the stats) still needs our `Update` wrapper, so with DOGMA a tall tooltip shows the icons under the stats.
- 1.0.0: first public release. Same code as 0.1.4 (tested in game); version label only.
- 0.1.4: Crafting Info captions were still below their icons on the first tooltip after loading a save (cause not
  found from the code). The layout now runs when Crafting Info's container objects are new (no longer only when our
  `AddRecipesContainer` wrapper saw the call) and once more if another script changes the frame height afterwards
  (at most once per built block). The layout under the description no longer rebuilds the icon grid (only moves it),
  so it works without the item list. Debug log: chosen layout, whether item lists were known, frame-height repairs.
- 0.1.3: Crafting Info captions slid below their icons on items with a long description (its caption window has
  the description's height and X-Ray centres text vertically). The fix now lays out Crafting Info's blocks every
  time it builds them (caption sized to its text, icons under it, under description/stats); the column right of the
  stats is used only when that layout is taller than the screen. Debug log prints the chosen layout.
- 0.1.2: fix for "Crafting Info in Tooltips" (icon mode) in tooltips taller than the screen: its side layout put
  the caption on the first stats line and the icons below the tooltip. New `quest_item_tooltip_craft_layout.script`
  replaces that step and lays the icon blocks out in a column right of the stats (or under everything when there is
  no room). MCM option "Fix Crafting Info icon layout" (default on).
- 0.1.1: fix: the tooltip block never appeared. Task objects are luabind class instances (`type()` = "userdata"),
  and the "is a table" check skipped every task. Debug log now lists task counts and every wanted item with its task.
- 0.1.0: first test build. Item tooltips show which active tasks want the item: task giver name and map, how many
  are needed, how many the player carries, minimum condition, optional extra items. Supports fetch tasks
  (incl. warfare weapon fetch), multifetch, DRX storyline retrieve tasks and delivery packages. MCM options for every
  part, English and Russian text.
