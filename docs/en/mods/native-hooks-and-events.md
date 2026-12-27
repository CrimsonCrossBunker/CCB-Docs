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
translation_source_fingerprint: 69a2cc2599ebda5a3dd8e02825fa273f5de5e855c57b6d8dbd4a469549e3b7d7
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

# Native Hook Engine & Event-Driven Modding

CCB provides two complementary event and extension layers:

1. **Built-in runtime events & synchronous C++ hooks (`ccb.runtime.on` / `ccb.runtime.hook`)**: subscribe to engine lifecycle events and native hooks (with integer `priority`).
2. **Cross-Mod Native Hook SDK (`require("ccb_hooks")`)**: define, override, wrap, and listen to typed, diagnosable cross-Mod hooks (`action` / `query` / `event`).

Paired dictionary: [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) · [Native Hooks Deep Dive](../api/lua/v1/reference/native-hooks.md).

## 1. Engine Lifecycle & Synchronous Hooks (`ccb.runtime`)

### Lifecycle & native events: `ccb.runtime.on`

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_ready", function(event)
    if event and event.new_game then
        ccb.services.message("New world is ready.")
    end
end, 1)

-- Common lifecycle events:
-- world_ready / hooks_frozen / before_save / after_save / shutdown
-- character_ready / character_conditions_changed / avatar_death
ccb.runtime.on("world_ready", "on_ready")

-- Native game event (returning false from cancellable events aborts default logic):
ccb.runtime.handler("guard_cbm", function(event)
    -- event.data / event.actors / event.participants
    return true -- return false to cancel CBM installation
end, 1)
ccb.runtime.on("game:befor_installs_cbm", "guard_cbm")
```

### Synchronous C++ hooks with priority: `ccb.runtime.hook`

```lua
local ccb = require("ccb")

ccb.runtime.handler("track_craft", function(payload)
    if not payload then return end
    local n = ccb.state.character.get("crafts_total", 0) + 1
    ccb.state.character.set("crafts_total", n)
end, 1)

-- Higher integer priority runs first (default 0); ties keep Mod-load & subscription order
ccb.runtime.hook("on_craft_result", "track_craft", { priority = 10 })
ccb.runtime.hook("on_creature_melee_attacked", "track_melee")
```

## 2. Cross-Mod Native Hook SDK (`require("ccb_hooks")`)

When exposing extension points for other Mods — or cleanly overriding and wrapping another Mod's behavior — use the pure-Lua SDK `require("ccb_hooks")` (declarations: `data/lua/types/ccb_hooks.d.lua`).

### Canonical Hook IDs & Prefixes

Hook IDs must match `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`, and the prefix must match the defining Mod's normalized prefix:

| Mod ID | Canonical prefix |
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

- **`action`**: side-effecting logic. `hooks.call` **never** short-circuits on `when`, preserving inline `if/else` branches.
- **`query`**: pure predicate or calculation. `hooks.query` runs inside native `purity_guard`, rejecting RNG, messages, variable writes, state mutations, and task scheduling.
- **`event`**: broadcast notification. `hooks.emit` invokes ordered listeners synchronously and omits `run`.

### Define, Override, Wrap & Listen

Perform all registrations before the **`hooks_frozen`** load barrier (inside `main.lua` or modules loaded synchronously by it):

```lua
local hooks = require("ccb_hooks")

-- 1. Define a Mod-owned action hook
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

-- 2. Define a broadcast event hook (no run)
hooks.define({
    id = "my_mod:water.purified",
    kind = "event",
    params = { actor = "character", amount = "integer" },
})

-- 3. Wrap an existing action/query hook around next_fn(p)
hooks.wrap("my_mod:water.purify", function(next_fn, p)
    local result = next_fn(p)
    hooks.emit("my_mod:water.purified", { actor = p.actor, amount = result })
    return result
end)

-- 4. Subscribe to an event hook
hooks.on("my_mod:water.purified", function(p)
    -- Ordered synchronous listener
end)
```

Use `hooks.override(id, { when = ..., run = ... })` when replacing an upstream hook implementation directly.

### Calling & Optional Calls

```lua
local hooks = require("ccb_hooks")

local purified = hooks.call("my_mod:water.purify", { actor = actor, amount = 2 })
local can_purify = hooks.query("my_mod:water.purify", { actor = actor })

-- For optional companion Mods, pass { optional = true }
local bonus = hooks.query("other_mod:water.bonus", { actor = actor }, { optional = true })
```

Execution guarantees:

- **Same-state fast path**: when all active wrappers and implementations live in the caller's state, `hooks_frozen` compiles direct local Lua closures; cross-state hooks dispatch via integer `slot_id` and typed marshalling.
- **Depth cap**: recursive dispatch is capped at **64**.
- **Persistent hook scheduling**: `hooks.schedule(turns, hook_id, args, opts)` (backed by `__ccb_hook_task`) and `hooks.every(spec)` (`world` or `character` scope).

## 3. Dependency Resolution & Conflict Diagnostics

`hooks_frozen` runs after all `main.lua` scripts load and before `character_ready` and `world_ready`:

- **Override precedence**: resolved along transitive Mod dependency edges, falling back to world load order.
- **Sibling conflicts**: when two unrelated Mods override the same hook, CCB logs a warning and keeps deterministic **last-loaded** precedence.

Three ways to diagnose conflicts:

1. **In script**: `hooks.provider_info("my_mod:water.purify")` exposes `owner_mod_id`, `when_owner_mod_id`, `run_owner_mod_id`, `single_state`, and `kind`.
2. **Debug Console `Hooks` tab**: filter by hook ID or Mod and inspect `Sibling Conflicts`, `Provider Chain`, `Wrappers`, `Listeners`, `Params`, and `Filter in Trace`.
3. **CLI export**:

```sh
./ccb_headless --list-hooks --json my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 4. Clean Lua v1 Event Patterns

- Register everything synchronously from `main.lua` so all definitions land before `hooks_frozen`.
- Keep `query` hooks and `action.when` predicates pure — no state writes, messages, or RNG.
- Always guard `payload` and check `handle:is_valid()` before touching live entities.

Next: **[Chapter 5: Declarative NPC Dialogue & Scripted Mapgen](./dialogue-and-mapgen.md)**.
