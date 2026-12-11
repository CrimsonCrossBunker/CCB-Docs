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
source_fingerprint: 7d1ad0a86a1b59e1187f823d72e5d3e9ed167ace49459d806c471baf85996a9d
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b0d643abb6aa47548287b529c7f9495da2be54e8da03b0739fd441f23210648d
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/main.cpp
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: src/sim/world/turn_scheduler.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/turn_scheduler.h
- path: src/sim/world/command_dispatcher.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/command_dispatcher.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/choice_session.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_script_hook_adapter.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.core-engine-lifecycle%29%3A+&body=Document+ID%3A+architecture.core-engine-lifecycle%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Core Engine Lifecycle and Turn Loop

This document explains the post-refactor lifecycle of **Cataclysm: Cleanwater Bomb (CCB)** across its 4-layer architecture: from process bootstrap, static content loading, and Lua Platform v1 mounting to `WorldRuntime` execution via `CommandDispatcher`, non-blocking `ChoiceSession`, `TurnScheduler`, declarative serialization, and clean shutdown.

---

## 1. End-to-End 4-Layer Lifecycle

```mermaid
sequenceDiagram
    autonumber
    participant Entry as "Entry: main.cpp / headless_main.cpp"
    participant Data as "Static Data: DynamicDataLoader / ContentDatabase"
    participant Lua as "L2 Scripting: ordered_data_session / lua_platform"
    participant Sim as "L1 Runtime: WorldRuntime / TurnScheduler"
    participant Session as "L2 Session: live_sim_session / CommandDispatcher"
    participant View as "L3 Frontend or Headless: ui_adaptor / IViewportPresentationPort"

    Entry->>Entry: Initialize allocator (cata_allocator), logging, localization, CLI flags
    Entry->>Data: Load core configs & mod static definitions, then ContentDatabase::freeze()
    Entry->>Lua: Run *.data.lua (ordered_data_session) & isolated per-mod lua_State
    Entry->>Sim: Construct WorldRuntime(WorldRuntimeServices, seed) & player_control_modes
    Lua->>Sim: mount_lua_script_hook_registry(&rt) installs IScriptHookRegistry
    Sim->>Lua: Emit world_ready via IScriptHookRegistry

    loop Each Turn & Interactive Dispatch
        View->>Session: Submit WorldCommand / supply ChoiceAnswer
        Session->>Sim: CommandDispatcher::dispatch(runtime, log, cmd)
        alt Choice required
            Sim-->>Session: Return CommandResult::need_choice(ChoiceSpec)
            View-->>Session: Resolve ChoiceAnswer and re-dispatch
        else Ready to commit
            Sim->>Sim: TurnScheduler::execute_turn(wr, hooks) across 5 phases
            Sim->>Lua: Dispatch synchronous hooks & scheduled tasks via IScriptHookRegistry
            Sim-->>View: Emit WorldMutationLog / refresh presentation snapshots
        end
    end

    Entry->>Sim: Atomic save via component_codec / savegame & Lua state persistence
    Entry->>Lua: unmount_lua_script_hook_registry(&rt) & lua_platform::shutdown()
```

---

## 2. Phase 1: Dual-Entry Process Bootstrap

CCB separates graphical desktop execution from zero-UI simulation execution:

- **Desktop graphical entry (`src/main.cpp` -> `cataclysm-tiles`)**: Initializes `cata::init_allocator()`, crash/diagnostic handlers, gettext catalogs, `SDL3` graphics/audio backends (L3 `src/legacy_frontends/`), main menu, and `live_sim_session`.
- **Pure headless entry (`src/session/headless_main.cpp` -> `ccb_headless`)**: Links only L0/L1 (`ccb_sim`) plus L2 (`src/scripting/`, `src/session/`) with zero SDL3, ImGui, or curses dependencies. Runs `ccb::sim::execute_headless_simulation(...)` using `--seed`, `--turns`, `--datadir`, `--user-dir`, and `--verify-only` for deterministic replays and mod checks.

---

## 3. Phase 2: Read-Only `ContentDatabase` & Two-Stage Lua Loading

Static definitions and scripted mod content follow a deterministic staged pipeline:

1. **Mod dependency resolution (`src/domains/systems/mod_manager.cpp`)**: Discovers `ccb` (with legacy `dda` alias compatibility) and enabled mod topological order, presenting the trusted-code execution notice before loading `mod.lua`.
2. **Ordered data stage (`ordered_data_session`)**: `src/scripting/lua_platform/lua_platform_loader.cpp` executes `load_core_content()` and `*.data.lua` in a shared ordered Lua VM via `ccb.content.*`, merging with passive JSON definitions. Once finalized, `ContentDatabase::freeze(generation)` exposes an immutable shared view to all world instances.
3. **Isolated per-mod runtime**: Each enabled mod receives an isolated Lua 5.4 `lua_State` (`prepare_mods`) with package-local `require("ccb")` and atomic candidate commit/rollback. After commit, `mount_lua_script_hook_registry(&rt)` binds L2 `LuaScriptHookAdapter` and `LuaDomainScriptPortAdapter` onto `WorldRuntime`.
   - In standalone or Lua-disabled builds, L1 defaults to `NullScriptHookRegistry` and runs with zero Lua linkage.

---

## 4. Phase 3: `WorldRuntime`, Non-Blocking Commands & 5-Phase Turn Loop

### 4.1 Instance-Owned World State

Each active world is encapsulated in `ccb::sim::WorldRuntime` (`src/sim/world/world_runtime.h`), owning:
- `TurnClock`, `SeededRandomSource`, `CalendarState`, and `DistractionSettings` (eliminating process-wide mutable globals);
- `SimulationRegionRegistry` and active `map` / `overmapbuffer` state;
- `CommandDispatcher`, `ChoiceSession`, `WorldMutationLog`, and `TurnScheduler`;
- Control ownership binding isomorphic `Character` + `PlayerSessionState` through `player_control_registry` and `player_control_modes`.

### 4.2 Non-Blocking Command & `ChoiceSpec` Exchange

Simulation rules never block on modal UI popups:

1. Callers (local input, replay, multiplayer server, or Zeus/MCP) submit a typed `ccb::protocol::WorldCommand` to `CommandDispatcher::dispatch(runtime, log, cmd)`.
2. Domain logic checks `ChoiceSession::query_active(rt, spec)` or `consume_active(rt, spec)`. If no matching `ChoiceAnswer` is present, the rule aborts without mutating world state and `CommandDispatcher` returns `CommandResult::need_choice(spec)`.
3. L2/L3 adapters render `ChoiceSpec` (or pull from replay/automated answers) and re-dispatch with `ChoiceAnswer` until `CommandStatus::applied`.

### 4.3 `TurnScheduler` 5-Phase Execution

`ccb::sim::TurnScheduler::execute_turn(wr, hooks)` (`src/sim/world/turn_scheduler.h`) executes five bitmask-tracked phases per logical turn:

1. `TurnPhase::advance_clock`: Advances `TurnClock`, solar cycle, and seasonal calendar state;
2. `TurnPhase::pre_turn_systems`: Evaluates cache invalidations, activity interrupts, and pre-turn hooks;
3. `TurnPhase::actor_turns`: Steps isomorphic `Character`, `npc`, `monster`, and `player_activity` / `activity_actor` AP budgets;
4. `TurnPhase::world_systems`: Steps `field` diffusion, `finite_water` hydrodynamics, `weather`, item wakeups, and `vehicle` physics;
5. `TurnPhase::post_turn_commit`: Flushes `WorldMutationLog` events, runs `IScriptHookRegistry` turn hooks and due `ccb.tasks`, and notifies `IViewportPresentationPort` / `ui_adaptor`.

---

## 5. Phase 4: Declarative Persistence & Clean Shutdown

1. **Atomic savegames**: `src/domains/savegame/` serializes world state, submaps, `Character`, `PlayerSessionState`, and entities using versioned `component_schema<T>` (`character_component_codec`) and atomic writes—never persisting derived caches or raw pointers.
2. **Lua persistent state & tasks**: `ccb.state` and `ccb.tasks` persist per scope alongside `last_task_id` monotonicity counters.
3. **Teardown**: Unbinds `live_sim_session`, calls `unmount_lua_script_hook_registry(&rt)` and `cata::lua_platform::shutdown()`, then tears down `WorldRuntime` and frontend resources.
