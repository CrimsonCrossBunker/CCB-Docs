---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-contracts
title: ccb.services Return Values & Pitfalls Guide
language: en
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- tools/lua_api/platform_api_reflection.py
- tools/lua_api/check_luals_declarations.py
- tests/lua_platform_luals_reflection_test.cpp
- src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- src/scripting/lua_platform/creatures/creatures_combat.cpp
- src/scripting/lua_platform/creatures/creatures_queries.cpp
- src/scripting/lua_platform/lua_platform_variables.cpp
- src/scripting/lua_platform/lua_platform_dialogue.cpp
source_symbols:
- monster_configured
- open_dialogue
- knockback
source_queries:
- CcbCreatureSnapshot
- CcbCreatureNearbyOptions
source_fingerprint: d74cb1de9a82eb87d428d10660a65d5ac1e30965e0d7f5f754409caad26b82a9
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5e8e729c42cad5abb5586c733415bcb3322882fb717e9849874224ea24324625
prerequisites:
- api.lua.platform-v1.overview
- api.lua.v1.reference.services
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-contracts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-contracts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1_coverage.schema.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- path: tools/lua_api/platform_api_reflection.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/platform_api_reflection.py
- path: tools/lua_api/check_luals_declarations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/check_luals_declarations.py
- path: tests/lua_platform_luals_reflection_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/lua_platform_luals_reflection_test.cpp
- path: src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- path: src/scripting/lua_platform/creatures/creatures_combat.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/creatures/creatures_combat.cpp
- path: src/scripting/lua_platform/creatures/creatures_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/creatures/creatures_queries.cpp
- path: src/scripting/lua_platform/lua_platform_variables.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_variables.cpp
- path: src/scripting/lua_platform/lua_platform_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_dialogue.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-contracts%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-contracts%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# `ccb.services` Return Values & Pitfalls Guide

The single biggest trap when calling `ccb.services.*` is assuming every function wraps success in `{ ok = true, value = ... }`. Memorize these three return patterns and your checks will always match the engine.

---

## 1. Three Return Patterns at a Glance

### Pattern 1: Mutations & entity reads — check `res.ok`

Most services that change game state or inspect live handles return `{ ok = true, value = ... }` on success, or `{ ok = false, error = { code, message } }` on failure:

```lua
local res = ccb.services.characters.snapshot(avatar)
if not res.ok then
    ccb.services.message("Read failed: " .. res.error.message)
    return
end
local name = res.value.name
```

### Pattern 2: `nearby` / `visible_monsters` queries — only failure sets `ok == false`

These three queries return a **plain data table** when valid, and `{ ok = false, error = ... }` only when the handle or map is invalid. **Never write `if page.ok then`!**

```lua
local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
if page.ok == false then
    return
end
for _, entry in ipairs(page.items) do
    -- entry.handle, entry.snapshot
end
```

### Pattern 3: Read-only catalogs & helpers — plain table or value

Definition lookups, limits, options, and math helpers return plain tables, arrays, or scalars with **no `.ok` field at all**:

```lua
local limits = ccb.services.recipes.limits()
local def = ccb.services.spells.definition("my_spell")
local active = ccb.services.mods.is_active("dda")
```

---

## 2. Which Service Uses Which Pattern?

### A. Plain table on success, `ok == false` only on failure (3 functions)

| Call | Success return | Failure return |
| --- | --- | --- |
| `services.creatures.nearby(observer, options?)` | `CcbCreatureNearbyPage` (`items`, `total`, `returned`, `offset`, `radius`, `limit`, `kind`, `attitude`, `origin`, `visible_only`, `include_avatar`, `include_hallucinations`, `has_more`, `truncated`) | `{ ok = false, error }` |
| `services.characters.nearby(observer, options?)` | `CcbCharacterNearbyPage` (same paging and filter fields) | `{ ok = false, error }` |
| `services.creatures.visible_monsters(observer, direction)` | `CcbVisibleMonsterSummary` (`direction`, `count`, `type_count`, `present`, `dangerous`) | `{ ok = false, error }` |

### B. Plain tables / scalars (no `.ok` wrapper)

| Category | Calls |
| --- | --- |
| **NPC & vehicle definitions** | `services.npcs.{classes, class}`, `services.vehicles.{definitions, definition}` |
| **Other catalogs** | `achievements.{definitions, definition}`, `addictions.{definitions, definition}`, `bionics.{definitions, definition}`, `martial_arts.{definitions, definition, technique_definitions}`, `mutations.{definitions, definition}`, `proficiencies.{definitions, definition, categories, category}`, `skills.{definitions, definition}`, `spells.{definitions, definition}`, `statistics.{definitions, definition, transformations, event_types}`, `vitamins.{definitions, definition}`, `spawns.group_members` |
| **Limits & environment** | `recipes.limits()`, `requirements.limits()`, `overmap.limits()`, `time.{snapshot, calendar, limits}`, `constants.snapshot()`, `safety.snapshot()`, `messages.recent(limit?)`, `mods.{active, is_active}`, `options.get(name)` |
| **World & overmap queries** | `world.{bounds, dimension, has_line_of_sight, tile_has_flag, light_level, field_strength, region, items_nearby, vehicles}`, `overmap.{search, matches, is_camp, is_camp_start, is_in_city}` |
| **Value types, registry & helpers** | `coords.*`, `enums.*`, `serde.*`, `units.*`, `random.real`, `registry.{kinds, get, list, revision, monster_default_faction}`, `registry.definitions.{kinds, describe, exists, get, list, revision}`, `sound.{play, play_ambient, channels}`, `targeting.*` |

### C. Mutating services returning `{ ok, value, error }`

In addition to standard entity calls, these methods all return a result table with `.ok`:

- `services.activities`: `clear_backlog`, `dismount`, `drop_nonfavorite_items`, `read`, `resume`, `socialize`, `start_training`, `suspend`, `target_practice`, `wait_for_npc`.
- `services.gameplay.environment.clear_saved_dimension(dimension)`.
- `services.npcs`: `stop_temporary_following`, `make_neutral`, `start_fleeing`, `start_mugging`, `join_player`, `leave_player`, `set_guarding`, `become_hostile`, `warn_player_departure`, `clear_stolen_item_claim`, `destinations`, `plan_travel`, `set_goal`, `lead_to`, `set_guard_position`, `companion_state`, `set_companion_role`, `open_companion_missions`, `offer_item`, `open_control_menu`, `take_control`.
- `services.overmap`: `closest(origin, options?)`, `closest_city(origin, known?)`, `random(origin, options?)`.

---

## 3. Tricky Signatures & Recent Updates

1. **`services.npcs.open_dialogue(target, speaker, topic?)`**
   - `target` accepts an NPC handle, a talkable monster handle, or a computer terminal (handle or participant table).
   - `topic` is optional and defaults to the target's `chat_topics`. Still check `.ok` on the result.
2. **`services.npcs.open_control_menu(avatar?)`**
   - `avatar` is optional (useful in succession callbacks after avatar death) and falls back to the active player; passing a non-avatar handle returns `wrong_subtype`.
3. **`services.characters.knockback(creature, options?)`**
   - Accepts any living `Creature` handle (both `Character` and `monster`).
   - `options` supports `force`, `stun`, `dam_mult`, `target`, and `direction`.
4. **`services.variables.*` (`get`, `get_string`, `get_number`, `get_tripoint`, `set`, `remove`, `copy`, `resolve`, `set_resolved`)**
   - Accepts either a `GameHandle` or a computer participant table instead of failing with `expected game_handle, got table`.
5. **`PlatformDialogueContext:set_interlocutor_variable_string(key, value)`**
   - Available inside writable `on_action` callbacks for NPCs, monsters, and computer terminals. When `has_interlocutor() == false`, reading interlocutor variables safely returns `nil`.
6. **Notable usertype details**
   - `ZoneToken.personal`: read-only boolean marking personal zones.
   - `PointCoord.xy` was removed (`:xy()` exists only on 3D `TripointCoord`).
   - `GameHandle.kind` and `subtype` include `'computer'` for terminal furniture.

---

## 4. Calibrated Submodules & Structures Overview

### 10 added submodules

| Submodule | Type | Key methods / constants |
| --- | --- | --- |
| `services.addictions` | `CcbAddictionsApi` | `definitions`, `definition`, `list`, `get`, `expose`, `remove`, `set`, `run_effect` |
| `services.constants` | `CcbConstantsApi` | `snapshot` |
| `services.enums` | `CcbEnumsApi` | `value`, `kinds`, `describe`, `values`, `has` |
| `services.followers` | `CcbFollowersApi` | `list`, `add`, `remove` |
| `services.mods` | `CcbModsApi` | `is_active`, `active` |
| `services.options` | `CcbOptionsApi` | `get` |
| `services.safety` | `CcbSafetyApi` | `snapshot` |
| `services.serde` | `CcbSerdeApi` | `encode`, `decode`, `types` + `format`, `version`, `max_bytes`, `max_depth`, `max_nodes`, `max_table_entries` |
| `services.statistics` | `CcbStatisticsApi` | `definitions`, `definition`, `values`, `value`, `transformations`, `transformation`, `event_types`, `event`, `scores`, `score` |
| `services.units` | `CcbUnitsApi` | `new`, `kinds`, `units` |

### Key additions in existing namespaces

- **`ccb.content`**: `edit_martial_art`, `edit_technique`
- **`services.characters`**: `by_id`, `count_nearby`, `can_see_location`, `armor`, `coverage`, `limb_score`, `set_attributes`, `modify_attributes`, `set_kill_xp`, `modify_kill_xp`, `choose_body_part`, `set_faction_relationship`, `is_alive`, `is_underwater`, `has_part_temp`, `set_movement_mode`
- **`services.coords`**: `max_range_points`, `point`, `tripoint`, `kinds`, `project_remain`, `project_combine`, `line`, `rectangle`, `box`, all 18 `point_<kind>`, and 14 `tripoint_<kind>` helpers
- **`services.bionics` / `spells` / `mutations` / `martial_arts` / `proficiencies` / `skills` / `vitamins` / `achievements`**: full catalog and mutation helpers (see [Services Dictionary](./services.md))
- **`services.world` / `overmap` / `time` / `spawns` / `sound` / `targeting` / `needs` / `effects` / `monsters` / `messages` / `random` / `recipes` / `requirements` / `registry` / `relocation`**: filled out filters and snapshot fields

### Completed option and snapshot types

- **`CcbCreatureNearbyOptions` / `CcbCharacterNearbyOptions`**: `offset?`, `limit?`, `radius?`, `visible_only?`, `include_avatar?`, `include_hallucinations?`, `kind?`, `attitude?`, `origin?`.
- **`CcbCreatureSnapshot`**: `hallucination`, `hp_percent`, `moves`, `pain`, `speed`, `power_rating`, `speed_rating`, `ranged_target_size`, `underwater`, `on_ground`, `digging`, `warm`, `has_weapon`, `effect_count`, `type_id`, and more.
- **`CcbCharacterSnapshot`** (with senses, movement, NPC state, combat, environment, needs, and carrying sub-snapshots), **`CcbEffectSnapshot.removes_effects`**, **`CcbVehicleSnapshot`** (`power`, `owner?`, `old_owner?`, `unloaded_mass`, `friendly_passengers`, `hostile_passengers`), plus `CcbCharacter{Attack,Knockback,Explosion}Options` and `CcbLuaValue`.

---

## Appendix: Reflection Checks & Generated Docs Sync

<details>
<summary>For engine contributors: automated C++ / Lua declaration verification</summary>

- **Static dual-source gate**: `tools/lua_api/platform_api_reflection.py` (enforced by `check_platform_coverage.py` and `ccb_platform_api_v1_coverage.schema.json`) requires zero missing or ghost table functions, usertype members, or unmapped `.set_function` registrations.
- **Tail lock on `return ccb`**: `tools/lua_api/check_luals_declarations.py` ensures `data/lua/types/ccb_platform_v1.d.lua` has exactly one `return ccb` with no trailing declarations.
- **Live Lua VM test**: `tests/lua_platform_luals_reflection_test.cpp` (`[lua][platform][luals][reflection]`) boots runtime and ordered-data VMs and verifies live tables and metatables (including `PlatformDialogueContext`, `PlatformCanvasContext`, and `ModDefinition`).
- **Regenerating dictionary pages**: After updating `ccb_platform_native_inventory.json`, `ccb_platform_api_v1.json`, or coverage manifests, rerun `scripts/generate_lua_platform_v1_reference.py` to sync **1,494** classes, **2,098** functions, and **183** C++ export roots (across **411** files) into `reference/*.md` and [Native Hooks & Events Dictionary](../hooks-reference.md).

</details>
