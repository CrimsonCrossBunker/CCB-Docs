---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.overview
title: CCB Project Architecture and 4-Layer Boundary
language: en
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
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
- src/sim/world/world_runtime.h
- tools/agent/check_arch_boundaries.py
source_symbols:
- class WorldRuntime
- LAYER_RANKS
source_queries:
- 'kind: project_map'
source_fingerprint: 14fd68d0fcfeab830a4a28806e69d3e8ef69222ae5721e90713476f25572caf8
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e77c34517da8d5d199fd453f4f972d9005b52c7e16379f441ff1106435564646
prerequisites:
- home
depends_on:
- architecture.project-map
- architecture.design-principles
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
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
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.overview%29%3A+&body=Document+ID%3A+architecture.overview%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CCB Project Architecture and 4-Layer Boundary

Cataclysm: Cleanwater Bomb (CCB) follows a **4-layer unidirectional dependency architecture (L0–L3)** paired with the **Lua-first Platform v1** scripting model. The native C++ engine owns typed protocols, pure simulation world runtimes, gameplay domains, resource loading, and platform frontends. **EOC (`effect_on_condition`) has been completely removed from the engine**; all executable mod content and runtime hooks enter solely through `require("ccb")` on `Lua Platform v1`.

## 4-Layer Unidirectional Dependency Wall (L0 → L3)

Dependencies point strictly downward: **higher layers may include and invoke lower layers, while lower layers must never include upward layers or link UI/frontend libraries**.

```mermaid
flowchart TD
    L3["L3 Legacy Frontends: src/legacy_frontends/ (SDL3 / ImGui / Audio / Menus)"] --> L2
    L3 --> L1
    L2["L2 Scripting & Session: src/scripting/ (Lua Platform v1) + src/session/ (WorldSession / MP / Zeus)"] --> L1
    L1["L1 Pure Sim & Domains: src/sim/ + src/domains/ + src/activities/ (builds ccb_sim / ccb_headless)"] --> L0
    L0["L0 Core & Protocol: src/core/ + src/protocol/ (ChoiceSpec / WorldCommand / Strong IDs)"]
```

| Layer | Directories | Core Types & Responsibilities | Build & Isolation Boundary |
| --- | --- | --- | --- |
| **L0** | `src/core/`, `src/protocol/` | `ccb::core::status`, forward headers `*_fwd.h`, `ChoiceSpec`, `ChoiceAnswer`, `WorldCommand`, `CommandResult`, `control_command_envelope`, `component_schema`, `actor_handle` | C++17 interface/foundation targets (`ccb_core`, `ccb_protocol`) with zero simulation state or UI dependencies |
| **L1** | `src/sim/`, `src/domains/`, `src/activities/` | `WorldRuntime`, `ContentDatabase`, `CommandDispatcher`, `ChoiceSession`, `TurnScheduler`, `WorldMutationLog`, `IScriptHookRegistry`, `IDomainScriptPort`, `component_codec`, `sim_session`, `player_control_modes`, 19 `src/domains/*` domains, and activity actors | **Zero UI, zero `g->`, zero `avatar`, zero threading primitives**; compiles standalone into `ccb_sim` and `ccb_headless` |
| **L2** | `src/scripting/`, `src/session/` | `src/scripting/lua_platform/` (Sol2 bindings, `ordered_data_session`, `LuaScriptHookAdapter`, generation-checked `game_handle`), `src/session/` (`live_sim_session`, `live_dialogue_session`, `dev_bridge`, `input_replay`, `multiplayer/mp_world_session`) | Mounts callbacks onto L1 via `IScriptHookRegistry` / `IDomainScriptPort`; may link `libsol`, must not include L3 render/modal headers |
| **L3** | `src/legacy_frontends/` | SDL3 rendering & shaders, ImGui, audio, `ui_adaptor`, `input_manager`, menus, and prompts consuming `ChoiceSpec` | Quarantined in `legacy_frontends/`; terminal `CURSES` and `ImTui` frontends are frozen/retired |
| **Root** | `src/` | Entry and shared files only (`main.cpp`, `item.h`, `version.cpp`, `version.cmake`, `resource.rc`) | Root `src/` is frozen (`<= 5` files); new C++ units must be placed in modular layers |

## Four Core Extension Contract Cards

Every new engine capability or domain change is governed by four contracts (detailed in [Design Principles and Core Extension Contracts](design-principles.md)):

1. **4-Layer Boundary & `ccb_sim` Link Wall**: `tools/agent/check_arch_boundaries.py` enforces unidirectional includes and `<= 800` soft / `<= 1000` hard line budgets; `tools/agent/check_sim_link_wall.py` enforces `B0 = 0` unresolved frontend/SDL/ImGui/curses references from `ccb_sim`.
2. **Explicit `WorldRuntime&` vs Read-Only `ContentDatabase&`**: Mutable globals (`g->`, `get_map()`, `get_avatar()`, `overmap_buffer`) are eliminated from L1; per-world mutable runtime state lives in `WorldRuntime`, while immutable definitions live in frozen `ContentDatabase`.
3. **Isomorphic `Character` + `PlayerSessionState` & Non-Blocking `ChoiceSpec`**: `class avatar` is retired; player and NPCs share `Character`, player-only session state lives in `PlayerSessionState`, control binding lives in `player_control_registry` / `player_control_modes`, and simulation rules emit `ChoiceSpec` via `ChoiceSession::query_active` instead of calling modal UI (`U1=U2=U3=U5=0`).
4. **Versioned Declarative Component Codec & `IScriptHookRegistry` Callback Inversion**: Savegames, multiplayer replication, Zeus inspection, and blueprints share `component_schema<T>` / `component_codec`; L1 invokes scripting exclusively through `IScriptHookRegistry` and `IDomainScriptPort` so standalone builds and tests run without linking Lua.

## Data, Scripting, and Verification Boundaries

- **Lua Platform v1 is the sole executable content language**: Mods import `local ccb = require("ccb")`, register static definitions in `*.data.lua` via `ccb.content.*`, and run behavioral logic in isolated per-mod trusted `lua_State` instances (see [Lua Platform v1 Overview](../api/lua/v1/overview.md)).
- **JSON is reserved for engine configs and passive static compatibility**: Used only for UI/font/color/keybinding/geography configuration and legacy passive static data (see [JSON Contract Overview](../json/overview.md)).
- **3-Tier Verification & Architecture Gates**: Validate via Tier 1 `tests/standalone/` -> Tier 2 `ccb_headless` & Lua contract tests -> Tier 3 `cata_test` core integration (see [Testing Strategy](../validation/testing.md)).

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check --strict-target
```

CCB selectively ports compatible upstream features while keeping explicit ownership of intentional differences and requiring a named `Responsible human` on every PR.
