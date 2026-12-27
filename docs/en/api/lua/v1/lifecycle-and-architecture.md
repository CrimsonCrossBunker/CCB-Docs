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
source_fingerprint: bd1cb40a52138f2aa766d146602ba8eb404cbb927a8a6473647ae01417043abd
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5cf67e51f8c9c220ee278f978dc6c2967113336921cf0d8a0c164c0011421ea3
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/loader/ordered_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/ordered_data.cpp
- path: src/scripting/lua_platform/loader/mod_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/mod_lifecycle.cpp
- path: src/scripting/lua_platform/runtime/transaction_apply_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/runtime/transaction_apply_core.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.lifecycle-and-architecture%29%3A+&body=Document+ID%3A+api.lua.platform-v1.lifecycle-and-architecture%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# How Mods Load, Why Handles Expire, and How Saves Work

When writing a CCB Mod, you only need to remember three things: **static data and logic scripts load in two steps**, **temporary handles never belong in a save file**, and **persistent data goes through `ccb.state` and `ccb.tasks`**. That prevents most beginner surprises.

---

## 1. Lua Code Loads in Two Steps

Think of loading a Mod as **“stocking the shelves first, then opening the shop”**:

1. **Step 1: Static config files (`*.data.lua`)**
   If `mod.lua` sets `ordered_data_files = true` and `data_path`, the engine runs `*.data.lua` in order to register static entries (`ccb.content.define_*`). When files are unchanged and stay purely static, CCB replays a binary cache for faster startup. Each `.data.lua` file gets its own local variable scope so files do not step on each other.
2. **Step 2: Main script (`main.lua`)**
   Once static data is stocked, CCB creates a **separate Lua 5.4 environment for each enabled Mod** and runs `main.lua`. Everything submitted with `ccb.content.add(...)` goes into a draft batch and is committed all at once after validation; if anything fails, the whole batch rolls back cleanly with an error instead of leaving half-broken data.

> **Security note**: Per-Mod Lua environments keep variables and module names separate, **not** sandboxed from the OS. CCB exposes the full Lua 5.4 standard library (`io`, `os`, `debug`, `load`, `package`, etc.) and treats enabled Mods as trusted code installed by the player.

### What a static data file looks like (`*.data.lua`)

Static data files call `ccb.content.define_*` directly—no `add(...)` call needed:

```lua
local ccb = require("ccb")

ccb.content.define_ascii_art {
    id = "example_cleanwater_cell",
    lines = {
        "<color_c_light_blue>[===]</color>",
    },
}
```

- **`ordered_data_files = true`**: Set in `mod.lua` so the engine scans `data_path` for `*.data.lua` in order.
- **`ccb.content.is_mod_active(mod_id)`**: Check inside `.data.lua` whether another Mod is enabled.
- **When hot reload works**: **Game → Reload Lua Mod scripts** reloads `main.lua` logic without restarting, **as long as static content did not change** and no Mod Lua code is currently executing. If you changed static definitions, restart or reload world data.

---

## 2. Why Shouldn't You Save a `GameHandle`?

A `GameHandle` from `ccb.services.handles.avatar()` (along with tokens like `MapTileToken`, `OvermapTileToken`, or `MissionToken`) is just a **temporary room keycard**—Lua never holds raw C++ pointers.

As soon as an object dies, gets consumed, leaves the loaded reality bubble, or the game reloads or hot-reloads scripts, old handles expire immediately (`handle:is_valid()` returns `false`). Always check before using one:

```lua
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

local snap = ccb.services.characters.snapshot(avatar)
if snap.ok and snap.value then
    ccb.services.message("Current character: " .. tostring(snap.value.name))
end
```

- **`avatar:is_valid()`**: Returns a boolean. If `false`, stop early instead of passing a dead handle into a service.
- **`snap.ok`**: Most service calls return a result table `{ ok, value, error = { code, message } }`. Check `snap.ok` before reading `snap.value`, and inspect `snap.error` when it fails. See [ccb.services Return Values & Pitfalls Guide](reference/services-contracts.md) for the three return patterns.

---

## 3. Saving Data Across Reloads (`ccb.state`)

Plain Lua globals are **never** saved. Use `ccb.state` to persist values across save/load:

```lua
-- Per-character counter (isolated per player in co-op)
local count = ccb.state.character.get("charm_uses", 0)
ccb.state.character.set("charm_uses", count + 1)

-- Assign nil to delete a saved key
ccb.state.character.set("old_flag", nil)
```

### Choosing a scope

| API | Scope | Typical use |
| --- | --- | --- |
| `ccb.state.character` | Current character (separate per player in co-op) | Personal progress, cooldown counts, player flags |
| `ccb.state.world` | Entire world save (isolated per Mod) | World event stages, global switches |

Both scopes provide `.get(key, fallback)`, `.set(key, value)`, and `.keys(after_key?, limit?)`.

### Allowed types and exact size limits

- **Allowed**: numbers, booleans, strings, `TripointCoord` (`tripoint_abs_ms`), explicit null sentinel `ccb.services.types.null`, and **dense arrays** (up to **`512`** nodes and **`8`** nesting levels).
- **Forbidden**: `GameHandle`, functions, and sparse tables (arrays with holes).
- **Exact size limits**:
  - Max **`1,024`** keys per scope; key length **`<= 256`** bytes;
  - Max **`64 KiB`** per string; max **`512 KiB`** per single value;
  - Max **`1 MiB`** per character state; max **`16 MiB`** per world state file.

---

## 4. Delayed and Repeating Tasks (`ccb.tasks`)

Schedule work for later with `ccb.tasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)` or `ccb.tasks.every(...)`.

- Saves store the **handler name, payload version, and permanent entity IDs**, not temporary handles.
- On reload, CCB resolves fresh `GameHandle` instances and passes them into `task.actor` and `task.participants`.
- If a required entity is in an unloaded map chunk, the task automatically retries after **`3,600`** turns without dropping data.
- When a Mod update changes payload fields, register `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)` to upgrade old saved tasks smoothly.

<details>
<summary>For engine contributors: caching, GC pause, and four-part handle validation</summary>

- **Stage 1 (`ordered_data.cpp`)**: `ordered_data_session` uses one shared `sol::state` with a separate `env` table per `.data.lua` file (`__index` pointing to globals). Pure static calls record into FlatBuffer cache via `native_flex_writer` / `static_fb_capture` (replayed while file size and mtime match); calling `require(...)` or dynamic paths marks the file tainted and falls back to normal Lua execution.
- **Stage 2 (`mod_lifecycle.cpp`, `transaction_apply_core.cpp`)**: Top-level `main.lua` runs with `lua_gc(..., LUA_GCSTOP)`. `apply_prepared_content` finalizes after cross-Mod inheritance; any failure rolls back in reverse registration order via `rollback_runtime_content`. `mod.lua` runs in a lightweight state that must return exactly one `ccb.ModDefinition`.
- **Hot-reload guard (`mod_lifecycle.cpp:590-630`)**: `reload_active_mods` checks `lua_getstack` for active Lua frames, guards re-entrancy with `script_reload_in_progress`, and requires `prepared_content_fingerprint() == active_fingerprint`.
- **Four-part handle validation (fail-closed)**: Every call verifies Owner Mod ID, `runtime_generation`, `world_generation`, and `identity_generation`.
- **Numeric precision**: Persistent numbers use IEEE-754 round-trip precision (limits in `script_persistent_state.h:88-92`, `rt_lifecycle_internal.h:32-33`, `lua_platform_values.cpp:432`, and `lua_platform_runtime_internal.h:96-99`).

</details>

---

## Related pages

- [Lua Platform v1: From Zero to Running](overview.md)
- [Hooks, Interception, State & Co-op Rules](cookbook/hooks-state-and-coop.md)
- [Runtime Callbacks & Hooks API Reference](reference/runtime-and-events.md)
- [Persistent State & Scheduled Tasks API Reference](reference/state-tasks-presentation.md)
