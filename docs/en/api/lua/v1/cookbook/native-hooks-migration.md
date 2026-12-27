---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.native-hooks-migration
title: 'Cookbook: 3rd-Party Mod Migration to Native Hooks, Typed Rules & Formula Handlers'
language: en
status: active
doc_type: how-to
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
- data/lua/ccb_hooks.lua
- data/lua/std/task_migrations.lua
- data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- data/mods/aftershock_exoplanet/jmath.lua
- data/mods/Isolation-Protocol/Player/sorcery.data.lua
- data/mods/immortal_path/magic/realms.data.lua
- data/mods/TEST_DATA/widgets.data.lua
source_symbols:
- task_migrations
- hooks.define
source_queries:
- migrate_task_handler
- ccb_hooks
source_fingerprint: eb29b9cabc2062eba6486621539ae26627d75bab8931ba584b5451c191133483
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 17be2481000b4897b7192e5201413e33013ad6f06bc1804509629b6183330f02
prerequisites:
- api.lua.v1.reference.native-hooks
- api.lua.v1.reference.declarative-dialogue
- api.lua.platform-v1.cookbook.hooks-state-and-coop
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/native-hooks-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/native-hooks-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua
- path: data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- path: data/mods/aftershock_exoplanet/jmath.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/aftershock_exoplanet/jmath.lua
- path: data/mods/Isolation-Protocol/Player/sorcery.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Isolation-Protocol/Player/sorcery.data.lua
- path: data/mods/immortal_path/magic/realms.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/immortal_path/magic/realms.data.lua
- path: data/mods/TEST_DATA/widgets.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/TEST_DATA/widgets.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.native-hooks-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.native-hooks-migration%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Migrating to Cross-Mod Hooks & Typed Rules (Cookbook)

When converting a larger Mod to pure Lua, the day-to-day jobs are: exposing clean extension points for other Mods, customizing vanilla behavior without clobbering sibling Mods, replacing JSON dialogue/HUD rules and math formulas, and rescuing pending tasks in old saves.

This guide groups those jobs into **7 focused tasks** with short, copyable snippets.

---

## 1. Define a Cross-Mod Hook & Call It Safely

Instead of dispatching `"EOC_..."` strings between Mods, declare a typed hook during `main.lua` startup (before the engine locks hooks):

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:needs.reset_dream_counter",
    kind = "action",
    params = { actor = "creature?" },
    run = function(_)
        ccb.services.variables.set_global("dream_counter", 0)
        return true
    end,
}
```

When calling a hook owned by an optional companion Mod, pass `{ optional = true }` so players without that Mod don't hit an error:

```lua
local hooks = require("ccb_hooks")

hooks.schedule(1, "my_mod:needs.reset_dream_counter")

hooks.call("other_mod:compat.on_tick", { actor = actor }, { optional = true })
if hooks.query("other_mod:compat.can_activate", { actor = actor }, { optional = true }) then
    -- Runs only if the optional Mod registered this hook and returned true
end
```

- **`id` convention**: `<your_prefix>:<domain>.<action>`.
- **`kind`**: `'action'` (performs work), `'query'` (pure read-only check), or `'event'` (broadcast notification).
- **`{ optional = true }`**: Returns `nil` / `false` quietly if no provider is loaded.

---

## 2. Layer Behavior Without Overwriting Other Mods (`wrap`)

When multiple Mods tweak the same rule, prefer **`hooks.wrap`** over `hooks.override` so every Mod stacks cleanly:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

hooks.wrap("dda:portal_storm.condition_flag_portal_proof", function(next_fn, p)
    if next_fn(p) ~= true then return false end
    local flag = std_var.safe_id("json_flag", "MAGICAL_MIND_PROTECTION")
    if p and p.actor and flag then
        local r = ccb.services.characters.has_flag(p.actor, flag)
        if r.ok and r.value == true then return false end
    end
    return true
end)
```

- **`next_fn(p)`**: Calls the previous layer (or original hook). Check your condition before calling `next_fn(p)` if you want to short-circuit first.
- **`std_var.safe_id(kind, id)`**: Builds a `GameId` safely, returning `nil` for absent optional IDs instead of throwing.

---

## 3. Write Pure Check Hooks (`kind = "query"`)

Both `"query"` hooks and `"action"` `when` predicates must be **side-effect free**—calling RNG, sending player messages, writing variables/state, or calling `hooks.schedule` inside them raises an error:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

hooks.define {
    id = "my_mod:mind.has_mind",
    kind = "query",
    params = { actor = "creature?", target = "creature?" },
    run = function(p)
        local who = p.target or p.actor
        if not who then return false end
        local flag = std_var.safe_id("json_flag", "HAS_MIND")
        local r = flag and ccb.services.characters.has_flag(who, flag)
        return r ~= nil and r.ok and r.value == true
    end,
}
```

- Use `query` for read-only questions ("can cast?", "has mind?", "is immune?") and invoke it with `hooks.query(id, p)`.

---

## 4. Pass Live Actors & Coordinates to Delayed Hooks

When calling `hooks.schedule`, **pass live `actor` / `target` handles and `TripointCoord` values directly**—CCB automatically persists stable IDs across saves and restores fresh typed values when the hook runs:

```lua
local hooks = require("ccb_hooks")

hooks.schedule(travel_turns, "my_mod:travel.arrive", {
    actor = actor_handle,       -- Persisted under character scope; restored as p.actor
    target = npc_handle,        -- Persisted as a participant; restored as p.target
    destination = dest_tripoint -- TripointCoord kept intact without stringifying
})
```

Declare the matching types in `params`:

```lua
hooks.define {
    id = "my_mod:travel.arrive",
    kind = "action",
    params = { actor = "character?", target = "creature?", destination = "tripoint?" },
    run = function(p)
        -- p.actor, p.target, and p.destination arrive ready to use
        return true
    end,
}
```

- **Tip**: Don't stringify coordinates into `"x,y,z"` or stash raw character IDs in global tables.

---

## 5. Replace JSON Dialogue & HUD Widget Rules

In `*.data.lua` files, use `dialogue_predicates`, `dialogue_actions`, and `widget_conditions` to build typed dialogue branches and HUD widgets:

### 5.1 Static Dialogue Rules (`*.data.lua`)

```lua
local ccb = require("ccb")
local p, a = ccb.content.dialogue_predicates, ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GUARD", line = ccb.content.text("State your business."),
    replies = {
        {
            text = ccb.content.text("I brought the supply crate."),
            when = p.all { p.has_mission("MY_SUPPLY"), p.has_item("speaker", "my_crate") },
            actions = {
                a.remove_items("speaker", "my_crate"),
                a.finish_mission("MY_SUPPLY", { success = true }),
                a.notify_player(ccb.content.text("Supplies logged."), "good"),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

### 5.2 HUD Widget Conditions (`*.data.lua`)

```lua
local ccb = require("ccb")
local p, wc = ccb.content.dialogue_predicates, ccb.content.widget_conditions

ccb.content.define_widget {
    id = "my_thirst_widget", style = "text", separator = ": ", label = ccb.content.text("THIRST"),
    clauses = {
        {
            id = "dehydrated", text = ccb.content.text("Dehydrated"), color = "light_red",
            when = p.all { wc.compare("thirst", ">", 240), wc.compare("thirst", "<=", 520) },
        },
        {
            id = "day_sight", text = ccb.content.text("Clear"), color = "yellow",
            when = p.all { p.actor_state("speaker", "can_see"), p.conversation_state("daylight") },
        },
    },
}
```

- For custom readouts (`variable = "custom", custom_handler = "..."`), register a matching `ccb.runtime.handler` in `main.lua`.

---

## 6. Replace Math Formula Objects with Plain Lua Functions

JSON formula definitions are no longer needed: write internal helpers as normal Lua functions, and register spell/magic formulas with `ccb.runtime.handler`:

```lua
local ccb = require("ccb")
local MAX_INT32 = 2147483647

local function exp_for_level(level)
    local l = math.max(0, tonumber(level) or 0)
    return 86 * l * (l + 1)
end

ccb.runtime.handler("my_realm_exp_for_level", function(ctx)
    local level = (type(ctx) == "table" and (ctx.level or ctx.input)) or 0
    return math.min(MAX_INT32, math.max(0, exp_for_level(level)))
end)

ccb.content.define_spell {
    id = "my_qi_refining",
    exp_for_level_formula = "my_realm_exp_for_level",
}
```

- **Return bounds**: `failure_chance_formula` must return a finite number in `[0.0, 1.0]`. `get_level_formula`, `exp_for_level_formula`, and `casting_xp_formula` must return a finite value in `[0, 2147483647]`.

---

## 7. Recurring Tasks (`hooks.every`) & Legacy Save Migrations

### 7.1 Replace Old Recurring Loops

Keep `start_key`, `deact_key`, and `legacy_due_key` so older saves carry over their existing cooldown state without double-scheduling:

```lua
local hooks = require("ccb_hooks")

hooks.every {
    id = "my_mod:ambient.omen_tick",
    scope = "world",
    interval = 1800,
    start_key = "eoc_glob_started:EOC_MY_OMEN",
    deact_key = "eoc_deact:EOC_MY_OMEN",
}

hooks.every {
    id = "my_mod:aura.character_pulse",
    scope = "character",
    interval = 60,
    deact_key = "eoc_deact:EOC_MY_PULSE",
    legacy_due_key = "__ccb_recurring_1234567890",
}
```

- **`avatar_only` (optional)**: For character-scoped hooks, this **defaults to `true`**; set `avatar_only = false` to run for all characters.

### 7.2 Rewrite or Retire Old Queued Tasks on Save Load

In `migrations/task_handlers.lua` (required from `main.lua`), use `std.task_migrations` to redirect old pending tasks or silently drop removed ones:

```lua
local tm = require("std.task_migrations")

tm.migrate_task("my_mod", "eoc:EOC_OLD_TASK", "my_mod:domain.new_hook", {
    owner = "my_mod",
    map_args = function(args)
        return { pos = tm.parse_tripoint_if_string(args.pos), power = tonumber(args.power) or 1 }
    end,
})

tm.migrate_world_every("my_mod", "eoc_glob:EOC_MY_OMEN", "my_mod:ambient.omen_tick", nil, "my_mod")

tm.retire_tasks({ { "my_mod", "eoc:EOC_REMOVED_FEATURE" } })
```

### 7.3 Avoid Scheduling Duplicate Character Tasks

In events that may fire more than once (such as `character_ready`), scan `ccb.tasks.list("__ccb_hook_task", "character", 1024).items` before calling `hooks.schedule`:

```lua
local function has_hook_task(character, hook_id)
    local page = ccb.tasks.list("__ccb_hook_task", "character", 1024)
    local items = type(page) == "table" and page.items or {}
    local loc = type(character.locator) == "function" and character:locator() or character.locator
    local want_id = type(loc) == "table" and loc.stable_id or nil
    for i = 1, #items do
        local e = items[i]
        if type(e.payload) == "table" and e.payload.hook_id == hook_id
            and (want_id == nil or e.actor_character_id == want_id) then
            return true
        end
    end
    return false
end
```

- To silently drop a single old task without the helper wrapper, call `ccb.runtime.migrate_task_handler(old_owner, old_handler, nil)`.

> **Next steps:** Full `ccb_hooks` and `std.*` details live in the [Cross-Mod Hooks & Utilities Reference](../reference/native-hooks.md); static dialogue rules live in the [Declarative Dialogue & Widget Reference](../reference/declarative-dialogue.md).
