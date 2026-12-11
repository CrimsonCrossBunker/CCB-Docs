---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.design-principles
title: Design Principles and Core Extension Contracts
language: en
status: active
doc_type: explanation
audiences:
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
- src/protocol/command.h
- src/sim/world/world_runtime.h
- src/sim/world/content_database.h
- src/sim/world/choice_session.h
- src/sim/world/component_codec.h
- src/sim/scripting/script_hook_registry.h
- src/domains/character/player_session_state.h
- tools/agent/check_arch_boundaries.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_ui_blocking.py
source_symbols:
- class WorldRuntime
- struct ContentDatabase
- struct ChoiceSpec
- class ChoiceSession
- class IScriptHookRegistry
- struct PlayerSessionState
source_queries: []
source_fingerprint: 2c9297553bef9cbda952442522f3705ba2c35fe05647d9aaede854b90926248b
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 37baa930dad6b167d10cb185bf94bab61f555c7462e926ec9bbf36315c8a6566
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: design
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/design-principles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/design-principles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/protocol/command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/protocol/command.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/content_database.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/choice_session.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/component_codec.h
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/script_hook_registry.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.design-principles%29%3A+&body=Document+ID%3A+architecture.design-principles%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Design Principles and Core Extension Contracts

CCB's architecture prioritizes **testability, unidirectional dependency isolation, zero global mutable state, and strict frontend/simulation decoupling**. Every engine proposal or domain modification must satisfy the four **Core Extension Contract Cards** below before implementation begins.

---

## Core Extension Contract Cards

### Card 1: 4-Layer Unidirectional Boundary & `ccb_sim` Link Wall

- **Layer hierarchy**: `L0 (core/, protocol/)` -> `L1 (sim/, domains/, activities/)` -> `L2 (scripting/, session/)` -> `L3 (legacy_frontends/)`.
- **Hard bans**:
  - Lower layers (L0/L1/L2) must never `#include` upward-layer headers.
  - `src/core/`, `src/protocol/`, `src/sim/`, and `src/session/` must have zero inclusions of `LEGACY_FRONTEND_HEADERS` (`sdltiles.h`, `cata_tiles.h`, `cursesdef.h`, `cursesport.h`, `cata_imgui.h`, `imtui/imtui.h`, `ui_manager.h`, `uilist.h`, `popup.h`, `inventory_ui.h`, `crafting_gui.h`, `render3d.h`) or system graphics headers (`SDL3/`, `curses.h`, `imgui/`, etc.).
  - `src/sim/` must not use threading primitives (`std::thread`, `std::mutex`, etc.); world state is owned and stepped on the single simulation thread.
- **File & root budgets**: Root `src/` is frozen (`<= 5` files); modular source files target `<= 800` lines soft / `<= 1000` lines hard.
- **Automated gates**:
  - `python3 tools/agent/check_arch_boundaries.py --check --strict-target`
  - `python3 tools/agent/check_sim_link_wall.py` (verifies `B0 = 0` unresolved frontend/SDL/ImGui/curses references in `ccb_sim`)

### Card 2: Explicit `WorldRuntime&` vs Read-Only `ContentDatabase&`

- **Eliminate mutable globals**: L1 simulation and domain code must not touch `g->`, `get_map()`, `get_avatar()`, `get_player_character()`, `overmap_buffer`, or mutable static/thread-local caches (`G1=G2=G3=G4=0`).
- **Ownership split**:
  - **`ccb::sim::WorldRuntime`** (`src/sim/world/world_runtime.h`): Owns one world instance's mutable runtime state—`TurnClock`, `SeededRandomSource`, `CalendarState`, `DistractionSettings`, `TurnScheduler`, `SimulationRegionRegistry`, `WorldMutationLog`, `CommandDispatcher`, `ChoiceSession`, and explicit `WorldRuntimeServices`. Multiple isolated `WorldRuntime` instances can step concurrently (`world_runtime_isolation_test`).
  - **`ccb::sim::ContentDatabase`** (`src/sim/world/content_database.h`): Frozen via `freeze(generation)` after content loading, providing a shared read-only view of static prototypes (items, recipes, monster types) without per-world duplication.

### Card 3: Isomorphic `Character` + `PlayerSessionState` & Non-Blocking `ChoiceSpec`

- **Retire `class avatar`**: Player and NPC actors share the unified `Character` model (`src/domains/character/character.h`). Player-specific session state (diary, `map_memory`, points of interest, `movecounter`, `follower_ids`, `local_player_id`) is factored into `ccb::domains::character::PlayerSessionState` (`src/domains/character/player_session_state.h`).
- **Control & observer modes**: Actor attachment, Zeus observer mode, and authority validation (`player`, `zeus_gm`, `script_director`, `dev_mcp`) live in `player_control_registry` (`src/domains/character/player_control.h`) and pure L1 `player_control_modes` (`src/sim/control/player_control_modes.h`).
- **Non-blocking choice exchange (`U1=U2=U3=U5=0`)**:
  - Simulation rules and domain functions must never block by calling `uilist`, `popup`, `query_yn`, or `get_input_event()`.
  - When user input is required, construct a `ccb::protocol::ChoiceSpec` (`src/protocol/command.h`) and call `ChoiceSession::query_active(rt, spec)` or `consume_active(rt, spec)`.
  - If no `ChoiceAnswer` is present yet, the rule returns early without mutating state and `CommandDispatcher` emits `CommandResult::need_choice(spec)`. Frontends, replay scripts, or tests supply `ChoiceAnswer` and re-dispatch cleanly.
  - Gate: `python3 tools/agent/check_ui_blocking.py --check`.

### Card 4: Versioned Declarative Component Codec & `IScriptHookRegistry` Callback Inversion

- **Unified declarative serialization**: Savegames (`src/domains/savegame/character_component_codec.h`), blueprints, multiplayer snapshots, and Zeus property inspection share L0 `ccb::protocol::component_schema<Record>` and L1 `src/sim/world/component_codec.h` with explicit `schema_version_t`, `field_descriptor`, `legacy_alias`, and safe defaults.
- **Script callback inversion**:
  - L1 defines only abstract ports `ccb::sim::IScriptHookRegistry` (`src/sim/scripting/script_hook_registry.h`) and `ccb::sim::scripting::IDomainScriptPort` (`src/sim/scripting/domain_script_port.h`), plus the no-op `NullScriptHookRegistry`.
  - L2 `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}` implements `LuaScriptHookAdapter` and `LuaDomainScriptPortAdapter`, mounting them onto `WorldRuntime` via `mount_lua_script_hook_registry(&rt)`. This allows `ccb_sim` and `tests/standalone/` to compile and pass without linking Lua.

---

## Proposal Evaluation & Content Boundaries

1. **Define the observable problem first**: Specify affected user/contributor flows, success criteria, failure modes, and invariants.
2. **Lua Platform v1 first—no EOC revival**: Express all new gameplay behavior, item actions, missions, and event hooks via `require("ccb")` on `Lua Platform v1`. **EOC is permanently removed**; passive JSON remains solely for engine configs and static data compatibility.
3. **Split before growing**: Never expand oversized C++ files; extract focused domain helpers into `src/domains/<domain>/` before adding new branches.
4. **Selective upstream porting & `Responsible human`**: Explicitly document common ancestor behavior, upstream changes, and intentional CCB divergences. A named `Responsible human` owns review sign-off on every PR.
