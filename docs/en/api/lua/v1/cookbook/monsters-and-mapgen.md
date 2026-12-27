---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.monsters-and-mapgen
title: Monsters, Loot & Mapgen
language: en
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/content/monsters_and_ai.lua
- data/mods/Lua_First_Example/content/environment_and_emissions.lua
- data/mods/dda/exodii_crash_mapgen.lua
source_symbols:
- define_monster
- define_monster_attack
- extend_item_group
- add_nested_mapgen
source_queries:
- on_postprocess
- spawns
- ScriptMapgenContext
source_fingerprint: 1794317f08f3005114749f31945c7b5eade3ac144f73234adc8d05796c9a94f8
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ebdad47725df25e4107403853757d22603f87e132f54c0d2d995c2e981bc1141
prerequisites:
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/monsters-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/monsters-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/monsters_and_ai.lua
- path: data/mods/Lua_First_Example/content/environment_and_emissions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/environment_and_emissions.lua
- path: data/mods/dda/exodii_crash_mapgen.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/exodii_crash_mapgen.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.monsters-and-mapgen%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.monsters-and-mapgen%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monsters, Loot & Mapgen

Bringing new encounters into CCB involves four cooperating subsystems: **monster and faction prototypes**, **monster and item spawn groups**, **static or scripted map generation**, and **live runtime spawn services**. This guide explains how each subsystem resolves inside the engine, its exact probability and coordinate math, all key builder options and defaults, and how to combine them without conflicting with vanilla or other Mods.

---

## Loading Stages & Roles

CCB separates static data registration from live world mutation. Calling an API in the wrong stage fails closed:

| Stage & File | Primary Entrypoints | Scope & Transactional Rules |
| --- | --- | --- |
| Ordered data load `*.data.lua` | `content.define_monster`, `define_monster_attack`, `define_mapgen_palette`, `define_mapgen` | Registers large static catalogs, proportional `copy_from` inheritance, evolution chains, and ASCII map layouts in Mod load order. |
| Script bootstrap `main.lua` | `content.Monster`, `MonsterAttack`, `MonsterGroup`, `ItemGroup`, `add_nested_mapgen`, `add_update_mapgen` | Stages fluent builders committed atomically via `content.add` or `extend_item_group`; any validation error rolls back the entire Mod transaction. |
| Live world `world_ready` onward | `ccb.services.mapgen`, `ccb.services.spawns`, `ccb.services.monsters` | Dynamically spawns monsters and NPCs, mutates live monster disposition, or applies transactional map updates to overmap tiles. |

Every fluent builder (such as `content.Monster { ... }`) lives purely in Lua memory until passed to `content.add(...)`. Definitions staged earlier in the same Mod transaction—such as a custom `Species`, `MonsterFaction`, `Harvest`, or `MonsterAttack`—can be referenced immediately by monsters in the same transaction. Full builder signatures live in the [Content Builders Reference](../reference/content.md).

---

## Monster Prototypes & Stats

A monster prototype combines shared taxonomy (`Species` and `MonsterFaction`) with body stats, senses, damage-type armor, and harvest tables.

### Species & Monster Factions

A `Species` provides shared flags, bleed fields, and morale triggers for an entire family of creatures, while a `MonsterFaction` controls default hostility toward humans, bots, and rival monster groups.

```lua
local ccb = require("ccb")
local content = ccb.content

-- Define a robotic species: bleeds defaults to "fd_null" (no blood), angered when hurt, fears fire
local sp = content.Species { id = "MY_SYNTH_GUARD", footsteps = "a quiet servo hum.", bleeds = "fd_null" }
sp:flag("ELECTRONIC"):anger("HURT"):fear("FIRE")
content.add(sp)

-- Define a monster faction inheriting unspecified relations from passive_machine
local fac = content.MonsterFaction { id = "my_fac_sentry", base = "passive_machine" }
fac:attitude("friendly", "my_fac_sentry"):attitude("friendly", "bot"):attitude("neutral", "human")
content.add(fac)
```

Key `Species` and `MonsterFaction` rules:

- **`Species` options**: `id` is required; `footsteps` sets the sound description heard by players out of sight and defaults to `"footsteps."`; `bleeds` specifies the native field ID spilled on injury and defaults to `"fd_null"` (no blood).
- **Inherited species triggers**: `:flag(flag_id)` grants a `MonsterFlag` to every member of the species. `:anger(trigger)`, `:fear(trigger)`, and `:placate(trigger)` accept the 12 native trigger enums: `'STALK'`, `'PLAYER_WEAK'`, `'PLAYER_CLOSE'`, `'HOSTILE_SEEN'`, `'HURT'`, `'FIRE'`, `'FRIEND_DIED'`, `'FRIEND_ATTACKED'`, `'SOUND'`, `'PLAYER_NEAR_BABY'`, `'MATING_SEASON'`, and `'BRIGHT_LIGHT'`.
- **`MonsterFaction` inheritance**: `base` (optional) names an existing `MonsterFaction` from which unspecified attitudes are inherited, defaulting to the engine's sentinel root faction. `:attitude(kind, target)` overrides the direct relation toward `target` using `'friendly'`, `'neutral'`, `'by_mood'` (hostile only when anger exceeds threshold), or `'hate'` (attack on sight).

### Core Stats & Vision

Once the species and faction are staged, build the monster body, melee dice, movement speed, and sensory ranges with `content.Monster { ... }`:

```lua
-- Build body stats: volume in ml (30 L), weight in g (40 kg)
local mon = content.Monster {
    id = "my_mon_sentry", name = "Cleanwater Patrol Sentry", plural_name = "Cleanwater Patrol Sentries",
    description = "A hovering spherical drone scanning nearby filtration conduits.",
    symbol = "d", color = "c_cyan", default_faction = "my_fac_sentry", harvest = "my_harvest_sentry",
    volume_ml = 30000, weight_grams = 40000, phase = "solid",
    -- speed = 100 matches baseline human speed; attack_cost = 100 move points per melee swing
    hp = 65, speed = 110, aggression = 0, morale = 100,
    tracking_distance = 8, attack_cost = 100,
    melee_skill = 4, melee_dice = 2, melee_sides = 4, dodge = 3,
    -- Day/night sight ranges are in tiles and require :flag("SEES") below to take effect
    vision_day = 35, vision_night = 25, luminance = 2.0,
}
-- Attach species plus mandatory sensory and headless flags
mon:species("MY_SYNTH_GUARD"):flag("SEES"):flag("HEARS"):flag("NOHEAD")
```

Important stat semantics, ranges, and validation boundaries:

- **Display & physical body**: `symbol` must occupy **exactly 1 display cell**; `volume_ml` and `weight_grams` must be positive integers; `phase` accepts `'null'`, `'solid'`, `'liquid'`, `'gas'`, or `'plasma'`; `looks_like` provides a tileset fallback sprite ID.
- **Mobility & melee rolls**: `hp` is positive base health prior to world difficulty scaling; `speed` is non-negative base speed (`100` matches a baseline human); `attack_cost` sets move points spent per melee swing (`100` is standard); base bash damage rolls `melee_dice` dice of `melee_sides` sides, resolved using non-negative `melee_skill` and `dodge`; `grab_strength` **defaults to `1`**.
- **Aggression & morale**: `aggression` is clamped to `-100..100` (negative values keep `'by_mood'` monsters passive until provoked; `aggressive_to_characters = true` forces hostility toward characters); `morale` sets the fleeing threshold, and `regenerates_morale = true` lets morale recover over time.
- **Vision, tracking & sensory flags**: `vision_day` and `vision_night` set sight range in tiles, **but a monster remains blind unless you also add `:flag("SEES")`**. Likewise, hearing requires `:flag("HEARS")` and scent tracking requires `:flag("SMELLS")` (filtered further via `:track_scent(scent_id)` and `:ignore_scent(scent_id)`). If `tracking_distance` is supplied, it must be **at least `3` tiles**. Note that `:flag("GEN_DORMANT")` is not transaction-safe in fluent builders.

### Armor, Resistances & Harvest

Attach per-damage-type armor resistances, elemental melee damage, weakpoint sets, and custom harvest tables before committing `mon` with `content.add`:

```lua
-- Define robotic harvest yields (Monster.harvest defaults to "human", so robots must override it!)
local harvest = content.Harvest {
    id = "my_harvest_sentry", message = "You strip the sentry's casing and power cells.", leftovers = "ruined_chunks",
}
-- mass_ratio is a 0..1 share of corpse mass (default 0); base_minimum defaults to 1
harvest:drop { output = "scrap", category = "flesh", base_minimum = 2, base_maximum = 4, mass_ratio = 0.3 }
harvest:drop { output = "battery", category = "flesh", base_minimum = 1, base_maximum = 2, mass_ratio = 0.1 }
content.add(harvest)

-- Set flat armor resistances per damage type, plus 6 electric melee damage with 2 armor penetration
mon:material("steel", 3):armor("bash", 8):armor("cut", 14):armor("bullet", 12):armor("electric", 25)
mon:melee_damage("electric", 6, 2):weakpoint_set("wps_robot")
content.add(mon)
```

Defense, regeneration, and butchery rules:

- **Damage-type armor & weakpoints**: `:armor(damage_type, amount)` sets flat resistance against any registered `DamageType` (`"bash"`, `"cut"`, `"stab"`, `"bullet"`, `"heat"`, `"acid"`, `"electric"`, etc.). `:weakpoint_set(set_id)` and `:weakpoint_family(proficiency_id, { bonus = ..., penalty = ... })` hook into native weakpoint armor penetration.
- **Bonus melee damage & reactive defense**: `:melee_damage(damage_type, amount, armor_penetration?)` adds typed damage on top of base bash dice. Setting `defense = { id = "ZAPBACK", chance = 50 }` on `Monster { ... }` triggers a native on-struck defense reaction with `0..100` percent probability.
- **Regeneration, bleeding & emissions**: `regenerates` restores HP per turn (`regenerates_in_dark = true` restricts healing to darkness), while `:regeneration_modifier(effect_id, amount)` suppresses regeneration under specific effects such as fire or acid. `bleed_rate` is a non-negative percentage (`0` prevents bleeding), `status_chance_multiplier` (`0..5`) scales incoming status chance, and `:emission(emission_id, interval_turns)` emits fields every positive N turns.
- **Harvest defaults**: On `Monster`, `harvest` **defaults to `"human"`**! Always override `harvest` (or set `"exempt"`) on robots, plants, or constructs so players do not butcher human flesh from machinery. On `Harvest`, `leftovers` defaults to `"ruined_chunks"` and `butchery_requirements` defaults to `"default"`; on `:drop`, `base_minimum` defaults to `1`, `skill_minimum` to `0`, `maximum` to `1000`, and `mass_ratio` (`0..1`) to `0`. Monsters also accept separate `dissect` and `decay` harvest list IDs.

### Prototype Inheritance

To create variants of an existing monster or abstract template without repeating every stat, set `copy_from`:

```lua
-- 1) Copy an existing monster in main.lua: omitted faction, size, and senses inherit from copy_from
local elite = ccb.content.Monster {
    id = "my_mon_sentry_elite", copy_from = "my_mon_sentry",
    name = "Heavy Cleanwater Sentry", color = "c_light_red", hp = 130, speed = 120,
}
-- Raise bullet armor on the elite variant and commit
elite:armor("bullet", 20)
ccb.content.add(elite)
```

During ordered `*.data.lua` loading, `content.define_monster` additionally supports `abstract = true`, proportional `inheritance` (`scale`, `offset`, `add`, `remove`), `upgrade` chains, and `revive_forms`:

```lua
-- 2) Proportional scaling and flag patching in *.data.lua
ccb.content.define_monster {
    id = "my_mon_sentry_mk3",
    copy_from = "my_mon_sentry",
    name = "Cleanwater Sentry Mk III",
    inheritance = {
        -- scale multiplies inherited HP, speed, and typed armor values
        scale = { hp = 1.5, speed = 1.1, armor = { cut = 1.25, bullet = 1.25 } },
        -- offset adds flat bonuses to melee skill and night vision range (tiles)
        offset = { melee_skill = 2, vision_night = 10 },
        add = { flags = { "HARDTOSHOOT" } },
        remove = { flags = { "HEARS" } },
    },
}
```

When `copy_from` is supplied, omitted scalar options (such as `name` or `default_faction`) retain the parent prototype's values rather than resetting to blank defaults.

---

## Attacks, AI & Death

Beyond basic melee swings, monsters can run cooldown-gated `MonsterAttack` abilities, custom `Behavior` decision trees, and synchronous Lua death callbacks.

### Custom Special Attacks

`MonsterAttack` supports two execution styles: a **pure Lua policy callback** (`:policy`) for custom ranged/aura skills, and a **native melee attack** (`:melee` + `:on_hit`) that uses engine body-part targeting, dodge, and block rolls.

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_sentry_pulse", function(payload)
    -- Verify the target handle is still live; returning false skips the attack without starting cooldown
    if not payload.target or not payload.target:is_valid() then return false end
    ccb.services.message("The patrol sentry discharges a warning shockwave!")
    -- Returning true consumes the action and starts the 5-turn cooldown
    return true
end, 1)

-- Register a policy-driven special attack; cooldown is in turns (defaults to 1)
local pulse = ccb.content.MonsterAttack { id = "my_atk_sentry_pulse", cooldown = 5 }
pulse:policy("my_sentry_pulse")
ccb.content.add(pulse)
```

To let the engine resolve melee hit rolls and armor first, then apply a status effect when the blow connects, combine `:melee` and `:on_hit`:

```lua
ccb.runtime.handler("my_shock_hit", function(payload)
    -- on_hit also fires on 0-damage armored hits, so require > 0 damage and a valid target handle
    if payload.total_damage > 0 and payload.target and payload.target:is_valid() then
        local dazed = ccb.services.types.id("effect", "dazed")
        -- Inflict the dazed effect for 3 turns
        ccb.services.effects.add(payload.target, dazed, ccb.services.time.duration(3, "turn"))
    end
end, 1)

-- 4-turn cooldown melee attack; move_cost defaults to 100, dodgeable and blockable default to true
local slam = ccb.content.MonsterAttack { id = "my_atk_shock_slam", cooldown = 4 }
slam:melee {
    move_cost = 120, dodgeable = true, blockable = true,
    damage = { { type = "bash", amount = 14 }, { type = "electric", amount = 8, armor_penetration = 4 } },
    avatar_hit = "The sentry's shock ram slams into you!",
}
slam:on_hit("my_shock_hit")
ccb.content.add(slam)
-- Attach to a monster (optional 2nd arg overrides cooldown in turns): mon:attack("my_atk_shock_slam", 6)
```

`MonsterAttack` contracts and defaults:

- **`cooldown`**: Finite non-negative turn count; **defaults to `1`**. Calling `mon:attack(attack_id, cooldown?)` attaches the attack and optionally overrides the cooldown for that monster. For native gun, grab, or bite attacks in `*.data.lua`, use `content.define_monster_attack`.
- **`:policy(handler_id)` return contract**: Receives `MonsterAttackPolicyPayload` (`attack_id`, `attacker`, `target`, `attacker_size`, `target_size`). Returning **`true` consumes the action and starts cooldown**; returning **`false` skips the attack without starting cooldown**.
- **`:melee(options)` defaults**: `move_cost` defaults to `100`; `minimum_hit_size` defaults to `-1` (unrestricted); `dodgeable` and `blockable` both **default to `true`**; each damage entry's `armor_multiplier` defaults to `1`.
- **`:on_hit(handler_id)`**: Fires whenever the native melee roll lands—**including hits reduced to `total_damage == 0` by armor**—and receives `MonsterAttackResultPayload` (`monster_type_id`, `attack_id`, `attacker`, `target`, `total_damage`).

### Behavior Trees & Goals

`content.Behavior` builds modular AI trees where branch nodes evaluate child nodes to pick a leaf `goal`, attached via `mon:goal(root_id)`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_should_patrol", function(payload)
    -- Confirm the AI subject handle is still valid before selecting patrol
    return payload.subject ~= nil and payload.subject:is_valid()
end, 1)

-- Leaf nodes set goal (never mix goal with :child); inverted = false keeps the predicate unflipped
local patrol = ccb.content.Behavior { id = "my_bhv_patrol", goal = "patrol" }
patrol:when("my_should_patrol", "perimeter", false)
ccb.content.add(patrol)

-- Branch root sets strategy and attaches children; bind to a monster via mon:goal("my_bhv_root")
local root = ccb.content.Behavior { id = "my_bhv_root", strategy = "fallback" }
root:child("my_bhv_patrol")
ccb.content.add(root)
```

- **Leaf vs branch exclusivity**: A `Behavior` node must either set `goal` (leaf node) or set `strategy` (`"sequential"`, `"fallback"`, or `"utility"`) with one or more `:child(id)` calls (branch node)—**never both on the same definition**.
- **Predicates & utility scores**: `:when(handler_id, argument?, inverted?)` runs a boolean Lua predicate (`inverted = true` flips the result); `"utility"` nodes score candidates via `:score(handler_id, argument?)`, or reuse native C++ predicates via `:when_native` and `:score_native`.

### Death Handlers & Corpses

You can run Lua logic on monster death either directly on your prototype via `mon:on_death(handler_id)` or non-destructively on an existing vanilla monster via `content.bind_monster_death(monster_id, handler_id)`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_sentry_self_destruct", function(payload)
    -- payload.monster is dying and rejected by live-creature services; read saved vars via get_number
    local stacks = payload.get_number("charge_stacks") or 1
    local pos = ccb.services.coords.tripoint_abs_ms(
        payload.position.x, payload.position.y, payload.position.z
    )
    if stacks >= 2 then
        ccb.services.message("A damaged sentry core ruptures at " .. tostring(pos.x) .. "," .. tostring(pos.y) .. "!")
    end
end, 1)

-- Option A: on your own Monster builder (death_corpse_type defaults to "NORMAL", or use "BROKEN" / "NO_CORPSE")
-- mon:on_death("my_sentry_self_destruct")

-- Option B: attach to an existing monster without redefining its stats or drops
ccb.content.bind_monster_death("mon_secubot", "my_sentry_self_destruct")
```

- **`death_corpse_type`**: Controls corpse creation and **defaults to `"NORMAL"`**; other choices are `"SPLATTER"`, `"BROKEN"`, and `"NO_CORPSE"` (which suppresses the corpse item while still rolling `death_drops`). `death_message` supports one `%s` monster-name placeholder.
- **Dying handle boundary (`CcbMonsterDefinitionDeathPayload`)**: Provides `monster_type_id`, `monster`, `killer` (optional), `position`, `killer_position`, and `get_number(key)`. Because the monster is already dying, **live-creature services reject `payload.monster`**; read any numeric variable saved on the monster via `payload.get_number(key)`.

---

## Monster Spawn Groups

Worldgen, overmap hordes, and mapgen rarely hardcode a single monster ID; instead they draw from a `MonsterGroup` weighted by spawn cost, pack size, season, and cataclysm evolution time:

```lua
local ccb = require("ccb")
local content = ccb.content

-- load_mode = "append" extends any prior group safely; default_monster is used when no entry matches
local grp = content.MonsterGroup {
    id = "GROUP_CLEANWATER_PATROL", default_monster = "my_mon_sentry", load_mode = "append",
}
-- Args: monster ID, relative weight 70, spawn budget cost_multiplier 10, pack size 1..2
grp:monster("my_mon_sentry", 70, 10, 1, 2, { conditions = { "DAY", "NIGHT" } })
-- Higher cost_multiplier (25) limits elite density; starts delays spawns until 14 days post-cataclysm
grp:monster("my_mon_sentry_elite", 20, 25, 1, 1, {
    starts = ccb.services.time.duration(14, "day"),
    ammo = { { id = "battery", minimum = 20, maximum = 50 } },
})
content.add(grp)
```

How `MonsterGroup` parameters affect spawns:

- **Group-level options**: `default_monster` specifies the fallback monster when no weighted entry matches; `is_animal = true` marks wildlife-only groups; `is_safe = true` marks safe-zone groups. `load_mode` accepts `'append'` (extends an existing group or creates it at this Mod's load position) or `'replace'` (clears prior entries first).
- **`:monster(id, weight, cost_multiplier, pack_min, pack_max, options?)`** and **`:group(group_id, ...)`**:
  - `weight`: Non-negative relative selection weight among currently eligible entries.
  - `cost_multiplier`: Non-negative spawn budget cost per monster. Raising `cost_multiplier` on elite monsters drains regional spawn points faster so a single roll does not flood a tile with bosses.
  - `pack_minimum` / `pack_maximum`: Inclusive pack count (`0..pack_maximum`) placed on a single draw.
  - `options`: `starts` delays availability until that `TimeDuration` after the cataclysm (scaled by the world's monster-evolution multiplier); `ends` retires the entry after that time (`0` keeps it active forever); `conditions` filters by time or season (`"DAY"`, `"NIGHT"`, `"DUSK"`, `"DAWN"`, `"SPRING"`, `"SUMMER"`, `"AUTUMN"`, `"WINTER"`); `event` restricts spawns to holidays; `ammo` seeds initial monster ammo counts.

---

## Loot & Item Groups

Monster `death_drops`, mapgen loot racks, and quest caches all sample from `ItemGroup` definitions. Understanding the two group kinds avoids skewed drop rates.

### Collection vs Distribution Math

The `kind` field on `content.ItemGroup { id = ..., kind = ... }` changes what each entry's integer `probability` means:

| `kind` | Meaning of `probability` | Probability Formula | Typical Use Case |
| --- | --- | --- | --- |
| `"collection"` | Independent percentage (`1..100`) | Every entry rolls **independently** with $P(\text{drop } i) = \frac{\min(p_i, 100)}{100}$. `100` is guaranteed; one roll can yield zero, one, or all entries. | Structured salvage kits or monster drops (guaranteed casing + 45% battery + 15% rare chip pool). |
| `"distribution"` | Relative weight (positive integer) | All entries form a single weighted pool that **picks 1 entry** with $P(\text{pick } i) = \frac{w_i}{\sum_k w_k}$. Weights do not need to sum to 100. | Random single-item loot tables (draw one tool out of five weighted candidates). |

```lua
local ccb = require("ccb")
local content = ccb.content

-- collection: scrap (80%) and battery (45%) roll independently and may both drop
local salvage = content.ItemGroup { id = "my_ig_sentry_drops", kind = "collection" }
salvage:item("scrap", 80)
salvage:item("battery", 45)
salvage:group("my_ig_rare_chip_pool", 15) -- 15% chance to draw once from a child pool
content.add(salvage)
```

Group-level container and ammo modifiers live right on `ItemGroup { ... }`: `with_ammo` and `with_magazine` (`0..100`) set the percentage chance that spawned guns or tools arrive loaded; `container` wraps the entire group's output inside a container item, `sealed` seals that container (**defaults to `true`**), and `overflow` selects `'none'`, `'spill'`, or `'discard'` when items exceed capacity.

### Nested Entries & Modifiers

When shorthand `:item(id, prob, variant?)` is too simple, `:entry(options)` lets you nest inline `collection` or `distribution` sub-pools and configure stack counts, charge ranges, damage levels, gun dirt, and containers per entry:

```lua
-- Outer kind = "collection" rolls every entry independently as a 1..100 percentage
local cache = ccb.content.ItemGroup { id = "my_ig_relay_cache", kind = "collection" }
-- 100% guaranteed 1-2 sealed plastic bottles of clean water (1-4 charges each; sealed defaults to true)
cache:entry {
    item = "water_clean", probability = 100, count = { 1, 2 },
    charges = { 1, 4 }, container = "bottle_plastic", sealed = true,
}
-- 60% chance to enter an inline "distribution" pool that picks 1 tool using 30:70 relative weights
cache:entry {
    probability = 60,
    distribution = {
        { item = "multitool", probability = 30, damage = { 0, 2 } },
        { item = "flashlight", probability = 70, charges = { 20, 100 } },
    },
}
ccb.content.add(cache)
```

Key `ItemGroupEntryOptions` fields on `:entry(...)`:

- **Mutually exclusive source**: Supply exactly one of `item`, `group`, `collection` (inline independent list), or `distribution` (inline weighted list).
- **`count` & `charges`**: Two-element integer pairs `{ min, max }`. `count` rolls item repetitions; `charges` rolls charge count per item (`-1` uses the item's native default or capacity).
- **`damage` & `dirt`**: Two-element inclusive integer intervals controlling initial item damage levels and firearm fouling.
- **Containers & relic modifiers**: `container` overrides each item's package (`"null"` strips default packaging; mutually exclusive with `container_group`), whereas `wrapper` places all counted items from the entry into one shared container; `sealed` **defaults to `true`**. Entries also accept `ammo`, `contents`, `flags`, `variables`, `active`, `event` (holiday filter), and `artifact` (procedural relic generation).

### Extending Vanilla Loot Safely

> [!IMPORTANT]
> When injecting custom items into vanilla or another Mod's existing item group (such as `"electronics"` or `"mil_surplus"`), **never call `content.add` or `content.upsert_item_group`**—`add` fails on duplicate IDs, and `upsert_item_group` wipes out prior entries! Always call **`content.extend_item_group`**.

```lua
local ccb = require("ccb")

-- Match the target vanilla group's kind ("electronics" is a weighted "distribution" pool)
local patch = ccb.content.ItemGroup { id = "electronics", kind = "distribution" }
patch:entry {
    item = "battery",
    probability = 15,      -- Relative selection weight 15
    charges = { 50, 100 }, -- Spawn with 50..100 battery charges
}
-- Append non-destructively so vanilla and earlier Mod entries stay intact
ccb.content.extend_item_group(patch)
```

`content.extend_item_group(definition)` appends entries onto an existing group of the **matching `kind`**, preserving every earlier entry and rolling back cleanly if any referenced item ID fails validation.

---

## Static & Scripted Mapgen

Each overmap tile (**OMT**) in CCB spans **`24 × 24` local map squares** (`x` and `y` in `0..23`). You can author rooms, buildings, and procedural details at three complementary layers.

### Palettes & ASCII Rows

During ordered `*.data.lua` loading, `content.define_mapgen_palette` and `content.define_mapgen` let you map single-character glyphs to terrain, furniture, and loot, then lay out rooms visually with ASCII `rows`:

```lua
local ccb = require("ccb")

-- Map single-character ASCII glyphs to terrain, furniture, and an 80% loot rack in *.data.lua
ccb.content.define_mapgen_palette {
    id = "my_pal_relay",
    layout = {
        terrain = { ["."] = "t_metal_floor", ["#"] = "t_wall_metal", ["+"] = "t_door_metal_c" },
        furniture = { ["C"] = "f_console", ["R"] = "f_rack" },
        item_groups = { ["R"] = { group = "my_ig_relay_cache", chance = 80 } },
    },
}
```

Reference your palette inside `define_mapgen`, draw `rows`, and add coordinate-based placements (shown below for a `6 × 6` `nested` room; `kind = "overmap"` uses 24 rows of 24 characters):

```lua
-- Register a 6x6 nested room (weight defaults to 1000) and place a sentry inside {2..3, 2..3}
ccb.content.define_mapgen {
    kind = "nested", id = "my_nest_relay_room", weight = 1000,
    layout = {
        palettes = { "my_pal_relay" }, size = { width = 6, height = 6 },
        rows = { "######", "#C..R#", "#....#", "#....#", "#..R.#", "##+###" },
        monster_placements = {
            { id = "my_mon_sentry", x = { 2, 3 }, y = { 2, 3 }, chance = 100, friendly = false },
        },
    },
}
```

Static mapgen layout capabilities:

- **`define_mapgen_palette`**: Pass `extend = true` to extend an existing palette in Mod load order. `layout` supports glyph tables for `terrain`, `furniture`, `traps`, `glyph_mappings`, `item_groups`, `item_spawns`, `monster_glyphs`, `monster_group_glyphs`, `vehicle_glyphs`, `npc_glyphs`, `computer_glyphs`, `zone_glyphs`, and `sealed_item_glyphs`.
- **`define_mapgen` kinds**: `'overmap'` (full 24×24 OMT generator, default `weight = 1000`), `'nested'` (reusable sub-chunk), or `'update'` (named one-OMT modification blueprint).
- **Coordinate placements**: `layout` accepts `fill_terrain`, `item_placements`, `item_group_placements`, `loot_placements`, `monster_placements`, `monster_group_placements`, `vehicle_placements`, `npc_placements`, `zone_placements`, `computer_placements`, `tile_edits`, and `nested` stamps, using either exact integer coordinates or `{ min, max }` inclusive ranges.

### Nested Chunks & Updates

In `main.lua`, `content.add_nested_mapgen` and `content.add_update_mapgen` run a `build(layout)` callback against a fluent `MapgenPatch` object so you can use loops and helper functions:

```lua
local ccb = require("ccb")

-- Register a 4x4 nested square chunk in main.lua (size must be 1..24; weight defaults to 1000)
ccb.content.add_nested_mapgen {
    id = "my_nest_relay_pad", size = 4, weight = 1000,
    build = function(layout)
        -- Clear pre-existing furniture, traps, and loose items before laying new flooring
        layout:erase_before_terrain()
        layout:terrain({ 0, 3 }, { 0, 3 }, "t_metal_floor")
        -- Plain string carries weight 1 vs broken console weight 2 (2/3 chance broken)
        layout:furniture(1, 1, { "f_console", { "f_console_broken", 2 } })
        layout:place_item_group("my_ig_relay_cache", { 2, 3 }, 2, { chance = 80, repetitions = 1 })
        layout:spawn_monster("my_mon_sentry", 2, 1, { chance = 100 })
    end,
}
```

Similarly, `content.add_update_mapgen` registers a named one-OMT modification patch ready to be triggered later by missions, dialogue, or Lua services:

```lua
-- Pre-register a one-OMT (0..23 local tiles) update patch triggered later by quests or dialogue
ccb.content.add_update_mapgen {
    id = "my_upd_unlock_relay",
    build = function(layout)
        -- Keep existing tile items/furniture while swapping (11, 12) to an open metal door
        layout:preserve_tile_contents()
        layout:terrain(11, 12, "t_door_metal_o")
        -- unique_id prevents duplicate copies of a unique story NPC from spawning
        layout:spawn_npc("npc_hacker", 12, 12, { unique_id = "MY_RELAY_TECH" })
    end,
}
```

`MapgenPatch` behavior and methods:

- **Dimensions & variant stacking**: `add_nested_mapgen` requires `size` in `1..24` and defaults `weight` to `1000`; **registering the same `id` multiple times adds weighted variants** sampled automatically by native mapgen. `add_update_mapgen` covers one OMT (`0..23`); registering the same `id` multiple times queues updates in registration order.
- **Tile clearing & orientation**: `:erase_before_terrain()` clears prior furniture, traps, and items before placing terrain; `:preserve_tile_contents()` keeps existing contents when changing terrain; `:keep_orientation()` disables automatic OMT rotation.
- **Placement methods**:
  - `:terrain(x, y, id)` and `:furniture(x, y, id)`: `x` and `y` accept an integer or `{ x1, x2 }`; `id` accepts a single ID string or weighted choices `{ "f_rack", { "f_null", 3 } }` (plain strings carry weight `1`).
  - `:place_item_group(group, x, y, { chance = 100, repetitions = 1 })`, `:clear_items(x1, y1, x2, y2)`, and `:set_faction_owner(faction, x, y)`.
  - `:spawn_monster(mon_id, x, y, { chance = ..., repetitions = ... })` and `:spawn_group(group_id, x, y, { repetitions = 1, pack_size = 1, mission_target = false })`.
  - `:spawn_npc(template, x, y, { repetitions = 1, unique_id = "...", mission_target = false })` and `:remove_npc(template, unique_id)`.
  - `:stamp_named(nested_id, x, y, z?)` and `:stamp(other_patch, x, y, { z = 0, chance = 100 })` to stamp roofs (`z = 1`) or sub-rooms.

### Mapgen Context Callbacks

To inspect neighboring overmap tiles and mutate submaps dynamically while an OMT is being generated, register a handler with `services.mapgen.on_generate` (primary generator) or `services.mapgen.on_postprocess` (runs after primary mapgen):

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_postprocess_field_relay", function(payload)
    local ctx = payload.context
    -- Always verify ctx:valid() first, and roll via ctx:random_chance (1-in-5) for seed determinism
    if not ctx or not ctx:valid() then return end
    if not ctx:random_chance(1, 5) then return end

    -- Lay a 5x5 metal pad inside local OMT coordinates (0..23)
    for x = 10, 14 do
        for y = 10, 14 do
            ctx:set_terrain_id(x, y, "t_metal_floor")
        end
    end
    ctx:set_furniture_id(12, 11, "f_console")
    ctx:place_item_group(11, 12, 13, 12, "my_ig_relay_cache", 85, "your_followers")
    ctx:place_monster(12, 13, "my_mon_sentry", 1, false, "", false)
    -- Zones and static NPCs queue (max 128 each) and publish atomically once the submap commits
    ctx:queue_zone(10, 10, 14, 14, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
    ctx:queue_npc(11, 11, "survivor_cop", "MY_OUTPOST_WARDEN")
end, 1)

-- Run postprocessing only on surface-level (z = 0) "field" overmap tiles
ccb.services.mapgen.on_postprocess("my_postprocess_field_relay", {
    terrain_ids = { "field" }, z_min = 0, z_max = 0,
})
```

> [!WARNING]
> **Ordinary `ccb.services` world-write calls are prohibited during mapgen callbacks!** The submap has not been attached to the live world yet. Perform all mutations through `payload.context` (`ScriptMapgenContext`); if the callback throws an error, the engine rolls back every submap edit and queued request automatically.

`ScriptMapgenContext` method summary:

- **Validity & operation budget**: Always check `ctx:valid()` first; inspect remaining transactional budget with `ctx:operations_used()` and `ctx:operations_remaining()`.
- **Neighbor inspection & deterministic RNG**: Query the current OMT ID via `:id()` and surrounding OMTs via `:north()`, `:east()`, `:south()`, `:west()`, `:neast()`, `:seast()`, `:swest()`, `:nwest()`, `:above()`, and `:below()`, plus `:zlevel()` and `:get_rotation()`. **Always roll randomness with `ctx:random_int(min, max)` and `ctx:random_chance(num, den)`** so mapgen stays deterministic for the world seed.
- **Terrain, furniture, traps & fields**: Read with `:terrain_at(x, y)`, `:furniture_at(x, y)`, `:trap_at(x, y)`; mutate with `:set_terrain_id` / `:set_terrain`, `:set_furniture_id`, `:set_trap_id`, `:reset(terrain_id)`, `:make_rubble`, `:fill_groundcover()`, `:add_field(x, y, id, intensity, age_turns)`, and `:remove_field(x, y, id)`.
- **Items, facilities & computers**: `:place_item`, `:place_item_group(x1, y1, x2, y2, group, chance, faction)`, `:set_item_faction`, `:place_liquid`, `:place_sealed_item`, `:place_vending_machine`, `:place_gas_pump`, `:place_sign`, `:set_graffiti`, and `:place_computer` (paired with `:add_computer_option`, `:add_computer_failure`, `:set_computer_access_handler`, and `:add_computer_chat_topic`).
- **Monsters & post-commit queues**: Place monsters and corpses via `:place_monster`, `:place_monster_group`, `:place_corpse`, and `:place_corpse_from_group`. Global zones and static NPCs use `:queue_zone(...)` and `:queue_npc(x, y, template_id, unique_id)` (**capped at `128` queued calls each per callback**), published after submap commit (zones first, then NPCs; existing `unique_id` NPCs are skipped cleanly).

---

## Runtime Spawns & Mapgen

Once `world_ready` has fired, live quests, item effects, and timers mutate maps and spawn encounters through [World & Map Services](../reference/services-world.md) and [Combat & Monster Services](../reference/services-combat.md).

### Applying Map Updates Live

To apply a registered `add_update_mapgen` blueprint mid-game with collision preflight and automatic rollback, resolve an `OvermapTileToken` and `MapgenUpdateToken`, then call `services.mapgen.apply`:

```lua
local ccb = require("ccb")
local services = ccb.services

local function unlock_relay_at(omt_coord)
    -- Resolve both OMT and update-blueprint tokens first; abort cleanly if either lookup fails
    local omt_tok = services.overmap.tile_token(omt_coord)
    local upd_id = services.types.id("update_mapgen", "my_upd_unlock_relay")
    local upd_tok = services.mapgen.update_token(upd_id)
    if not (omt_tok.ok and upd_tok.ok) then return false end

    -- mapgen.apply runs collision preflight (cancel_on_collision = true by default) and rolls back if tx.ok is false
    local tx = services.mapgen.apply(omt_tok.value, upd_tok.value)
    if not tx.ok then
        services.message("Relay doorway blocked: " .. tostring(tx.error and tx.error.code))
        return false
    end
    return true
end
```

Choose the right runtime mapgen function for your use case:

- **`services.mapgen.apply(target_omt_token, update_token, options?)`**: **Strict transactional path**. Runs preflight collision checks (`cancel_on_collision` enabled by default) and rolls back cleanly on conflict. Succeeds only when `tx.ok == true` (`tx.value.state == "committed"`), reporting `'rejected'`, `'rolled_back'`, or `'rollback_failed'` in `tx.error.state`.
- **`services.mapgen.run_update(target_omt_token, update_or_patch, options?)`**: **Immediate native path**. Accepts either a `MapgenUpdateToken` or an ad-hoc `services.mapgen.patch()`, and supports `options.mission` or `options.mission_source` for mission-target spawns, **without transactional rollback** for external NPC, vehicle, or zone side effects.
- **`services.mapgen.schedule_update(target_omt_token, update_token, delay, key?)`**: Queues a delayed mapgen update (`delay` must be positive) and returns the scheduled `TimePoint`.

### Spawning Monsters & NPCs

Use `ccb.services.spawns` to place monsters, populations, hallucinations, or template NPCs around loaded map-square coordinates, and `ccb.services.monsters` to inspect or command live monsters afterward:

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_deploy_escort", function(payload)
    local actor = payload.character or services.handles.avatar()
    -- Check snap.ok to confirm the actor is loaded and obtain a valid abs_ms position
    local snap = services.creatures.snapshot(actor)
    if not snap.ok or not snap.value then return end

    local mon_id = services.types.id("monster", "my_mon_sentry")
    -- Spawn up to 2 friendly outdoor sentries 2..6 tiles away (defaults 1..10) for 150 turns, dropping no loot (default false)
    local res = services.spawns.population(mon_id, snap.value.position, {
        count = 2, min_radius = 2, max_radius = 6,
        outdoor_only = true, friendly = true, temporary_drop_items = false,
        lifespan = services.time.duration(150, "turn"),
    })
    -- Blocked tiles reduce res.value.spawned without failing; check res.ok before reading counts
    if res.ok and res.value then
        services.message("Escort sentries deployed: " .. tostring(res.value.spawned))
    end
end, 1)
```

Core `services.spawns` and `services.monsters` methods and defaults:

- **Population placement `spawns.population(type_or_group, pos, options?)`**:
  - Accepts either `GameId<monster>` (one shared prototype) or `GameId<monster_group>` (draws a fresh member per placement attempt).
  - `count` defaults to `1` (or a synchronous `fun(): integer` provider); `hallucinations` defaults to `0` and runs before real spawns. Blocked tiles are not errors—check `res.value.spawned` and `res.value.visible`.
  - `min_radius` / `max_radius` default to **`1` / `10`** (`0..60`, `max_radius >= min_radius`); `outdoor_only` and `indoor_only` are mutually exclusive.
  - `lifespan` accepts a fixed `TimeDuration` or `{ minimum = ..., maximum = ... }` up to `10000` days; `temporary_drop_items` **defaults to `false`** so timed summons do not leave farmable corpses or loot.
- **Single monster & NPC spawns**:
  - `spawns.monster(mon_id, pos, radius?, upgrade?)`: `radius` defaults to `0` (center first, then nearest ring up to `60`); `upgrade` **defaults to `true`**; returns `{ handle, monster, position, hallucination }` in `res.value`.
  - `spawns.monster_configured(mon_id, pos, options?)` and `spawns.monster_from_group(group_id, pos, options?)`: Single-creature spawns supporting `pet`, `pacified`, `summoner`, `name`, `upgrade`, and `lifespan`.
  - `spawns.npc(template_id, pos, options?)`: Spawns one NPC from `GameId<npc_template>` (`min_radius` and `max_radius` default to `0`), supporting `unique_id` (up to 256 bytes), `traits` (`GameId<mutation>[]`, up to 128), `hallucination`, and `lifespan`.
- **Live monster control (`services.monsters`)**: Query loaded monsters with `monsters.nearby(origin, radius, ids?)`, `monsters.seeing_position(pos, radius)`, or `monsters.count_nearby(origin, ids?, { radius = 30, attitude = "hostile" })`; mutate live state with `monsters.set_hp`, `monsters.set_friendly`, `monsters.set_disposition`, `monsters.modify_disposition`, `monsters.set_summon`, `monsters.cast_spell`, or `monsters.die(mon, { remove_corpse = true, suppress_message = true })`.

> **Where to go next:** Browse full signatures in the [Content Builders Reference](../reference/content.md), [Combat & Monster Services](../reference/services-combat.md), and [World & Map Services](../reference/services-world.md). Next, wire your NPCs into branching conversations, factions, and quests in [Dialogue, Factions & Missions](dialogue-and-missions.md).
