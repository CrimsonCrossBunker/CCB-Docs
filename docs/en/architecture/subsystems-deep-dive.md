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
source_fingerprint: 553ec144e5c542f5db6dc171f20e775d50dfc2dd4afe1b28298ea5b176da34d8
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 372ff11cadaf39a06813d76a248c2b8d9e44a380a31ca134e57613aa33d97b3a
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/content_database.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/turn_scheduler.h
- path: src/sim/control/player_control_modes.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/control/player_control_modes.h
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/finite_water.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.subsystems-deep-dive%29%3A+&body=Document+ID%3A+architecture.subsystems-deep-dive%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# How Subsystems Work Together

Detailed internals for each domain live in the [subsystem manuals](../subsystems/character.md). Instead of repeating class diagrams here, this page walks through **three everyday gameplay actions** to show how CCB's subsystems hand work off to one another.

## Walkthrough 1: Filling a Canteen at a Puddle

One simple player action passes through **character, pockets, finite water, and the mutation log**:

```text
1. Character            issues a "fill container" command
2. item / item_pocket   checks watertight flag and remaining capacity (ml)
3. finite_water         identifies water source kind and deducts real volume
4. WorldMutationLog     records tile & item updates so the UI refreshes
```

- **Why this chain matters**: Keeping volume accounting inside `finite_water` prevents infinite free water, and keeping `watertight` on `item_pocket` ensures cloth bags leak naturally.
- **Read next**: [Items & Pockets](../subsystems/items.md), [Finite Water & Environment](../subsystems/water.md).

## Walkthrough 2: A Monster Strikes the Player and Triggers a Lua Hook

Combat finishes all math inside pure L1 rules first, then taps the abstract callback socket to notify Lua:

```cpp
// L1 rules: after hit & armor math finish, notify the abstract socket
void notify_melee_hit( WorldRuntime &rt, Creature &attacker,
                       Creature &target, item &weapon ) {
    rt.hooks().observe_melee_attack( attacker, target, weapon );
}
```

- **Collaboration chain**:
  1. `combat_system` / `melee_attack` rolls hit location, armor absorption, and residual damage.
  2. `Character` (`src/domains/character/character.h`) updates body-part HP while player-only extras stay cleanly inside `PlayerSessionState`.
  3. L1 fires `IScriptHookRegistry`; when L2's `LuaScriptHookAdapter` is mounted, mods subscribed to `on_creature_melee_attacked` receive safe `GameHandle` arguments.
- **Read next**: [Combat & Damage](../subsystems/combat.md), [Characters & Creatures](../subsystems/character.md).

## Walkthrough 3: A Mod Uses a Handle After a Vehicle Splits or an Item Transforms

If a vehicle breaks apart in a crash or an item transforms in place, dereferencing a raw pointer from Lua would crash the game. The L2 bridge checks generation counters on every access:

```cpp
// L2 bridge sketch: verify generation stamps before touching the object
if( handle.runtime_generation() != cur_runtime_gen
    || handle.world_generation() != cur_world_gen ) {
    return error_result( "stale handle" );
}
```

- **Three safety stamps**: `runtime_generation` (did the script runtime reload?), `world_generation` (did the world switch or reload?), and per-entity counters (such as `item_identity_generation_`, or `retire_vehicle_handle_identity` when a vehicle splits).
- **Result**: Old handles never crash the process; they cleanly return `ok = false`.
- **Read next**: [Vehicles & Parts](../subsystems/vehicles.md), [C++ Lua Bridge](../cpp/lua-bridge.md).

## 4. Jump to a Single Subsystem Manual

| Subsystem to explore | Go here |
| --- | --- |
| Body parts, `Character`, and `PlayerSessionState` | [Characters & Creatures Manual](../subsystems/character.md) |
| Prototypes vs instances and nested pockets | [Items & Pockets Manual](../subsystems/items.md) |
| Sliding map bubble, `overmap`, and `define_mapgen` | [Map & Mapgen Manual](../subsystems/map.md) |
| Coverage, armor layers, and combat hooks | [Combat & Damage Manual](../subsystems/combat.md) |
| Finite water, weather, and field diffusion | [Finite Water & Environment Manual](../subsystems/water.md) |
| Vehicle frames, powertrains, tires, and appliances | [Vehicles & Parts Manual](../subsystems/vehicles.md) |

<details>
<summary>Core cross-system headers (for C++ contributors)</summary>

- `src/sim/world/world_runtime.h`: per-world runtime owner.
- `src/sim/world/content_database.h`: frozen read-only definition store.
- `src/sim/world/turn_scheduler.h`: 5-phase turn scheduler.
- `src/sim/control/player_control_modes.h`: actor control & observer modes.
- `src/domains/character/character.h` & `player_session_state.h`: isomorphic actor & player session state.
- `src/domains/map/finite_water.h`: conserving water flow & source classification.
- `src/scripting/lua_platform/lua_platform_handle.h`: generation-checked handles & vehicle retirement.

</details>
