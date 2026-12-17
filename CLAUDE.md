# Item Tooltips by Expand (folder and repository: quest-item-tooltip)

## Merged mod

Also holds Stash Item Counter since 1.1.0 (`stash_item_counter*.script`, its own MCM id and log tag `[StashItemCounter]`). Not tested in game as a merged package. Decisions and history of the merged mod: `docs/parts/stash-item-counter/`.

Goal: the item tooltip shows which active task wants the item, how many are needed, and on which map the task giver
is (map name only, no exact position). Shipped readmes: `src/README_EN.txt`, `src/README_RU.txt` (cp1251).

## Files
- `src/gamedata/scripts/quest_item_tooltip.script`: all logic (log tag `[QuestItemTooltip]`).
  `DEFAULTS` is the mod's only defaults table; `setting(key)` (MCM value or default) and `get_default(key)` are the
  public helpers the other two scripts use.
- `src/gamedata/scripts/quest_item_tooltip_mcm.script`: MCM (id `quest_item_tooltip`, one page). Every `def` comes
  from `quest_item_tooltip.get_default`.
- `src/gamedata/scripts/quest_item_tooltip_craft_layout.script`: fix for "279- Crafting Info in Tooltips - Utjan"
  icon mode (MCM `fix_craft_layout`, default true). Crafting Info's own layout is broken in two ways:
  - `SyncRecipesText` gives the caption the description's height, and X-Ray centres text vertically, so the caption
    slides below its icons.
  - Above a 768 high frame, `MoveRecipesRightVertical` puts the caption on the first stats line and stretches the
    icon view to the frame height. `Sync_Finale(true, nil, desc, frame)` then cuts the frame to the description.

  What we do:
  - `MoveRecipesRightVertical` becomes a no-op. The `Sync_Finale` cut after it becomes "fit the frame to all
    content".
  - A wrapped `AddRecipesContainer` records each container's item list.
  - After Crafting Info's `Update`, we lay out the shown blocks (`recipes`, `cooking`) under
    desc/stats/ammo/parts. Only when that is taller than 768 do they go in one column right of the stats (not if
    the column is < 90 wide or would hit ammo/parts). Then we fit the frame.
  - The layout runs again when `self.CC.recipes/cooking` are new objects, and once per built block when another
    script changed the frame height after us.
  - Installed on the first `actor_on_first_update` (Crafting Info is `zzz_*` and loads after us).

  DOGMA weapon tooltips (`zzzz_dogma_gui_weapon_tooltips_main`) re-installs its own `UIInfoItem.Update`/`Show` in
  `actor_on_update`, which drops our Update wrapper. Never fight that (recursion). The hooks that survive are
  `SyncRecipesText`, `Sync_Finale`, `Sync_Y` (keeps captions with their boxes) and `Sync_H` (column beside the stats
  in DOGMA's final stack). Crafting Info is identical on GAMMA `main` and `dev2`. Debug lines: `craft layout: ...`.
  **Always compare UI objects with `rawequal`.** Lua-defined luabind classes (`UICellContainer`, `UIInfoItem`
  widgets) have no `__eq`, so `==` between two different instances is a Lua error (1.0.2 crash).
- `src/gamedata/configs/text/{eng,rus}/ui_st_quest_item_tooltip.xml`: tooltip words (`st_qit_*`) + MCM strings
  (rus = Windows-1251).

## Version
In `mod.json`, both readme titles + history, main script header, both text files (comment line + MCM credits).

## How it works (keep)
- Hook: wraps `ui_item.item_description` and `ui_item.get_sec_desc` in `on_game_start`. Starting with 1.0.5,
  a one-shot event after the actor first-update callbacks reattaches the section hook after DOGMA. Both the
  engine's direct description call and GAMMA's `get_obj_desc` use the object hook. Append quest text after the
  original description returns so its cache still holds only the base text. The widget rebuilds on a new
  hover. There is no forced rebuild while the same tooltip is open.
- Active tasks: `task_manager.get_task_manager().task_info` filtered by `db.actor:get_task(tid, true) ~= nil`
  (finished repeatable tasks stay in `task_info` with stage 255; `<tid>_fetch` vars are set when the job is only
  described in dialog or shown on the PDA taskboard, before the player accepts it; 278 of 380 GAMMA fetch configs
  clear them with `pstor_reset` in `on_complete`, the rest leave them).
  Task objects are luabind `class` instances: `type(tsk)` is `"userdata"`, never `"table"` (0.1.0 skipped every task
  because of a table check). QoL Bundle's quest icon loops over `task_info` too (accepted tasks only) and skips
  `last_check_task` "complete"/"fail", so it marks the same items as we do; offers only heard in dialog are not marked.
- Pstor key: keep reading `<tid>_fetch`. `fetch_func`'s first argument is where setup writes, but the game's own
  status check (`actor_has_fetch_item`) and PDA text (`general_fetch_task`) read `<tid>_fetch`, so that is what
  completes the task. They differ only in Job_to_Done's `[simulation_task_14d]` (copy of 14c with every name left at
  14c, only in `v31.1 - radiation rework`): that task can't complete by bringing items at all, so showing 14c's item
  for it would mislead. Decided 2026-11-14, don't switch to parsing `fetch_func`.
- Sources per task:
  - fetch: pstor `<tid>_fetch` (section string) + `<tid>_fetch_count` (Tasks QoL Pack `tasks_fetch.script` wins in
    both profiles; same storage on `dev2`). A number in `_fetch` = `drx_sl_money_task_status`, skipped.
    `actor_has_fetch_weapon_warfare` needs condition >= 0.6. Artefact containers (`_af_aam/_af_iam/_af_aac/_lead_box`)
    count, as in `actor_has_fetch_item`.
  - multifetch: `required_item_N[_num|_cond]` / `optional_item_N...` read from `task_manager.task_ini` (the module's
    `_M` is local; `m_data.multifetch_data` is only the same table after a load). Cached per task id.
  - DRX retrieve: `status_functor = drx_sl_retrieve_item_task_status`, items in `status_functor_params`.
  - delivery: pstor `<tid>` = table `{ item_1_sec, item_1_id, target_id }` (`tasks_delivery.script`).
    Read the spawned package ID when rendering an object tooltip. Section previews only have a section name.
- Giver: `<tid>_target_id` (warfare return target) -> `tsk.task_giver_id` -> story object from the task id prefix
  (same order as `general_fetch_task`'s target). Map: `game_graph():vertex(se.m_game_vertex_id):level_id()` ->
  `alife():level_name` -> translate.
- The item index is rebuilt on demand after task or MCM callbacks, with a fixed 1000 ms `INDEX_TTL` fallback.
  Inventory counting only runs for wanted items. Multiuse fetch items count uses. A boxed artefact counts
  as one when the actor has no loose copy. Nimble, Trapper, warfare weapons, and ordinary artefact fetches
  take their green indicator from the task's evaluated stage, which also handles dev2's parts check.
- Base GAMMA "337- QoL Bundle - Utjan" `fetch_item_icon.script` draws a quest icon on the same items (fetch,
  delivery, multifetch); we complement it, no conflict.

## Profiles
- Same relevant mods in `v31.1 - radiation rework` and `G.A.M.M.A`: Tasks QoL Pack, QoL Bundle (Utjan), Crafting Info
  in Tooltips all enabled. `Job_to_Done_-_Redone_ver._1.9.1` (only in `v31.1 - radiation rework`) changes one nil
  check in `task_manager.script`, no effect here.

## Open items
- Not covered yet: other GAMMA task types with item requirements (intercept artefact, urgent orders, NTA stash,
  `special_steps_for_lostzone_tasks` psy helmet / Jupiter documents, story quests driven by dialogs/infoportions).
- Public repository `expand0501/quest-item-tooltip` since 1.0.0 (2026-11-15).

## More detail (read only the section the task needs)
- `docs/notes.md` (design details, technical findings): "Crafting Info caption history with DOGMA weapon tooltips (found 2026-11-26)"
- `docs/history.md` (versions, build progress, test runs, regression plans): "Tests"
