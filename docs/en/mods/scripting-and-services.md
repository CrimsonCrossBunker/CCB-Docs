---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.scripting-and-services
title: Gameplay Logic with require("ccb")
language: en
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
- data/mods/Lua_First_Example/runtime/behaviour.lua
source_symbols:
- CcbResult
- GameHandle
- CcbPlatformServices
- CcbPlatformStateScope
- CcbPlatformTasks
- CcbPlatformPresentation
- CcbPlatformInteractionApi
source_queries: []
source_fingerprint: 017138b192ff1d1788061d87fd7da1cd0547da5d9af3a62a7120d8984c175970
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 01e0c5b1a4cde7302dbf9edeade005012abed8893746785009caa04f0427da6d
prerequisites:
- mods.content-data-lua
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/scripting-and-services/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/scripting-and-services/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/behaviour.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/behaviour.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.scripting-and-services%29%3A+&body=Document+ID%3A+mods.scripting-and-services%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Gameplay Logic with `require("ccb")`

Once static definitions are staged, your Mod's gameplay loop runs inside runtime callbacks. This chapter introduces the five core Platform v1 runtime building blocks: strong handles, `CcbResult`, domain services, persistent state/tasks, and non-blocking player interactions.

Paired dictionary: [Services Dictionary](../api/lua/v1/reference/services.md) · [State / Tasks / Presentation](../api/lua/v1/reference/state-tasks-presentation.md) · [Service Contracts](../api/lua/v1/reference/services-contracts.md).

## 1. Strong Handles (`GameHandle`)

Characters, items, monsters, vehicles, and camps are represented by generation-checked `GameHandle` objects bound to the owning Mod, runtime generation, and world generation:

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local status = avatar:status()
    if status.ok then
        -- Handle is live and safe to pass to domain services
    end
end
```

Rules of thumb:

- **Never cache live handles in globals or saves**: entity death, unloading, world reload, or script reload invalidates old handles (`is_valid()` returns `false`).
- **Store stable identities**: persist `character_id`, `item_uid`, or `tripoint_abs_ms`, or pass `actor` / `participants` to `ccb.tasks.after` so the engine resolves fresh handles on dispatch.
- **Read coordinates via snapshots**: `ccb.services.creatures.snapshot(avatar)` returns `.value.position` as a `TripointCoord`.

## 2. `CcbResult` Error Handling

Domain calls that may fail due to stale handles, bounds checks, or missing resources return a `CcbResult` envelope:

```lua
-- { ok = true, value = ... } or { ok = false, error = { code = "...", message = "..." } }
```

Keep a tiny `unwrap` helper to distinguish expected gameplay rejections from unexpected bugs:

```lua
local ccb = require("ccb")

local function unwrap(result, label)
    if not result.ok then
        local code = result.error and result.error.code or "unknown"
        local msg = result.error and result.error.message or ""
        error(string.format("%s failed [%s]: %s", label, tostring(code), msg))
    end
    return result.value
end

-- Expected gameplay rejection: inspect .ok and inform the player
local consumed = ccb.services.inventory.consume(
    actor,
    ccb.services.types.id("item", "lua_first_cleanwater_cell"),
    1
)
if not consumed.ok then
    ccb.services.message("Missing purification capacitor cell.")
    return 0
end

-- Operation whose preconditions already hold: fail loudly on error
unwrap(
    ccb.services.effects.add(
        actor,
        ccb.services.types.id("effect", "lua_first_nano_recovery"),
        ccb.services.time.duration(31, "turn")
    ),
    "effects.add"
)
```

## 3. Core `ccb.services.*` Tour

Services are grouped by native domain (complete list in the [Services Dictionary](../api/lua/v1/reference/services.md)):

| Namespace | Common tasks |
| --- | --- |
| `handles` | Active avatar handle via `handles.avatar()` |
| `types` | Typed IDs (`types.id(kind, value)`) and explicit empty value `types.null` |
| `time` / `coords` | `time.snapshot()`, `time.duration(n, "turn")`, `coords.tripoint_abs_ms(x, y, z)` |
| `creatures` / `characters` | Health, healing, damage, `snapshot(handle)` for position and state |
| `inventory` / `equipment` / `items` | Consume, give, equip, and inspect items |
| `effects` / `needs` / `mutations` / `bionics` | Status effects, stamina/needs, mutations, bionics |
| `monsters` / `npcs` / `spawns` | Spawning, NPC orders, faction interactions |
| `map` / `overmap` / `world` / `weather` | Tile edits, overmap queries, locations, weather |
| `messages` / `message` | `ccb.services.message(text)` or `ccb.services.messages.add(text, severity)` |
| `random` / `trade` / `translate` | Deterministic RNG, barter/payments, runtime i18n |

## 4. Persistent State (`ccb.state`)

Each Mod owns two isolated save sidecar scopes: `ccb.state.character` (saved with the character) and `ccb.state.world` (saved with the world):

```lua
local ccb = require("ccb")

-- Read and write
local count = ccb.state.character.get("tonic_uses", 0) + 1
ccb.state.character.set("tonic_uses", count)

-- Pass nil to delete a key; pass ccb.services.types.null to keep a present empty key
ccb.state.world.set("temp_flag", nil)

-- Paginate keys in bytewise lexicographic order (limit: 1..200, default 20)
local page = ccb.state.world.keys(nil, 20)
for _, key in ipairs(page.items) do
    -- page.next_after is present only when another page exists
end
```

Persistence rules and bounds:

- Allowed value types: booleans, integers, finite floats, strings, `ccb.services.types.null`, `tripoint_abs_ms` coordinates, and dense arrays (up to **512 nodes** and **8 nesting levels**).
- Live handles, functions, cyclic tables, and arrays with named keys are rejected.
- State codec encoding limit is **1 MiB**; runtime scope file limit is **16 MiB**.

## 5. Delayed & Recurring Tasks (`ccb.tasks`)

Schedule named callbacks that survive save/reload:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_pulse_tick", function(task)
    if not task.actor or not task.actor:is_valid() then
        return
    end
    local res = ccb.services.needs.modify(task.actor, { stamina = 100 })
    if not res.ok then return end
    if task.payload.remaining > 1 then
        ccb.tasks.after(10, "my_pulse_tick",
            { remaining = task.payload.remaining - 1 }, 1, "character", task.actor)
    end
end, 1)

-- Keep payload serializable; pass live entities via actor/participants
local task_id = ccb.tasks.after(
    10,
    "my_pulse_tick",
    { remaining = 3 },
    1,
    "character",
    actor
)
```

Core functions:

- `ccb.tasks.after(turns, handler_id, payload?, version?, scope?, actor?, participants?)` — one-shot delayed task (up to 4 required participants).
- `ccb.tasks.every(interval_turns, handler_id, ...)` — recurring task.
- `ccb.tasks.cancel(task_id)`, `get(id)`, `list(handler_id, scope, limit)`, `next(handler_id, scope)` — queries return detached snapshots.
- Turn queues: `after_character_turn`, `has_character_turn`, `after_avatar_turn`, `ensure_avatar_turn`, `has_avatar_turn`.
- Payload upgrades: `ccb.runtime.migrate_task_payload(handler_id, from_ver, to_ver, fn)` migrates older saved payloads cleanly.

## 6. Non-Blocking Interactions (`ccb.presentation` & `ccb.services.interaction`)

To keep headless tests, input replays, and multiplayer safe, simulation paths must not invoke blocking C++ popups. Use native non-blocking presentation APIs instead:

```lua
local ccb = require("ccb")

ccb.presentation.notice("Sensor self-check complete.")

if ccb.presentation.confirm("Start another scan cycle?") then
    local selected = ccb.presentation.choose("Choose scan mode:", {
        { id = "fast", label = "Fast scan", description = "Uses fewer turns" },
        { id = "deep", label = "Deep scan", description = "Inspects adjacent tiles", enabled = true },
    })
    if selected == "fast" then
        ccb.services.message("Fast scan started.")
    end
end

local note = ccb.presentation.input_text("Label this marker:", {
    initial = "Camp A",
    max_length = 64,
})
```

For richer menus (hotkeys, cancel control, description pane toggle, integer input), use `ccb.services.interaction.choose`, `confirm`, `input_text`, and `input_number`; for map picking, use `ccb.services.targeting.*`; for custom 2D UI windows, use `ccb.presentation.canvas` (logical size `1..2048`, `4096` primitives/frame, returns `false` without invoking your callback when headless). In headless engine tests, required menus auto-pick the first enabled entry and optional menus cancel.

Next: **[Chapter 4: Native Hook Engine & Event-Driven Modding](./native-hooks-and-events.md)**.
