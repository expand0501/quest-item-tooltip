Item Tooltips 1.2.0 by Expand
Quest Item Tooltip and Stash Item Counter in one mod. If you have the separate mods, remove or disable them.
MCM settings carry over (two MCM pages, as before).

Quest Item Tooltip 1.2.0 by Expand
For S.T.A.L.K.E.R. Anomaly / G.A.M.M.A.

WHAT IT DOES
When you hover over an item that one of your active tasks wants, its tooltip gets a block like this:

  Needed for tasks:
   * Sidorovich (Cordon): bring 3 - you have 1
   * Barkeep (Rostok): bring 1, condition at least 60% - you have 0
   * Deliver to Wolf (Cordon)

- who wants the item and on which map that person is now (only the map name, not the exact place)
- how many the task needs, and how many you carry (green = enough, yellow = some, red = none)
- minimum condition when the task asks for one
- works in the inventory, stashes, trade and loot windows

Supported tasks: "bring me N items" fetch tasks (most item tasks in GAMMA, including warfare weapon
tasks), tasks with several items and optional extra items, DRX storyline "retrieve item" tasks, and
delivery packages (shows whom to deliver them to). Artefacts in a container count for artefact tasks.
Only tasks you have accepted are shown. Works next to the small quest icon that GAMMA's QoL Bundle draws
on task items.

REQUIREMENTS
- G.A.M.M.A. (or Anomaly 1.5.2 with modded exes)
- MCM (included in GAMMA), optional: without it the defaults below are used

INSTALLATION (MO2)
Install this archive with MO2 ("Install a new mod from an archive") and enable it. No conflicts known.
Safe to install or remove mid-playthrough: the mod saves nothing, it only reads the game's task data.

MCM -> "Quest Item Tooltip" (quest text updates the next time the tooltip opens)
  Enable                 - default on
  Task giver name        - default on
  Task giver map         - default on
  Task title             - the task title from the PDA, default off
  How many you carry     - default on (items in stashes are not counted)
  Optional extra items   - default on
  Delivery packages      - default on
  Fix Crafting Info icon layout - default on (see COMPATIBILITY)
  Debug log              - default off

COMPATIBILITY
"Crafting Info in Tooltips" (Utjan, in GAMMA) with item icons on draws its "Used for crafting /
cooking" captions in the wrong place: below their icons on items with a long description, and on the
first stats line with the icons below the tooltip when the tooltip is too tall for the screen. This mod
lays these blocks out again: caption, then icons, under the description and stats; only when that does
not fit on the screen, in a column right of the stats when there is room. With DOGMA, icons
stay below if the column cannot fit. Reopen the tooltip after changing the setting in MCM.

PERFORMANCE
Quest data is read when a tooltip is built. The task index refreshes after task changes or when it
is older than one second. Inventory counting is limited to wanted items. Crafting captions move
when their icon blocks change position.

VERSION HISTORY
1.2.0 - New MCM option in the stash counter: count multi-use items by uses (default) or by number of items.
1.1.1 - With stash counts switched off, saving no longer reads your stashes.
1.1.0 - Stash Item Counter is now part of this mod. Remove the separate mod.
1.0.6 - Code cleanup: all settings defaults now come from one place. No change in game.
1.0.5 - DOGMA section previews retain quest text. Tall crafting tooltips can use a side column with DOGMA. Captions skip unchanged positions. Nimble and Trapper weapon jobs show a condition hint, and multifetch counts follow the task cutoff.
1.0.4 - Only the assigned delivery package shows its recipient. Boxed and loose artefacts show the same task count. Weapon and artefact fetch colours follow task readiness, and quest text refreshes when you reopen the tooltip.
1.0.3 - Crafting Info captions stay above their icons when DOGMA weapon tooltips moves the icon blocks (caption was drawn over the icons).
1.0.2 - Fixed a crash when opening item tooltips with Crafting Info in Tooltips installed ("No such operator [__eq] defined in class [UICellContainer]").
1.0.1 - Crafting Info captions no longer slide below their icons when DOGMA weapon tooltips is installed.
1.0.0 - first public release (same as 0.1.4).
0.1.4 - Crafting Info layout fix also on the first tooltip after loading a save (more robust detection).
0.1.3 - Crafting Info captions no longer slide below their icons on items with a long description.
0.1.2 - fix for Crafting Info in Tooltips icons in tall tooltips (were drawn in the wrong place).
0.1.1 - fix: the tooltip block never appeared (all tasks were skipped). Debug log lists the found tasks.
0.1.0 - first test build.

CREDITS
Author: Expand.
Tooltip hook modelled on "Crafting Info in Tooltips" by Utjan.


=== Stash counter ===

Item tooltips show how many of the item you carry and how many lie in all your stashes, on any map.
Task item requirements (task board, task offers) get an "In stashes" total next to the nearby-stashes counter.

Counted stashes: your placed backpacks, furniture containers and workshop storage. Loot stashes are not counted.
Ammo is counted in rounds and multi-use items in uses (task texts count ammo boxes, like the game's own counters).
The remaining uses of a multi-use item far away are known only after the mod has seen it: when you put it into a
stash, or when you hover an item or save while that stash is near. Until then it counts as 1.
MCM "Count multi-use items by uses": switch it off to count the items themselves instead.

Install: MO2, any priority.
Settings: MCM > Stash Item Counter (works without MCM on defaults).
Mid-playthrough: safe to add and remove.
