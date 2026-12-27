---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.native-hooks-and-events
title: Native Hook Engine & Event-Driven Modding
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
- data/lua/types/ccb_hooks.d.lua
- data/lua/ccb_hooks.lua
- data/lua/types/ccb_platform_v1.d.lua
- src/scripting/lua_platform/hook_registry.h
source_symbols:
- ccb_hooks.define
- ccb_hooks.override
- ccb_hooks.wrap
- ccb_hooks.on
- ccb_hooks.provider_info
- hooks_frozen
- sibling_conflicts
- CcbNativeHookOptions
source_queries: []
source_fingerprint: ae000dae3f46521fe4b3687e4bf08db47a96107a73267ef5b7a281a678f48222
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b751d1e9f1c4052ab054ae3918d65a92463dd900896d964af72331ccd73c3430
prerequisites:
- mods.scripting-and-services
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/native-hooks-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/native-hooks-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.native-hooks-and-events%29%3A+&body=Document+ID%3A+mods.native-hooks-and-events%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Hooking into Game Events

The single most common modding question is: **"When does my code actually run?"**

This chapter shows the two friendliest ways to hitch a ride on the game:

1. **Built-in game events & hooks (`ccb.runtime.on` / `ccb.runtime.hook`)**: run your code when a world starts, when crafting finishes, or when a monster evolves.
2. **Playing nice with other Mods (`require("ccb_hooks")`)**: leave extension points other Mods can plug into, or safely wrap someone else's feature without editing their files.

Lookup dictionary: [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) · [Native Hooks Deep Dive](../api/lua/v1/reference/native-hooks.md).

## 1. Listen to Built-In Events: `ccb.runtime.on`

When something happens in the game and you simply want to react to it:

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_ready", function(event)
    if event and event.new_game then
        ccb.services.message("New world is ready. Good luck!")
    end
end, 1)

-- Common moments:
-- world_ready / before_save / after_save / shutdown
-- character_ready / character_conditions_changed / avatar_death
ccb.runtime.on("world_ready", "on_ready")

-- Some events let you stop the default action by returning false:
ccb.runtime.handler("guard_cbm", function(event)
    -- Inspect event.data / event.actors / event.participants
    return true -- return false to cancel installing this bionic
end, 1)
ccb.runtime.on("game:befor_installs_cbm", "guard_cbm")
```

## 2. Step In on Game Actions: `ccb.runtime.hook`

To run code when crafting finishes, a monster upgrades, or a melee attack lands, use `ccb.runtime.hook`. If multiple Mods listen to the same hook, `priority` picks who goes first:

```lua
local ccb = require("ccb")

-- Count every item the player crafts
ccb.runtime.handler("track_craft", function(payload)
    if not payload then return end
    local n = ccb.state.character.get("crafts_total", 0) + 1
    ccb.state.character.set("crafts_total", n)
end, 1)

-- Higher priority runs first (default 0); ties keep Mod-load order
ccb.runtime.hook("on_craft_result", "track_craft", { priority = 10 })

-- React whenever a monster evolves into a tougher form
ccb.runtime.handler("watch_upgrade", function(payload)
    if payload and payload.monster and payload.monster:is_valid() then
        ccb.services.message("Something nearby just evolved...")
    end
end, 1)
ccb.runtime.hook("on_monster_upgraded", "watch_upgrade")
```

Other handy hooks include `on_creature_melee_attacked`, `on_mon_death`, and `on_game_started` — search the [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) for the full list.

## 3. Play Nice with Other Mods: `require("ccb_hooks")`

If you want to let other Mods extend a "purify water" mechanic — or wrap someone else's hook without touching their files — pull in the pure-Lua helper `require("ccb_hooks")` (editor autocomplete file: `data/lua/types/ccb_hooks.d.lua`).

### Pick a Clash-Free Hook Name

Names follow `prefix:group.action` (lowercase letters, numbers, and underscores — like `my_mod:water.purify`). A few built-in and bundled Mods have fixed short prefixes; everyone else uses their lowercased `mod_id`:

| Mod ID | Prefix |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| Any other Mod | Lowercased `mod_id` |

### Three Hook Kinds

- **`action` (do something)**: allowed to change the game. `hooks.call` does **not** skip `run` if `when` returns `false`, so callers keep their own `if/else` control.
- **`query` (ask a question)**: look, don't touch! The game blocks RNG, messages, saves, and task scheduling inside `hooks.query` so it stays read-only.
- **`event` (broadcast notice)**: rings a bell for every listening Mod in order; no `run` function needed.

### Try It: Define, Wrap & Listen

Register everything before the game locks hooks (`hooks_frozen`) — simply put these calls in `main.lua` (or a file it `require`s):

```lua
local hooks = require("ccb_hooks")

-- 1. Define your Mod's "purify water" action hook
hooks.define({
    id = "my_mod:water.purify",
    kind = "action",
    params = {
        actor = "character",
        amount = { type = "integer", required = false },
    },
    when = function(p)
        return p.actor:is_valid()
    end,
    run = function(p)
        return p.amount or 1
    end,
})

-- 2. Define a broadcast event hook (no run function)
hooks.define({
    id = "my_mod:water.purified",
    kind = "event",
    params = { actor = "character", amount = "integer" },
})

-- 3. Wrap it: purify first, then broadcast the event
hooks.wrap("my_mod:water.purify", function(next_fn, p)
    local result = next_fn(p)
    hooks.emit("my_mod:water.purified", { actor = p.actor, amount = result })
    return result
end)

-- 4. Subscribe to the broadcast
hooks.on("my_mod:water.purified", function(p)
    -- Called synchronously in order
end)
```

Use `hooks.override(id, { when = ..., run = ... })` when you want to replace another Mod's implementation directly.

### Call It (and Stay Safe When an Add-On Mod Is Disabled)

```lua
local hooks = require("ccb_hooks")

local purified = hooks.call("my_mod:water.purify", { actor = actor, amount = 2 })
local can_purify = hooks.query("my_mod:water.purify", { actor = actor })

-- For optional companion Mods, pass { optional = true } so missing hooks don't error
local bonus = hooks.query("other_mod:water.bonus", { actor = actor }, { optional = true })
```

Two nice built-in safeguards:

- Calls inside the same Mod skip extra overhead via a direct local shortcut; recursion stops at depth **64** so runaway loops cannot hang the game.
- To fire a cross-Mod hook later or on a schedule, use `hooks.schedule(turns, hook_id, args, opts)` and `hooks.every(spec)` (`world` or `character` scope — survives save/reload!).

## 4. What If Two Mods Override the Same Hook?

Right after every `main.lua` loads and before you enter the world (`hooks_frozen`), the game resolves the final winner:

- If Mod B depends on Mod A, Mod B wins automatically.
- If two unrelated Mods both override the same hook, CCB logs a warning and deterministically lets the **last-loaded** Mod win so every run behaves the same way.

Three ways to check for clashes:

1. **In Lua**: `hooks.provider_info("my_mod:water.purify")` tells you `owner_mod_id`, `when_owner_mod_id`, `run_owner_mod_id`, `single_state`, and `kind`.
2. **Debug Console `Hooks` tab**: filter by hook ID or Mod and inspect `Sibling Conflicts`, `Provider Chain`, `Wrappers`, `Listeners`, `Params`, and `Filter in Trace`.
3. **Command line**:

```sh
./ccb_headless --list-hooks --json my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 5. Three Habits That Save Headaches

- **Register in `main.lua`** so every hook lands before `hooks_frozen`.
- **Keep `query` and `action.when` read-only** — no state writes, messages, or dice rolls.
- **Check `payload` and `is_valid()`** before touching characters or monsters from an event.

Next up — storytelling and building your own rooms: **[Chapter 5: NPC Dialogue & Custom Rooms](./dialogue-and-mapgen.md)**.
