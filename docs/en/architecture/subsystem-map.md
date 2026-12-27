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
source_fingerprint: d8e2981955a69e427296a1983f2f0987d53882fc0e972edd5ae10fd1a43a59f4
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4c57557e5fcf00cdcaf1b704bc4d665481454e6a34583941c99b876c887bba35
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: src/core/arch_layer.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/core/arch_layer.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystem-map%29%3A+&body=Document+ID%3A+architecture.subsystem-map%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Subsystem Map

If [Project Map](project-map.md) is the floor directory, this page is the room nameplate list. Subsystems are grouped by what players experience, with source paths, tests, and deep links.

> **Heads-up**: Legacy `src/avatar.*` (`class avatar`) and EOC (`effect_on_condition`) have been removed, and root `src/` is frozen against new gameplay modules.

## 1. Core Foundation & World Scheduling (L0 / L1)

| Subsystem | One-line role | Authoritative paths | Primary tests |
| --- | --- | --- | --- |
| Core foundation (L0) | Status codes, forward headers, and memory allocator | `src/core/` | `arch_foundation_test` |
| Protocol & commands (L0) | Commands, `ChoiceSpec`, component schemas, actor handles | `src/protocol/` | `protocol_contracts_test` |
| World runtime & scheduler (L1) | Owns world state, 5-phase turn loop, control modes | `src/sim/world/`, `src/sim/control/`, `src/sim/session/` | `world_runtime_test`, `world_runtime_isolation_test` |
| Script callback sockets (L1) | Decouples rules from Lua linkage | `src/sim/scripting/` | `domain_script_port_test` |

## 2. Characters, Creatures & Combat (L1)

| Subsystem | One-line role | Authoritative paths | Further reading |
| --- | --- | --- | --- |
| Character & session state | Shared actor class plus player-only map memory & followers | `src/domains/character/` | [Character Manual](../subsystems/character.md), [C++ Character](../cpp/character.md) |
| Mutations & effects | Mutation trees, buffs, and periodic effect ticks | `src/domains/character/` (`mutation*`, `effect*`) | `mutation_test`, `periodic_effect_engine_test` |
| Creatures & monsters | Base creature class, monster types, AI, special attacks | `src/domains/creatures/` | [C++ Creatures](../cpp/creatures.md), [C++ Monsters](../cpp/monsters.md) |
| Combat & damage | Melee rolls, blocks, ballistics, armor layers, explosions | `src/domains/combat/` | [Combat Manual](../subsystems/combat.md), `combat_pipeline_test` |

## 3. Items, Crafting & Activities (L1)

| Subsystem | One-line role | Authoritative paths | Further reading |
| --- | --- | --- | --- |
| Items, inventory & pockets | Prototypes vs instances, nested pockets, hotkey index | `src/item.h`, `src/domains/items/` | [Items Manual](../subsystems/items.md), [C++ Items](../cpp/items.md), [C++ Pockets](../cpp/pockets.md) |
| Crafting & recipes | Recipe registry, temp crafting inventories, craft commands | `src/domains/crafting/` | `crafting_test` |
| Multi-turn activities | Crafting, repairs, sorting, pet transfers, and sleep | `src/activities/` | `activity_tracker_test` |

## 4. Maps, Environment & Vehicles (L1)

| Subsystem | One-line role | Authoritative paths | Further reading |
| --- | --- | --- | --- |
| Local map & finite water | `11 x 11` sliding bubble, fields, conserving water flow | `src/domains/map/` | [Map Manual](../subsystems/map.md), [Water Manual](../subsystems/water.md), [C++ Map](../cpp/map.md) |
| Overmap & mapgen | Global `overmap` index and procedural room generation | `src/domains/worldgen/`, `src/domains/systems/overmapbuffer.cpp` | [C++ Overmap](../cpp/overmap.md), [C++ Mapgen](../cpp/mapgen.md) |
| Vehicles & appliances | Modular frames, powertrains, tires, and appliances | `src/domains/vehicles/` | [Vehicles Manual](../subsystems/vehicles.md), [C++ Vehicles](../cpp/vehicles.md) |

## 5. Story, Saves, Scripting & Frontend Shell (L1–L3)

| Subsystem | One-line role | Authoritative paths | Further reading |
| --- | --- | --- | --- |
| Dialogue, missions & camps | Native/Lua dialogue, faction missions, survivor camps | `src/domains/dialogue/`, `missions/`, `camp/`, `npc/` | `faction_camp_test`, `live_dialogue_session` |
| Savegames & codecs | Atomic writes and versioned schema codecs | `src/domains/savegame/` | `component_codec_test`, `refactor_save_roundtrip_test` |
| Mod loading & i18n | Topological mod discovery and translation catalogs | `src/domains/systems/` (`mod_manager*`, `translations*`) | [C++ Mod Loading](../cpp/mod-loading.md), `translations_test` |
| Lua Platform v1 bridge (L2) | Ordered data loader, hook adapter, generation-safe handles | `src/scripting/lua_platform/`, `data/lua/`, `tools/lua_api/` | [C++ Lua Bridge](../cpp/lua-bridge.md) |
| Session, MP & replay (L2) | Live sessions, debug bridge, multiplayer, headless runner | `src/session/` | `refactor_mp_replay_test`, `ccb_headless` |
| Visual, input & audio shell (L3) | SDL3 rendering, ImGui, keybindings, and sound | `src/legacy_frontends/`, `android/` | `ui_prompt_hook_test`, `ui_profile_test` |

## 6. Run Gates After Cross-Layer Changes

Run these three static checks whenever you touch includes or cross-layer calls (never scan `obj-lua/`):

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_project_metadata.py
```

To see how these subsystems cooperate during real gameplay actions, read [How Subsystems Work Together](subsystems-deep-dive.md).
