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
source_fingerprint: 12fdd02f2a392ec68a4306760ffb5426d19ffbe23ec24ad1fe893d31ae5e6b90
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2e5a5a5f046e4140bce7a272fb5ee0b94d3d700aa3a5a8e59151a50923934fbe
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_platform_values.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_values.h
- path: src/scripting/lua_platform/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_runtime_services.cpp
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/README.md
- path: tools/lua_api/generate_platform_native_inventory.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/generate_platform_native_inventory.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.native-binding-guide%29%3A+&body=Document+ID%3A+cpp.native-binding-guide%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# C++ Engine Native Binding and Lua Export Guide

This guide explains how CCB engine contributors safely expose new C++ native capabilities or callback hooks to **Lua Platform v1 (`require("ccb")`)** while respecting the 4-layer dependency wall and contract coverage gates.

> **Retirement note**: Legacy `ccb_api_v5.d.lua`, `catalua_*`, `require_capability`, and global `game.*` APIs are completely gone. All bindings live in L2 `src/scripting/lua_platform/` and `data/lua/types/ccb_platform_v1.d.lua`.

---

## 1. Four Binding Rules

1. **Preserve L1 -> L2 callback inversion**:
   - When L1 simulation (`src/sim/`, `src/domains/`) needs to call into Lua, add pure virtual methods and value structs only in L1 `src/sim/scripting/` (`IScriptHookRegistry` / `IDomainScriptPort`), and implement them in L2 `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}`. **L1 must never `#include` `sol` or `lua.hpp`**.
2. **Use generation-checked `game_handle` & `CcbResult` envelopes**:
   - Never expose raw C++ pointers (`Character*`, `item*`, `vehicle*`, `monster*`) to Lua.
   - Always resolve handles via `resolve_exact_character` / `resolve_exact_item_for_character` (checking `runtime_generation`, `world_generation`, and entity identity generations) and return values through `make_game_value_result` / `make_game_error_result`.
3. **Direct bounded memory copies—zero JSON serialization shims**:
   - Use `sol2` stack bindings and `src/scripting/lua_platform/lua_platform_values.h` (`script_value_map`, `read_optional_table`) to copy bounded snapshots; never expose mutable references to internal engine containers.
4. **100% parity between C++ registration, LuaLS declarations, and generated inventories**:
   - Every exported table, function, and `usertype` on `ccb` must have matching annotations in `data/lua/types/ccb_platform_v1.d.lua` and pass all `tools/lua_api` gates.

---

## 2. Step 1: Implement the Binding in `src/scripting/lua_platform/`

Place domain-scoped helpers inside `src/scripting/lua_platform/<domain>/` (respecting the `<= 800` line soft target) and register them onto `ccb.services` / `ccb.content` during `install_runtime_api`:

```cpp
// Example: register a generation-safe service helper under src/scripting/lua_platform/<domain>/
#include "scripting/lua_platform/lua_platform_handle.h"
#include "scripting/lua_platform/lua_platform_sol.h"

namespace cata::lua_platform
{

sol::table get_example_metric(
    sol::this_state ts,
    const game_handle &target_handle,
    const std::function<game_handle_runtime()> &current_runtime,
    const std::function<std::size_t()> &current_world_gen )
{
    sol::state_view lua( ts );
    std::optional<game_handle_error> err;
    Character *actor = resolve_exact_character(
        target_handle, current_runtime(), current_world_gen(), err );
    if( actor == nullptr ) {
        return make_game_error_result( lua, *err );
    }
    return make_game_value_result( lua, sol::make_object( lua, actor->get_moves() ) );
}

} // namespace cata::lua_platform
```

Key checks:
- Route world mutations through `WorldRuntime` / `WorldMutationLog` and enforce read/write phase callbacks (`require_read` / `require_write`).
- Keep `CATA_ENABLE_LUA_PLATFORM` conditional wiring and `lua_platform_disabled.cpp` intact in `src/CMakeLists.txt`.

---

## 3. Step 2: Annotate `ccb_platform_v1.d.lua`

Add LuaLS declarations inside `data/lua/types/ccb_platform_v1.d.lua` (never under `game.*`):

```lua
---@param character GameHandle Exact live Character handle.
---@return CcbResult result `value` is the actor's current move budget.
function CcbCharactersApi.example_metric(character) end
```

---

## 4. Step 3: Regenerate Inventories & Run Contract Gates

Run the Platform v1 generators and full contract test suite from the CCB source root:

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

After passing static contract gates, run affected Tier 2 (`ccb_headless`) and Tier 3 (`CATA_TEST_SUITE=lua`) tests before merging, then sync `CCB-Docs` in one command after source merge.
