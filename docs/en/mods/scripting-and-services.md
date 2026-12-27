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
translation_source_fingerprint: f388a7222a541e5df880779f688589377869e3036d6a7a133e249efdce03a3e5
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

Once your items and monsters exist, this chapter gives you the fun building blocks: grab the player, print a message, hand out an item, heal HP, apply a buff, save numbers across saves, run something a few turns later, and pop up a choice menu.

Lookup dictionary: [Services Dictionary](../api/lua/v1/reference/services.md) · [State, Tasks & Popups](../api/lua/v1/reference/state-tasks-presentation.md) · [Detailed Service Notes](../api/lua/v1/reference/services-contracts.md).

> **Two newcomers in two sentences**:
>
> - **`GameHandle` (temporary reference token)**: Points to one live character, monster, or item right now. Check `is_valid()` before using it so you never touch something that has disappeared, and **never** store one in a save file or global variable.
> - **`CcbResult` (action result)**: Most functions that can fail return a small table with `ok` (`{ ok = true, value = ... }` on success, or `{ ok = false, error = { code, message } }` on failure). Get in the habit of writing `if not res.ok then return end`.

## 1. Grab the Player & Send a Message

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

ccb.services.message("A cool breeze sweeps across the shelter.")
ccb.services.messages.add("Alert: unregistered signal detected!", "warning")
```

- `handles.avatar()` returns the temporary token for the current player; `is_valid()` confirms the character is live.
- Need their current coordinates? Call `ccb.services.creatures.snapshot(avatar)` and read `.value.position`.
- To find the same character or item much later, store a stable ID instead of the token (or hand the token to `ccb.tasks.after` below).

## 2. Check Action Results with `res.ok`

For normal gameplay rejections (like "the player has no battery"), check `res.ok` and show a friendly message. For mistakes that should never happen, a tiny `unwrap` helper spots bugs fast:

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

-- Normal failure: tell the player and stop gracefully
local consumed = ccb.services.inventory.consume(
    actor,
    ccb.services.types.id("item", "lua_first_cleanwater_cell"),
    1
)
if not consumed.ok then
    ccb.services.message("Missing purification capacitor cell.")
    return 0
end

-- Preconditions already checked: fail loudly if something unexpected happens
unwrap(
    ccb.services.effects.add(
        actor,
        ccb.services.types.id("effect", "lua_first_nano_recovery"),
        ccb.services.time.duration(31, "turn")
    ),
    "effects.add"
)
```

## 3. Give an Item, Heal HP & Add a Buff

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

-- 1. Hand the player 1 clean-water filter core
local give_res = ccb.services.inventory.give(
    avatar,
    ccb.services.types.id("item", "sample_filter_core"),
    1
)
if not give_res.ok then return end

-- 2. Heal 10 HP on every body part (use creatures.heal for just one part)
local heal_res = ccb.services.characters.heal_all(avatar, 10)
if not heal_res.ok then return end

-- 3. Add a buff/effect lasting 30 turns
local eff_res = ccb.services.effects.add(
    avatar,
    ccb.services.types.id("effect", "happy"),
    ccb.services.time.duration(30, "turn")
)
if not eff_res.ok then return end
```

- `ccb.services.types.id("kind", "id")` tags your ID with its category so you never pass an item ID where a monster or effect ID belongs.
- `ccb.services.time.duration(30, "turn")` means "30 game turns."
- To heal one body part (including monsters), use `ccb.services.creatures.heal(target, ccb.services.types.id("body_part", "torso"), 10)`.
- To tweak stamina, thirst, or hunger, use `ccb.services.needs.modify(avatar, { stamina = 100 })`.

## 4. Handy Cheat Sheet (`ccb.services.*`)

Full directory in the [Services Dictionary](../api/lua/v1/reference/services.md). These are the ones you will reach for most:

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

## 5. Save Data Across Saves (`ccb.state`)

Plain Lua variables vanish when you close the game. Put anything you want to keep into `ccb.state`, which gives every Mod two private storage lockers:

- `ccb.state.character`: travels with the **current character**.
- `ccb.state.world`: travels with the **whole world**.

```lua
local ccb = require("ccb")

-- Read and bump a counter (defaults to 0 if never saved)
local count = ccb.state.character.get("tonic_uses", 0) + 1
ccb.state.character.set("tonic_uses", count)

-- Pass nil to delete a key; pass ccb.services.types.null to keep an empty slot
ccb.state.world.set("temp_flag", nil)

-- List saved keys page by page (limit: 1..200, default 20)
local page = ccb.state.world.keys(nil, 20)
for _, key in ipairs(page.items) do
    -- page.next_after is set only when another page exists
end
```

What fits inside:

- Booleans, integers, normal floats, strings, `ccb.services.types.null`, `tripoint_abs_ms` coordinates, and simple 1, 2, 3 lists (up to **512 nodes** and **8 nesting levels**).
- Do **not** store functions, temporary reference tokens (`GameHandle`), self-referencing tables, or lists with holes/mixed string keys.
- Limits are generous: **1 MiB** per saved value and **16 MiB** per storage file.

## 6. Run Something Later (`ccb.tasks`)

Want a tonic that restores stamina every 10 turns for 3 ticks — even if the player saves and quits in between? Use `ccb.tasks`:

```lua
local ccb = require("ccb")

-- Register a named, versioned handler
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

-- Put plain data in payload; pass the live character via the actor argument
local task_id = ccb.tasks.after(
    10,
    "my_pulse_tick",
    { remaining = 3 },
    1,
    "character",
    actor
)
```

Useful helpers:

- `ccb.tasks.after(turns, handler_id, payload?, version?, scope?, actor?, participants?)` — run once later (up to 4 participants).
- `ccb.tasks.every(interval_turns, handler_id, ...)` — repeat every N turns.
- `ccb.tasks.cancel(task_id)`, `get(id)`, `list(handler_id, scope, limit)`, `next(handler_id, scope)` — cancel or inspect queued tasks.
- Turn queues: `after_character_turn`, `has_character_turn`, `after_avatar_turn`, `ensure_avatar_turn`, `has_avatar_turn`.
- Updating old saves after changing `payload`: use `ccb.runtime.migrate_task_payload(handler_id, from_ver, to_ver, fn)`.

## 7. Pop Up Choice Menus & Text Prompts (`ccb.presentation`)

Always ask the player questions through `ccb.presentation`! It shows clean in-game popups while keeping replays, multiplayer, and automated tests from getting stuck:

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

- `choose` returns the `id` of the entry the player clicked (or `nil` if cancelled).
- Need hotkeys, cancel control, or integer inputs? Try `ccb.services.interaction.choose`, `confirm`, `input_text`, and `input_number`.
- Want the player to pick a tile on the map? Use `ccb.services.targeting.*`. Want a custom 2D window? Use `ccb.presentation.canvas` (logical size `1..2048`, up to `4096` shapes per frame; returns `false` when there is no window).
- During windowless automated tests, required menus auto-pick the first enabled entry and optional menus cancel.

Next chapter — answering "when does my code actually run?": **[Chapter 4: Hooking into Game Events](./native-hooks-and-events.md)**.
