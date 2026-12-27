---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.native-binding-guide
title: C++ Engine Native Binding and Lua Export Guide
language: en
status: active
doc_type: how-to
audiences:
- experienced-contributor
- maintainer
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
- src/sim/scripting/script_hook_registry.h
- src/sim/scripting/domain_script_port.h
- src/scripting/lua_platform/lua_platform_handle.h
- src/scripting/lua_platform/lua_platform_values.h
- src/scripting/lua_platform/lua_platform_runtime_services.cpp
- src/scripting/lua_platform/lua_script_hook_adapter.h
- data/lua/types/ccb_platform_v1.d.lua
- tools/lua_api/README.md
- tools/lua_api/generate_platform_native_inventory.py
source_symbols:
- resolve_exact_character
- make_game_value_result
- install_runtime_api
- class IScriptHookRegistry
source_queries: []
source_fingerprint: 8b856757ead69a228f665a09c7133aca2fc6a2f5a51d0a11d20a7242a36da46e
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f520c038cf013e971096399c4d58025deab86e068df7fdd505c68be9f48f244c
prerequisites:
- architecture.overview
- cpp.lua-bridge
depends_on: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/native-binding-guide/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/native-binding-guide/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/native-binding-guide/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/native-binding-guide/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_platform_values.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_values.h
- path: src/scripting/lua_platform/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime_services.cpp
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/README.md
- path: tools/lua_api/generate_platform_native_inventory.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/generate_platform_native_inventory.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.native-binding-guide%29%3A+&body=Document+ID%3A+cpp.native-binding-guide%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native Binding and Lua Export Guide

## What it does (in 3 sentences)

Use this guide when you want to expose a new C++ function to **Lua Platform v1 (`require("ccb")`)** safely. The whole workflow is **4 fixed steps**: write the C++ binding, register it into the API table, add LuaLS type annotations, and regenerate manifests + run checks. Legacy `ccb_api_v5.d.lua`, `catalua_*`, and `game.*` are deleted — do not add new exports there.

## Common tasks and source entry points

Follow these **4 steps**, keeping each domain file focused (soft limit: 800 lines):

### Step 1: Write a generation-safe C++ binding (never return raw pointers)

Create or edit a domain file under `src/scripting/lua_platform/<domain>/`. Validate the handle with `resolve_exact_character`, then wrap the result in `CcbResult`:

```cpp
// src/scripting/lua_platform/<domain>/example_binding.cpp
sol::table get_example_moves(
    sol::this_state ts, const game_handle &target,
    const std::function<game_handle_runtime()> &cur_rt,
    const std::function<std::size_t()> &cur_gen )
{
    sol::state_view lua( ts );
    std::optional<game_handle_error> err;
    Character *actor = resolve_exact_character( target, cur_rt(), cur_gen(), err );
    if( actor == nullptr ) {
        return make_game_error_result( lua, *err );
    }
    return make_game_value_result( lua, sol::make_object( lua, actor->get_moves() ) );
}
```

- `resolve_exact_character`: checks runtime generation, world generation, and entity identity; populates `err` when stale.
- `make_game_error_result` / `make_game_value_result`: construct standard `{ ok = false, ... }` or `{ ok = true, value = ... }` result tables.

### Step 2: Register the function in the domain installer

Attach the binding to the appropriate `ccb.services` sub-table in `src/scripting/lua_platform/lua_platform_runtime_services.cpp` (`install_runtime_api`) or the matching domain installer:

```cpp
// Register inside install_runtime_api or a domain installer
characters_api.set_function(
    "example_moves",
    [current_runtime, current_world_gen]( sol::this_state ts, const game_handle &target ) {
        return get_example_moves( ts, target, current_runtime, current_world_gen );
    } );
```

- If simulation code (`src/sim/`, `src/domains/`) needs to call **into** Lua, never `#include` Lua headers in L1. Add a pure virtual method on `IScriptHookRegistry` / `IDomainScriptPort` under `src/sim/scripting/`, then implement it in `lua_script_hook_adapter.{h,cpp}`.
- Keep the `lua_platform_disabled.cpp` stub in sync when `CATA_ENABLE_LUA_PLATFORM` is off.

### Step 3: Add `ccb_platform_v1.d.lua` LuaLS annotations

Declare parameter and return types on the matching API class in `data/lua/types/ccb_platform_v1.d.lua`:

```lua
---@param character GameHandle Exact live Character handle.
---@return CcbResult result On success, `value` is the actor's current move budget.
function CcbCharactersApi.example_moves(character) end
```

- Use colon syntax (for example `GameHandle:locator()`) whenever the binding is a `sol2` method.

### Step 4: Regenerate manifests and run contract gates

From the CCB repo root, refresh the inventory, contract, and coverage files, then run all automated checks:

```sh
# 1. Regenerate native registration inventory
python3 tools/lua_api/generate_platform_native_inventory.py

# 2. Regenerate public contract & coverage reports
python3 tools/lua_api/generate_platform_contract.py
python3 tools/lua_api/generate_platform_coverage.py

# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## Core rules and pitfalls

- **Never expose raw pointers or internal containers**: always wrap `Character*`, `item*`, `vehicle*`, and `monster*` in `game_handle`, and copy structured tables via `src/scripting/lua_platform/lua_platform_values.h` (`script_value_map`, `read_optional_table`).
- **Respect read/write phase guards**: mutate world state through `WorldRuntime` / `WorldMutationLog` and follow `require_read` / `require_write`.
- **Keep manifests and declarations in lockstep**: skipping either `ccb_platform_v1.d.lua` or regeneration fails Step 4 immediately.

## Full engineering details (persistence / performance / verification)

- **Key files**:
  - `src/scripting/lua_platform/lua_platform_handle.h` (handle resolution & `CcbResult` builders)
  - `src/scripting/lua_platform/lua_platform_values.h` (bounded value marshaling)
  - `src/scripting/lua_platform/lua_platform_runtime_services.cpp` (`install_runtime_api`)
  - `tools/lua_api/README.md` and `tools/lua_api/generate_platform_native_inventory.py`
- **Performance**: avoid JSON round-trips on hot bindings; rely on direct `sol2` stack calls and bounded in-memory copies.
- **Follow-up tests**: after the contract gates pass, run affected `ccb_headless` smoke checks and Lua integration tests (e.g., `CATA_TEST_SUITE=lua`).
