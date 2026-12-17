# Stash Item Counter by Expand

Goal: item tooltips show how many of an item the player carries and has in all own stashes (any map); task item
requirements show the all-stashes total after "in nearby stashes". Log tag `[StashItemCounter]`.

## Decisions (Expand's yes, 2026-12-09)

- MCM: `enabled` (on), `show_inventory` (on), `show_stashes` (on), `show_zero` (off: a line with count 0 is hidden),
  `show_levels` (off: per-map line, only under a shown stash line), `taskboard` (on), `debug` (off).
- Fixed (script): ammo in rounds, multi-use items in uses; task texts count objects (ammo boxes) and uses, like
  `z_fetch_shows_count`. Only own stashes: `player_created_stashes` + `workshop_stashes`. `INDEX_TTL` 3000 ms.
- Reading all own stashes on tooltip hover is approved (on demand and on game save, never per frame).

## How it works

- Contents come from `alife():get_children(box)`, so offline stashes work. Only `clsid.inventory_box_s` boxes.
- Uses of multi-use items are readable only online: remembered by item id + section in `m_data.stash_item_counter`
  (recorded on put-into-box, index rebuild and save); unknown = 1. Offline ammo: `utils_stpk.get_ammo_data`.
- Hooks: `ui_item.item_description` / `get_sec_desc` (same pattern as quest-item-tooltip, reattached after DOGMA);
  `z_fetch_shows_count.extend_news_text` (appends to its last line).

## Files

- `src/gamedata/scripts/stash_item_counter.script` (logic, `DEFAULTS`), `stash_item_counter_mcm.script`.
- `src/gamedata/configs/text/{eng,rus}/ui_st_stash_item_counter.xml` (both cp1251 header).

## Related installed mods

- 463- Tasks QoL Pack - Serious: winning `z_fetch_shows_count.script` (337- QoL Bundle - Utjan has the same function).
- PDA_Taskboard_Redesign_v1.3-test: shows that text on the task board.
- 245- Hideout Furniture - Aoldri: fills `player_created_stashes` / `workshop_stashes`.
- Quest Item Tooltip (ours): wraps the same `ui_item` functions.

## Open items

- Not tested in game. Public repository `expand0501/stash-item-counter` (2026-12-09); no GitHub release yet.
- Artefacts inside lead boxes / containers are counted as the container section, not as the artefact.
- MCM `count_uses` (default on): tooltip amounts of multi-use items in uses; off = number of items. Taskboard total and task lines stay in the game's units.
