---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.core-engine-lifecycle
title: Core Engine Lifecycle and Turn Loop
language: en
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/main.cpp
- src/session/headless_main.cpp
- src/sim/world/world_runtime.h
- src/sim/world/turn_scheduler.h
- src/sim/world/command_dispatcher.h
- src/sim/world/choice_session.h
- src/scripting/lua_platform/lua_platform_loader.h
- src/scripting/lua_platform/lua_script_hook_adapter.h
source_symbols:
- class WorldRuntime
- class TurnScheduler
- class CommandDispatcher
- class ordered_data_session
- mount_lua_script_hook_registry
source_queries: []
source_fingerprint: 6c84727ab2aadd125ec2f1b3330259debe6937d97658f5b6fe5b7d7268e31ea4
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f1e1ffd1f134d1f838a44f655375d6e4f215a92df13d511272a8df9a8c4cf957
prerequisites:
- architecture.overview
depends_on:
- architecture.design-principles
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/core-engine-lifecycle/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/core-engine-lifecycle/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/core-engine-lifecycle/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/core-engine-lifecycle/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/main.cpp
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/turn_scheduler.h
- path: src/sim/world/command_dispatcher.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/command_dispatcher.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/choice_session.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_script_hook_adapter.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.core-engine-lifecycle%29%3A+&body=Document+ID%3A+architecture.core-engine-lifecycle%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Core Engine Lifecycle: From Boot to Save and Shutdown

This page walks through what CCB actually does in time order. Instead of memorizing C++ names up front, follow four plain stages: **bootstrap -> load static definitions -> step turns -> save and shut down.**

## 1. Main Flow at a Glance

```mermaid
sequenceDiagram
    participant Entry as "Entrypoint"
    participant Data as "Static Data & Lua"
    participant Sim as "WorldRuntime"
    participant View as "UI or Headless"

    Entry->>Data: 1. Load configs & mods, freeze read-only defs
    Data->>Sim: 2. Build world instance, mount Lua hooks
    Sim->>Data: Emit world_ready
    loop Every turn
        View->>Sim: 3. Submit command or ChoiceAnswer
        Sim-->>View: Return ChoiceSpec if needed, else step 5 phases
    end
    Entry->>Sim: 4. Atomic save, unmount Lua, and exit
```

## 2. Four Plain-English Stages

### Stage 1: Process Bootstrap (Two Entrypoints)
CCB builds two separate executables depending on whether you need a window:
- **Graphical game (`cataclysm-tiles`)**: Starts in `src/main.cpp`, prepares allocator, logging, localization, and SDL3 graphics/audio, then opens the main menu.
- **Headless runner (`ccb_headless`)**: Starts in `src/session/headless_main.cpp` with zero UI libraries. Use `--seed`, `--turns`, and `--verify-only` for deterministic checks and mod validation.

### Stage 2: Load Blueprints & Attach Scripts
Before a world starts running, content loads in a strict order:
1. **Sort dependencies**: `src/domains/systems/mod_manager.cpp` discovers the core pack and enabled mods in topological order.
2. **Collect static data**: `*.data.lua` runs inside `ordered_data_session` alongside passive JSON configs. After finalization, `ContentDatabase` freezes into a read-only shared view.
3. **Start isolated Lua VMs**: Each enabled mod gets its own Lua 5.4 state to run `main.lua` and mount `require("ccb")` callbacks onto `WorldRuntime`. Standalone tests without Lua fall back to `NullScriptHookRegistry`.

### Stage 3: Step Turns (Non-Blocking Loop)
During play, everything moves through typed commands and fixed turn phases:
- Inputs, multiplayer actions, and replay files submit a `WorldCommand` to `CommandDispatcher::dispatch`.
- When a rule needs player input, it never freezes on a popup; it yields `CommandResult::need_choice(spec)` through `ChoiceSession` and resumes once `ChoiceAnswer` arrives.
- `TurnScheduler::execute_turn` then advances **5 ordered phases** (clock -> pre-turn checks -> actors -> world physics -> commit & scheduled tasks).

### Stage 4: Atomic Save & Clean Shutdown
- `src/domains/savegame/` persists worlds, submaps, characters, and player session state via versioned `component_codec` schemas.
- `ccb.state` and `ccb.tasks` save per scope along with `last_task_id` to prevent duplicate execution.
- Shutdown unbinds the session, calls `unmount_lua_script_hook_registry`, shuts down Lua, and finally releases the world and frontend resources.

## 3. The Five Turn Phases

| Order | `TurnPhase` | What happens in this phase |
| --- | --- | --- |
| 1 | `advance_clock` | Advances world time, daylight cycle, and seasonal calendar |
| 2 | `pre_turn_systems` | Invalidates stale caches, checks activity interrupts, runs pre-turn hooks |
| 3 | `actor_turns` | Steps `Character`, NPC, monster, and multi-turn activity AP budgets |
| 4 | `world_systems` | Steps fire/smoke fields, finite water flow, weather, and vehicle physics |
| 5 | `post_turn_commit` | Flushes mutation log, fires Lua turn hooks & due `ccb.tasks`, notifies UI |

## 4. Key Classes and Source Locations

| Stage | Primary C++ Class / Function | Authoritative Files |
| --- | --- | --- |
| Desktop / Headless entry | `main` / `execute_headless_simulation` | `src/main.cpp`, `src/session/headless_main.cpp` |
| Read-only definitions | `ContentDatabase::freeze` | `src/sim/world/content_database.h` |
| Isolated world instance | `WorldRuntime` | `src/sim/world/world_runtime.h` |
| Commands & choice prompts | `CommandDispatcher`, `ChoiceSession` | `src/sim/world/command_dispatcher.h`, `src/sim/world/choice_session.h` |
| 5-phase turn loop | `TurnScheduler::execute_turn` | `src/sim/world/turn_scheduler.h` |
| Lua loading & hook mount | `ordered_data_session`, `mount_lua_script_hook_registry` | `src/scripting/lua_platform/lua_platform_loader.h`, `lua_script_hook_adapter.h` |

<details>
<summary>Why can multiple `WorldRuntime` instances run in one process?</summary>

`TurnClock`, `SeededRandomSource`, `CalendarState`, `SimulationRegionRegistry`, and `WorldMutationLog` are all owned per `WorldRuntime` instance instead of living in global statics. Tests can therefore step completely isolated worlds concurrently inside one process.

</details>
