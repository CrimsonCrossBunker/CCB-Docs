---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.lua-bridge
title: Native Lua Bridge
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/CMakeLists.txt
- src/lua/CMakeLists.txt
- src/sol/config.hpp
- src/sim/scripting/script_hook_registry.h
- src/sim/scripting/domain_script_port.h
- src/scripting/lua_platform/lua_platform_loader.h
- src/scripting/lua_platform/lua_platform_runtime.h
- src/scripting/lua_platform/lua_platform_handle.h
- src/scripting/lua_platform/lua_script_hook_adapter.h
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- tools/lua_api/check_cmake_contract.py
source_symbols:
- platform_version = 1
- class IScriptHookRegistry
- class LuaScriptHookAdapter
- configure_lua_platform
- validate_cmake_contract
source_queries:
- PROPERTIES LANGUAGE C
- '#define SOL_BUILD_CXX_MODE 1'
source_fingerprint: e88a62d2c048550b00730a4268177d039909b8d919783aaa7b32779cb9d59907
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cb4d8dca255650f87e27809643399b381196ab24de93824b4d0e912481df403e
prerequisites:
- cpp.mod-loading
depends_on:
- cpp.native-binding-guide
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/lua-bridge/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/lua-bridge/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: src/lua/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/lua/CMakeLists.txt
- path: src/sol/config.hpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sol/config.hpp
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_platform_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/check_cmake_contract.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/check_cmake_contract.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.lua-bridge%29%3A+&body=Document+ID%3A+cpp.lua-bridge%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native Lua Bridge

## What it does (in 3 sentences)

This layer is the adapter between CCB's C++ simulation core and **Lua Platform v1 (`require("ccb")`)**. It lets the simulation stay completely free of Lua headers while safely forwarding item uses, mapgen calls, and game events to Mod scripts when enabled. You do not need to edit this layer to write Lua Mods, but this is the main map for debugging script crashes, hot reload, or new native bindings.

> Legacy `game.*`, v5 script APIs, and EOC (`effect_on_condition`) are completely retired; `require("ccb")` is the sole supported runtime.

## Common tasks and source entry points

Follow these **5 steps** to trace any C++ <-> Lua interaction:

| Step | What you are tracing | First two files to open |
| --- | --- | --- |
| 1. Core callback interfaces | How pure C++ code asks for optional script hooks | `src/sim/scripting/script_hook_registry.h`, `src/sim/scripting/domain_script_port.h` |
| 2. Script-layer adapter mounting | How Lua plugs into and detaches from the runtime | `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}`, `lua_script_hook_adapter_ext.cpp` |
| 3. Two-stage loading & isolated VMs | Where static data vs. runtime scripts run and reload | `src/scripting/lua_platform/lua_platform_loader.{h,cpp}`, `loader/mod_lifecycle.cpp` |
| 4. Generation-safe handles & values | How Lua manipulates actors/items without raw pointers | `src/scripting/lua_platform/lua_platform_handle.{h,cpp}`, `lua_platform_values.{h,cpp}` |
| 5. Unified C ABI & CMake rules | How desktop, headless, and Android link Lua identically | `src/lua/CMakeLists.txt`, `src/sol/config.hpp`, `src/CMakeLists.txt` |

### 1) Core callback interfaces (zero Lua dependency)
- `IScriptHookRegistry` and `NullScriptHookRegistry` (`src/sim/scripting/script_hook_registry.h`): declare `has_hook`, `invoke_item_use`, `invoke_mapgen_hook`, `invoke_event_hook`, and `dispatch_script_event_hook`.
- `IDomainScriptPort` (`src/sim/scripting/domain_script_port.h`): exposes plain-C++ value interfaces for item use, spells, dialogue conditions/actions/text, and tasks so `ccb_sim` and standalone tests build without Lua.

### 2) Script-layer adapter mounting
- `LuaScriptHookAdapter` and `LuaDomainScriptPortAdapter` implement both interfaces in L2.
- `WorldRuntime` startup calls `mount_lua_script_hook_registry(&rt)`; shutdown calls `unmount_lua_script_hook_registry(&rt)` and `lua_platform::shutdown()`.
- Static synchronous hook specs live in `src/scripting/lua_platform/rt_hooks/hook_specs.cpp`, including the read-only `on_monster_upgraded` observer hook (fired after `monster::try_upgrade()` with `monster`, `from_type`, `to_type`, `position`, and `reason`, preserving native variables).

### 3) Two-stage loading and isolated VMs
- **Stage 1 (static data)**: `load_core_content()` and `ordered_data_session` run `*.data.lua` inside a shared ordered Lua 5.4 VM, writing immutable definitions into native registries with optional bytecode (`flush_bytecode_cache`) and static FlexBuffer (`flush_static_fb_cache`) caches.
- **Stage 2 (runtime scripts)**: `prepare_mods` / `commit_prepared_mods` create a fresh `lua_State` per enabled Mod, inject `package.loaded["ccb"]` (no global `game` table), and roll back the entire candidate batch on any error.
- **Hot reload & console**: `loader/mod_lifecycle.cpp` (`reload_active_mods()`) allows swapping runtime registrations only when the static content fingerprint is unchanged and no Lua call stack is active. `loader/mod_console.cpp` (`execute_console()`) captures up to `64 KiB` of `print(...)` output and safely expands non-cyclic tables (depth ≤ 2, ≤ 20 raw fields per table) without invoking metamethods.
- **Health stats & error logging**: `collect_runtime_stats()` reports Lua memory, handler/hook counts, and pending persistent tasks; `run_lua_gc()` runs GC safely outside active call stacks; `lua_error_reporter.{h,cpp}` feeds the thread-safe `debug_menu::lua_error_log` with deduplication counts and full tracebacks.

### 4) Generation-safe handles and bounded values
- Dynamic objects (creatures, characters, NPCs, monsters, items, vehicles, camps) are always wrapped in `game_handle` — raw C++ pointers are never exposed. Every lookup checks runtime generation, world generation, and per-entity identity generation (`item_identity_generation_`, `vehicle_identity_generation_`, `npc_lifetime`). Destruction or in-place transforms call `retire_*_handle_identity` immediately.
- Return values use `make_game_value_result` / `make_game_error_result` (`CcbResult`). Structured tables are copied via `lua_platform_values.{h,cpp}` with cycle and size checks.
- Verified recent fixes and alignments:
  - **Stale item talkers**: `rt_hooks/event_bridge.cpp` (`platform_talker_to_lua()`) returns `nil` when `talker.get_const_item()` is non-null but `location->get_item() == nullptr`.
  - **No cold overmap generation on queries**: `overmap/overmap_queries.cpp` (`overmap_matches_location_near()` / `overmap_is_camp()`) uses `overmapbuffer::ter_existing()` instead of `ter()`.
  - **Character script state output**: `lua_platform_state.cpp` writes encoded Mod state with `JsonOut::write_raw_value()`.
  - **Canvas frame rate & input**: `ccb.presentation.canvas` supports `options.fps` (integer `15..120`, default `60`) plus `key_down(key)`, `key_pressed(key)`, and `mouse()`.
  - **LuaLS method parity**: `GameHandle:locator()`, `UnitValue:value(unit)`, `UnitValue:is_integral()`, and `TimeDuration:value(unit)` use colon method signatures matching `sol2`.

### 5) Unified C ABI and CMake contract
- Desktop, headless, and Android (`android/app/jni/CMakeLists.txt`) compile `src/lua/*.c` with a strict Lua C ABI:
  - `src/lua/CMakeLists.txt` sets `PROPERTIES LANGUAGE C` on `LUA_SOURCES` and configures `LUA_BUILD_AS_DLL` / `LUA_USE_DLOPEN`.
  - `src/sol/config.hpp` defines `#define SOL_BUILD_CXX_MODE 1` to link `liblua` via `extern "C"`.
  - `src/CMakeLists.txt` propagates `CATA_ENABLE_LUA_PLATFORM` and `libsol` through `configure_lua_platform(TARGET)`.

## Core rules and pitfalls

- **Never compile `src/lua/*.c` as `LANGUAGE CXX` or define `SOL_USE_CXX_LUA`**: that breaks cross-platform ABI and exception consistency and fails `check_cmake_contract.py`.
- **Never block the simulation thread on error prompts**: `LUA_ERROR_NOTIFY` accepts `popup` / `notice` / `silent`, and never opens blocking dialogs in headless mode, `test_mode`, capture mode, or worker threads.
- **Hot reload does not reload static definitions**: changing `*.data.lua` causes `reload_active_mods()` to return `requires_full_data_reload`, requiring a full reload or restart.

## Full engineering details (persistence / performance / verification)

- **Tooling**:
  - Scaffolding & editor SDK: `tools/create_lua_mod.py` and `tools/lua_api/mod_sdk.py` (`init` / `check` / `compare`).
  - Read-only state inspector: `tools/lua_api/inspect_state.py <world>/lua_platform_world.json --mod <ID> [--task <N>]`.
  - Translation extraction: `tools/lua_api/extract_translations.py` and `extract_translations_rules.py` (lexical scanning only — never executes Lua — skipping `text_without_extraction` and bare `<...>` tag strings).
- **Verification**: run these contract checks whenever bridge code, LuaLS declarations, or CMake files change:

```sh
# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Next: read the [Native Binding and Lua Export Guide](native-binding-guide.md) and [Lua Platform v1 Lifecycle and Architecture](../api/lua/v1/lifecycle-and-architecture.md).
