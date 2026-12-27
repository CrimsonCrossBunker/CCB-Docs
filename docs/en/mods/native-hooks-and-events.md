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
translation_source_fingerprint: 774c73a5644f55ceeac9ca34555f3da8f3c21295823d1003a859f0f05c1c16ca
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

The most common modding question is simple: **"When does my code actually run?"**

This chapter covers two clean ways to run your code at the right moment:

1. **Built-in game events & hooks (`ccb.runtime.on` / `ccb.runtime.hook`)**: run code on world start, crafting, or monster upgrades.
2. **Playing nice with other Mods (`require("ccb_hooks")`)**: offer extension points other Mods can plug into, or wrap someone else's feature without editing their files.

Dictionary links: [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) · [Native Hooks Guide](../api/lua/v1/reference/native-hooks.md).

## 1. Listen to Built-In Events: `ccb.runtime.on`

Use `ccb.runtime.on` when something happens in the game (new world, save, shutdown) and you want to react:

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_ready", function(event)
    if event and event.new_game then
        ccb.services.message("New world is ready. Good luck!")
    end
end, 1)

ccb.runtime.on("world_ready", "on_ready")
```

- Common events: `world_ready`, `before_save`, `after_save`, `character_ready`, `avatar_death`, and `shutdown`.
- `event.new_game` is `true` only on a brand-new world, not on save reloads.

Some events also let you cancel the default action by returning `false`:

```lua
ccb.runtime.handler("guard_cbm", function(event)
    -- Inspect event.data / event.actors / event.participants
    return true -- return false to cancel installing this bionic
end, 1)

ccb.runtime.on("game:befor_installs_cbm", "guard_cbm")
```

## 2. Step In on Game Actions: `ccb.runtime.hook`

Use `ccb.runtime.hook` to run code after crafting, monster evolution, or melee hits. When multiple Mods listen to one hook, `priority` sets the order:

```lua
local ccb = require("ccb")

ccb.runtime.handler("track_craft", function(payload)
    if not payload then return end
    local n = ccb.state.character.get("crafts_total", 0) + 1
    ccb.state.character.set("crafts_total", n)
end, 1)

-- Higher priority runs first (default 0); ties follow Mod-load order
ccb.runtime.hook("on_craft_result", "track_craft", { priority = 10 })
```

Here is a second small example for monster evolution (always check `is_valid()` first):

```lua
ccb.runtime.handler("watch_upgrade", function(payload)
    if payload and payload.monster and payload.monster:is_valid() then
        ccb.services.message("Something nearby just evolved...")
    end
end, 1)

ccb.runtime.hook("on_monster_upgraded", "watch_upgrade")
```

More hooks (`on_creature_melee_attacked`, `on_mon_death`, `on_game_started`, and more) live in the [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md).

## 3. Play Nice with Other Mods: `require("ccb_hooks")`

Use `require("ccb_hooks")` when you want other Mods to extend one of your mechanics or wrap another Mod's logic safely (autocomplete declarations: `data/lua/types/ccb_hooks.d.lua`).

### Pick a Clash-Free Hook Name

Names use `prefix:group.action` (lowercase letters, digits, underscores — e.g. `my_mod:water.purify`). Built-in/bundled Mods use fixed short prefixes; everyone else uses their lowercased `mod_id`:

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

Register everything inside `main.lua` (or files it `require`s) so every hook lands before `hooks_frozen`.

### 3.1 Define an Action: `hooks.define`

`action` hooks perform work and may change game state. `query` hooks ask read-only questions — CCB blocks RNG, messages, saves, and task scheduling inside them:

```lua
local hooks = require("ccb_hooks")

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
```

- `id` (required): unique hook name.
- `kind` (required): `"action"`, `"query"`, or `"event"`.
- `params`: parameter schema; `{ type = "integer", required = false }` marks an optional parameter.
- `when` (optional): checks eligibility. `hooks.call` does **not** skip `run` when `when` returns `false`, so callers keep their own `if/else` flow.

### 3.2 Broadcast & Listen: `event` + `hooks.on`

An `event` notifies every subscribed Mod in order and takes no `run` function:

```lua
local hooks = require("ccb_hooks")

hooks.define({
    id = "my_mod:water.purified",
    kind = "event",
    params = { actor = "character", amount = "integer" },
})

hooks.on("my_mod:water.purified", function(p)
    -- Called synchronously in order
end)
```

- Trigger all listeners synchronously with `hooks.emit("my_mod:water.purified", { actor = actor, amount = 2 })`.

### 3.3 Wrap Existing Behavior: `hooks.wrap`

Add logic before or after an existing hook by wrapping it — always call `next_fn(p)` to run the original implementation:

```lua
local hooks = require("ccb_hooks")

hooks.wrap("my_mod:water.purify", function(next_fn, p)
    local result = next_fn(p)
    hooks.emit("my_mod:water.purified", { actor = p.actor, amount = result })
    return result
end)
```

- To replace another Mod's implementation outright instead of wrapping it, use `hooks.override(id, { when = ..., run = ... })`.

### 3.4 Call a Hook (and Handle Optional Add-On Mods)

```lua
local hooks = require("ccb_hooks")

local purified = hooks.call("my_mod:water.purify", { actor = actor, amount = 2 })
local can_purify = hooks.query("my_mod:water.purify", { actor = actor })

-- For optional companion Mods, pass { optional = true } so missing hooks don't error
local bonus = hooks.query("other_mod:water.bonus", { actor = actor }, { optional = true })
```

- Same-Mod calls take a fast local shortcut; recursion stops at depth **64**.
- Schedule cross-Mod hooks later with `hooks.schedule(turns, hook_id, args, opts)` and `hooks.every(spec)` (`world` or `character` scope, persisted across saves).
- Calling `hooks.call`, `query`, or `emit` before `hooks_frozen` raises an error.

## 4. What If Two Mods Override the Same Hook?

Once every `main.lua` finishes loading and before entering the world (`hooks_frozen`), CCB resolves the winner:

- If Mod B depends on Mod A, Mod B wins automatically.
- If two unrelated Mods override the same hook, CCB logs a warning and deterministically picks the **last-loaded** Mod.

Three ways to inspect overrides:

1. **In Lua**: `hooks.provider_info("my_mod:water.purify")` returns `owner_mod_id`, `when_owner_mod_id`, and `run_owner_mod_id`.
2. **Debug Console `Hooks` tab**: inspect `Sibling Conflicts`, `Provider Chain`, `Wrappers`, and `Listeners`.
3. **Command line**:

```sh
./ccb_headless --list-hooks --json my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 5. Three Habits That Save Headaches

- **Register in `main.lua`** so every hook lands before `hooks_frozen`.
- **Keep `query` and `action.when` read-only** — no state writes, messages, or RNG rolls.
- **Check `payload` and `is_valid()`** before touching characters or monsters from an event.

Next up — storytelling and custom rooms: **[Chapter 5: NPC Dialogue & Custom Rooms](./dialogue-and-mapgen.md)**.
