---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-contracts
title: Domain Services Calibration, Return Envelopes & Stage E Contract Reference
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
source_fingerprint: 2988821ba996cc39d6d7e1135868650bddad4cd2e123a59858a03dee562b4ac7
authority: api-contract
verified_commit: 6fcb4dc9389451a22f23a1322134ce9b4a416300
verified_at: '2026-12-16'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e5415fecf5f7a5f02891885b7145f9985fd27916e352c7dc0f4c3a9d4f463d9d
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6fcb4dc9389451a22f23a1322134ce9b4a416300
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1_coverage.schema.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- path: tools/lua_api/platform_api_reflection.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/tools/lua_api/platform_api_reflection.py
- path: tools/lua_api/check_luals_declarations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/tools/lua_api/check_luals_declarations.py
- path: tests/lua_platform_luals_reflection_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/tests/lua_platform_luals_reflection_test.cpp
- path: src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- path: src/scripting/lua_platform/creatures/creatures_combat.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/creatures/creatures_combat.cpp
- path: src/scripting/lua_platform/creatures/creatures_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/creatures/creatures_queries.cpp
- path: src/scripting/lua_platform/lua_platform_variables.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/lua_platform_variables.cpp
- path: src/scripting/lua_platform/lua_platform_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/lua_platform_dialogue.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-contracts%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-contracts%0ALanguage%3A+en%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Domain Services Calibration, Return Envelopes & Stage E Contract Reference

This reference documents the calibrated Lua-first Platform v1 (`require("ccb")`) service surface, bare-return versus `CcbResult` return-envelope conventions, expanded `Options` / `Snapshot` schemas, Stage E handle & dialogue updates, and the permanent dual-source method-level reflection gates.

> **Generated Reference Sync Note**: After regenerating `data/lua/reference/ccb_platform_native_inventory.json`, `ccb_platform_api_v1.json`, and `ccb_platform_api_v1_coverage.json`, re-run `CCB-Docs`'s `scripts/generate_lua_platform_v1_reference.py` so the auto-generated `reference/{entrypoint-and-core,content,runtime-and-events,services,dialogue,state-tasks-presentation,class-index}.md` volumes and [Native Hooks & Events Dictionary](../hooks-reference.md) reflect all **1,494** classes, **2,098** functions, and **183** native export roots (**411** registration files).

## 1. Dual-Source Method-Level Reflection Parity

`data/lua/types/ccb_platform_v1.d.lua` is now verified at **method and member granularity** against both C++ registration sources and live Platform v1 Lua VMs:

- **Static C++ ↔ LuaLS gate** (`tools/lua_api/platform_api_reflection.py`, enforced by `tools/lua_api/check_platform_coverage.py` and `data/lua/reference/ccb_platform_api_v1_coverage.schema.json`):
  - Requires **0** missing `ccb.*` table functions, **0** ghost `ccb.*` table functions, **0** missing bound `sol2` usertype members, **0** ghost usertype members, and **0** unmapped native `.set_function` registrations (`1,392 / 1,392` table functions and `1,178 / 1,178` non-metamethod usertype members across `183` export roots).
- **Trailing declaration lock** (`tools/lua_api/check_luals_declarations.py`):
  - Enforces exactly one `return ccb` statement and rejects any `---@...` declaration or Lua code appearing after `return ccb`.
- **Live Lua VM Catch2 reflection test** (`tests/lua_platform_luals_reflection_test.cpp`, tags `[lua][platform][luals][reflection]`):
  - Boots real runtime (`mod_source_type::mod`) and ordered content-load (`install_ordered_data_api`) Platform v1 Lua VMs, walks every live `ccb.*` table and `sol2` usertype metatable (including nil-hidden `PlatformDialogueContext`, `PlatformCanvasContext`, and `ModDefinition`), and asserts 100% live parity with `ccb_platform_v1.d.lua`.

## 2. Return-Envelope Conventions: `CcbResult` vs Bare Returns

Not every `ccb.services.*` function wraps its success payload in `{ ok = true, value = ... }`. Always check the exact return contract below:

### A. Hybrid Fail-Closed Queries (Bare Payload on Success, `CcbResult` ONLY on Error)

These three live-handle query APIs return a **bare table** directly when the handle resolves, and return `{ ok = false, error = { code, message } }` **only** when the handle is invalid/stale/wrong subtype or the active map is unavailable:

| API | Success Return (Bare) | Error Return |
| --- | --- | --- |
| `services.creatures.nearby(observer, options?)` | `CcbCreatureNearbyPage` (`items`, `total`, `returned`, `offset`, `radius`, `limit`, `kind`, `attitude`, `origin`, `visible_only`, `include_avatar`, `include_hallucinations`, `has_more`, `truncated`) | `CcbResult` (`ok = false`, `error`) |
| `services.characters.nearby(observer, options?)` | `CcbCharacterNearbyPage` (same pagination & filter metadata) | `CcbResult` (`ok = false`, `error`) |
| `services.creatures.visible_monsters(observer, direction)` | `CcbVisibleMonsterSummary` (`direction`, `count`, `type_count`, `present`, `dangerous`) | `CcbResult` (`ok = false`, `error`) |

```lua
local page = ccb.services.creatures.nearby(avatar, {
    radius = 12,
    kind = "monster",
    attitude = "hostile",
    visible_only = true,
})
-- Check `page.ok == false`, NOT `if page.ok then ...`!
if page.ok == false then
    return
end
for _, entry in ipairs(page.items) do
    -- entry.handle, entry.snapshot
end
```

### B. Always-Bare Catalog, Value & World Query APIs

These APIs return detached tables, arrays, or scalars directly (never wrapped in `CcbResult`):

| Category | Bare-Return APIs |
| --- | --- |
| **NPC & Vehicle Catalogs** | `services.npcs.classes(options?)` (`CcbNpcClassPage`), `services.npcs.class(id)` (`CcbNpcClassSnapshot`), `services.vehicles.definitions(options?)` (`CcbVehicleDefinitionPage`), `services.vehicles.definition(id)` (`CcbVehicleDefinitionSnapshot`) |
| **Other Definition Catalogs** | `achievements.{definitions, definition}`, `addictions.{definitions, definition}`, `bionics.{definitions, definition}`, `martial_arts.{definitions, definition, technique_definitions}`, `mutations.{definitions, definition}`, `proficiencies.{definitions, definition, categories, category}`, `skills.{definitions, definition}`, `spells.{definitions, definition}`, `statistics.{definitions, definition, transformations, event_types}`, `vitamins.{definitions, definition}`, `spawns.group_members` |
| **Limits & Snapshots** | `recipes.limits()`, `requirements.limits()`, `overmap.limits()`, `time.{snapshot, calendar, limits}`, `constants.snapshot()`, `safety.snapshot()`, `messages.recent(limit?)`, `mods.{active, is_active}`, `options.get(name)` |
| **World & Overmap Queries** | `world.{bounds, dimension, has_line_of_sight, tile_has_flag, light_level, field_strength, region, items_nearby, vehicles}`, `overmap.{search, matches, is_camp, is_camp_start, is_in_city}` |
| **Value, Registry & UI Helpers** | `coords.*`, `enums.*`, `serde.*`, `units.*`, `random.real`, `registry.{kinds, get, list, revision, monster_default_faction}`, `registry.definitions.{kinds, describe, exists, get, list, revision}`, `sound.{play, play_ambient, channels}`, `targeting.*` |

### C. `CcbResult`-Wrapped Mutation & Entity Services

Live handle mutations and state queries return `CcbResult` (`{ ok = true, value = ... }` or `{ ok = false, error = { code, message } }`). The following previously untyped/`any` methods are now accurately annotated as returning `CcbResult`:

- `services.activities`: `clear_backlog`, `dismount`, `drop_nonfavorite_items`, `read`, `resume`, `socialize`, `start_training`, `suspend`, `target_practice`, `wait_for_npc`.
- `services.gameplay.environment.clear_saved_dimension(dimension)`.
- `services.npcs`: `stop_temporary_following`, `make_neutral`, `start_fleeing`, `start_mugging`, `join_player`, `leave_player`, `set_guarding`, `become_hostile`, `warn_player_departure`, `clear_stolen_item_claim`, `destinations`, `plan_travel`, `set_goal`, `lead_to`, `set_guard_position`, `companion_state`, `set_companion_role`, `open_companion_missions`, `offer_item`, `open_control_menu`, `take_control`.
- `services.overmap`: `closest(origin, options?)`, `closest_city(origin, known?)`, `random(origin, options?)`.

## 3. Newly Calibrated Services & Methods

### Ten Previously Undeclared Sub-Services on `ccb.services`

| Service | Class | Exported Functions & Constants |
| --- | --- | --- |
| `services.addictions` | `CcbAddictionsApi` | `definitions`, `definition`, `list`, `get`, `expose`, `remove`, `set`, `run_effect` |
| `services.constants` | `CcbConstantsApi` | `snapshot` |
| `services.enums` | `CcbEnumsApi` | `value`, `kinds`, `describe`, `values`, `has` |
| `services.followers` | `CcbFollowersApi` | `list`, `add`, `remove` |
| `services.mods` | `CcbModsApi` | `is_active`, `active` |
| `services.options` | `CcbOptionsApi` | `get` |
| `services.safety` | `CcbSafetyApi` | `snapshot` |
| `services.serde` | `CcbSerdeApi` | `encode`, `decode`, `types` + constants `format`, `version`, `max_bytes`, `max_depth`, `max_nodes`, `max_table_entries` |
| `services.statistics` | `CcbStatisticsApi` | `definitions`, `definition`, `values`, `value`, `transformations`, `transformation`, `event_types`, `event`, `scores`, `score` |
| `services.units` | `CcbUnitsApi` | `new`, `kinds`, `units` |

### Newly Exposed Functions on Existing Tables

| Table | Newly Calibrated Functions / Constants |
| --- | --- |
| `ccb.content` | `edit_martial_art`, `edit_technique` |
| `services.achievements` | `definitions`, `definition`, `list`, `get`, `set_enabled`, `report`, `reset` |
| `services.bionics` | `definitions`, `list`, `get`, `install`, `remove`, `set_power`, `activate`, `deactivate`, `configure`, `quote_limb_repairs`, `repair_limbs` |
| `services.characters` | `by_id`, `count_nearby`, `can_see_location`, `armor`, `coverage`, `limb_score`, `set_attributes`, `modify_attributes`, `set_kill_xp`, `modify_kill_xp`, `choose_body_part`, `set_faction_relationship`, `is_alive`, `is_underwater`, `has_part_temp`, `set_movement_mode` |
| `services.coords` | `max_range_points` constant + `point`, `tripoint`, `kinds`, `project_remain`, `project_combine`, `line`, `rectangle`, `box`, all 18 `point_<kind>` and remaining 14 `tripoint_<kind>` constructors |
| `services.effects` | `list`, `adjust_intensity`, `update` |
| `services.martial_arts` | `definitions`, `definition`, `technique_definitions`, `list`, `get`, `remove`, `select`, `set_hands_free`, `trigger` |
| `services.messages` | `recent` |
| `services.monsters` | `modify_disposition`, `set_summon`, `count_species_nearby`, `count_groups_nearby` |
| `services.mutations` | `definition`, `list`, `get`, `set_variant` |
| `services.needs` | `modify`, `set_calories`, `get_gut_calories`, `set_gut_calories`, `modify_gut_calories`, `get_gut_vitamin`, `set_gut_vitamin`, `modify_gut_vitamin`, `daily_calories`, `morale`, `add_morale`, `remove_morale`, `clear_morale`, `modify_sleep`, `reset_sleep`, `set_health` |
| `services.overmap` | `limits`, `search`, `closest`, `closest_city`, `random`, `matches`, `is_camp`, `is_camp_start`, `is_in_city` |
| `services.proficiencies` | `definitions`, `categories`, `category`, `list`, `grant`, `remove`, `set_progress` |
| `services.random` | `real` |
| `services.recipes` / `requirements` | `limits` |
| `services.registry` / `registry.definitions` | `kinds`, `revision` (`registry`); `kinds`, `describe`, `exists`, `revision` (`registry.definitions`) |
| `services.relocation` | `local_at`, `clear_dimension` |
| `services.skills` | `definitions`, `definition`, `list`, `set_training`, `practice` |
| `services.sound` | `play`, `play_ambient`, `channels` |
| `services.spawns` | `group_members`, `monster_configured`, `monster_from_group`, `hallucination` |
| `services.spells` | `definitions`, `definition`, `list`, `knows`, `can_learn`, `learn`, `gain_experience`, `gain_levels`, `level_adjustment`, `set_level_adjustment`, `school_level_adjustment`, `set_school_level_adjustment`, `set_mana`, `modify_mana`, `set_casting_ignore`, `set_favorite`, `queue_cast` |
| `services.targeting` | `choose_adjacent`, `choose_direction`, `look_around`, `choose_overmap_point`, `choose_area`, `choose_adjacent_for_action`, `choose_adjacent_where` |
| `services.time` | `snapshot`, `calendar`, `limits`, `set_now`, `advance`, `reschedule` |
| `services.vitamins` | `definition`, `list`, `get`, `set`, `modify`, `reset_daily` |
| `services.world` | `bounds`, `dimension`, `has_line_of_sight`, `tile_has_flag`, `light_level`, `field_strength`, `region`, `items_nearby`, `vehicles`, `transform_line`, `emit`, `spawn_item_group`, `spawn_item_in_container`, `remove_item` |

### Usertype Calibration

- **`ZoneToken.personal`** (`boolean`): Added missing read-only property indicating whether a zone is an avatar-relative personal zone.
- **`PointCoord.xy`**: Removed ghost declaration (`xy()` is bound only on `TripointCoord`, not 2D `PointCoord`).
- **`GameHandle.kind` & `GameHandle.subtype`**: Added `'computer'` for native `game_handle_kind::computer` (`talker_furniture` computer terminals).

## 4. Stage E Signature & Handle Contract Updates

1. **`services.npcs.open_dialogue(target, speaker, topic?)`**:
   - `target: GameHandle | CcbDialogueParticipant` — now accepts an NPC `GameHandle`, a talkative `monster` `GameHandle`, or a `computer` `GameHandle` / `talker_furniture` computer dialogue participant table (carrying hidden `__ccb_handle` metatable metadata).
   - `topic?: string` — now optional; omitting `topic` opens the target's default `chat_topics`. Returns `CcbResult<CcbNpcDialogueResult>`.
2. **`services.npcs.open_control_menu(avatar?)`**:
   - `avatar?: GameHandle` — now optional; omitting `avatar` (for example in `avatar_death` succession callbacks) falls back to the primary active avatar. Passing an explicit non-avatar handle still fails closed with `wrong_subtype`. Returns `CcbResult<CcbNpcControlMenuResult>` (`changed`, `speaker_id_before`, `speaker_id_after`, `handles_invalidated`).
3. **`services.characters.knockback(creature, options?)`**:
   - `creature: GameHandle` — generalized via `handle.resolve_creature(...)` to accept **any live `Creature`** (`Character` or `monster`).
   - `options?: CcbCharacterKnockbackOptions` (`force?: integer`, `stun?: integer`, `dam_mult?: integer`, `target?: TripointCoord`, `direction?: TripointCoord`).
4. **`services.variables.*` (`get`, `get_string`, `get_number`, `get_tripoint`, `set`, `remove`, `copy`, `resolve`, `set_resolved`)**:
   - Accept `GameHandle | CcbDialogueParticipant` (creatures, items, vehicles, and `talker_furniture` computer tables) without throwing `expected game_handle, got table`.
5. **`PlatformDialogueContext`**:
   - Added `PlatformDialogueContext:set_interlocutor_variable_string(key: string, value: string)` for writable `on_action` callbacks (symmetric with `set_speaker_variable_string`, supporting NPCs, monsters, and `talker_furniture` computers).
   - Guarded `has_alpha` / `has_beta` access across `sample_technique`, `grant_item_to_speaker`, `purchase_pet`, `gendered_text`, `speaker_variable_string`, and `interlocutor_variable_string` (no-beta dialogues return `nil` rather than emitting `debugmsg` or reading alpha).

## 5. Expanded Options & Snapshot Schemas

- **`CcbCreatureNearbyOptions` / `CcbCharacterNearbyOptions`**: `offset?`, `limit?`, `radius?`, `visible_only?`, `include_avatar?`, `include_hallucinations?`, `kind?` (`'any'|'character'|'avatar'|'npc'|'monster'`), `attitude?` (`'any'|'hostile'`), `origin?` (`TripointCoord`).
- **`CcbCreatureSnapshot`**: Added `hallucination`, `hp_percent`, `moves`, `pain`, `speed`, `power_rating`, `speed_rating`, `ranged_target_size`, `underwater`, `on_ground`, `digging`, `warm`, `has_weapon`, `effect_count`, `type_id`, `friendly?`, `friendly_value?`, `anger?`, `morale?`, `difficulty?`, `grab_strength?`, `size_index?`, `vision_range?`.
- **`CcbCharacterSnapshot` & sub-snapshots**: Completed `CcbCharacterSensesSnapshot`, `CcbCharacterMovementSnapshot`, `CcbCharacterNpcStateSnapshot`, `CcbCharacterCombatSnapshot`, `CcbCharacterEnvironmentSnapshot`, `CcbCharacterNeedsSnapshot`, `CcbCharacterCarryingSnapshot`, and full `services.characters.snapshot` + quick world-snapshot fields.
- **`CcbEffectSnapshot`**: Added `removes_effects: CcbEffectRelatedIdPage`.
- **`CcbVehicleSnapshot`**: Added `power`, `owner?`, `old_owner?`, `unloaded_mass`, `friendly_passengers`, `hostile_passengers`.
- **Combat option types**: Defined `CcbCharacterAttackOptions`, `CcbCharacterKnockbackOptions`, `CcbCharacterExplosionOptions`, and `CcbLuaValue`.
