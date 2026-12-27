---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.native-hooks-migration
title: Legacy Mod Migration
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
translation_source_fingerprint: 7995ebb8724ea9c06ea082d3b0999abfc355d062d5b983b83750686c79f9ee82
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

# Legacy Mod Migration

Converting a large total-conversion or overhaul Mod (such as psionics, sorcery realms, cybernetics, or melee perk systems) into pure Lua involves much more than defining items. You need clean cross-Mod extension points, save-load-safe enchantment and magic formulas, martial-art lifecycle and technique handlers, declarative dialogue/HUD rules, and seamless migration for tasks queued in older saves.

This guide covers each subsystem's underlying mechanics, runnable Lua patterns, configuration fields, exact bounds, and save-compatibility rules.

---

## Splitting Migration Duties

Route each legacy callback mechanism to the CCB API designed for its lifecycle instead of funneling everything through global hooks:

| Legacy Pattern | Target CCB Mechanism | Lifecycle & Rationale |
| --- | --- | --- |
| Cross-Mod `"EOC_..."` dispatch or add-on override points | `require("ccb_hooks")` (`define` / `wrap` / `override` / `on`) | Registered during `main.lua` load; resolved by Mod dependency topology at `hooks_frozen` |
| Enchantment stat formulas, active conditions, magic progression/failure formulas | `ccb.runtime.handler` + `Enchantment` / `define_magic_type` / `define_spell` | Supports detached snapshot evaluation during save reconstruction with strict numeric bounds |
| Martial-art style triggers & technique condition/grapple/position callbacks | `ccb.runtime.handler` + `:on(phase, id)` / `set_martial_art_handler` / `define_technique` | Invoked synchronously by C++ combat phases with typed combat contexts |
| Static `talk_topic` branches & sidebar `widget` clauses | `dialogue_predicates`, `dialogue_actions`, `widget_conditions` in `*.data.lua` | Layered in Mod data order and evaluated natively with zero Lua boundary overhead |
| Pending `"eoc:..."` / `"eoc_glob:..."` timers in existing saves | `require("std.task_migrations")` (`ccb.runtime.migrate_task_handler`) | Rewrites or silently retires legacy queued tasks during save load before validation |

---

## Cross-Mod Hook Migration

### Defining and Optional Calls

Instead of invoking raw `"EOC_..."` strings across Mods, declare a typed hook during `main.lua` loading (before `hooks_frozen` fires):

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

-- Declare a cross-Mod action hook during main.lua load (before hooks_frozen); prefix must match this Mod
hooks.define {
    id = "my_mod:needs.reset_dream_counter",
    kind = "action",
    params = { actor = "creature?" }, -- Trailing "?" marks an optional live Creature handle
    run = function(p)
        -- Check :is_valid() before mutating entity storage in case the optional actor handle expired
        if p.actor and p.actor:is_valid() then
            ccb.services.variables.set(p.actor, "dream_counter", 0)
        end
        ccb.services.variables.set_global("dream_counter", 0)
        return true
    end,
}
```

When calling a hook owned by an optional companion Mod at runtime, pass `{ optional = true }` so sessions without that Mod do not raise an unknown-hook error:

```lua
local hooks = require("ccb_hooks")

-- Schedule after 1 turn (1 second); actor is persisted by stable ID and rebound when due
hooks.schedule(1, "my_mod:needs.reset_dream_counter", { actor = actor })

-- optional = true (defaults to false): returns nil from call and false from query when uninstalled
hooks.call("other_mod:compat.on_tick", { actor = actor }, { optional = true })
if hooks.query("other_mod:compat.can_activate", { actor = actor }, { optional = true }) then
    -- Runs only when the companion Mod is active and its query returns true
end
```

- **Canonical prefix rule**: `id` must match `<canonical_prefix>:<domain>.<action>` (`^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`), where `<canonical_prefix>` matches the defining Mod's official prefix (`ccb` uses `dda`; see [Hooks & Std Modules](../reference/native-hooks.md) for the full prefix table).
- **Three `kind` values**: `"action"` for state-changing operations (`hooks.call`), `"query"` for side-effect-free checks (`hooks.query`), and `"event"` for broadcast notifications (`hooks.on` / `hooks.emit`, with no `run` or `when`).
- **`{ optional = true }` timing**: Effective only after `hooks_frozen`—missing hooks return `nil` from `hooks.call` and `false` from `hooks.query`. Dispatching any hook before `hooks_frozen` always throws an error.

### Wrapping and Partial Overrides

When multiple add-on Mods customize the same rule (for example, portal-storm immunity checks), **prefer `hooks.wrap` over `hooks.override`**. Wrappers compose into an onion chain ordered by Mod dependency topology so sibling Mods never clobber one another:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- Compose an onion wrapper in Mod dependency order so sibling add-ons never overwrite each other
hooks.wrap("dda:portal_storm.condition_flag_portal_proof", function(next_fn, p)
    -- Delegate to the inner chain first; short-circuit if already false
    if next_fn(p) ~= true then
        return false
    end
    -- safe_id returns nil instead of throwing when an optional cross-Mod flag is absent
    local flag = std_var.safe_id("json_flag", "MAGICAL_MIND_PROTECTION")
    if p and p.actor and p.actor:is_valid() and flag then
        -- Check both r.ok and r.value == true to exempt protected characters cleanly
        local r = ccb.services.characters.has_flag(p.actor, flag)
        if r.ok and r.value == true then return false end
    end
    return true
end)
```

- **Controlling `next_fn(p)`**: You can short-circuit before calling `next_fn(p)`, post-filter its return value as shown above, or adjust fields on `p` before forwarding.
- **Sibling conflict detection**: If two unrelated sibling Mods both `override` the same hook, CCB logs a warning naming both Mods and recommending `hooks.wrap`. When `hooks.override(id, { when = ..., run = ... })` is appropriate in a downstream dependent Mod, you can supply only `run` or only `when`—the omitted half keeps the lower-priority provider's implementation.

### Side-Effect-Free Queries

Every `"query"` hook chain (including wrappers) and every `"action"` hook's `when` predicate executes under the native `purity_guard`:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- kind = "query" runs under purity_guard: RNG, messages, state writes, and task scheduling are blocked
hooks.define {
    id = "my_mod:mind.has_mind",
    kind = "query",
    params = { actor = "creature?", target = "creature?" },
    run = function(p)
        -- Inspect explicit target first, falling back to actor, and verify :is_valid()
        local who = p.target or p.actor
        if not who or not who:is_valid() then return false end
        local flag = std_var.safe_id("json_flag", "HAS_MIND")
        -- Require r.ok and boolean r.value == true so stale handles or absent flags return false
        local r = flag and ccb.services.characters.has_flag(who, flag)
        return r ~= nil and r.ok and r.value == true
    end,
}
```

- **Blocked side effects**: Calling `services.random.*`, `services.message*`, `services.variables.set*`, `ccb.state.*.set`, `ccb.tasks.*`, or `hooks.schedule` inside `hooks.query` immediately raises an error. Any helper that rolls RNG (such as computing a random next storm delay) must be declared as `kind = "action"`.

### Scheduled Hook Handles

When scheduling a delayed hook with `hooks.schedule(turns, hook_id, args?, opts?)`, **pass live `actor` and `target` handles and `TripointCoord` values directly inside `args`**:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:travel.arrive",
    kind = "action",
    params = { actor = "character?", target = "creature?", destination = "tripoint?" },
    run = function(p)
        -- Verify the rebound Character handle is still live and an abs_ms destination was supplied
        if not p.actor or not p.actor:is_valid() or not p.destination then
            return false
        end
        -- Check both res.ok (valid call) and res.value.accepted (native teleport_to_point succeeded)
        local res = ccb.services.relocation.teleport_character(p.actor, p.destination)
        return res.ok and res.value.accepted == true
    end,
}

-- Delay 30 turns (30 seconds): actor and target are persisted by stable identity and rebound on fire
-- hooks.schedule(30, "my_mod:travel.arrive", { actor = player, target = guide, destination = pos })
```

- **Automatic handle lifting**: `hooks.schedule` extracts `args.actor` into the native task's `actor` slot (defaulting `opts.scope` to `"character"`) and `args.target` into `opts.participants.target`, re-injecting fresh `GameHandle`s into `p.actor` and `p.target` when due.
- **Additional participant handles**: `GameHandle` values under keys other than `actor` and `target` inside `args` are rejected during save serialization. Pass extra handles explicitly via `opts = { participants = { escort = npc_handle } }`.

---

## Enchantment Formula Handlers

Legacy Mods often pack complex math formulas and trait/weather checks into `enchantment` definitions. When migrating enchantments, one engine lifecycle detail is paramount: **character save reconstruction runs before `world_ready`**—meaning the engine evaluates stat, speed, and carry-weight modifiers while loading a save before live world services or `ctx.speaker` handles exist!

CCB's `ccb.content.Enchantment` solves this through **declarative detached input snapshots**: you declare which stats, skills, spell levels, or character/environment facts an enchantment needs (`load_skills`, `load_spell_levels`, `load_character_inputs`), and the engine supplies detached snapshot tables in `ctx` during both save reconstruction and normal gameplay.

### Dynamic Value Modifiers

Adapted from `aftershock_exoplanet/shared_enchantment_values.lua`, this enchantment scales ranged bonus dynamically from the bearer's Intelligence and effective spell level:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Runs during save reconstruction before world_ready; read only detached ctx fields, never live services
ccb.runtime.handler("my_precog_range_add", function(ctx)
    -- Unknown spells report -1 in ctx.spell_levels; clamp at 0 before scaling
    local lvl = math.max(0, ctx.spell_levels["my_precog_aim"] or 0)
    local int_stat = (ctx.stats and ctx.stats.intelligence) or 8 -- Default baseline Intelligence = 8
    return 1 + (lvl * 0.25) * (int_stat / 8.0) -- Additive ranged bonus in map tiles
end)

content.add(content.Enchantment {
    id = "ENCH_MY_PRECOG_AIM",
    native_modifier_order = true, -- Evaluate handlers in native stat and damage slot order
}
    :value("RANGE", {
        add_handler = "my_precog_range_add",
        -- Passing load_skills = {} and load_spell_levels enables save-load detached evaluation
        load_skills = {},
        load_spell_levels = { "my_precog_aim" },
    })
    :value("MOVE_COST", { multiply = 0.1 }))
```

- **Enabling save-load evaluation**: Supplying `load_skills` (pass `{}` when you only need `ctx.stats`) or `load_spell_levels` on `:value(slot, opts)` (as well as `:incoming_damage`, `:melee_damage`, and `:post_armor_damage`) enables `add_handler` and `multiply_handler` during save reconstruction.
- **Callback input `ctx` (`CcbEnchantmentNumericInputs`)**:
    - `ctx.stats`: `{ strength, dexterity, intelligence, perception }` detached snapshot.
    - `ctx.skills`: `table<string, integer>` for skills listed in `load_skills`.
    - `ctx.spell_levels`: `table<string, integer>` for spells listed in `load_spell_levels` (`-1` when unknown).
    - `ctx.speaker`: Live `GameHandle` available **only after `world_ready`**. Keep numeric callbacks pure over detached inputs; share reusable numeric math across Mods via `ccb.runtime.call_number(handler_id, ...)`.
- **`native_modifier_order = true`**: Evaluates modifier handlers in the engine's standard stat and damage slot order. Note that setting `item_instance = true` (storing constant relic modifiers per item instance) rejects dynamic numeric and distance handlers.

### Activation and Vision Handlers

To gate an enchantment on worn flags, worn items, traits, or weather/daylight state, declare `condition_handler` alongside `load_character_inputs`:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Evaluate worn flags and outdoor state purely from detached ctx.character_inputs snapshots
ccb.runtime.handler("my_wears_active_cryosuit", function(ctx)
    local inp = ctx.character_inputs
    return inp ~= nil
        and inp.worn_flags["ACTIVE_CRYOSUIT"] == true
        and inp.environment.outside == true
end)

content.add(content.Enchantment {
    id = "ENCH_MY_CRYOSUIT_CLIMATE",
    name = content.text("Cryosuit Climate Shield"),
    has = "WORN", -- Active only while the host item is worn
    condition_handler = "my_wears_active_cryosuit",
    -- Explicitly request every character/environment fact read by condition_handler
    load_character_inputs = {
        worn_flags = { "ACTIVE_CRYOSUIT" },
        environment = { outside = true },
    },
}
    :value("CLIMATE_CONTROL_HEAT", { add = 75 })) -- Grants +75 warmth compensation units outdoors
```

- **Common `load_character_inputs` keys**: Opt into `stats`, `base_stats`, `physiology` (hunger, thirst, sleepiness, focus, perceived pain, body size), `mana`, `pain`, `morale`, `radiation`, `move_mode`, `armed`, `traits`, `active_traits`, `effects`, `effect_intensities`, `worn_items`, `worn_flags`, `wielded_flags`, `character_flags`, `character_variables`, `global_variables`, `nearby_monsters`, and `environment` (`daylight`, `outside`, `weather`, `season`, `moon_phase`, `terrain_flags`, `fields`, etc.).
- **Special sense vision (`:vision(opts)`)**: Supports `distance_handler` (numeric range in tiles), `condition_handler` (target detection predicate), and `target_inputs` (`species`, `flags`, `hostile`, `warm`, `line_of_sight`, etc., exposed on `ctx.target_inputs`).

---

## Spell and Magic Formulas

Legacy JSON formula objects on `magic_type` and `spell` are replaced by named `ccb.runtime.handler` callbacks. Resolution follows a three-tier fallback chain: **per-spell handler (`define_spell` / `Spell`) → magic-type handler (`define_magic_type` / `MagicType`) → built-in engine default**.

```lua
local ccb = require("ccb")
local MAX_INT32 = 2147483647 -- Progression formulas must return finite values in [0, 2147483647]

ccb.runtime.handler("my_realm_exp_for_level", function(ctx)
    local l = math.max(0, tonumber(ctx.level or ctx.input) or 0)
    return math.min(MAX_INT32, math.floor(86 * l * (l + 1)))
end)

ccb.runtime.handler("my_realm_level_for_exp", function(ctx)
    -- Inverse curve mapping accumulated XP back to a non-negative integer spell level
    local xp = math.max(0, tonumber(ctx.experience or ctx.input) or 0)
    local lvl = math.floor((math.sqrt(1 + (4 * xp) / 86) - 1) / 2)
    return math.min(MAX_INT32, math.max(0, lvl))
end)

ccb.runtime.handler("my_realm_fail_chance", function(ctx)
    -- Verify ctx.caster:is_valid() and snap.ok before reading pain (defaults to 0 when absent)
    local snap = (ctx.caster and ctx.caster:is_valid())
        and ccb.services.characters.snapshot(ctx.caster) or nil
    local pain = (snap and snap.ok and snap.value.pain) or 0
    -- Failure chance must be clamped strictly to [0.0, 1.0]
    return math.min(1.0, math.max(0.0, pain * 0.01))
end)
```

Bind the handlers onto your magic system in `*.data.lua`:

```lua
local ccb = require("ccb")

-- Register the magic system in ordered *.data.lua; level and XP formulas must be paired
ccb.content.define_magic_type {
    id = "my_qi_realm",
    energy_source = "MANA",
    get_level_formula = "my_realm_level_for_exp",
    exp_for_level_formula = "my_realm_exp_for_level",
    failure_chance_formula = "my_realm_fail_chance",
    failure_cost_fraction = 0.25,      -- Pay 25% of mana cost on a failed cast (defaults to 0)
    failure_experience_fraction = 0.2, -- Award 20% of casting XP on failure (engine default is 0.2)
}
```

- **Formula and failure slots**:
    - `get_level_formula` and `exp_for_level_formula` (paired via `:progression(level_h, exp_h)` on the `MagicType` builder): receive `phase = "level_for_experience"` (`ctx.experience`) and `phase = "experience_for_level"` (`ctx.level`) respectively, and must return a finite non-negative number in `[0, 2147483647]`.
    - `casting_xp_formula` (builder `:casting_experience(id)`): receives `{ magic_type_id, spell_id, phase = "casting_experience", input, caster }` and returns a finite value in `[0, 2147483647]`.
    - `failure_chance_formula` (builder `:failure_chance(id)`): receives `phase = "failure_chance"` and **must return a finite number clamped to `[0.0, 1.0]`**.
    - Failure penalties & backlash: `define_magic_type` accepts static `failure_cost_fraction` (default `0`) and `failure_experience_fraction` (default `0.2`), while the `MagicType` builder also supports dynamic `:failure_cost(id)` and `:failure_experience(id)` handlers. Post-failure side effects bind to `on_failure` (receiving `{ magic_type_id, spell_id, caster }`).

---

## Martial Art Phase Handlers

Combat Mods that previously wired dodge, block, pause, and kill triggers through scattered EOCs now bind directly to martial-art lifecycle phases and typed technique callbacks.

### Eleven Style Lifecycle Phases

Immediately after applying native buffs for a phase, the engine invokes your phase handler with `CcbMartialArtPhaseContext` (`{ martial_art_id, phase, character }`):

```lua
local ccb = require("ccb")

-- Register the phase handler in main.lua; runs synchronously after native dodge buffs apply
ccb.runtime.handler("my_style_on_dodge", function(ctx)
    -- Confirm ctx.character is still valid, then grant a 2-turn (2-second) riposte poise effect
    if not ctx.character or not ctx.character:is_valid() then return end
    local eff = ccb.services.types.id("effect", "my_riposte_poise")
    ccb.services.effects.add(ctx.character, eff, ccb.services.time.duration(2, "turn"))
end)

-- Option A: Attach to an already loaded style inside *.data.lua
-- ccb.content.set_martial_art_handler("style_my_duelist", "dodge", "my_style_on_dodge")

-- Option B: Chain directly on the MartialArt builder in main.lua
-- ccb.content.MartialArt({ id = "style_my_duelist", name = "Duelist" }):on("dodge", "my_style_on_dodge")
```

- **All 11 `CcbMartialArtPhase` names**: `"static"` (passive tick check), `"move"`, `"pause"`, `"hit"`, `"attack"`, `"dodge"`, `"block"`, `"gethit"`, `"miss"`, `"crit"`, and `"kill"`.

### Technique Combat Callbacks

Techniques defined via `ccb.content.define_technique` in `*.data.lua` (or `ccb.content.Technique` in `main.lua`) expose dedicated eligibility, application, and tactical plan callbacks:

```lua
local ccb = require("ccb")

-- Eligibility check: reject targets >1 size tier larger or targets already stunned
ccb.runtime.handler("my_allow_stagger_strike", function(combat)
    if combat.attacker_size + 1 < combat.target_size then return false end
    if not combat.target or not combat.target:is_valid() then return false end
    local stunned = ccb.services.types.id("effect", "stunned")
    -- Check r.ok and r.value so we do not waste stagger strikes on already-stunned foes
    local r = ccb.services.effects.has(combat.target, stunned)
    return not (r.ok and r.value == true)
end)

-- Post-hit hook: knock back 1 tile and stun for 1 turn on the final hit if target is still alive
ccb.runtime.handler("my_apply_stagger_strike", function(app)
    if app.repeat_index == app.repeat_count and app.target and app.target:is_valid() then
        ccb.services.characters.knockback(app.target, { force = 1, stun = 1 })
    end
end)
```

Reference those handlers from your ordered technique definition:

```lua
local ccb = require("ccb")

-- Define the melee technique in *.data.lua and wire both named runtime handler IDs
ccb.content.define_technique {
    id = "tec_my_stagger_strike",
    name = ccb.content.text("Stagger Strike"),
    melee_allowed = true,
    weighting = 2, -- Selection weight = 2 (defaults to 1 when omitted)
    when = "my_allow_stagger_strike",
    on_apply = "my_apply_stagger_strike",
}
```

- **Technique callback slots**:
    - `when` (`define_technique` and `effects[i].when`): Evaluated against a target with `CcbTechniqueCombatContext` (`attacker`, `target`, `attacker_size`, `target_size`, `attacker_strength`, `target_grab_strength`, `target_bodytype`), returning `boolean`.
    - `active_when` (`Technique` builder): Evaluates manual/automatic activation across phases `'menu'|'start'|'continue'|'target'` using `CcbTechniqueConditionPayload`, returning `boolean`.
    - `on_apply`: Runs after each repetition's native effects with `CcbTechniqueApplicationContext` (`technique_id`, `attacker`, `target`, `repeat_index`, `repeat_count`, `total_damage?`, `weapon_id?`).
    - Tactical planners: `cooldown_duration` (`CcbTechniqueCooldownPayload`), `charge_damage` (mounted-charge multiplier clamped to `1..max_multiplier`), `grapple_plan` (`CcbTechniqueGrapplePayload -> CcbTechniqueGrapplePlan`), and `position_plan` (`CcbTechniquePositionPayload -> CcbTechniquePositionPlan` for adjacent tile/door/window breaches).

---

## Declarative Dialogue and Widgets

### Static Dialogue Rules

Inside `*.data.lua`, replace JSON `talk_topic` EOC predicates and effects with `ccb.content.dialogue_predicates` and `ccb.content.dialogue_actions`:

```lua
local ccb = require("ccb")
-- Evaluated directly by C++ during ordered *.data.lua dialogue without Lua callback overhead
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_OUTPOST_GUARD",
    line = ccb.content.text("Present your pass and supply crate."),
    replies = {
        {
            text = ccb.content.text("Here is the supply crate."),
            -- p.all short-circuits in order: player ("speaker") must own the mission and carry the crate
            when = p.all { p.has_mission("MY_SUPPLY"), p.has_item("speaker", "my_crate") },
            actions = {
                -- Remove matching crates, conclude the mission as succeeded, and log a "good" notice
                a.remove_items("speaker", "my_crate"),
                a.finish_mission("MY_SUPPLY", { success = true }),
                a.notify_player(ccb.content.text("Supplies logged."), "good"),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

### Sidebar Widget Clauses

Sidebar HUD widgets (`define_widget`) combine `ccb.content.widget_conditions` (`compare` and `test`) with `dialogue_predicates`:

```lua
local ccb = require("ccb")
local p, wc = ccb.content.dialogue_predicates, ccb.content.widget_conditions

-- Define a text sidebar widget in *.data.lua; C++ renders the first clause whose when rule matches
ccb.content.define_widget {
    id = "my_hydration_widget", style = "text", separator = ": ",
    label = ccb.content.text("HYDRATION"),
    clauses = {
        {
            id = "parched", text = ccb.content.text("Dehydrated"), color = "light_red",
            -- Warn when native thirst reading falls within (240, 520]
            when = p.all { wc.compare("thirst", ">", 240), wc.compare("thirst", "<=", 520) },
        },
        {
            id = "clear_day", text = ccb.content.text("Clear Sight"), color = "yellow",
            -- Combine actor sight state on the avatar ("speaker") with daylight state
            when = p.all { p.actor_state("speaker", "can_see"), p.conversation_state("daylight") },
        },
    },
}
```

- **Custom numeric meters**: When the 22 built-in `WidgetReading` metrics aren't enough, set `variable = "custom", custom_handler = "my_widget_meter"` and register a matching `ccb.runtime.handler` in `main.lua` receiving `{ avatar, widget }` and returning `{ value = integer, minimum?, normal_minimum?, normal_maximum?, maximum? }` (pass `INT_MIN` and `INT_MAX` together when there is no normal band). Full reading lists appear in [Dialogue Conditions & Actions](../reference/declarative-dialogue.md).

---

## Recurring Hooks and Save Rescue

### Carrying Over Recurring Loops

When replacing legacy recurring EOCs with `hooks.every`, preserve `start_key`, `deact_key`, and `legacy_due_key` so players upgrading mid-playthrough keep their existing cooldown progress and deactivation flags without double-scheduling:

```lua
local hooks = require("ccb_hooks")

-- World recurring loop every 1800 turns (30 minutes);
-- preserving start_key and deact_key prevents duplicate timers and honors saved deactivation flags
hooks.every {
    id = "my_mod:ambient.omen_tick",
    scope = "world",
    interval = 1800,
    start_key = "eoc_glob_started:EOC_MY_OMEN",
    deact_key = "eoc_deact:EOC_MY_OMEN",
}

-- Character recurring loop every 60 turns (1 minute);
-- avatar_only defaults to true (skips NPCs), and legacy_due_key adopts saved due-turn progress
hooks.every {
    id = "my_mod:aura.character_pulse",
    scope = "character",
    interval = 60,
    deact_key = "eoc_deact:EOC_MY_PULSE",
    legacy_due_key = "__ccb_recurring_1234567890",
    avatar_only = true,
}
```

- **`scope = "world"` options**: `start_key` prevents duplicate scheduling on every `world_ready`; `deact_key` halts rescheduling whenever that key is truthy (`true`, `"1"`, `"true"`, or non-zero number) in `ccb.state.world` or global native variables; `stop_when = function(p) ... end` adds a dynamic termination check, and `args = { ... }` supplies static payload fields.
- **`scope = "character"` options**: `interval` accepts either a positive integer or `function(p) return turns end`; `avatar_only` **defaults to `true`** (set `avatar_only = false` to run on NPCs too); `legacy_due_key` adopts saved `__ccb_recurring_<uint64>` due turns seamlessly.

### Rewriting Queued Save Tasks

Existing saves may still contain pending `"eoc:..."` or `"eoc_glob:..."` tasks. Create `migrations/task_handlers.lua` (and `require` it from `main.lua`) using `std.task_migrations` to redirect live tasks or silently retire deleted ones on load:

```lua
local tm = require("std.task_migrations")

-- Rewrite pending one-shot EOC tasks during save load before validation, normalizing string coords
tm.migrate_task("my_mod", "eoc:EOC_OLD_HACK_UNLOCK", "my_mod:hacking.unlock_door", {
    owner = "my_mod",
    map_args = function(args)
        return {
            furn_pos = tm.parse_tripoint_if_string(args.furn_pos), -- "(x, y, z)" -> tripoint_abs_ms
            difficulty = tonumber(args.difficulty) or 1,           -- Default difficulty fallback = 1
        }
    end,
})

-- Redirect queued legacy world-recurring EOC timers onto the new hooks.every target
tm.migrate_world_every("my_mod", "eoc_glob:EOC_MY_OMEN", "my_mod:ambient.omen_tick", nil, "my_mod")

-- Silently drop deleted legacy task IDs on load without showing missing-handler warnings
tm.retire_tasks({
    { "my_mod", "eoc:EOC_REMOVED_LEGACY_EVENT" },
})
```

- **Payload flattening & coordinate parsing**: `tm.migrate_task` automatically flattens legacy `task.payload.vars` entries before calling `map_args(args, task)`. Convert legacy `"(120, -45, 0)"` strings into typed `tripoint_abs_ms` values with `tm.parse_tripoint_if_string`.
- **Silent retirement**: Always list deleted task handlers in `tm.retire_tasks` (which calls `ccb.runtime.migrate_task_handler(old_owner, old_handler, nil)` under the hood) so players loading older saves never see missing-handler warnings. Note that core `dda` tasks used `"ccb"` as their `old_owner`.

### Deduplicating Character Tasks

Before calling `hooks.schedule` inside events that fire on every reload (such as `character_ready`), scan `ccb.tasks.list("__ccb_hook_task", "character", 1024)` to ensure the character does not already own a pending task for that `hook_id`:

```lua
local ccb = require("ccb")

local function has_pending_hook_task(character, hook_id)
    -- Verify character:is_valid() before extracting its save-stable character ID via :locator()
    if not character or not character:is_valid() then return false end
    local page = ccb.tasks.list("__ccb_hook_task", "character", 1024) -- Inspect up to 1024 queued hook tasks
    local items = type(page) == "table" and page.items or {}
    local loc = character:locator()
    local want_id = type(loc) == "table" and loc.stable_id or nil
    for i = 1, #items do
        local e = items[i]
        -- Match both hook_id and actor_character_id so co-op players never collide
        if type(e.payload) == "table" and e.payload.hook_id == hook_id
            and (want_id == nil or e.actor_character_id == want_id) then
            return true
        end
    end
    return false
end
```

> **Where to go next**: See [Hooks & Std Modules](../reference/native-hooks.md) for every function in `ccb_hooks`, `std.table`, `std.math`, `std.variables`, and `std.task_migrations`, or see [Dialogue Conditions & Actions](../reference/declarative-dialogue.md) for all 18 predicates and 24 actions.
