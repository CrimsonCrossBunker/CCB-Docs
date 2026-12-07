---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.lifecycle-and-architecture
title: 'Lua Platform v1: Two-Stage Lifecycle & Runtime Architecture'
language: en
status: active
doc_type: explanation
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- src/scripting/lua_platform/loader/ordered_data.cpp
- src/scripting/lua_platform/loader/mod_lifecycle.cpp
- src/scripting/lua_platform/runtime/transaction_apply_core.cpp
source_symbols:
- GameHandle
- CcbPlatformTasks
- CcbPlatformState
source_queries:
- ordered_data
- platform_version
source_fingerprint: 788096129c85bb8d44539cfa7b85d384a4db0a39204ac70f876b1a932e5b3e98
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 43eb15bc2b6021faa934c9fadb74c3fcc9ab4975cbaea73b108b97af608d6f04
prerequisites:
- api.lua.platform-v1.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/lifecycle-and-architecture/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/lifecycle-and-architecture/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/lifecycle-and-architecture/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/lifecycle-and-architecture/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/loader/ordered_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/loader/ordered_data.cpp
- path: src/scripting/lua_platform/loader/mod_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/loader/mod_lifecycle.cpp
- path: src/scripting/lua_platform/runtime/transaction_apply_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/runtime/transaction_apply_core.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.lifecycle-and-architecture%29%3A+&body=Document+ID%3A+api.lua.platform-v1.lifecycle-and-architecture%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Two-Stage Lifecycle & Architecture

Lua Platform v1 is CCB's sole content and runtime scripting engine. It integrates Lua cleanly across the engine's `L1/L2` boundary through a **two-stage loading model**, **per-Mod isolated `lua_State` runtimes**, and **generation-checked handles**.

---

## 1. Two-Stage Execution Model

CCB separates ordered static data definitions from per-Mod runtime staging and callbacks:

```text
[Stage 1: Ordered Static Data Loading]
  data/json/**/*.data.lua + companion directories with ordered_data_files = true
  └─ Shared ordered VM (ordered_data_session)
     ├─ Each .data.lua executes inside its own isolated env table
     ├─ Calls ccb.content.define_* -> native_flex_writer / static_fb_capture
     └─ Pure static records replay from FlatBuffer cache on unchanged mtime/size

[Stage 2: Transactional Content Staging & Per-Mod Runtime]
  Each enabled Mod's main.lua
  └─ Dedicated isolated sol::state (per-mod runtime)
     ├─ Full Lua 5.4 stdlib enabled (Trusted Code policy)
     ├─ Stages builders via ccb.content.* (Item/Recipe/Monster/...)
     ├─ Registers ccb.runtime.handler / on / hook & ccb.dialogue.*
     └─ Validates + finalizes -> atomic commit or reverse-order rollback
```

### Stage 1: `*.data.lua` Shared Ordered Static VM

When a Mod enables `ordered_data_files = true` alongside `data_path` in `mod.lua` (for example `data/mods/dda/mod.lua` with `data_path = "../../json"` and `ordered_data_files = true`), CCB executes `*.data.lua` files interleaved in native data-load order:

- **Shared VM, Per-File Environment**: `ordered_data_session` creates one shared `sol::state`, but binds each `.data.lua` chunk to a fresh environment table `env` (with `__index` pointing to globals) so top-level locals/globals do not leak across files.
- **Declarative `define_*` Surface**: Exposes `ccb.content.define_item`, `ccb.content.define_monster`, `ccb.content.define_construction`, `ccb.content.define_mapgen`, `ccb.content.define_dialogue_topic`, `ccb.content.define_ascii_art`, and `ccb.content.is_mod_active(mod_id)`.
- **FlatBuffer Replay Cache**: Pure static calls serialize through `native_flex_writer` and replay from the FlatBuffer cache on subsequent launches when file size and mtime match; calling `require(...)`, dynamic table factories, or non-cacheable registrations automatically taints capture for that file (`src/scripting/lua_platform/loader/ordered_data.cpp`).
- **Minimal `.data.lua` Example**:

```lua
local ccb = require("ccb")

ccb.content.define_ascii_art {
    id = "example_cleanwater_cell",
    lines = {
        "<color_c_light_blue>[===]</color>",
    },
}
```

### Stage 2: Per-Mod Isolated Runtime `lua_State` (`main.lua`)

During regular Mod loading, CCB first reads any optional `mod.lua` in a small standalone metadata state (requiring exactly one `ccb.ModDefinition` return value), resolves dependency order, and then creates **one isolated `sol::state` per enabled Mod** to run `main.lua`:

1. **Ownership & Namespace Isolation**: Each Mod keeps its own globals, `package.loaded`, and runtime owner ID (`owner_mod_id`). `package.loaded["ccb"]` is always bound to that state's dedicated `CcbPlatformV1` table.
2. **Trusted Code Standard Library Policy**: Player-enabled Mods are treated as trusted executable code. The full bundled Lua 5.4 stdlib (`io`, `os`, `debug`, `load`, `loadfile`, `dofile`, `package`, and host-supported native `package.loadlib`) is available with a Mod-local searcher prepended ahead of system searchers. Per-Mod states provide namespace/ownership isolation, **not a process sandbox or crash boundary**; CCB emits an execution-risk notice before discovering `mod.lua`.
3. **Transactional Staging, GC Pause & Atomic Commit**: Incremental GC is paused (`LUA_GCSTOP`) during top-level `main.lua` execution to avoid churn over fluent builder chains. `ccb.content.*` builders stage candidate mutations via `add` / `replace` / `upsert` / `extend_item_group`. `apply_prepared_content` resolves deferred inheritance, validates, and finalizes; any failure rolls back applied candidates in **reverse registration order** (`rollback_runtime_content`).
4. **Hot Reload Gate**: **Debug menu -> Game -> Reload Lua Mod scripts** swaps runtime callbacks in place **only when the static content fingerprint is unchanged** and no active Mod is currently inside a Lua call stack. Static content edits always require restarting or reloading the world.

---

## 2. Generation-Checked `GameHandle` & Tokens

Lua never holds raw C++ pointers. Entities and map/mission references are exposed as value-typed **`GameHandle`** and token types (`MapTileToken`, `OvermapTileToken`, `MissionToken`, `CampExpansionToken`, `MapgenUpdateToken`):

- **Four-Way Validation**: Every service call checks **owning Mod identity**, **runtime generation**, **world generation**, and the object's native **`identity_generation`**.
- **Fail-Closed Contract**: Once an entity dies, moves containers/transforms, unloads, or the world/runtime resets, existing handles immediately fail closed (`handle:is_valid()` returns `false`, `handle:status()` reports an error).
- **Structured `CcbResult` Envelope**: Domain operations return `{ ok = boolean, value = ..., error = { code = ..., message = ... } }`; always check `result.ok` instead of assuming success.

```lua
local ccb = require("ccb")

ccb.runtime.handler("inspect_avatar_status", function()
    local avatar = ccb.services.handles.avatar()
    if not avatar:is_valid() then
        return
    end
    local snap = ccb.services.characters.snapshot(avatar)
    if snap.ok and snap.value then
        ccb.services.message("Active character: " .. tostring(snap.value.name))
    end
end, 1)
```

---

## 3. `ccb.state` & `ccb.tasks` Persistence Lifecycle

Plain Lua globals are never saved across save/load cycles. Use Platform persistence services instead:

- **Scoped State (`ccb.state`)**:
  - `ccb.state.character.get(key, fallback)` / `.set(key, value)` / `.keys(after_key?, limit?)`: Scoped to the active callback's Character (isolated per player in co-op).
  - `ccb.state.world.get(key, fallback)` / `.set(key, value)` / `.keys(after_key?, limit?)`: Scoped to the world save under the owning Mod ID.
  - **Value Constraints**: Accepts scalars (`boolean`/`number`/`string`), explicit empty marker `ccb.services.types.null`, absolute map-square `TripointCoord` (`tripoint_abs_ms`), and **dense arrays** (max 512 nodes, depth 8). Live `GameHandle` values, functions, and sparse tables are rejected. State codec limit is `1 MiB` (scope file limit `16 MiB`) with IEEE-754 round-trip double precision.
- **Persistent Scheduled Tasks (`ccb.tasks`)**:
  - `ccb.tasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)` and `ccb.tasks.every(...)` store named `handler_id`, `payload_version`, bounded data, and stable native IDs (`actor_character_id`, `actor_item_uid`, `actor_monster_uid`, `actor_vehicle_uid`).
  - **Reload Resolution & Unloaded-Area Retry**: On reload, stable IDs resolve into fresh transient `GameHandle` instances (`task.actor`, `task.participants`). If a required entity is currently unloaded, the task automatically retries `3600` turns later without firing early or losing state.
  - **Payload Version Migration**: Register `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)` to upgrade saved task payloads cleanly across Mod updates.

---

## Related Pages

- [Lua Platform v1: Zero to Running](overview.md)
- [Event Hooks, Interception, State Persistence & Co-op Rules](cookbook/hooks-state-and-coop.md)
- [Runtime Handlers & Hooks API Reference](reference/runtime-and-events.md)
- [State, Tasks & Presentation API Reference](reference/state-tasks-presentation.md)
