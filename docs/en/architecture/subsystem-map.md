---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.subsystem-map
title: Subsystem map
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- src/CMakeLists.txt
- src/core/arch_layer.h
- tools/agent/check_arch_boundaries.py
source_symbols:
- LAYER_RANKS
source_queries:
- 'kind: project_map'
source_fingerprint: 42e12beaa0a874b6fb0f646f19940bd19ea1a448d636279ad8dada9a2815b99c
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b1f7f17dc74a58e3a02530df7b083311096d42649b6a087f46b1a1dfd7be2d9e
prerequisites:
- architecture.overview
depends_on:
- architecture.project-map
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: architecture
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/subsystem-map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystem-map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/subsystem-map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/subsystem-map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: src/core/arch_layer.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/core/arch_layer.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystem-map%29%3A+&body=Document+ID%3A+architecture.subsystem-map%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Subsystem map

This page maps gameplay and engine subsystems to their post-refactor 4-layer paths, key symbols, and verification entry points. Always confirm exact definitions with `rg` before editing.

> **Important removals**: `src/avatar.*` (`class avatar`) and `effect_on_condition` (EOC) have been removed from the engine, and root `src/` is frozen to `<= 5` entry/shared files.

## Layered Subsystem Mapping

| Layer | Subsystem | Authoritative Paths | Key Symbols & Responsibilities | Primary Verification |
| --- | --- | --- | --- | --- |
| **L0** | Core Foundation | `src/core/` | `ccb::core::status`, forward headers `*_fwd.h`, `cata_allocator` | `arch_foundation_test` |
| **L0** | Wire Protocol & Commands | `src/protocol/` | `ChoiceSpec`, `ChoiceAnswer`, `WorldCommand`, `control_command_envelope`, `component_schema`, `actor_handle` | `protocol_contracts_test` |
| **L1** | World Runtime & Scheduling | `src/sim/world/`, `src/sim/control/`, `src/sim/session/` | `WorldRuntime`, `ContentDatabase`, `CommandDispatcher`, `ChoiceSession`, `TurnScheduler`, `WorldMutationLog`, `component_codec`, `sim_session`, `player_control_modes`, `zeus_executor` | `world_runtime_test`, `world_runtime_isolation_test`, `component_codec_test`, `sim_link_probe_test` |
| **L1** | Script Callback Inversion | `src/sim/scripting/` | `IScriptHookRegistry`, `NullScriptHookRegistry`, `IDomainScriptPort` | `domain_script_port_test` |
| **L1** | Character & Session State | `src/domains/character/` | `Character`, `PlayerSessionState`, `player_control_registry` (replaces retired `avatar`) | `character_modifier_test`, `player_control_modes_test` |
| **L1** | Items / Inventory / Pockets | `src/item.h`, `src/domains/items/`, `src/domains/character/character_inventory.cpp` | `item`, `item_contents`, `item_pocket`, `inventory` | `sim_items_test`, `item_test`, `item_pocket_test`, `inventory_transaction_test` |
| **L1** | Creatures / Monsters | `src/domains/creatures/` | `Creature`, `monster`, `MonsterGenerator`, `creature_tracker` | `sim_creatures_test`, `creature_test`, `monster_test` |
| **L1** | Combat & Damage | `src/domains/combat/` | `combat_system`, `damage_instance`, `melee_attack`, `ballistics`, `explosion` | `combat_pipeline_test`, `sim_combat_test`, `archery_damage_test` |
| **L1** | Map & Finite Water | `src/domains/map/` | `map`, `current_map`, `submap`, `field`, `finite_water` | `map_test`, `finite_water_test`, `current_map_test` |
| **L1** | Overmap & Mapgen | `src/domains/worldgen/`, `src/domains/systems/overmapbuffer.cpp` | `overmap`, `overmapbuffer`, `mapgen_function`, `mapgendata` | `overmap_test`, `mapgen_function_test` |
| **L1** | Vehicles | `src/domains/vehicles/` | `vehicle`, `vehicle_part`, `veh_type`, `vehicle_autodrive` | `vehicle_test` |
| **L1** | Crafting & Recipes | `src/domains/crafting/` | `craft_command`, `recipe_dictionary`, `temp_crafting_inventory` | `crafting_test` |
| **L1** | Mutations & Effects | `src/domains/character/` (`mutation*`, `effect*`) | `mutation_branch`, `effect_type`, `effect_source` | `mutation_test`, `effect_test`, `periodic_effect_engine_test` |
| **L1** | Dialogue / Missions / Camp | `src/domains/dialogue/`, `src/domains/missions/`, `src/domains/camp/`, `src/domains/npc/` | `dialogue`, `mission`, `basecamp`, `npc` (native + Lua dialogue; zero EOC) | `faction_camp_test`, `live_dialogue_session` |
| **L1** | Activities | `src/activities/` | `player_activity`, `activity_actor`, `p1_*`, `p2_*` | `activity_tracker_test` |
| **L1** | Savegame & Component Codec | `src/domains/savegame/` | `savegame`, `savegame_json`, `character_component_codec` | `component_codec_test`, `refactor_save_roundtrip_test` |
| **L1** | Mod Loading & Localization | `src/domains/systems/` (`mod_manager*`, `translations*`) | `mod_manager`, `set_language`, `translation` | `worldfactory_test`, `translations_test`, `translation_system_test` |
| **L2** | Lua Platform v1 Bridge | `src/scripting/lua_platform/`, `data/lua/`, `tools/lua_api/` | `ordered_data_session`, `LuaScriptHookAdapter`, `game_handle`, `require("ccb")` | `tools/lua_api` tests, `ccb_headless`, `CATA_TEST_SUITE=lua` |
| **L2** | Session, MP, Zeus & Replay | `src/session/` | `live_sim_session`, `live_zeus_adapter`, `live_dialogue_session`, `dev_bridge`, `input_replay`, `mp_world_session`, `headless_main.cpp` | `input_replay_protocol`, `refactor_mp_replay_test`, `ccb_headless` |
| **L3** | Legacy Frontends (SDL3 / UI / Input) | `src/legacy_frontends/`, `android/` | `ui_adaptor`, `ui_prompt_hook`, `input_manager`, `input_context`, `cata_tiles`, `render3d` (`CURSES`/`ImTui` frozen/retired) | `ui_prompt_hook_test`, `ui_profile_test`, Android `./gradlew test` |

## Cross-Subsystem Gates

Run static architecture checks after modifying includes or layer boundaries (never scan `obj-lua/`):

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_project_metadata.py
```

Continue to [Design Principles and Core Extension Contracts](design-principles.md) and [Core Engine Subsystems Deep Dive](subsystems-deep-dive.md).
