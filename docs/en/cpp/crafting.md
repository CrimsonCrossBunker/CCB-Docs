---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.crafting
title: Crafting subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/crafting/crafting.h
- src/domains/crafting/crafting.cpp
- src/domains/crafting/craft_command.h
- src/domains/crafting/craft_reservation.h
- src/activities/p1_craft.cpp
- tests/crafting_test.cpp
source_symbols:
- class craft_command
source_queries: []
source_fingerprint: 0c35f6a3e5d2fd131bb1686c17adc347d3d21c0ffe08603374041e76d9d48c3d
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1d4aaac645408ff725d60f38e4c370f3cb3d9d34b17e20855e1c9f28a60ca949
prerequisites:
- cpp.character
- cpp.inventory
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-crafting
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/crafting/crafting.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/crafting.h
- path: src/domains/crafting/crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/crafting.cpp
- path: src/domains/crafting/craft_command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/craft_command.h
- path: src/domains/crafting/craft_reservation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/craft_reservation.h
- path: src/activities/p1_craft.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/p1_craft.cpp
- path: tests/crafting_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/crafting_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.crafting%29%3A+&body=Document+ID%3A+cpp.crafting%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Crafting subsystem

## What it does (in 3 sentences)

Think of Crafting as a "prep ingredients -> claim the pot -> simmer step by step" kitchen workflow: it checks recipe knowledge and reachable materials, tags required tools and power sources as reserved, and hands execution off to a multi-turn activity.
Even if the player pauses to drink, fight, or reload a save, other automation will not steal reserved items, and a failed step rolls back cleanly to where it started.
If you only want to add recipes or tweak crafting speed with Lua, read [Items and recipes cookbook](../api/lua/v1/cookbook/items-and-recipes.md) first; come back here when changing selection menus, reservations, or step rollback.

## Common tasks and source entry points

- **Trace a craft from start to finish**:
  1. Recipe lookup and plan selection: `src/domains/crafting/crafting.{h,cpp}` and `craft_command.{h,cpp}` (stores the chosen components).
  2. Temporary inventory and reservations: `craft_inventory.cpp`, `temp_crafting_inventory.{h,cpp}`, `craft_providers.cpp` (read-only view of usable items), plus `craft_reservation.{h,cpp}`, `craft_reservations.cpp`, and `craft_reservation_search.cpp` (locks tools and power sources).
  3. Multi-turn stepping and rollback: `src/domains/character/char_crafting_ops.h`, `src/activities/p1_craft.cpp`, and `src/activities/p1_craft_progress.cpp`.
- **Change the crafting menu**: UI code lives strictly in L3 `src/legacy_frontends/crafting_gui.cpp`; L1 crafting logic never opens blocking popups.
- **Add new recipes**: prefer **Lua Platform v1** (`ccb.content.Recipe` and runtime crafting hooks) before adding engine logic under `src/domains/crafting/`.

### The 6 reserved provider kinds

`craft_reservation::provider_kind` (`src/domains/crafting/craft_reservation.h`) tracks all six provider types and persists a `binding` record on the in-progress craft item:

| Provider kind | What it represents in game | How identity is stored |
| --- | --- | --- |
| `item` | Concrete tool or material in a bag or on the ground | `provider_uid` (item UID) |
| `furniture` | Furniture pseudo-tool (such as a workbench or stove) | `tile` (absolute coordinate) |
| `terrain` | Terrain pseudo-tool | `tile` (absolute coordinate) |
| `vehicle_part` | Installed vehicle tool part | Base item `provider_uid` |
| `intrinsic` | Character bionic or mutation tool | Bound to the crafter |
| `environment` | Fire, water source, keg, tank, or similar tile source | Runtime environment check |

## Key rules and pitfalls

- **Reserve independent tools inside worn pockets separately**: `craft_providers.cpp` uses `independent_contents` so reserving one wrench in a backpack does not hide a separate screwdriver in the same bag, while a tool's attached magazine and mods still belong to the same unit.
- **Never treat temporary inventory as a real bag**: the `temp_crafting_inventory` returned by `Character::crafting_inventory(...)` holds only references and pseudo-tools. Never persist it, change ownership through it, or bypass reservations.
- **Keep step rollback intact**: before advancing a step, `p1_craft.cpp` snapshots `old_step` and `old_step_progress` so failures or cancellations restore both fields without double-consuming materials or progress.
- **Re-check item locations before consuming**: consumed items must hold a valid `item_location`; interactive prompts go through `ChoiceSession::consume_active`.
- **Historical sync notes**: see the [draft crafting reservations synchronization note](crafting-reservations-sync.md) for PR background.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and persistence

- **Ownership**: `recipe_dictionary` (`ContentDatabase::recipes`) owns immutable recipes. `Character` and nearby containers own real source items; in-progress craft items and `p1_craft` own selected components, `craft_reservation::binding`, and step progress.
- **Dependencies**: `recipe`, `item_location` / `item_pocket`, skills, proficiencies, tool qualities, `clzones`, `player_activity`, `WorldRuntime&`, and `ChoiceSession`.
- **Persistence**: `craft_command` choices, in-progress craft items, and `craft_reservation::binding` persist in savegames and validate against recipe edits on load. `temp_crafting_inventory` and GUI filters never persist.

### Performance

Recipe filtering scans large inventories frequently. Reuse scoped requirement snapshots and `craft_reservation_index` instead of rescanning every item for each candidate part.

### Verification

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[crafting]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

<details>
<summary>CCB differences from upstream</summary>

CCB modularized crafting across `src/domains/crafting/` and `src/activities/p1_craft.cpp`, isolated `crafting_gui.cpp` in L3, and added independent pocket-tool reservations, `old_step`/`old_step_progress` rollback guards, Lua Platform v1 hooks, and non-blocking `ChoiceSpec` prompts.

</details>
