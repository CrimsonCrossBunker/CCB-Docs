---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.cheatsheet
title: Mod API Cheatsheet (Lua Platform v1)
language: en
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- PlatformCanvasContext
- CcbSpaceApi
source_queries:
- require("ccb_hooks")
source_fingerprint: 3a3e74c01b5a23fefc835f487f9928b20b93bca76f3cc6cc16a07ed3f3a356b4
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 59b5d69b7f3bf21d244744d11ae2384961e1f9d1acb60d2c6a6490b4ad0e793e
prerequisites:
- api.lua.v1.index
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.cheatsheet%29%3A+&body=Document+ID%3A+api.lua.v1.cheatsheet%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API Cheatsheet

One page of the most useful Lua snippets — copy, paste, tweak, and run. Click the link at the end of any section whenever you want the full parameter list.

> Back to [Mod API Dictionary](index.md) · [A–Z Class & Function Index](reference/class-index.md) · [Game Events & Hooks Dictionary](hooks-reference.md) · [Step-by-Step Tutorials](../../../mods/index.md)

<a id="entrypoint-and-mod-lua"></a>

## 1. Set up a Mod

Create a folder with `main.lua` (required) and `mod.lua` (optional, for the Mod's name and dependencies):

```lua
-- mod.lua (optional: name, version, and dependencies)
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_mod",
    name = ccb.content.text("My First Mod"), -- translatable text
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true, -- automatically loads *.data.lua static config files
}
```

```lua
-- main.lua (required: dynamic behavior)
local ccb = require("ccb")
assert(ccb.platform_version == 1) -- make sure the game matches this API version
```

- `ccb` has **10** top-level fields:
  - **7 core functional entries**: `ccb.content` (add content), `ccb.services` (work with the game world), `ccb.state` (save data across saves), `ccb.tasks` (turn timers), `ccb.presentation` (menus and prompts), `ccb.runtime` (events and hooks), and `ccb.dialogue` (NPC dialogue).
  - **3 base/bridge fields**: `ccb.ModDefinition` (declare Mod metadata), `ccb.platform_version` (always `1`), and `ccb._hooks_native` (internal bridge for `ccb_hooks.lua`; use `require("ccb_hooks")` instead).
- Full details: [Entrypoint & Core Types](reference/entrypoint-and-core.md).

<a id="content-builders-and-data-lua"></a>

## 2. Add items, recipes, and monsters

Put static definitions in `*.data.lua` (for example `content/items.data.lua`), and recipes or dynamic behavior in `main.lua`:

```lua
-- content/items.data.lua (static config: define one item)
local ccb = require("ccb")

ccb.content.define_item {
    id = "my_sensor",
    category = "tools",
    name = ccb.content.text("pocket water sensor"),
    description = ccb.content.text("A tiny probe for checking water purity."),
    symbol = "?",
    color = "light_cyan",
    mass = "120 g",
    volume = "100 ml",
}
```

```lua
-- content/monsters.data.lua (static config: define one monster)
local ccb = require("ccb")

ccb.content.define_monster {
    id = "my_scout_bot",
    name = ccb.content.text("camp scout bot"),
    description = ccb.content.text("A small wheeled bot circling the camp."),
    symbol = "r",
    color = "light_blue",
}
```

```lua
-- main.lua (dynamic behavior: add a crafting recipe)
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "my_sensor",
    result = "my_sensor",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500,
    autolearn = true,
}
recipe:component("scrap", 1) -- requires 1 scrap metal
ccb.content.add(recipe)
```

- To tweak base-game or other Mods' content, use `ccb.content.edit_item("id")`, `edit_recipe("id")`, and friends; to update-or-create, use `upsert_*`.
- Need singular/plural translations? Use `ccb.content.plural_text("sensor", "sensors")`. More in [Content Definitions & Builders](reference/content.md) · [Tutorial: Items & Recipes](../../../mods/content-data-lua.md).

<a id="services-quick-reference"></a>

## 3. Find the player and show messages

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
-- GameHandle is a temporary reference ID; always check is_valid() before using it
if not avatar:is_valid() then return end

local turn = ccb.services.turn() -- current turn number
ccb.services.message("Welcome back! It is turn " .. tostring(turn) .. ".")
```

- Use `ccb.services.translate("text")` to look up translations and `ccb.services.format(...)` for placeholder formatting.
- Browse all 68 helper modules in [Domain Services](reference/services.md).

<a id="ccbresult-and-gamehandle"></a>

## 4. Change HP, status, and add buffs

Most calls return an operation result (`CcbResult`): check `res.ok` before reading `res.value`.

```lua
-- 1) Read stats and heal every body part by 10 HP
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

local snap = ccb.services.characters.snapshot(avatar)
if not snap.ok then return end -- bail out cleanly if something failed

local healed = ccb.services.characters.heal_all(avatar, 10)
if healed.ok then
    ccb.services.message("Feeling much better!")
end
```

```lua
-- 2) Add a 30-turn buff effect
local eff_id = ccb.services.types.id("effect_type", "my_boost")
local dur = ccb.services.time.duration_from_turns(30)
ccb.services.effects.add(avatar, eff_id, dur, { intensity = 1 })
```

```lua
-- 3) Find nearby monsters (returns a plain list table on success,
--    and ok == false only when an error happens)
local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
if page.ok == false then return end
for _, entry in ipairs(page.items) do
    -- entry.handle is a temporary reference ID for that creature
end
```

- Also handy: `characters.heal(avatar, body_part, amount)`, `characters.damage(avatar, damage_type, amount)`, `effects.has(...)`, `effects.remove(...)`, `services.wounds`, and `services.needs` (hunger, thirst, pain).
- Full return value guide: [`ccb.services` Return Values & Pitfalls Guide](reference/services-contracts.md).

<a id="give-items-and-inventory"></a>

## 5. Give items and check inventory

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

-- Read the player's tile and spawn the item right there
local snap = ccb.services.creatures.snapshot(avatar)
if snap.ok then
    local item_id = ccb.services.types.id("itype", "my_sensor")
    ccb.services.world.spawn_item(snap.value.position, item_id, 1, true)
end

-- Peek at what the player is carrying (limit is optional)
local inv = ccb.services.inventory_snapshot(avatar, 20)
if inv.ok then
    -- read the item list from inv.value
end

-- Check what is in hand or whether a specific item is worn
local wielded = ccb.services.inventory.wielded(avatar)
local wearing = ccb.services.inventory.is_wearing(avatar, ccb.services.types.id("itype", "backpack"))
```

- Move items between ground, containers, and backpacks with `ccb.services.items.transfer(item_handle, from_holder, to_holder, qty)`; equip or unequip gear with `ccb.services.equipment.wield / wear / unequip`.

<a id="state-and-tasks"></a>

## 6. Save data across saves and schedule timers

```lua
local ccb = require("ccb")

-- Data saved across save/load, separated by "world" or "character"
-- Store numbers, text, booleans, coords, and simple lists — never save a GameHandle!
ccb.state.world.set("my_mod.counter", 1)
local count = ccb.state.world.get("my_mod.counter", 0) -- 2nd arg is the default value
ccb.state.character.set("visited", true)
local page = ccb.state.character.keys(nil, 50) -- list saved keys page by page

-- Timer: runs "my_timer_done" after 10 turns, even after saving and reloading
local avatar = ccb.services.handles.avatar()
if avatar:is_valid() then
    local task_id = ccb.tasks.after(10, "my_timer_done", { step = 1 }, 1, "character", avatar)
    -- Cancel it later if you no longer need it:
    ccb.tasks.cancel(task_id)
end
```

- Repeat on an interval with `ccb.tasks.every(interval_turns, handler_id, ...)`. More in [State, Tasks & Presentation](reference/state-tasks-presentation.md).

<a id="presentation-and-canvas"></a>

## 7. Show menus, inputs, and a mini canvas

```lua
-- Show a choice menu, text prompt, and confirmation dialog
local ccb = require("ccb")

local choice = ccb.presentation.choose("What would you like to do?", {
    { id = "yes", label = "Continue" },
    { id = "no", label = "Cancel" },
})
local name = ccb.presentation.input_text("Name your scout bot", {})
local ok = ccb.presentation.confirm("Are you sure?")
ccb.presentation.notice("All done!")
```

```lua
-- Draw your own simple window with keyboard and mouse input
ccb.presentation.canvas({ title = "Demo", width = 320, height = 200 }, function(ctx)
    if ctx:key_pressed("escape") then ctx:close() return end
    local mouse = ctx:mouse()
    ctx:rect(0, 0, 320, 200, 16, 20, 28, 255)
    ctx:text(12, 12, string.format("mouse: %d,%d", mouse.x, mouse.y), 255, 255, 255, 255)
    if ctx:button("close", "Close", 12, 48, 80, 28, false) then ctx:close() end
end)
```

- `PlatformCanvasContext` methods: `:is_open()`, `:close()`, `:key_down(key)`, `:key_pressed(key)`, `:mouse()`, `:rect(...)`, `:text(...)`, `:sprite(...)`, and `:button(...)`. Details: [State, Tasks & Presentation](reference/state-tasks-presentation.md#platformcanvascontext).

<a id="native-hooks-and-std"></a>

## 8. Listen to events and hooks

```lua
local ccb = require("ccb")

-- 1) React to built-in game events (register a handler name, then attach it)
ccb.runtime.handler("on_ready_greet", function()
    ccb.services.message("Mod is ready!")
end, 1)
ccb.runtime.on("world_ready", "on_ready_greet")

-- Listen to an engine event hook (for example, when crafting finishes):
ccb.runtime.handler("after_craft", function(payload)
    ccb.services.message("Finished crafting!")
end, 1)
ccb.runtime.hook("on_craft_result", "after_craft")
```

```lua
-- 2) Define your own game event hook so other Mods can extend or wrap it
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:sample.greet",
    kind = "action", -- "action" | "query" | "event"
    params = { actor = "character?" },
    run = function(p)
        ccb.services.message("Hello!")
    end,
}

hooks.wrap("my_mod:sample.greet", function(next_fn, p)
    return next_fn(p) -- run the original logic, plus anything before/after
end)

-- Call after all Mods finish loading and hooks are locked in:
hooks.call("my_mod:sample.greet", { actor = avatar }, { optional = true })
hooks.schedule(5, "my_mod:sample.greet", { actor = avatar })
```

- Helpful built-in utility modules: `require("std.table")`, `require("std.math")`, `require("std.variables")`, and `require("std.task_migrations")`.
- See all 62 engine events in [Game Events & Hooks Dictionary](hooks-reference.md).

<a id="dialogue"></a>

## 9. Write NPC dialogue

Put straightforward conversations in `.data.lua` static config files. When lines or choices need to react dynamically to game state, use `ccb.dialogue.register_topic` in `main.lua`:

```lua
-- content/dialogue.data.lua (static config: define dialogue topics)
local ccb = require("ccb")

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GUIDE",
    line = ccb.content.text("Hello! Need a hand with anything?"),
    replies = {
        { text = ccb.content.text("Tell me about the area"), success = { topic = "TALK_MY_GUIDE_INFO" } },
        { text = ccb.content.text("Goodbye"), success = { topic = "TALK_DONE" } },
    },
}
```

```lua
-- main.lua (dynamic behavior: build lines and replies with Lua)
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "TALK_MY_DYNAMIC",
    dynamic_line = function(ctx)
        return "It is currently turn " .. tostring(ccb.services.turn()) .. "."
    end,
    responses = {
        { text = "Got it", topic = "TALK_DONE" },
    },
}
```

- To add a reply to an existing NPC topic, use `ccb.dialogue.extend_topic(...)`. More in [NPC Dialogue System](reference/dialogue.md) · [Static Dialogue & Widgets](reference/declarative-dialogue.md).

<a id="cli-and-tooling"></a>

## 10. Handy CLI commands (scaffold & test)

```sh
# Generate a new Mod folder with VS Code autocomplete ready to go
python3 tools/create_lua_mod.py /path/to/my_mod --template complete

# Refresh autocomplete types and run static checks
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod

# Quick checks without opening the game window
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --list-hooks --json
```
