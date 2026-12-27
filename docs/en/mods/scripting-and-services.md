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
translation_source_fingerprint: 1020cf8b163a272daf2614f60d270368df41c7aae39f79a0eae386854ddc6705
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

# Effects, Healing, Saved Data & Choice Popups

Once your items and monsters exist, this chapter walks through one small building block per snippet: grab the player, check results, hand out items, heal HP, add buffs, save counters across reloads, run delayed tasks, and open choice menus.

Dictionary links: [Services Dictionary](../api/lua/v1/reference/services.md) · [State, Tasks & Popups](../api/lua/v1/reference/state-tasks-presentation.md) · [Return Values & Pitfalls](../api/lua/v1/reference/services-contracts.md).

> **Two everyday helpers in two sentences**:
>
> - **`GameHandle` (temporary reference token)**: points to a live character, monster, or item right now. Always call `is_valid()` first, and **never** save one into persistent storage or a global variable.
> - **`CcbResult` (action result)**: most calls that can fail return a table with `ok` (`{ ok = true, value = ... }` on success, `{ ok = false, error = { code, message } }` on failure). Start with `if not res.ok then return end`.

## 1. Grab the Player & Send a Message

`handles.avatar()` returns the current player's temporary token; check `is_valid()` before printing messages:

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

ccb.services.message("A cool breeze sweeps across the shelter.")
ccb.services.messages.add("Alert: unregistered signal detected!", "warning")
```

- `handles.avatar()` (no parameters): returns a `GameHandle` or `nil`.
- `is_valid()`: confirms the character is still live; read coordinates via `ccb.services.creatures.snapshot(avatar)` (`.value.position`).
- `messages.add(text, severity?)`: adds a message with an optional severity label such as `"warning"`.

## 2. Check Action Results with `res.ok`

For expected gameplay rejections (like a missing battery), check `res.ok` and show a friendly message:

```lua
local ccb = require("ccb")

local consumed = ccb.services.inventory.consume(
    actor,
    ccb.services.types.id("item", "lua_first_cleanwater_cell"),
    1
)
if not consumed.ok then
    ccb.services.message("Missing purification capacitor cell.")
    return 0
end
```

- `types.id(kind, value)`: tags an ID with its type so you never mix up item, monster, or effect IDs.
- `inventory.consume(character, item_type, count, charges?)`: returns `ok = false` cleanly rather than crashing.

When preconditions are already verified and a failure would mean a bug, a small `unwrap` helper fails fast with context:

```lua
local function unwrap(result, label)
    if not result.ok then
        local code = result.error and result.error.code or "unknown"
        local msg = result.error and result.error.message or ""
        error(string.format("%s failed [%s]: %s", label, tostring(code), msg))
    end
    return result.value
end
```

## 3. Give an Item

Use `inventory.give` to hand the player a specific quantity of an item:

```lua
local ccb = require("ccb")
local res = ccb.services.inventory.give(
    avatar,
    ccb.services.types.id("item", "sample_filter_core"),
    1
)
if not res.ok then return end
```

- Arguments: character handle, typed item ID, quantity (optional 4th `options` table sets variant/charges/etc.).
- Returns a `CcbResult`; `res.ok` is `false` if the character is invalid or the transfer fails.

## 4. Heal HP

`characters.heal_all` restores HP across every body part at once:

```lua
local ccb = require("ccb")
local res = ccb.services.characters.heal_all(avatar, 10)
if not res.ok then return end
```

- To heal one body part (including monsters), call `ccb.services.creatures.heal(target, ccb.services.types.id("body_part", "torso"), 10)`.
- To adjust stamina, thirst, or hunger, call `ccb.services.needs.modify(avatar, { stamina = 100 })`.

## 5. Add a Buff or Status Effect

Pair `effects.add` with `time.duration` to apply a timed buff or debuff:

```lua
local ccb = require("ccb")
local res = ccb.services.effects.add(
    avatar,
    ccb.services.types.id("effect", "happy"),
    ccb.services.time.duration(30, "turn")
)
if not res.ok then return end
```

- `time.duration(value, unit)`: `"turn"` means 30 game turns here.
- Optional 4th `options` table configures body part, intensity, and other details.

## 6. Handy Cheat Sheet (`ccb.services.*`)

Full directory in the [Services Dictionary](../api/lua/v1/reference/services.md). Everyday namespaces:

| Namespace | Everyday uses |
| --- | --- |
| `handles` | Get the current player via `handles.avatar()` |
| `types` | Tagged IDs (`types.id(kind, value)`) and explicit empty value `types.null` |
| `time` / `coords` | `time.snapshot()`, `time.duration(n, "turn")`, `coords.tripoint_abs_ms(x, y, z)` |
| `creatures` / `characters` | Heal, hurt, and `snapshot(handle)` for position and stats |
| `inventory` / `equipment` / `items` | Give, consume, wear, and inspect items |
| `effects` / `needs` / `mutations` / `bionics` | Buffs, stamina/thirst, mutations, bionics |
| `monsters` / `npcs` / `spawns` | Spawning, NPC orders, faction relations |
| `map` / `overmap` / `world` / `weather` | Edit tiles, inspect the overmap, change weather |
| `messages` / `message` | `ccb.services.message(text)` or `ccb.services.messages.add(text, severity)` |
| `random` / `trade` / `translate` | Random numbers, trading, runtime translations |

## 7. Save Data Across Saves (`ccb.state`)

Plain Lua variables vanish on quit. Each Mod gets two private storage lockers: `ccb.state.character` (per character) and `ccb.state.world` (per world):

```lua
local ccb = require("ccb")

local count = ccb.state.character.get("tonic_uses", 0) + 1
ccb.state.character.set("tonic_uses", count)

-- Pass nil to delete a key; pass ccb.services.types.null to keep an empty slot
ccb.state.world.set("temp_flag", nil)

local page = ccb.state.world.keys(nil, 20)
for _, key in ipairs(page.items) do
    -- page.next_after is set only when another page exists
end
```

- `keys(after_key?, limit?)`: `limit` is `1..200`, defaulting to `20`; read-only pagination.
- **Allowed values**: booleans, integers, normal floats, strings, `types.null`, `tripoint_abs_ms` coordinates, and dense `1, 2, 3...` arrays or plain data tables.
- **Rejected values**: functions, `GameHandle` tokens, self-referencing tables, and sparse or mixed-key arrays.
- **Verified limits (`script_persistent_state.h` and `lua_platform_state.cpp`)**: **1,024** keys per scope, **256-byte** keys, **64 KiB** strings, **512** nodes / **8** nesting levels, **512 KiB** total in-memory state, and **1 MiB** JSON-encoded file size.

## 8. Run Something Later (`ccb.tasks`)

Need a stamina pulse every 10 turns that survives save and reload? Register a named, versioned handler first:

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
```

Then schedule it with `ccb.tasks.after` (pass the live handle in `actor`, never inside `payload`):

```lua
local task_id = ccb.tasks.after(
    10,
    "my_pulse_tick",
    { remaining = 3 },
    1,
    "character",
    actor
)
```

- `tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`: runs once later (up to 4 named participants matching `[A-Za-z_][A-Za-z0-9_]{0,31}`).
- Use `tasks.every` to repeat, and `tasks.cancel(id)`, `get(id)`, `list(...)`, or `next(...)` to manage queued tasks.
- When changing `payload` formats between Mod versions, register `ccb.runtime.migrate_task_payload(handler_id, from_ver, to_ver, fn)` to upgrade older saves.

## 9. Pop Up Choice Menus & Text Inputs (`ccb.presentation`)

Ask player questions through `ccb.presentation` so replays, multiplayer, and windowless automated tests never hang:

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
```

For short text input, call `input_text`:

```lua
local note = ccb.presentation.input_text("Label this marker:", {
    initial = "Camp A",
    max_length = 64,
})
```

- `choose(prompt, entries)`: returns the chosen entry's `id` (or `nil` if cancelled); `entries` must be a dense 1..N array.
- For hotkeys or integer inputs, use `ccb.services.interaction.*`; for picking a map tile, use `ccb.services.targeting.*`.
- For custom 2D panels, use `ccb.presentation.canvas` (default logical size `960×720`, range `1..2048`, up to `4096` operations per frame; returns `false` without a window).

Next chapter — answering "when does my code actually run?": **[Chapter 4: Hooking into Game Events](./native-hooks-and-events.md)**.
