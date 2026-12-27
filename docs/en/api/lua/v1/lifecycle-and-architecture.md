---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.lifecycle-and-architecture
title: Load Order & Saves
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
translation_source_fingerprint: 23b75cd276f35fc9df097c50ac686aaea3c21758ccfe96852c42778bd6ea6b5b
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

# Load Order and Saves

Reliable CCB Mods rest on three engine invariants: **static data and main scripts load in distinct transactional phases**, **every entity handle and callback context is bound to checked lifetime generations**, and **only explicit pure values stored in `ccb.state` and `ccb.tasks` survive saving and reloading**.

This page walks through the complete runtime timeline—from `mod.lua` discovery, FlatBuffer static caching, atomic `main.lua` commits, and live script hot reload, all the way to handle expiration, savefile quotas, and task migrations.

> Back to [Mod API Home](index.md) · [Script Quickstart and Overview](overview.md) · [Quick Cheatsheet](cheatsheet.md) · [Return Values and Pitfalls](reference/services-contracts.md)

---

## Startup and Load Timeline

From selecting a world's Mod list to exiting a save, Lua Platform v1 advances through eight ordered stages with strict API boundaries at each transition:

| Step | Lifecycle Phase | File or Event | Allowed Operations and Engine Actions |
| --- | --- | --- | --- |
| 1 | Metadata discovery | `mod.lua` | Executes in a standalone lightweight VM requiring exactly one `ccb.ModDefinition` return value; resolves `id`, `dependencies`, `conflicts`, `data_path`, and world options. |
| 2 | Core bootstrap | Core `main.lua` | Registers static base-game definitions before a world is selected so main-menu and world-creation UIs have core catalogs. |
| 3 | Ordered static data | `*.data.lua` or static `entry` | When `ordered_data_files = true`, runs `ccb.content.define_*` interleaved with JSON in native Mod and companion order, replaying FlatBuffer binary caches when unchanged. |
| 4 | Candidate preparation | Per-Mod `main.lua` | Creates one isolated Lua 5.4 VM per enabled Mod (with incremental GC paused), staging `ccb.content` builders, `ccb.runtime` handlers, `ccb.dialogue` topics, and `ccb_hooks` specs. |
| 5 | Inheritance and commit | Native finalization | Resolves deferred cross-file/cross-Mod inheritance, validates references, and finalizes registries; rolls back every applied Mod in **reverse order** on any failure. |
| 6 | World mount and readiness | `hooks_frozen` → `character_ready` → `world_ready` | Increments `world_generation`, loads character and world state sidecars, freezes cross-Mod hooks, unlocks `ccb.services` / `ccb.state` / `ccb.tasks`, fires readiness events, and enables incremental GC. |
| 7 | Gameplay turn loop | `on_turn` and live hooks | Dispatches 62 synchronous `ccb.runtime.hook` points, `game:*` events, dialogue callbacks, and prompts; runs due `ccb.tasks` timers each turn and steps incremental GC. |
| 8 | Save and world teardown | `before_save` → disk → `after_save` / `shutdown` | Validates size caps in memory before writing save files; flushes bytecode and FlatBuffer caches on exit, tears down active runtimes, and invalidates all handles. |

---

## Ordered Static Data Phase

Setting `ordered_data_files = true` in `mod.lua` instructs the data loader to scan `*.data.lua` files under `data_path` (plus active companion interaction folders) right alongside JSON files at your Mod's exact load-order position.

### Inheritance and Binary Cache

The ordered data phase is purpose-built for **large declarative catalogs that participate in native inheritance**:

- **Interleaved native load order**: `*.data.lua` definitions enter the exact same typed C++ registries as passive JSON in directory order, so a Lua item or monster can inherit (`copy_from`) from earlier JSON or earlier Mods—and later files can inherit from it.
- **Per-file environment isolation**: One `ordered_data_session` shares a single Lua state across a Mod's `.data.lua` files for speed, but wraps every file in its own fresh environment table (`__index` pointing to globals) so top-level variables never leak across files.
- **Automatic FlatBuffer binary cache**: Whenever a `.data.lua` file calls only pure `ccb.content.define_*` writers and its file size and `mtime` match the cached pack, subsequent game startups skip running Lua altogether and replay the binary FlatBuffer records directly.
- **Operations that bypass binary replay**: Calling `require(...)` for any module other than `"ccb"`, calling `ccb.content.is_mod_active(id)`, using `dialogue_predicates` / `dialogue_actions` / `widget_conditions`, or invoking dynamic-record writers (`define_dialogue_topic`, `define_weakpoint_set`, `define_widget`, `define_mission`, `define_npc_class`, `set_martial_art_handler`) marks that file tainted so CCB safely falls back to normal Lua execution on each load.

### Ordered Phase Capabilities

Inside `*.data.lua`, call `ccb.content.define_*` directly—never wrap static calls in `ccb.content.add(...)`:

```lua
-- content/terrain_and_items.data.lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "cleanwater_test_strip",
    category = "tools",
    name = ccb.content.plural_text("water test strip", "water test strips"),
    description = ccb.content.text("Changes color within seconds when dipped in contaminated water."),
    symbol = "/",
    color = "white",
    mass = "5 g",
    volume = "5 ml",
}

if ccb.content.is_mod_active("aftershock_exoplanet") then
    ccb.content.define_ascii_art {
        id = "cleanwater_exo_badge",
        lines = { "<color_c_cyan>[EXO-PURE]</color>" },
    }
end
```

- **Available here**: 60+ `ccb.content.define_*` writers, `patch_overmap_terrain`, `text`, `plural_text`, `gendered_line`, `is_mod_active`, plus ordered-only helpers `ccb.content.dialogue_predicates`, `dialogue_actions`, and `widget_conditions` (documented in [Static Dialogue and Widgets](reference/declarative-dialogue.md)).
- **Unavailable here**: No world exists during static loading—do not access `ccb.services`, `ccb.state`, `ccb.tasks`, `ccb.presentation`, or `ccb.runtime` inside `.data.lua`.

---

## Main Script and Transactions

Once ordered static files finish, CCB enters Stage 2: it allocates one dedicated Lua 5.4 state per enabled Mod in dependency order and executes each Mod's `main.lua` (or custom `entry`).

### Isolated VMs and Commits

While top-level `main.lua` executes, CCB pauses incremental garbage collection (`LUA_GCSTOP`) so bulk fluent builder chains never stall or collect mid-chain references, running a clean collection cycle as soon as the entry chunk returns:

```lua
-- main.lua: top-level code only registers callbacks, hooks, and content builders
local ccb = require("ccb")
assert(ccb.platform_version == 1)

ccb.runtime.handler("on_strip_use", function(ctx)
    ctx:message("Strip reading clean: zero heavy-metal contamination.")
    return 1 -- consume 1 charge or item instance
end, 1)

local kit = ccb.content.Item {
    id = "cleanwater_field_kit",
    name = ccb.content.text("portable water test kit"),
    description = ccb.content.text("A pocket reagent dropper and color chart."),
    symbol = "+",
}
kit:mass_grams(180)
kit:volume_ml(200)
kit:on_use("on_strip_use", "Test water sample")
ccb.content.add(kit)
```

- **Per-Mod state isolation**: Mod A and Mod B never share `_G`, `package.loaded`, or raw Lua userdata. Cross-Mod calls go through `require("ccb_hooks")` or `ccb.runtime.call_number / call_character / call_creature`, which automatically marshal numbers or rebind `GameHandle` targets to the receiving Mod's runtime.
- **No world calls at top level**: Because no save world is mounted while `main.lua` executes, calling `ccb.services.handles.avatar()` or `ccb.state.world.get(...)` at top level fails closed. Always place live world operations inside registered handlers.

### Rollback vs Live Mutations

After every Mod's `main.lua` finishes staging its candidate state, CCB runs a single atomic commit pipeline:

1. Resolves deferred native inheritance across earlier JSON and Mods (`resolve_deferred`);
2. Validates and applies each Mod's staged `content_transaction` in load order (`apply_prepared_content`);
3. Verifies global post-finalization invariants (`validate_finalized_prepared_content`);
4. **All-or-nothing commit**: If Mod `k` references a missing item ID, an unregistered handler name, or an out-of-range value, CCB invokes `rollback_runtime_content` in **reverse order** (`k -> k - 1 -> ... -> 1`) so native registries never retain half-applied definitions.

> **Load-time transactions vs live world writes**: Reverse rollback covers **load-time content registration**. Once gameplay begins, calls to `ccb.services.*` mutate the world immediately—a script error later in the same callback will not undo earlier mutations unless an API explicitly promises atomic preflighting (such as `ccb.services.equipment.wield` or `ccb.services.trade.commit`).

---

## World Readiness and Reload

### World Startup Event Order

Whenever a new game starts or an existing save loads, CCB mounts the world in a deterministic sequence:

1. **Bump world generation and retire tokens**: Increments `world_generation` and resets all map-tile tokens, overmap-tile tokens, horde tokens, trade quote tokens, and prior dialogue sessions.
2. **Load persistent state and tasks**: Reads `<player_save_base>.lua_platform.json` and `<world_dir>/lua_platform_world.json`, restores `ccb.state` keys and pending `ccb.tasks` entries, and marks every active runtime `world_is_ready = true`.
3. **Freeze hooks and fire `hooks_frozen`**: Locks the `ccb_hooks` registry (forbidding further `define / override / wrap / on` calls and unlocking `call / query / emit`) and notifies `"hooks_frozen"` subscribers.
4. **Start event bridge and deliver `character_ready`**: Attaches the native game event bus and fires `"character_ready"` (with `payload.actors.character` and `payload.new_character`) for each initialized or loaded character.
5. **Fire `world_ready` and due tasks**: Dispatches `"world_ready"` (`payload.new_game`), runs any persistent tasks already due on the current turn, and switches every Mod VM to tuned incremental GC (`LUA_GCINC`).

### Hot Reload and Console

During iteration, **Debug Menu → Game → Reload Lua Mod scripts** hot-swaps `main.lua` callbacks across all active Mods without leaving your current session, subject to three strict safety gates:

- **No active Lua call stack or re-entrant reload**: If any Mod currently has an executing Lua stack frame (for instance, inside an open Lua prompt or hook callback) or another reload is already running, reload aborts immediately without touching active states.
- **Unchanged static content fingerprint**: CCB re-executes `main.lua` in candidate states and compares deterministic content fingerprints (including whether patch fields were omitted vs explicitly set, plus translation contexts). If any static definition changed, reload aborts with `requires_full_data_reload` and preserves the running session—restart or reload world data when static content changes.
- **What survives vs what resets**: `ccb.state.world`, `ccb.state.character`, and pending `ccb.tasks` remain intact; newly registered `ccb.runtime` handlers, hooks, and `ccb.dialogue` callbacks take effect immediately; and `runtime_generation` increments, invalidating any `GameHandle` cached in module variables prior to the reload.

For interactive inspection, **Debug Menu → Console → Lua** evaluates an entered chunk outside the ImGui draw frame inside any selected Mod's live state. Use `return` to inspect up to `16` values (`<= 1,024` bytes per string and up to `20` raw fields per table, without invoking `__tostring` or `__pairs`). Console mutations apply immediately and are not rolled back on error.

---

## When Handles Expire

Lua scripts never hold raw C++ pointers (`Creature*`, `item*`, `vehicle*`). Every [`GameHandle`](reference/entrypoint-and-core.md#gamehandle)—along with `MapTileToken`, `OvermapTileToken`, `MissionToken`, and `TradeQuoteToken`—is a **generation-bound keycard**.

### Four-Part Generation Checks

Every `ccb.services` operation validates handles fail-closed against four independent identities before touching native memory:

1. **Owner Mod ID**: A handle minted for Mod A is rejected if passed raw into Mod B's runtime (cross-Mod APIs like `ccb.runtime.call_character` and `ccb_hooks` rebind the entity cleanly to the target runtime).
2. **Runtime generation (`runtime_generation`)**: Increments on hot reload or candidate replacement, expiring handles cached in Lua tables before the reload.
3. **World generation (`world_generation`)**: Increments whenever a world loads, reloads, or exits to the main menu.
4. **Entity identity generation (`identity_generation`)**: Changes or retires the moment a creature dies, an item is consumed/merged/destroyed, or an entity leaves the loaded reality bubble. (For example, final `avatar_death` deliberately delivers copied `character_id` and `position` values rather than a dead handle.)

```lua
local ccb = require("ccb")

local function inspect_target(handle)
    -- 1) Fast boolean guard before calling domain services
    if not handle or not handle:is_valid() then
        return
    end
    -- 2) Detailed diagnostic envelope (codes such as stale / dead / unloaded)
    local st = handle:status()
    if not st.ok then
        ccb.services.diagnostic("Handle unusable [" .. st.error.code .. "]: " .. st.error.message)
        return
    end
    -- 3) Detached snapshot: snap.value is a plain copy, never a live C++ reference
    local snap = ccb.services.creatures.snapshot(handle)
    if snap.ok then
        ccb.services.message("Target: " .. snap.value.name)
    end
end
```

### Tile Tokens and Revisions

Map-square edits (`ccb.services.map`) combine generation-bound `MapTileToken` values with compare-and-swap `expected_revision` integers so stale snapshots never overwrite concurrent tile changes:

```lua
local ccb = require("ccb")

local function clear_tile_trap(abs_pos)
    local tok_res = ccb.services.map.tile(abs_pos) -- requires an abs_ms TripointCoord
    if not tok_res.ok then return end

    local snap = ccb.services.map.snapshot(tok_res.value)
    if not snap.ok or not snap.value.trap then return end

    -- Pass snap.value.revision; fails closed if the tile changed in the meantime
    ccb.services.map.edit(tok_res.value, snap.value.revision, { trap_clear = true })
end
```

---

## What Gets Saved

Persist Mod-owned structured state in `ccb.state` (or use `ccb.services.variables` when sharing string/numeric/tripoint variables with native dialogue predicates).

### World and Character Scopes

`ccb.state` provides two symmetric scopes supporting `.get(key, fallback?)`, `.set(key, value)`, and paginated key discovery `.keys(after_key?, limit?)`:

| Scope API | Save Location | Isolation and Co-op Behavior | Typical Use Cases |
| --- | --- | --- | --- |
| `ccb.state.world` | `<world_dir>/lua_platform_world.json` | Namespaced per `mod_id`; shared across the world save | Global story stages, world counters, server-wide flags |
| `ccb.state.character` | Character save + `.lua_platform.json` sidecar | Isolated per `Character` ID and per `mod_id`; independent per player in Co-op | Personal cooldowns, character quest progress, player markers |

- **Orphan Mod preservation**: If a save is loaded and re-saved while a Mod is temporarily absent, CCB retains that Mod's existing state records and `last_task_id` counter rather than wiping them.
- **Paginated key inspection**: `keys(after_key?, limit?)` runs after `world_ready`, returning copied keys in bytewise lexicographic order strictly after `after_key` (`limit` defaults to `20`, range `1..200`, providing `next_after` only when more pages remain).

### Allowed Types and Quotas

CCB enforces all size caps while staging JSON in memory—if a write or serialization exceeds a quota, it raises an error before touching the destination file on disk:

```lua
local ccb = require("ccb")

-- Integers and floats preserve distinct types (floats use IEEE-754 round-trip precision)
ccb.state.world.set("stage", 2)
ccb.state.world.set("purity_ratio", 0.9875)

-- Absolute map-square coordinates (tripoint_abs_ms) are pure values and save directly
local beacon_pos = ccb.services.coords.tripoint_abs_ms(120, -45, 0)
ccb.state.world.set("last_beacon_pos", beacon_pos)

-- Use ccb.services.types.null to keep an explicit empty key; assign nil to delete a key
ccb.state.character.set("optional_note", ccb.services.types.null)
ccb.state.character.set("obsolete_key", nil)
```

| Limit Dimension | Exact Rule and Hard Quota |
| --- | --- |
| Allowed scalars | `boolean`, 64-bit `integer`, finite `number` (`NaN` and `math.huge` rejected), `string`, explicit empty sentinel `ccb.services.types.null`, and `TripointCoord` (`tripoint_abs_ms`). |
| Allowed containers | `ccb.state` accepts **dense 1-based arrays** up to **`512`** total nodes and **`8`** nesting levels; `ccb.tasks` `payload` tables additionally permit nested string-keyed maps. |
| Key count and length | Maximum **`1,024`** keys per Mod per scope (`world` or each `character`); non-empty keys **`<= 256`** bytes. |
| Value and file sizes | Single string **`<= 64 KiB`** (`8,192` bytes in `after_character_turn` data); single value **`<= 512 KiB`**; per-character state codec **`<= 1 MiB`**; scope file **`<= 16 MiB`**. |

---

## What Never Belongs in Saves

Attempting to persist any of the items below will either silently vanish on reload or fail immediately with a validation error:

| Anti-Pattern | Why It Breaks or Fails | Save-Safe Replacement |
| --- | --- | --- |
| Storing state in Lua globals or module-level `local cache = {}` | VM memory is never serialized; wiped on quit, load, and script hot reload. | Store durable data in `ccb.state.world` or `ccb.state.character`; rebuild derived caches in `world_ready`. |
| Passing `GameHandle`, `MapTileToken`, or `MissionToken` to `ccb.state` or task `payload` | Handles bind to live session generations and expire on reload; rejected on `.set(...)`. | Pass live handles to `actor` / `participants` on `ccb.tasks.after`; store static `game_id.value` strings or `tripoint_abs_ms` positions. |
| Saving Lua functions, closures, coroutines, or `PlatformDialogueContext` | Code objects and callback-scoped contexts cannot serialize across runs. | Register callbacks with `ccb.runtime.handler("name", fn, ver)` and persist the handler name or state enum. |
| Sparse arrays with `nil` holes (`{ [1] = "a", [3] = "c" }`) or cyclic tables | Rejected by the dense-array validator. | Keep `1..N` contiguous indices; represent intentionally empty slots with `ccb.services.types.null` (compare with `== ccb.services.types.null`, since all Lua userdata are truthy). |
| Saving bubble-local coordinates (`bub_ms`) as raw `{ x, y, z }` numbers | Reality-bubble origins shift whenever the player crosses submap boundaries! | Convert with `ccb.services.world.to_absolute(pos)` and save the `tripoint_abs_ms` value. |

---

## Saved Timers and Migrations

`ccb.tasks` persists due turns, named handler IDs, versioned payloads, and permanent entity identities together so delayed and repeating logic works reliably across saves.

### Entity Rebinding and Retries

Pass an optional `actor` handle (`Character`, `Item`, `Monster`, or `Vehicle`) and up to **`4`** named `participants` (role keys matching ASCII `[A-Za-z_][A-Za-z0-9_]{0,31}`) when scheduling `ccb.tasks.after` or `ccb.tasks.every`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("escort_check", function(task)
    -- On dispatch (even after save/load), permanent UIDs resolve to fresh GameHandles
    local leader = task.actor
    local crate = task.participants.supply_box
    if leader and leader:is_valid() and crate and crate:is_valid() then
        ccb.services.message("Both escort leader and supply crate are loaded.")
    end
end, 1)

-- Schedule inside a runtime callback (up to 1,024 pending persistent tasks per Mod)
local function start_escort_timer(avatar_handle, crate_handle)
    return ccb.tasks.after(
        30, "escort_check", { stage = 1 }, 1, "character",
        avatar_handle, { supply_box = crate_handle }
    )
end
```

- **Automatic `3,600`-turn unloaded-chunk retry**: If a required item, monster, or vehicle actor/participant is outside the loaded reality bubble when the due turn arrives, CCB marks it `pending` and reschedules the task **`3,600` turns** later without dropping the task or advancing its recurring interval prematurely.
- **Same-pass cancellation**: Due tasks snapshot in `(due_turn, task_id)` order; an earlier callback in the same turn pass can still call `ccb.tasks.cancel(later_id)` to stop a later due task before its individual dispatch starts.

### Payload and Handler Migrations

When a Mod update changes a task's `payload` fields or removes an obsolete timer handler, register load-time migrations so existing player saves upgrade cleanly:

```lua
local ccb = require("ccb")

-- Bumped handler to payload_version = 2
ccb.runtime.handler("escort_check", function(task)
    ccb.services.diagnostic("Escort stage: " .. tostring(task.payload.stage_label))
end, 2)

-- Upgrade saved v1 payloads to v2 (supports multi-hop v1 -> v2 -> v3 chains)
ccb.runtime.migrate_task_payload("escort_check", 1, 2, function(old_payload, meta)
    return {
        stage_label = "phase_" .. tostring(old_payload.stage or 1),
    }
end)

-- Pass nil to silently retire a deleted legacy timer without player warning popups
ccb.runtime.migrate_task_handler("my_mod", "legacy_removed_timer", nil)
```

- **Fail-safe task retirement**: Tasks whose handler is missing without a retirement rule or whose payload migration throws an error are discarded individually, logged in detail to `debug.log`, and summarized in the message log rather than bricking the save. Use `require("std.task_migrations")` for bulk handler rewrites and retirements.

---

## Trust Model and Debugging

- **Per-Mod VMs are namespace isolation, not an OS sandbox**: CCB treats player-enabled Mods as **trusted executable code**. Each state opens the full Lua 5.4 standard library (`io`, `os`, `debug`, `load`, `package`) and permits native dynamic libraries; separate `sol::state` instances prevent global-variable and module collisions, not infinite loops, native crashes, or external filesystem side effects.
- **Bounded API checks remain active**: Even for trusted code, `ccb.services`, `ccb.state`, `ccb.tasks`, and `ccb.presentation` enforce strict pagination caps, coordinate-frame checks, four-part handle validation, and savefile size limits so bugs surface immediately at the call site.

---

## Related Pages

- [Script Quickstart and Overview](overview.md) · [Quick Cheatsheet](cheatsheet.md)
- [Return Values and Pitfalls](reference/services-contracts.md) · [State, Tasks, and Presentation Reference](reference/state-tasks-presentation.md)
- [Runtime and Event Payloads Reference](reference/runtime-and-events.md) · [Event Hooks, Saved State, and Co-op Rules](cookbook/hooks-state-and-coop.md)
