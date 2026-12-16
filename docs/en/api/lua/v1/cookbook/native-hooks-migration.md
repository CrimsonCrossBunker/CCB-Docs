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
verified_commit: 6fcb4dc9389451a22f23a1322134ce9b4a416300
verified_at: '2026-12-16'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d5e58d6ecabd12b4b30ea91ec1440ffd6ee5bf8da4b90726be8fa6796c607abf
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6fcb4dc9389451a22f23a1322134ce9b4a416300
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/ccb_hooks.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/std/task_migrations.lua
- path: data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- path: data/mods/aftershock_exoplanet/jmath.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/aftershock_exoplanet/jmath.lua
- path: data/mods/Isolation-Protocol/Player/sorcery.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/Isolation-Protocol/Player/sorcery.data.lua
- path: data/mods/immortal_path/magic/realms.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/immortal_path/magic/realms.data.lua
- path: data/mods/TEST_DATA/widgets.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/TEST_DATA/widgets.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.native-hooks-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.native-hooks-migration%0ALanguage%3A+en%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook: Migrating Mods to Native Hooks, Typed Rules & Formula Handlers

This guide walks Mod authors through migrating legacy CDDA/EOC behaviors, JSON dialogue/widget rules, `jmath` expressions, and existing savegame tasks onto pure Lua-first Platform v1 (`require("ccb")` and `require("ccb_hooks")`).

## 1. Replacing EOCs with `ccb_hooks`

Previously, Mods triggered behaviors by string ID (`"EOC_..."` or `"eoc:..."`). In Platform v1, cross-Mod extension points use canonical Hook IDs registered during `main.lua` evaluation before `hooks_frozen`:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "dda:character_needs.reset_dream_counter",
    kind = "action",
    params = { actor = "creature?" },
    run = function(_)
        ccb.services.variables.set_global("dream_counter", 0)
        return true
    end,
}
```

Any loaded Mod can invoke or schedule it directly, or guard optional sibling hooks with `{ optional = true }`:

```lua
local hooks = require("ccb_hooks")

hooks.schedule(1, "dda:character_needs.reset_dream_counter")

-- Safely call or query an optional extension point after hooks_frozen
-- (`my_mod:` below is an illustrative placeholder prefix for a 3rd-party Mod):
hooks.call("my_mod:compat.on_tick", { actor = actor }, { optional = true })
if hooks.query("my_mod:compat.can_activate", { actor = actor }, { optional = true }) then
    -- enabled when an optional expansion provides this hook
end
```

For domain callbacks attached to game content (`define_spell` `impact_handler` / `:lua_impact`, `Terrain:on_examine` / `Furniture:on_examine`, `Item:on_use` / `on_tick` / `on_consume`, `AddictionType:tick_policy`, `VehiclePart.on_activate`, `OvermapTerrain.{on_entry, on_exit}`, and `Snippet` `on_examine`), register a named `ccb.runtime.handler` in `main.lua` (or a required module) and forward to `hooks.call` if other Mods should wrap or override it.

## 2. Option A Handle Lifting & Typed Coordinates in `hooks.schedule`

Pass live `actor` / `target` handles and typed `TripointCoord` values directly in `hooks.schedule`'s `args` table instead of serializing coordinates to strings or routing through table side-channels:

```lua
hooks.schedule(travel_turns, "dda:refugee_factions.nunez_travel_to_tacoma", {
    actor = actor_handle,                  -- Automatically lifted into opts.actor and restored as p.actor
    target = npc_handle,                   -- Automatically lifted into opts.participants.target and restored as p.target
    refcenter_nunez_departure = dep_pos,   -- TripointCoord preserved in clean_args
    tacoma_nunez_trailer_arrive = arr_pos, -- TripointCoord preserved in clean_args
})
```

And declare those lifted fields in the target Hook's `params`:

```lua
hooks.define {
    id = "dda:refugee_factions.nunez_travel_to_tacoma",
    kind = "action",
    params = {
        actor = "character?",
        target = "creature?",
        refcenter_nunez_departure = "tripoint|string?",
        tacoma_nunez_trailer_arrive = "tripoint|string?",
    },
    run = function(p)
        -- p.actor, p.target, and both TripointCoord positions are intact
        return true
    end,
}
```

## 3. Composing Mods with `wrap`, Partial `override`, & `hooks.query`

Prefer `hooks.wrap` when adding modifiers so dependent Mods compose cleanly without overwriting each other:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- Real DDA query hook (`data/mods/dda/logic/portal_storm_core.lua`) wrapped
-- by dependent Mods (e.g., MindOverMatter and Xedra_Evolved) without overwriting
-- each other's portal-storm immunity checks:
hooks.wrap("dda:portal_storm.condition_flag_portal_proof", function(next_fn, p)
    if next_fn(p) ~= true then
        return false
    end
    local actor = p and p.actor or nil
    local flag = std_var.safe_id("json_flag", "MAGICAL_MIND_PROTECTION")
    if actor and flag then
        local r = ccb.services.characters.has_flag(actor, flag)
        if r.ok and r.value == true then
            return false
        end
    end
    return true
end)
```

Keep `"query"` hooks and `"action"` `when` functions strictly pure (`purity_guard` forbids random rolls, UI messages, variable/state mutations, and `hooks.schedule`):

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- Real MindOverMatter query hook (`data/mods/MindOverMatter/logic/telepathy.lua`):
hooks.define {
    id = "mom:telepathy.has_mind",
    kind = "query",
    params = { actor = "creature?", target = "creature?" },
    run = function(p)
        local who = p.target or p.actor
        if not who then
            return false
        end
        local immune_flag = std_var.safe_id("json_flag", "TEEP_IMMUNE")
        local immune_eff = std_var.safe_id("effect", "eff_monster_immune_to_telepathy")
        local flag_r = immune_flag and ccb.services.characters.has_flag(who, immune_flag)
        local eff_r = immune_eff and ccb.services.effects.has(who, immune_eff)
        if (flag_r and flag_r.ok and flag_r.value) or (eff_r and eff_r.ok and eff_r.value) then
            return false
        end
        local has_mind = std_var.safe_id("json_flag", "HAS_MIND")
        local mind_r = has_mind and ccb.services.characters.has_flag(who, has_mind)
        return mind_r ~= nil and mind_r.ok and mind_r.value == true
    end,
}
```

## 4. Migrating Legacy Dialogue & Widget Rules

Replace legacy JSON `"condition"`, `"effect"`, `"math"`, and `"roll_contested"` rules on `talk_topic`, `mission_definition`, `widget`, `technique`, `monster_attack`, and `faction`/`npc_class` with ordered `*.data.lua` builders (`dialogue_predicates.*`, `dialogue_actions.*`, `widget_conditions.{compare, test}`) and/or named `ccb.runtime.handler` predicates:

**Dialogue topic & mission rules (`*.data.lua`):**

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_EXAMPLE_GUARD",
    line = ccb.content.text("State your business."),
    replies = {
        {
            text = ccb.content.text("I brought the supplies."),
            when = p.all {
                p.has_mission("EXAMPLE_SUPPLY_MISSION"),
                p.has_item("speaker", "example_crate"),
            },
            actions = {
                a.remove_items("speaker", "example_crate"),
                a.finish_mission("EXAMPLE_SUPPLY_MISSION", { success = true }),
                a.notify_player(ccb.content.text("Delivery accepted."), "good"),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

**Widget conditions & custom gauges (`*.data.lua` + `ccb.runtime.handler`):**

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local wc = ccb.content.widget_conditions

ccb.content.define_widget {
    id = "example_thirst_widget",
    style = "text",
    separator = ": ",
    label = ccb.content.text("THIRST"),
    clauses = {
        {
            id = "dehydrated",
            text = ccb.content.text("Dehydrated"),
            color = "light_red",
            when = p.all { wc.compare("thirst", ">", 240), wc.compare("thirst", "<=", 520) },
        },
        {
            id = "day_sight",
            text = ccb.content.text("Clear"),
            color = "yellow",
            when = p.all { p.actor_state("speaker", "can_see"), p.conversation_state("daylight") },
        },
    },
}
```

For `technique.when`, `monster_attack.when`, `faction` / `shopkeeper_*` `condition_handler`, `mutation:reflex`, and custom widget ranges (`variable = "custom", custom_handler = "..."`), register the predicate/evaluator with `ccb.runtime.handler` in `main.lua` or a `require`d module and reference its handler ID string from the data definition.

## 5. Migrating `jmath` / `MathFunction` to Native Lua & Formula Handlers

Convert every legacy `jmath` expression into normal Lua functions inside your Mod's modules, and bind magic-type or per-spell formulas directly via `ccb.runtime.handler`:

```lua
local ccb = require("ccb")
local M = {}

local MAX_INT32 = 2147483647

function M.realm_exp_for_level(level)
    local l = math.max(0, tonumber(level) or 0)
    return 86 * l * (l + 1)
end

function M.realm_get_level(experience)
    local exp = math.max(0, tonumber(experience) or 0)
    return math.max(0, math.floor((-86 + math.sqrt(7396 + 344 * exp)) / 172))
end

ccb.runtime.handler("immortal_path_realm_exp_for_level", function(ctx)
    local level = (type(ctx) == "table" and (ctx.level or ctx.input)) or 0
    return math.min(MAX_INT32, math.max(0, M.realm_exp_for_level(level)))
end)

ccb.runtime.handler("immortal_path_realm_get_level", function(ctx)
    local exp = (type(ctx) == "table" and (ctx.experience or ctx.input)) or 0
    return math.min(MAX_INT32, math.max(0, M.realm_get_level(exp)))
end)

return M
```

> **Numeric domain requirements**: `failure_chance_formula` must return a finite number clamped to `[0.0, 1.0]`. Progression and XP handlers (`get_level_formula`, `exp_for_level_formula`, `casting_xp_formula`) must return a finite number inside `[0, INT_MAX]`.

Reference the handler ID directly from `define_magic_type` or `define_spell`:

```lua
ccb.content.define_spell {
    id = "realm_qi_refining",
    -- ...
    get_level_formula = "immortal_path_realm_get_level",
    exp_for_level_formula = "immortal_path_realm_exp_for_level",
}
```

## 6. Recurring Timers (`hooks.every`) & Savegame Task Migration

Replace old `eoc_glob:*` / `eoc_rec:*` timers with `hooks.every`, keeping `start_key`, `deact_key`, and `legacy_due_key` intact so existing saves preserve cooldowns and one-time activation state:

```lua
-- Illustrative 3rd-party Mod examples (`my_mod:` placeholder prefix):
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

Inside `data/mods/<mod>/migrations/task_handlers.lua` (required by `main.lua`), register save-load task rewrites and silent retirements using `std.task_migrations` (or directly via `ccb.runtime.migrate_task_handler`):

```lua
local ccb = require("ccb")
local task_migrations = require("std.task_migrations")

-- Rewrite a saved legacy EOC task into a __ccb_hook_task targeting a Hook ID
task_migrations.migrate_task("my_mod", "eoc:EOC_OLD_TASK", "my_mod:domain.new_hook", {
    owner = "my_mod",
    map_args = function(args)
        return {
            pos = task_migrations.parse_tripoint_if_string(args.pos),
            power = tonumber(args.power) or 1,
        }
    end,
})

-- Rewrite a legacy world recurring timer with __ccb_every_tick = true
task_migrations.migrate_world_every(
    "my_mod",
    "eoc_glob:EOC_MY_OMEN",
    "my_mod:ambient.omen_tick",
    nil,
    "my_mod"
)

-- Silently drop deleted legacy handlers from saves without warning popups
task_migrations.retire_tasks({
    { "my_mod", "eoc:EOC_REMOVED_FEATURE" },
})

-- Or equivalently via the raw platform API:
ccb.runtime.migrate_task_handler("my_mod", "eoc:EOC_ANOTHER_REMOVED_TASK", nil)
```

## 7. Hookifying Standalone Procedural Events & Timers (L5)

When converting a Mod's standalone event listeners (`ccb.runtime.on` / `ccb.runtime.hook`) and delayed timers (`ccb.tasks.after*`) onto `ccb_hooks`, follow three steps:

1. **Define typed hooks and keep thin runtime bridges**:
   Wrap the core logic in `hooks.define` with an explicit `params` schema, and forward the native event listener to `hooks.call`:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

-- Real innawood Hook wrapping DDA's portal storm escalation (`data/mods/innawood/portal_storm_strength.lua`):
hooks.define {
    id = "innawood:portal_storm.worsen",
    kind = "action",
    params = { actor = "character?" },
    run = function()
        -- custom storm escalation logic
        return true
    end,
}

-- Use hooks.wrap (not hooks.override) on shared dda:portal_storm.* hooks
-- so sibling Mods compose without conflict warnings:
hooks.wrap("dda:portal_storm.worsen", function(_, p)
    return hooks.call("innawood:portal_storm.worsen", { actor = p and p.actor or nil })
end)
```

2. **Convert delayed tasks to `hooks.schedule` and deduplicate via `ccb.tasks.list`**:
   Pass `{ actor = character, ... }` directly to `hooks.schedule` (Option A automatically lifts `actor` into `opts.actor` and selects `scope = "character"`). When checking whether a character timer is already queued on `character_ready`, inspect `ccb.tasks.list("__ccb_hook_task", "character", 1024).items`:

```lua
local function has_scheduled_hook(character, hook_id)
    local page = ccb.tasks.list("__ccb_hook_task", "character", 1024)
    local items = type(page) == "table" and page.items or nil
    if type(items) ~= "table" then
        return false
    end
    local loc = character and character.locator
    if type(loc) == "function" then
        loc = character:locator()
    end
    local want_id = type(loc) == "table" and loc.stable_id or nil
    for i = 1, #items do
        local entry = items[i]
        local payload = entry and entry.payload
        if type(payload) == "table" and payload.hook_id == hook_id
            and (want_id == nil or entry.actor_character_id == want_id) then
            return true
        end
    end
    return false
end

if not has_scheduled_hook(character, "innawood:portal_storm.milder_storms_due") then
    hooks.schedule(1, "innawood:portal_storm.milder_storms_due", { actor = character })
end
```

3. **Register savegame task migrations in `migrations/task_handlers.lua`**:
   Ensure every retired `ccb.tasks.after*` handler name maps cleanly to its new Hook ID under the Mod's exact runtime `mod_id` (`"ccb"` for `dda`, `"innawood"` for `innawood`, etc.), and `require("migrations.task_handlers")` from `main.lua`:

```lua
local task_migrations = require("std.task_migrations")

-- Real L5 migrations (data/mods/dda/migrations/task_handlers.lua, owner "ccb"):
task_migrations.migrate_task("ccb", "portal_storm_end_due", "dda:portal_storm.end_due")
task_migrations.migrate_task("ccb", "lixa_unfold_hallway", "dda:lixa_hallway.unfold_hallway")
task_migrations.migrate_task("ccb", "finish_isherwood_wall", "dda:mission_construction.finish_isherwood_wall")

-- Real non-dda L5 migration (data/mods/innawood/migrations/task_handlers.lua, owner "innawood"):
task_migrations.migrate_task("innawood", "innawood_milder_portal_storms_due", "innawood:portal_storm.milder_storms_due")
```
