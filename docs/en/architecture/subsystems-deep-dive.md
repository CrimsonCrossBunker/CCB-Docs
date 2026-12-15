---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.subsystems-deep-dive
title: Core Engine Subsystems Deep Dive
language: en
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/sim/world/world_runtime.h
- src/sim/world/content_database.h
- src/sim/world/turn_scheduler.h
- src/sim/control/player_control_modes.h
- src/domains/character/character.h
- src/domains/character/player_session_state.h
- src/domains/map/finite_water.h
- src/scripting/lua_platform/lua_platform_handle.h
source_symbols:
- 'class Character : public Creature, public visitable'
- struct PlayerSessionState
- class player_control_modes
- water_source_kind
- class game_handle
source_queries: []
source_fingerprint: 5e36809fb5c602d9e62f304d627b8f8a2dfa1970aab9bafa3ea1937d1d7a9410
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 68d371102a7958f39e6ef0da5fe4b246512af4da13b6a854a3f7f4d2b91a6d83
prerequisites:
- architecture.overview
depends_on:
- architecture.design-principles
- architecture.subsystem-map
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: architecture
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/subsystems-deep-dive/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystems-deep-dive/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/subsystems-deep-dive/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystems-deep-dive/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/content_database.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/turn_scheduler.h
- path: src/sim/control/player_control_modes.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/control/player_control_modes.h
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/finite_water.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystems-deep-dive%29%3A+&body=Document+ID%3A+architecture.subsystems-deep-dive%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Core Engine Subsystems Deep Dive

This guide is written for C++ engine contributors and advanced mod authors. It explains the post-refactor 4-layer module boundaries of **Cataclysm: Cleanwater Bomb (CCB)**, the unified entity composition model, non-blocking command dispatch, and the Lua Platform v1 inversion bridge.

---

## 1. 4-Layer Module Dependency Overview

```mermaid
graph TD
    subgraph L3["L3 Legacy Frontends (src/legacy_frontends/)"]
        UI["ui_adaptor / ui_prompt_hook"]
        Input["input_manager / input_context"]
        SDL["SDL3 Rendering & Shaders / Audio"]
    end

    subgraph L2["L2 Scripting & Session (src/scripting/, src/session/)"]
        Lua["Lua Platform v1 (ordered_data_session / LuaScriptHookAdapter)"]
        Session["live_sim_session / dev_bridge / mp_world_session"]
    end

    subgraph L1["L1 Pure Sim & Domains (ccb_sim: src/sim/, src/domains/, src/activities/)"]
        Kernel["WorldRuntime / ContentDatabase / CommandDispatcher / TurnScheduler"]
        Domains["Character + PlayerSessionState / item / map / finite_water / vehicle"]
        Activities["player_activity / activity_actor"]
        ScriptPort["IScriptHookRegistry / IDomainScriptPort"]
    end

    subgraph L0["L0 Core & Protocol (src/core/, src/protocol/)"]
        Proto["ChoiceSpec / WorldCommand / component_schema / actor_handle"]
    end

    L3 --> L2
    L3 --> L1
    L2 --> L1
    L1 --> L0
    Lua -.implements.-> ScriptPort
```

---

## 2. Isomorphic Entities: `Creature`, `Character` & `PlayerSessionState`

CCB **retired the `class avatar` inheritance branch**, replacing it with an isomorphic `Character` entity, composed `PlayerSessionState`, and `player_control_registry`:

```mermaid
classDiagram
    class Creature {
        +tripoint pos()
        +int get_moves()
        +int get_hp()
        +deal_damage(damage_instance)
        +process_turn()
    }
    class Character {
        +inventory inv
        +bodypart_map body
        +wield(item)
        +wear_item(item)
        +WorldRuntime* world()
    }
    class PlayerSessionState {
        +player_id local_player_id
        +unique_ptr~map_memory~ player_map_memory
        +vector~point_of_interest~ points_of_interest
        +set~character_id~ follower_ids
        +int movecounter
    }
    class player_control_registry {
        +bind_world(WorldRuntime*)
        +effective_view_center(sim_world_iface)
        +prompts()
    }
    class npc {
        +npc_attitude attitude
        +npc_autonomy
    }
    class monster {
        +mtype* type
        +plan_path()
        +special_attacks
    }

    Creature <|-- Character
    Character <|-- npc
    Creature <|-- monster
    Character o-- PlayerSessionState : "player session state"
    player_control_registry --> Character : "possession & observer control"
```

- **Isomorphic `Character` (`src/domains/character/character.h`)**: Models attributes, the 12-part body anatomy, worn apparel, wielded items, recipes, and skills identically for player-controlled characters and NPCs.
- **`PlayerSessionState` (`src/domains/character/player_session_state.h`)**: Holds player-only session state—`map_memory`, points of interest, follower IDs, daily calories, and `local_player_id`.
- **`player_control_modes` & `player_control_registry`**: Governs actor attachment, Zeus observer camera, and authority validation across single-player and co-op sessions.

---

## 3. Runtime Isolation: `WorldRuntime`, `ContentDatabase` & `TurnScheduler`

- **`ContentDatabase` (`src/sim/world/content_database.h`)**: Holds immutable pointers (`Item_factory`, `recipe_dictionary`, `MonsterGenerator`) frozen via `freeze(generation)` after startup loading.
- **`WorldRuntime` (`src/sim/world/world_runtime.h`)**: Owns one world's mutable state (`TurnClock`, `SeededRandomSource`, `CalendarState`, `SimulationRegionRegistry`, `WorldMutationLog`, `CommandDispatcher`, `ChoiceSession`, and `WorldRuntimeServices`). Multiple `WorldRuntime` instances step concurrently with full isolation (`dual_world_runtime_isolation_test`).
- **`TurnScheduler` (`src/sim/world/turn_scheduler.h`)**: Executes five explicit phases per logical turn: `advance_clock`, `pre_turn_systems`, `actor_turns`, `world_systems`, and `post_turn_commit`.

---

## 4. Non-Blocking Decisions & Activities: `ChoiceSpec` & `activity_actor`

1. **Non-blocking choice exchange**: `src/protocol/command.h` defines `ChoiceSpec` (`confirm`, `select_one`, `select_many`, `target_coord`, `integer_input`, `text_input`) and `ChoiceAnswer`. L1 domain and activity code queries `ChoiceSession::query_active(rt, spec)` and yields `CommandResult::need_choice(spec)` when unanswered—eliminating blocking `uilist`/`popup` calls from simulation code.
2. **Multi-turn activities (`src/activities/`)**: `player_activity` and polymorphic `activity_actor` implementations coordinate crafting, vehicle repair, zone sorting, and sleeping with interrupt detection and pause/resume continuity (`p1_craft`, `p1_reload`, etc.).

---

## 5. Maps, Finite Water & 3D World (`src/domains/map/`, `src/domains/worldgen/`)

- **3D grid & sliding bubble**: Terrain and furniture live in `12 x 12 x 1` `submap` units; each active local bubble or multiplayer `resident_region` maintains an `11 x 11` `submap` sliding window (`map`), indexed globally by `overmap` (`180 x 180` OMTs) and `overmapbuffer`.
- **Finite water (`finite_water.{h,cpp}`)**: Models mass-conserving water volumes across z-levels, distinguishing `water_source_kind` (fresh/salt, finite/infinite) and balancing flow during `world_systems`.

---

## 6. Items, Recursive Pockets & Declarative Component Codecs

- **Recursive pocket trees (`src/item.h`, `src/domains/items/`)**: Every `item` owns `item_contents` and nested `item_pocket` compartments enforcing mass (g), volume (ml), length (mm), `watertight`, `rigid`, and draw move costs.
- **Versioned component codecs (`src/protocol/component_schema.h`, `src/sim/world/component_codec.h`, `src/domains/savegame/character_component_codec.h`)**: Unified schemas drive savegame serialization, multiplayer entity snapshots, blueprints, and Zeus inspection with `legacy_alias` fallback.

---

## 7. Lua Platform v1 Callback Inversion & Generation-Safe Handles

- **Callback inversion (`IScriptHookRegistry` / `IDomainScriptPort`)**: L1 contains zero `sol2` or `lua.h` includes; L2 `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}` implements and mounts Lua dispatch onto `WorldRuntime`.
- **Generation-checked `game_handle` (`src/scripting/lua_platform/lua_platform_handle.{h,cpp}`)**: Wraps `Character`, `npc`, `item`, `vehicle`, and `basecamp` identity alongside `runtime_generation`, `world_generation`, and entity-specific generation counters so stale references after unload, death, or in-place item transforms fail safely rather than crashing.
