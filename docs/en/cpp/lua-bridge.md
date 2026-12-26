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
source_fingerprint: a0d01438bd9421c37cc31054c4efcc50ffe5162bfffab98b175799c2d290c7c3
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8908ada6c29a624692e40e9cd8ef1547598b8c4f9a789c5cbc1f9189b97d92bd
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: src/lua/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/lua/CMakeLists.txt
- path: src/sol/config.hpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sol/config.hpp
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_platform_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_runtime.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/check_cmake_contract.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/check_cmake_contract.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.lua-bridge%29%3A+&body=Document+ID%3A+cpp.lua-bridge%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native Lua Bridge

**Lua Platform v1 (`require("ccb")`)** is CCB's sole supported scripting runtime, loader, state model, and mod boundary. Both EOC (`effect_on_condition`) and retired v5 surfaces have been removed. Native bridge code lives strictly in **L2 (`src/scripting/lua_platform/`)** and decouples from the L1 simulation kernel through **callback inversion ports (`IScriptHookRegistry` and `IDomainScriptPort`)**.

---

## 1. L1 -> L2 Callback Inversion Boundary

To allow L1 `ccb_sim` and Tier 1 `tests/standalone/` targets to compile and pass without linking Lua or `sol2`, core simulation never calls into `src/scripting/` directly:

- **L1 abstract ports (`src/sim/scripting/`)**:
  - `IScriptHookRegistry` and `NullScriptHookRegistry` (`script_hook_registry.{h,cpp}`): defines `has_hook`, `invoke_item_use`, `invoke_mapgen_hook`, `invoke_event_hook`, and `dispatch_script_event_hook`.
  - `IDomainScriptPort` (`domain_script_port.{h,cpp}`): exposes pure C++ value interfaces for item use, spells, dialogue predicates/actions/lines, and task callbacks.
- **L2 concrete adapters (`src/scripting/lua_platform/`)**:
  - `LuaScriptHookAdapter` and `LuaDomainScriptPortAdapter` (`lua_script_hook_adapter.{h,cpp}`, `lua_script_hook_adapter_ext.cpp`) implement the L1 ports.
  - Startup and `ccb_headless` initialization call `mount_lua_script_hook_registry(&rt)` to bind Lua dispatch onto `WorldRuntime`, and teardown calls `unmount_lua_script_hook_registry(&rt)` + `lua_platform::shutdown()`.
  - The static synchronous hook catalog is split into `src/scripting/lua_platform/rt_hooks/hook_specs.cpp` and adds the observe-only **`on_monster_upgraded`** hook (fired after each in-place `monster::try_upgrade()` type change with `monster`, `from_type`, `to_type`, `position`, and `reason`, while preserving native `services.variables`).

### Monster Husbandry Instance Extensions (APIs & Hooks)

- **L1 -> L2 husbandry hook adapter**:
  - Pure C++ L1 plan structs live in `src/sim/scripting/domain_script_husbandry_types.h` (`MonsterDropEntry`, `MonsterRefillUddersPlan`, `MonsterShearPlan`, `ButcheryHarvestPlan`, `MonsterBeforeReproducePlan`) with default no-op implementations on `IDomainScriptPortExt` in `src/sim/scripting/domain_script_port_husbandry.cpp`, keeping non-Lua core builds decoupled.
  - L2 dispatch and bindings live in `src/scripting/lua_platform/lua_script_hook_adapter_husbandry.cpp`, `src/scripting/lua_platform/rt_hooks/husbandry_handlers.cpp`, and `src/scripting/lua_platform/creatures/creatures_husbandry.cpp` (falling back to the base no-op methods inside each method body when `CATA_ENABLE_LUA_PLATFORM=OFF` so vtable linkage stays intact).
- **11 new `ccb.services.monsters.*` instance APIs**:
  - Ammo / milk reserve: `get_ammo(monster, item_id)`, `set_ammo(monster, item_id, amount)`, `get_all_ammo(monster)`
  - Pet conversion: `make_pet(monster, actor?)` (wraps `monster::make_pet()` / `make_pet(Character&)` with permanent `pet` effect, friendly state, and optional tracking plus `on_monster_tame`)
  - Reproduction control: `get_reproduction(monster)`, `set_baby_timer(monster, time?)`, `set_reproduces(monster, reproduces)`
  - Growth / upgrade control: `get_upgrade_state(monster)`, `set_upgrade_time(monster, day)`, `set_upgrade_in_days(monster, days)`, `try_upgrade(monster, pin_time?)`
- **7 new runtime hooks & `on_mon_death` payload additions**:
  - Observe hooks: `on_monster_milk` (`character`, `monster`, `item`, `amount`, `remaining`), `on_monster_reproduce` (`monster`, `offspring`, `eggs`, `position`, `due_time`), and `on_egg_hatch` (`egg`, `offspring`, `position`).
  - Intercept hooks: `on_monster_refill_udders` (`allow`, `amount`, `cooldown_turns`), `on_monster_shear` (`allow`, `drops`, `cooldown_turns`), `on_butchery_harvest` (live `corpse`, `monster_type`, `action`; overrides `allow`, `products`), and `on_monster_before_reproduce` (`allow`, `count`, `next_interval_turns`).
  - `on_mon_death` adds `corpse` (live handle to the generated corpse item) and `monster_vars` (snapshot copy of up to 256 native monster variables) so mods can copy lineage state from the dying monster onto the corpse.

---

## 2. Two-Stage Loading & Isolated VM Model

1. **Ordered static data stage (`ordered_data_session`)**:
   `src/scripting/lua_platform/lua_platform_loader.cpp` executes `load_core_content()` and mod `*.data.lua` files inside a shared ordered Lua 5.4 VM, registering immutable prototypes via `ccb.content.*` alongside bytecode (`flush_bytecode_cache`) and static FlexBuffer caches (`flush_static_fb_cache`).
2. **Per-mod isolated runtime `lua_State`**:
   `prepare_mods` / `commit_prepared_mods` creates one isolated `lua_State` per active mod, installs a package-local `package.loaded["ccb"]` table, and enables full Lua 5.4 stdlib and native module loading under the trusted-code policy (no capability sandbox and **no global `game` table**). Load failures trigger candidate rollback.
3. **Reloading & console boundaries**:
   `src/scripting/lua_platform/loader/mod_lifecycle.cpp` supports replacing script handlers in-place while rejecting reentrant reloads and requiring a restart if static definitions change.
   - **Console & runtime health**: `execute_console()` in `src/scripting/lua_platform/loader/mod_console.cpp` captures raw `print(...)` output (64 KiB cap, restored on scope exit; on script error `output` stays empty while `error` includes captured prints and traceback) and expands non-cyclic nested tables without invoking metamethods (depth <= 2, at most 20 raw fields per table). `lua_platform_loader.h` exposes read-only `collect_runtime_stats()` (memory, handlers, hooks, pending persistent tasks) and call-stack-guarded `run_lua_gc()`.
   - **Always-on Lua error log & non-blocking alerts**: `src/scripting/lua_platform/lua_error_reporter.{h,cpp}` routes loader, hook, dialogue, task, and `rt_hooks/` callback/contract errors through `call_protected_with_traceback` / `report_lua_error` into the always-on, thread-safe `debug_menu::lua_error_log` (owned by `debug_capture`) with dedup counts and full Lua tracebacks; `debug_capture::hook_trace_entry` records `error` and emits it in JSONL when non-empty. `LUA_ERROR_NOTIFY` (`popup` / `notice` / `silent`) controls in-game surfacing and never blocks headless, `test_mode`, capture-mode, or worker-thread execution.

---

## 3. Generation-Checked Handles (`game_handle`) & Bounded Values

- **Zero raw pointers (`src/scripting/lua_platform/lua_platform_handle.{h,cpp}`)**:
  Every dynamic entity (`Creature`, `Character`, `npc`, `monster`, `item`, `vehicle`, `basecamp`) crosses the Lua boundary wrapped in `game_handle`, validated against `runtime_generation`, `world_generation`, and entity-specific identity generations (`item_identity_generation_`, `npc_lifetime`, `vehicle_identity_generation_`, `camp_handle_identity_state`). Destruction, unloading, or in-place item transforms call `retire_*_handle_identity` immediately so stale handles fail cleanly.
- **Result envelopes & copies**: `make_game_value_result` and `make_game_error_result` construct `CcbResult` tables; `lua_platform_values.{h,cpp}` deep-copies structured values while enforcing cycle and size bounds.
- **Invalid item talker fallback**: In `platform_talker_to_lua()` (`src/scripting/lua_platform/rt_hooks/event_bridge.cpp`), when `talker.get_const_item()` returns a non-null `item_location *` whose `get_item()` is `nullptr` (for example, an item relocated or invalidated before the callback runs), the bridge returns Lua `nil` instead of dereferencing null or falling through to a bogus detached `topic` snapshot.
- **Non-generating overmap queries (`src/scripting/lua_platform/overmap/overmap_queries.cpp`)**: `overmap_matches_location_near()` and `overmap_is_camp()` inspect `overmapbuffer::ter_existing()` instead of `ter()`, ensuring Lua queries do not trigger cold synchronous overmap generation (ungenerated OMT tiles evaluate as non-matching).
- **Character script state serialization (`src/scripting/lua_platform/lua_platform_state.cpp`)**: `character_script_state::serialize()` serializes persistent mod state objects via `JsonOut::write_raw_value()` rather than accessing `JsonOut::get_stream()` directly.
- **LuaLS method signature alignment (`data/lua/types/ccb_platform_v1.d.lua`)**: `GameHandle:locator()`, `UnitValue:value(unit)`, `UnitValue:is_integral()`, and `TimeDuration:value(unit)` are declared and exported in `data/lua/reference/ccb_platform_api_v1.json` as method function signatures matching their native `sol2` bindings.
- **Canvas frame rate and per-frame input snapshots (`ccb.presentation.canvas` / `PlatformCanvasContext`)**: Adds `options.fps` (up to a 60 FPS frame loop) and per-frame input queries `key_down(key)`, `key_pressed(key)`, and `mouse()` (returning `PlatformCanvasMouseState`) for interactive native canvas scripts.

---

## 4. Unified Bundled Lua C ABI & CMake Contract

Desktop CMake, `ccb_headless`, and Android (`android/app/jni/CMakeLists.txt`) share the same bundled `src/lua/*.c` sources compiled strictly with the **Lua C ABI**:

- `src/lua/CMakeLists.txt` sets `PROPERTIES LANGUAGE C` on `LUA_SOURCES`, defines `LUA_BUILD_AS_DLL` / `LUA_USE_DLOPEN`, and exports symbols (`--export-dynamic`).
- `src/sol/config.hpp` defines `#define SOL_BUILD_CXX_MODE 1` and consumes Lua via `extern "C"`. **Never define `SOL_USE_CXX_LUA` or compile `src/lua/*.c` as `LANGUAGE CXX`**.
- `src/CMakeLists.txt` propagates `CATA_ENABLE_LUA_PLATFORM` and `libsol` uniformly via `configure_lua_platform(TARGET)`.

---

## 5. Developer Tooling & Contract Gates

- **Scaffolding & editor SDK**: `tools/create_lua_mod.py` and `tools/lua_api/mod_sdk.py` (`init` / `check` / `compare`).
- **Read-only save inspection**: `tools/lua_api/inspect_state.py <world>/lua_platform_world.json --mod <ID> [--task <N>]`.
- **Translation extraction**: `tools/lua_api/extract_translations.py` and `tools/lua_api/extract_translations_rules.py` (token-based POT extraction for `ccb.content.define_*` / `content.define_*` static definitions including `define_item` / `define_monster` regular plurals, `conditional_names`, `special_attacks`, and mapgen signs/computers; native Lua catalogs such as `dreams`, `statistics`, `native_effects` memorial logs, `addictions`, `mutation_categories`, `faction_missions`, and `end_screens`; `actions.set_translated_string`; filtered runtime helper calls; and `/logic/` UI specification tables, while excluding pure `<...>` tag strings and `text_without_extraction`).
- **Contract verification gate (`tools/lua_api/`)**: Audits `ccb_platform_v1.d.lua`, native registration inventory, public contract, coverage, and CMake ABI parity:

```sh
# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Continue to [C++ Engine Native Binding and Lua Export Guide](native-binding-guide.md) and [Lua Platform v1 Lifecycle & Architecture](../api/lua/v1/lifecycle-and-architecture.md).
