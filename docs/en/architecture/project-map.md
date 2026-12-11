---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.project-map
title: Project map and authority boundaries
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
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- ai/generated-files.yml
- CMakePresets.json
source_symbols: []
source_queries:
- 'kind: project_map'
- 'kind: test_matrix'
source_fingerprint: f02de46d381a4e928c79605d5afa99933d4ab3c3bb3f5e99878ea0893dc1f0ec
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ed1c9a9a36bff476f984dd150ce33ed5b03103627634277ca7c2cfe632618c9e
prerequisites:
- home
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/project-map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/project-map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: ai/generated-files.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/generated-files.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.project-map%29%3A+&body=Document+ID%3A+architecture.project-map%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Project map and authority boundaries

This project map answers three practical questions: where a change belongs, which boundaries must not be crossed, and which verification tier applies. The minimal offline map lives in the root `AGENTS.md`, while machine-readable routing lives in `ai/project-map.yml` and `ai/test-matrix.yml`.

## Repository Layer Map

| Path | Layer / Responsibility | Rules & Next Steps |
| --- | --- | --- |
| `src/core/`, `src/protocol/` | **L0** Core status, forward declarations, and pure data contracts (`ChoiceSpec`, `WorldCommand`, `component_schema`, `actor_handle`) | Zero simulation object ownership and zero UI dependencies; soft limit `<= 800` lines per file |
| `src/sim/` | **L1** Pure simulation kernel (`WorldRuntime`, `ContentDatabase`, `CommandDispatcher`, `ChoiceSession`, `TurnScheduler`, `WorldMutationLog`, `IScriptHookRegistry`, `sim_session`) | Must never include `legacy_frontends/` or OS UI headers; compiles into `ccb_sim` and `tests/standalone/` |
| `src/domains/` | **L1** 19 decomposed gameplay domains (`character/`, `items/`, `creatures/`, `map/`, `worldgen/`, `vehicles/`, `crafting/`, `combat/`, `dialogue/`, `missions/`, `camp/`, `computer/`, `movement/`, `npc/`, `savegame/`, `game/`, `iuse/`, `iexamine/`, `systems/`) | Pass explicit `(WorldRuntime&, ...)` or host context; zero `g->`, `get_map()`, `avatar`, or blocking popups |
| `src/activities/` | **L1** `player_activity`, `activity_actor`, and sharded activity actors (`p1_*`, `p2_*`) | Route interactive decisions through `ChoiceSession`; never invoke `uilist`/`popup` |
| `src/scripting/lua_platform/` | **L2** `Lua Platform v1` (`sol2` bindings, `ordered_data_session`, `LuaScriptHookAdapter`, generation-checked `game_handle`) | Sole Lua runtime; sync `data/lua/types/ccb_platform_v1.d.lua` and `tools/lua_api` contracts on public changes |
| `src/session/` | **L2** Session adapters (`live_sim_session`, `live_dialogue_session`, `dev_bridge`, `input_replay`, `multiplayer/mp_world_session`, `headless_main.cpp`) | Bridges L1 `sim_session` with L3 frontends, multiplayer, Zeus, MCP, and replay |
| `src/legacy_frontends/` | **L3** Quarantined legacy UI & render shells (`sdl/`, `imgui/`, `audio/`, `menus/`, `input/`, `render3d/`) | Terminal `CURSES`/`ImTui` are frozen/retired; new frontends bind to `sim_session` and `protocol/` |
| `src/` root | Frozen entry layer (`main.cpp`, `item.h`, `version.cpp`, `version.cmake`, `resource.rc`) | Root `src/` is frozen (`<= 5` files); never dump new implementation files at root |
| `data/lua/`, `tools/lua_api/` | Platform v1 LuaLS declarations, generated contract inventories, and Mod SDK tools | Contract changes must pass `tools/lua_api` tests |
| `data/core/`, `data/json/`, `data/mods/` | Underlying engine configs (UI/fonts/colors/keybindings), passive static JSON, and bundled Lua mods | EOC is 100% removed; all new game behavior uses `require("ccb")` |
| `tests/standalone/`, `tests/` | Tier 1 standalone tests (`< 3s`) and Tier 3 Catch2 core integration tests | Run from narrowest to widest along the 3-tier pyramid |
| `tools/agent/`, `ai/` | Architecture boundary, link-wall, UI-blocking, function-metric gates, and machine metadata | Never bypass gates or hand-edit generated files listed in `ai/generated-files.yml` |
| `CMakeLists.txt`, `CMakePresets.json`, `android/` | Sole authoritative build configuration (`CMake + Ninja + CMakePresets.json` & Android Gradle) | Legacy `Makefile`/`.vcxproj` are retired; never scan or commit `obj-lua/` |

## Tracing a Behavior

1. Start from an observable symptom, domain name, `WorldCommand` struct, Lua symbol, or test case name.
2. Locate definitions and callers in `src/domains/<domain>/`, `src/sim/`, or `src/scripting/lua_platform/` using `rg`; never scan `obj-lua/`.
3. Check `ai/generated-files.yml` before touching generated inventories or headers.
4. Validate using the narrowest matching tier in the 3-tier testing pyramid and `tools/agent/` gates.

## Authority Boundaries

This project map is a navigation index, not a runtime specification:

- Runtime behavior is authoritative in `src/` (`src/sim/`, `src/domains/`, `src/activities/`) and `tests/`;
- Build behavior is authoritative in `CMakeLists.txt`, `src/CMakeLists.txt`, `CMakePresets.json`, and CI workflows;
- API contracts are authoritative in `data/lua/types/ccb_platform_v1.d.lua`, `data/lua/reference/ccb_platform_api_v1.json`, and `src/protocol/`.

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```
