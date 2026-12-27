---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.monsters-loot-and-hordes
title: Monsters, Loot Tables & Hordes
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
- data/mods/Lua_First_Example/content/monsters_and_ai.lua
source_symbols:
- Monster
- ItemGroup
- CcbMonstersApi
- CcbSpawnsApi
- CcbHordesApi
source_queries: []
source_fingerprint: 482d54c92db8a6c874a76c35a166c0d66944c5722c57e5384200320c03436f9b
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 54e369df4f6491ae3ac140e99bc71522aaf14bb6530f6cea1c9d0233bf2e75a7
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
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/monsters-loot-and-hordes/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/monsters-loot-and-hordes/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/monsters-loot-and-hordes/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/monsters-loot-and-hordes/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/monsters_and_ai.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.monsters-loot-and-hordes%29%3A+&body=Document+ID%3A+mods.monsters-loot-and-hordes%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monsters, Loot Tables & Hordes

Want to populate the wasteland with robotic patrol hounds that travel in packs, expose fragile optical lenses to aimed strikes, drop salvageable battery cells on death, and answer acoustic lure beacons across the overmap? This chapter walks from startup content definitions all the way to live creature queries, safe pack spawning, and overmap horde steering.

Full API dictionaries: [Content Builders Reference](../api/lua/v1/reference/content.md#monsterdefinition) · [Combat, Monsters & Hordes Services](../api/lua/v1/reference/services-combat.md#ccbmonstersapi) · [Runtime & Events Reference](../api/lua/v1/reference/runtime-and-events.md).

---

## How Monsters, Loot & Hordes Work

Before authoring your first creature or loot pool, keep four engine invariants in mind:

1. **Startup prototypes vs. live world services**: Factions, species, weakpoint sets, special attacks, harvest lists, item groups (`ItemGroup`), and monster spawn groups (`MonsterGroup`) are static prototypes registered during Mod loading via `ccb.content.*`. If a definition references a missing faction or unregistered callback ID, the entire registration transaction fails closed and rolls back cleanly. Once a save loads (`world_ready` onward), you inspect and mutate live creatures through `ccb.services.creatures`, `monsters`, `spawns`, and `hordes`.
2. **Reality-bubble creatures vs. overmap hordes**: Inside the loaded local map around the player (the reality bubble), every creature is a full tactical actor addressed by a generation-safe `GameHandle`. Kilometers away on unloaded overmap tiles, roaming monster populations exist as lightweight overmap horde entities (`HordeEntityToken`) or legacy submap groups (`LegacyHordeToken`), materializing into tactical monsters only when the local map loads.
3. **Physical units and turn timing**: Monster definitions express `volume_ml` in milliliters (`ml`) and `weight_grams` in grams (`g`). Baseline `speed = 100` grants 100 move points per turn, while `attack_cost = 100` spends 100 move points per melee swing (one swing per 1-second `turn` at baseline speed). Cooldowns and lifespans use integer `turns` or `TimeDuration` values.
4. **Fail-closed handles and tokens**: Whenever a monster dies, unloads outside the reality bubble, or a horde entity is dispersed, its `GameHandle` or `HordeEntityToken` becomes stale immediately. Always guard handles and tokens with `:is_valid()`, and always check `res.ok` on `CcbResult` envelopes before reading `res.value`.

---

## Factions, Species & Weakpoint Sets

Believable enemies rely on three shared building blocks before you even write the monster itself: a **faction** deciding who they fight, a **species** sharing blood/electronic traits and morale triggers, and optional **weakpoint sets** rewarding well-aimed hits.

### Monster Factions and Species

Use `ccb.content.MonsterFaction` to wire inter-faction hostility rules, and `ccb.content.Species` to group shared flags, bleed fields, and emotional triggers:

```lua
local ccb = require("ccb")
-- Derive a patrol-drone faction from the native passive_machine root
local fac = ccb.content.MonsterFaction { id = "fac_cleanwater_drone", base = "passive_machine" }
fac:attitude("friendly", "fac_cleanwater_drone") -- Never infight with fellow drones
fac:attitude("friendly", "bot")                  -- Cooperate with vanilla robots
fac:attitude("by_mood", "human")                 -- Fight humans only when angered or aggressive
ccb.content.add(fac)

-- Define a synthetic species: bleeds nothing (fd_null default), retaliates when hurt, flees fire
local spec = ccb.content.Species {
    id = "SPECIES_CLEANWATER_SYNTH",
    description = ccb.content.text("synthetic patrol automaton"),
    footsteps = ccb.content.text("a faint servo hum."),
    bleeds = "fd_null",
}
spec:flag("ELECTRONIC"):anger("HURT"):fear("FIRE")
ccb.content.add(spec)
```

Key rules and defaults for factions and species:

- **`MonsterFaction` options and `:attitude(kind, target)`**: `base` (optional) names the parent faction inherited when no direct attitude is declared. `kind` accepts `'friendly'`, `'neutral'`, `'by_mood'` (hostility scales dynamically with the monster's `aggression` and current anger), or `'hate'` (attack on sight).
- **`Species` options and trigger methods**: `footsteps` defaults to `"footsteps."` and `bleeds` defaults to `"fd_null"` (no blood field). `:flag(flag_id)` grants a monster flag to every member of the species; `:anger(trigger)`, `:fear(trigger)`, and `:placate(trigger)` attach shared emotional triggers.
- **12 valid trigger strings**: `'STALK'`, `'PLAYER_WEAK'`, `'PLAYER_CLOSE'`, `'HOSTILE_SEEN'`, `'HURT'`, `'FIRE'`, `'FRIEND_DIED'`, `'FRIEND_ATTACKED'`, `'SOUND'`, `'PLAYER_NEAR_BABY'`, `'MATING_SEASON'`, and `'BRIGHT_LIGHT'`.

### Weakpoint Sets

To give heavily armored enemies exploitable seams or sensors, register a `ccb.content.WeakpointSet` with weighted sub-targets, per-damage-type armor modifiers, and status effects:

```lua
local ccb = require("ccb")
local wps = ccb.content.WeakpointSet { id = "wps_cleanwater_drone" }

-- Add an exposed lens with selection weight 15 (default coverage is 100), flagged as a head hit
wps:weakpoint {
    id = "wp_optic_lens",
    name = ccb.content.text("exposed optical lens"),
    coverage = 15, good = true, head = true,
}
-- Piercing strikes against the lens face only 25% armor and deal 1.8x damage
wps:armor_multiplier("wp_optic_lens", "stab", 0.25)
wps:damage_multiplier("wp_optic_lens", "stab", 1.8)
-- Hits dealing at least 10% max HP have a 60% chance to blind the drone for 3..6 turns
wps:effect("wp_optic_lens", {
    effect = "blind", chance = 60,
    duration_min_turns = 3, duration_max_turns = 6,
    damage_required_min = 10,
    message = ccb.content.text("The lens shatters, blinding %s!"),
})
ccb.content.add(wps)
```

`WeakpointSet` methods and defaults:

- `:weakpoint(options)`: `id` is required (unique within the set); `coverage` sets non-negative hit selection weight (defaults to `100`); `good = true` marks an attacker-favorable weakpoint; `head = true` treats hits as headshots.
- Damage and armor modifiers (all taking `weakpoint_id, damage_type, value`): `:armor_multiplier`, `:armor_penalty` (flat armor reduction), `:damage_multiplier`, and `:critical_multiplier`.
- `:effect(weakpoint_id, options)`: accepts `effect` (`EffectType` ID), `chance` (`0..100`), `permanent`, `duration_min_turns` / `duration_max_turns`, `intensity_min` / `intensity_max`, `damage_required_min` / `damage_required_max` (`0..100` percent of max HP), and player-facing `message`.

---

## Defining Monsters & Evolution

### Core Stats, Armor and Harvest Lists

Watch out for one classic pitfall when authoring non-human enemies: **`Monster` defaults `harvest` to `"human"` whenever `harvest` is omitted and not inherited via `copy_from`**! Always pair robots, mutants, or wildlife with an explicit `ccb.content.Harvest` list so butchering a drone never yields human flesh:

```lua
local ccb = require("ccb")
-- Define salvage drops when disassembling the downed drone (leftovers defaults to ruined_chunks)
local harvest = ccb.content.Harvest {
    id = "harvest_cleanwater_drone",
    message = "You carefully salvage the intact synthetic components.",
    leftovers = "ruined_chunks",
    butchery_requirements = "default",
}
-- Yield 1..3 scrap metal pieces capped at 35% of the corpse's total mass
harvest:drop { output = "scrap", category = "flesh", base_minimum = 1, base_maximum = 3, mass_ratio = 0.35 }
ccb.content.add(harvest)
```

With the harvest list, species, and weakpoint set in place, assemble the complete `ccb.content.Monster` prototype:

```lua
local ccb = require("ccb")
-- Build the patrol drone prototype (volume 18000 ml = 18 L, mass 12000 g = 12 kg)
local drone = ccb.content.Monster {
    id = "mon_cleanwater_drone",
    name = ccb.content.text("clean-water patrol drone"),
    description = ccb.content.text("A hovering spherical scout with an optical lens recessed in steel."),
    symbol = "d", color = "c_cyan",
    default_faction = "fac_cleanwater_drone", harvest = "harvest_cleanwater_drone",
    death_drops = "ig_cleanwater_drone_drops", death_corpse_type = "BROKEN", -- Leave a broken chassis (defaults to NORMAL)
    volume_ml = 18000, weight_grams = 12000,
    hp = 55, speed = 110, attack_cost = 100,
    melee_skill = 4, melee_dice = 2, melee_sides = 4, dodge = 3,
    vision_day = 35, vision_night = 20,
    aggression = 10, morale = 80, tracking_distance = 8,
}
drone:species("SPECIES_CLEANWATER_SYNTH"):material("steel", 2)
drone:armor("bash", 6):armor("cut", 10):armor("bullet", 8)
drone:weakpoint_set("wps_cleanwater_drone")
drone:weakpoint_family("prof_elec_robotics", { bonus = 2.0, penalty = -1.0 })
drone:anger_trigger("FRIEND_ATTACKED"):flag("SEES"):flag("HEARS"):flag("FLY")
ccb.content.add(drone)
```

Quick reference for `ccb.content.Monster` fields and chain methods:

| Category | Fields & chain methods | Units, bounds & important defaults |
| --- | --- | --- |
| **Identity & inheritance** | `id`, `copy_from`, `name`, `plural_name`, `description`, `symbol`, `color`, `looks_like`, `default_faction` | `symbol` must be a single display-cell glyph; `copy_from` inherits any earlier monster or abstract template. |
| **Physique & mobility** | `volume_ml`, `weight_grams`, `phase`, `hp`, `speed`, `dodge`, `vision_day`, `vision_night`, `luminance` | Volume in `ml`, mass in `g`; `phase` is `'solid' \| 'liquid' \| 'gas' \| 'plasma'`; `vision_*` ranges are in map tiles. |
| **Melee & protection** | `attack_cost`, `melee_skill`, `melee_dice`, `melee_sides`, `melee_armor_penetration`, `grab_strength`, `:armor(type, val)`, `:melee_damage(type, val, ap?)` | Base bash roll is `melee_dice`d`melee_sides`; add extra damage types via `:melee_damage`; `grab_strength` defaults to `1`. |
| **Mindset & senses** | `aggression`, `morale`, `tracking_distance`, `aggressive_to_characters`, `regenerates_morale`, `:anger_trigger`, `:fear_trigger`, `:placate_trigger`, `:track_scent` | `aggression` spans `-100..100`; `tracking_distance` must be `>= 3` tiles; attach behavior-tree roots via `:goal(behavior_id)`. |
| **Corpse & drops** | `harvest`, `dissect`, `decay`, `death_drops`, `death_corpse_type`, `death_message`, `:on_death(handler_id)` | `harvest` defaults to `"human"`; `death_corpse_type` is `'NORMAL' \| 'SPLATTER' \| 'BROKEN' \| 'NO_CORPSE'` (default `'NORMAL'`). |
| **Flags & anatomy** | `:species(id)`, `:material(id, portions?)`, `:flag(id)`, `:weakpoint_set(id)`, `:weakpoint_family(prof, opts?)`, `:emission(id, interval_turns)`, `:starting_ammo(id, count)` | Attach flags such as `"SEES"`, `"HEARS"`, `"NOHEAD"`, `"ELECTRONIC"` (`"GEN_DORMANT"` is rejected in transactional builders). |

- **Binding death callbacks onto existing vanilla monsters**: Call `ccb.content.bind_monster_death("mon_zombie_hulking", "my_hulk_death_handler")` during Mod loading to attach a `CcbMonsterDefinitionDeathPayload` listener (`monster_type_id`, `position`, `killer`, and `get_number(key)`) without redefining stats or corpse rules.

### Evolution Upgrades and Upgrade Hooks

Monsters in CCB evolve over elapsed world days. Author static evolution schedules with the `upgrade` table on `ccb.content.define_monster` inside ordered `*.data.lua` files, and react to live in-place evolutions via the synchronous `on_monster_upgraded` native hook:

```lua
-- 1. In *.data.lua: declare a 14-day half-life upgrade path into the heavy patrol drone
local ccb = require("ccb")
ccb.content.define_monster {
    id = "mon_cleanwater_drone_scout",
    copy_from = "mon_cleanwater_drone",
    name = ccb.content.text("light scout drone"),
    upgrade = {
        half_life = 14,                     -- Half-life in days; use grow_at_age for fixed-age growth
        monster = "mon_cleanwater_drone",   -- Or supply monster_group to roll an evolved form from a group
    },
}
```

In `main.lua`, subscribe to `on_monster_upgraded` to buff or inspect newly evolved creatures (in-place upgrades automatically preserve instance variables stored via `ccb.services.variables`):

```lua
local ccb = require("ccb")

-- 2. In main.lua: react synchronously whenever a live monster completes an upgrade step
ccb.runtime.handler("on_drone_evolved", function(payload)
    -- Always validate payload.monster before calling live monster services
    if not payload or not payload.monster:is_valid() then
        return
    end
    if payload.to_type.value == "mon_cleanwater_drone" then
        -- Grant +40 morale upon evolution (payload.reason is 'age_grow' or 'half_life')
        ccb.services.monsters.modify_disposition(payload.monster, { morale = 40 })
    end
end, 1)

ccb.runtime.hook("on_monster_upgraded", "on_drone_evolved")
```

---

## Special Attacks & Monster Groups

### Special Attacks and Attack Callbacks

Beyond basic melee swings, monsters can equip cooldown-gated special abilities (`ccb.content.MonsterAttack`) combining a boolean eligibility predicate (`:policy`), native melee hit resolution (`:melee`), and post-hit callbacks (`:on_hit`):

```lua
local ccb = require("ccb")
-- Register the eligibility gate (return true to fire) and post-hit callback in main.lua
ccb.runtime.handler("drone_shock_policy", function(payload)
    return payload.target ~= nil and payload.target:is_valid()
end, 1)
ccb.runtime.handler("drone_shock_on_hit", function(payload)
    -- Fires on any resolved hit (even 0 damage); print flavor text when electric damage penetrates
    if payload.total_damage > 0 and payload.target and payload.target:is_valid() then
        ccb.services.message("High-voltage arcs surge across your gear!")
    end
end, 1)

-- Define a 5-turn (5-second) shock strike; attach via drone:attack("atk_drone_shock", 5)
local shock = ccb.content.MonsterAttack { id = "atk_drone_shock", cooldown = 5 }
shock:policy("drone_shock_policy")
shock:melee {
    move_cost = 110, dodgeable = true, blockable = true, -- Costs 110 moves (defaults to 100)
    damage = { { type = "electric", amount = 12, armor_penetration = 4 } },
    avatar_hit = ccb.content.text("The %s jabs you with an electrified probe!"),
}
shock:on_hit("drone_shock_on_hit")
ccb.content.add(shock)
```

Attack builder options and callback payloads:

- **`MonsterAttack` options and monster binding**: `cooldown` defaults to `1` turn; `drone:attack(attack_id, cooldown?)` attaches the attack and optionally overrides its cooldown for that specific monster type. For purely scripted non-melee abilities, `drone:on_attack(attack_id, handler_id)` binds a per-monster execution callback.
- **`:policy(handler_id)` (`MonsterAttackPolicyPayload`)**: receives `attack_id`, `attacker` (`GameHandle`), `target` (`GameHandle?`), `attacker_size`, and `target_size?`; return `true` to fire or `false` to hold cooldown.
- **`:melee(options)` and `:on_hit(handler_id)`**: `:melee` configures `move_cost` (default `100`), `minimum_hit_size` (default `-1`), `dodgeable` / `blockable` (both default `true`), `damage` array, and `avatar_hit` / `avatar_miss` / `avatar_no_damage` / `npc_hit` strings. `:on_hit` receives `MonsterAttackResultPayload` including post-armor `total_damage`.

### Monster Groups and Pack Weights

Overmap terrains, buildings, and hordes draw spawns from `ccb.content.MonsterGroup` pools rather than hardcoded monster IDs. Setting `load_mode = "append"` lets your Mod inject new enemies into vanilla spawn groups non-destructively:

```lua
local ccb = require("ccb")

-- Append patrol drones into a spawn group (creates the group automatically if absent)
local grp = ccb.content.MonsterGroup {
    id = "GROUP_ROBOT_PATROL",
    default_monster = "mon_cleanwater_drone_scout",
    load_mode = "append",
}
-- Arguments: monster_id, weight 120, cost_multiplier 2, pack_minimum 1, pack_maximum 3
grp:monster("mon_cleanwater_drone", 120, 2, 1, 3, {
    starts = ccb.services.time.duration(3, "days"), -- Unlock 3 days after the cataclysm begins
    conditions = { "DAY", "DUSK" },                 -- Restrict natural spawns to daytime and dusk
})
ccb.content.add(grp)
```

- **`:monster` and `:group` parameters**: `weight` sets non-negative selection frequency; `cost_multiplier` scales how much regional spawn budget each pack consumes (raise this on elite monsters so one roll does not flood a block); `pack_minimum..pack_maximum` sets squad size per roll.
- **`MonsterGroupSpawnOptions`**: supports `starts` / `ends` (`TimeDuration` evolution windows; `ends = 0` stays active forever), `conditions` (`"DAY"`, `"NIGHT"`, `"SUMMER"`, `"WINTER"`), `event` (holiday filter), and `ammo` (`{ { id = "...", minimum = 10, maximum = 30 } }`).

---

## Loot Tables with ItemGroup

Monster `death_drops`, mapgen loot racks, and runtime supply drops all sample from `ccb.content.ItemGroup`. Always pick the right `kind` before adding entries:

| Group `kind` | Roll mechanics | Meaning of `probability` | Best used for |
| --- | --- | --- | --- |
| **`"collection"`** | **Independent per-entry rolls**: every child rolls its own percentage die; zero, several, or all entries may drop together. | `0..100` independent percentage (`100` guarantees the item). | Monster `death_drops` (guaranteed scrap + 40% battery), survival kits. |
| **`"distribution"`** | **Weighted single pick**: sums all child weights and picks **exactly one** child per roll. | Positive relative integer weight (need not sum to 100). | Random weapon lockers, junk drawers, or an inline "pick one rare module" sub-pool. |

Using `:entry(options)`, you can nest an inline `distribution` inside a `collection`, override stack counts, battery/ammo charges, and seal items inside containers:

```lua
local ccb = require("ccb")
-- Define the drone's death_drops table: collection rolls each entry's percentage independently
local drops = ccb.content.ItemGroup { id = "ig_cleanwater_drone_drops", kind = "collection" }
drops:entry { item = "scrap", probability = 85, count = { 2, 4 } }
drops:entry { item = "light_battery_cell", probability = 40, charges = { 20, 80 } }
-- 25% chance to roll once against an inline weighted distribution pool
drops:entry {
    probability = 25,
    distribution = {
        { item = "water_purifier", probability = 50, charges = { 5, 10 }, container = "bag_plastic", sealed = true },
        { item = "9mm", probability = 35, charges = { 15, 30 } },
        { group = "tools_electronics", probability = 15 },
    },
}
ccb.content.add(drops)

-- Inject custom loot into an existing vanilla distribution group without wiping prior entries
local patch = ccb.content.ItemGroup { id = "electronics", kind = "distribution" }
patch:item("light_battery_cell", 15)
ccb.content.extend_item_group(patch)
```

Key `ItemGroup` options, `:entry` overrides, and registration modes:

- **Top-level group options**: `with_ammo` and `with_magazine` (`0..100` percent chance for spawned guns/tools to come loaded); `container`, `sealed` (default `true`), and `overflow` (`'none' | 'spill' | 'discard'`) wrap the entire group's output inside a container item.
- **Shorthands vs. `:entry(options)`**: `:item(id, probability?, variant?)` and `:group(id, probability?)` cover quick rows. Use `:entry` when specifying `count = { min, max }`, `charges = { min, max }` (`-1` uses native default/full capacity), `ammo = { item = "..." }`, `container` (`"null"` strips default packaging), `damage = { min, max }`, `dirt`, `flags`, or nested `collection` / `distribution` arrays.
- **Three registration calls**: `ccb.content.add` registers a brand-new group ID; `ccb.content.extend_item_group` appends entries to an existing group of matching `kind` with transactional rollback; `ccb.content.upsert_item_group` adds or replaces the group at your Mod's load position.

---

## Runtime Creature, Spawn & Horde Control

Once `world_ready` fires, four dedicated `ccb.services.*` submodules let you inspect creatures, tame or command monsters, spawn packs safely, and steer overmap hordes.

### Shared Creature Snapshots and Sight Queries

`ccb.services.creatures` works uniformly across the player avatar, NPCs, and monsters — making it your go-to module for threat scanning, line-of-sight checks, detached stat snapshots, and direct damage or healing:

```lua
local ccb = require("ccb")
local function scan_visible_threats()
    local avatar = ccb.services.creatures.avatar()
    -- Scan up to 16 hostile monsters within 25 tiles seen by the avatar (returns ok = false if invalid)
    local page = ccb.services.creatures.nearby(avatar, {
        radius = 25, kind = "monster", attitude = "hostile", visible_only = true, limit = 16,
    })
    if page.ok == false then return 0 end
    for _, entry in ipairs(page.items) do
        local h = entry.handle
        -- Read a detached snapshot and verify unobstructed geometric line of sight
        local snap_res = h:is_valid() and ccb.services.creatures.snapshot(h) or nil
        local los_res = h:is_valid() and ccb.services.creatures.has_line_of_sight(avatar, h) or nil
        if snap_res and snap_res.ok and los_res and los_res.ok and los_res.value then
            ccb.services.diagnostic(string.format("Threat %s: HP %d/%d, speed %d",
                snap_res.value.display_name, snap_res.value.hp, snap_res.value.hp_max, snap_res.value.speed))
        end
    end
    return page.total
end
```

Core `ccb.services.creatures` capabilities:

- **Lookup & pagination**: `avatar()` returns the live avatar `GameHandle`; `at(abs_ms_pos, allow_hallucination?)` resolves the creature occupying an absolute map square (`allow_hallucination` defaults to `true`); `nearby(observer, options?)` filters by `radius`, `kind` (`'any' | 'character' | 'avatar' | 'npc' | 'monster'`), `attitude` (`'any' | 'hostile'`), `visible_only`, `include_avatar`, and `limit` (`1..256`).
- **Detached snapshots & trait checks**: `snapshot(handle)` returns `CcbCreatureSnapshot` (`kind`, `hp`, `hp_max`, `hp_percent`, `speed`, `moves`, `position`, `type_id`, plus monster-specific `friendly`, `friendly_value`, `anger`, `morale`, and `vision_range`); `has_species(h, species_id)`, `has_flag(h, flag_id)`, `has_flag_text(h, raw_flag)`, and `volume_ml(h)` (in `ml`).
- **Three distinct sight tests**: `can_see(observer, target)` evaluates lighting, blindness, and senses (`Creature::sees`); `player_can_see(target)` checks active player-camera visibility; `has_line_of_sight(observer, target)` checks pure map geometry regardless of darkness; `visible_monsters(avatar, dir)` summarizes safe-mode danger along `"N"`, `"SE"`, etc.
- **Damage & healing**: `damage(target, damage_type_id, amount, opts?)` and `heal(target, body_part_id, amount)` (adjusting aggregate HP on monsters).

### Taming, Disposition and Monster Control

When operating specifically on live monsters, `ccb.services.monsters` controls pet/friendly allegiance, anger and morale tuning, temporary summon lifespans, on-demand spell abilities, and fast unpaginated population counts:

```lua
local ccb = require("ccb")
local function tame_and_empower_drone(drone_handle, avatar_handle)
    if not drone_handle:is_valid() then return false end
    -- Make permanently friendly (-1 native friendly counter; false resets to 0)
    local friend_res = ccb.services.monsters.set_friendly(drone_handle, true)
    if not friend_res.ok then return false end
    -- Clear anger and boost morale (positive friendly values decay by 1 per turn; negative is permanent)
    ccb.services.monsters.set_disposition(drone_handle, { anger = 0, morale = 100, friendly = -1 })
    -- Convert into a 30-minute summon bound to the avatar without leaving items/corpse on expiry (false)
    local span = ccb.services.time.duration(30, "minutes")
    ccb.services.monsters.set_summon(drone_handle, span, avatar_handle, false)
    -- Trigger an immediate monster fake-spell burst independent of normal attack cooldown ticks
    local pulse_spell = ccb.services.types.id("spell", "cleanwater_emp_burst")
    if pulse_spell:is_valid() then
        ccb.services.monsters.cast_spell(drone_handle, pulse_spell, { min_level = 2 })
    end
    return true
end
```

Key `ccb.services.monsters` methods and runtime mechanics:

- **Taming & disposition**: `set_friendly(mon, true)` assigns permanent friendliness (`-1`); `set_disposition(mon, { anger?, morale?, friendly? })` sets exact counters (`friendly > 0` counts down temporary pacification turns, `0` is wild, `< 0` is permanent), while `modify_disposition(mon, deltas)` applies signed deltas.
- **Abilities, HP & death**: Regular special attack cooldowns tick automatically per `MonsterAttack` `cooldown` and `:policy`; to fire a monster ability on demand from script, call `cast_spell(mon, spell_id, { hit_self?, min_level?, max_level? })`. `set_hp(mon, hp)` assigns raw aggregate HP, and `die(mon, { remove_corpse?, suppress_message? })` runs full native death callbacks and events (`remove_corpse = true` suppresses `death_drops`).
- **Fast counts & sightline Reverse-lookup**: `nearby(origin, radius, ids?)` lists live monsters on the same Z-level (`0..1000` tiles); `seeing_position(pos, radius)` returns all monsters currently able to see a tile; `count_nearby`, `count_species_nearby`, and `count_groups_nearby` count matching monsters with `{ radius? = 1000, attitude? = "hostile" | "friendly" | "both" }` (defaulting to `"hostile"`).

### Safe Monster, Pack and NPC Spawning

Never guess a raw coordinate offset to force-spawn ambushers — if that square is a brick wall or deep water, placement will collide. `ccb.services.spawns` automatically searches valid passable tiles across a `0..60` tile ring:

```lua
local ccb = require("ccb")

local function deploy_ambush_and_scout(center_abs_ms)
    local group_id = ccb.services.types.id("monster_group", "GROUP_ROBOT_PATROL")
    -- Roll 4 patrol monsters onto valid outdoor tiles 5..12 map squares from center_abs_ms
    local pack_res = ccb.services.spawns.population(group_id, center_abs_ms, {
        count = 4,
        min_radius = 5,
        max_radius = 12,
        outdoor_only = true,
    })
    -- Safely place a unique field scout NPC 1..3 tiles away (skips duplicate unique_id clones)
    local npc_tpl = ccb.services.types.id("npc_template", "cleanwater_field_scout")
    local npc_res = npc_tpl:is_valid() and ccb.services.spawns.npc(npc_tpl, center_abs_ms, {
        min_radius = 1,
        max_radius = 3,
        unique_id = "cleanwater_scout_alpha",
    }) or nil
    return (pack_res.ok and pack_res.value.spawned or 0), (npc_res and npc_res.ok)
end
```

`ccb.services.spawns` methods and defaults:

- **Single monster placement**: `monster(mon_id, pos, radius?, upgrade?)` checks the center square first, then expands outward up to `radius` (default `0`, max `60`), with **`upgrade` defaulting to `true`** (automatically scaling the monster to current world evolution progress!). Use `monster_configured(mon_id, pos, opts)` or `monster_from_group(group_id, pos, opts)` for full options.
- **`CcbMonsterSpawnOptions`**: supports `min_radius` / `max_radius` (`0..60`), `outdoor_only` / `indoor_only` (mutually exclusive), `open_air_allowed`, `upgrade`, `friendly`, `pet` (marks directly as a player pet), `pacified`, `hallucination`, `temporary_drop_items`, `name`, `summoner`, and `lifespan`. If every candidate tile is obstructed, `res.ok` fails closed with `"blocked"` instead of telefragging walls.
- **Packs, NPCs & hallucinations**: `population(mon_or_group_id, pos, opts)` places multiple creatures (`min_radius` defaults to `1`, `max_radius` defaults to `10`; passing a `monster_group` re-draws weights on each attempt); `npc(template_id, pos, opts)` spawns a template NPC with optional `unique_id`, `traits`, and `lifespan`. Also provides `hallucination`, `hostile_hallucination`, `group_members`, and `choose_monster_from_group`.

### Overmap Horde Queries, Steering and Dispersal

When an event needs to lure roaming hordes toward a siren tower or disperse enemies surrounding an outpost, use `ccb.services.hordes`. Pay close attention to coordinate scales: **area query centers take absolute overmap-terrain coordinates (`abs_omt`), whereas individual entity spawns, destinations, and signal broadcasts take absolute map-square coordinates (`abs_ms`)**:

```lua
local ccb = require("ccb")
local function pulse_lure_or_disperse(avatar_abs_ms, lure_abs_ms)
    -- Project the player's fine map square up to abs_omt and broadcast an acoustic lure signal
    local center_omt = ccb.services.coords.project_to(avatar_abs_ms, "omt")
    local sum, limits = ccb.services.hordes.summary(center_omt), ccb.services.hordes.limits()
    ccb.services.hordes.broadcast_signal(lure_abs_ms, math.min(60, limits.maximum_signal_power))
    -- Query active and idle horde entities within a 4-OMT radius around the player
    local page = ccb.services.hordes.entities(center_omt, {
        radius = math.min(4, limits.maximum_radius), flavors = { "active", "idle" }, limit = 32,
    })
    for _, ent in ipairs(page.items) do
        if ent.token:is_valid() then
            -- Disperse entities within 12 tiles (invalidates ent.token); steer outer entities to lure
            if ent.position:game_distance(lure_abs_ms) <= 12 then
                ccb.services.hordes.remove_entity(ent.token)
            else
                ccb.services.hordes.alert_entity(ent.token, lure_abs_ms, 40)
            end
        end
    end
    return sum.estimated_size
end
```

`ccb.services.hordes` capability summary:

| Category | Core functions | Coordinate / token rules & behavior |
| --- | --- | --- |
| **Quotas & definitions** | `limits()`, `definitions(opts?)`, `definition(group_id)`, `monsters(group_id, recursive?, opts?)`, `contains(group_id, mon_id)` | Inspect maximum query radius, tracking intensity, and signal power (`CcbHordeLimits`), plus registered horde monster-group rosters. |
| **Situational awareness** | `summary(abs_omt)`, `entities(abs_omt, opts?)`, `entity(token)` | Scans existing overmaps only (`existing_only = true`, never force-generating unexplored overmaps); `flavors` filters `"active"`, `"idle"`, `"dormant"`, `"immobile"`. |
| **Spawning & steering** | `spawn_entity(abs_ms, mon_id)`, `alert_entity(token, dest_abs_ms, intensity)`, `broadcast_signal(center_abs_ms, power)` | `spawn_entity` inserts an overmap-tracked monster and returns a valid `HordeEntityToken`; `alert_entity` updates destination and tracking intensity (token stays valid); `broadcast_signal` attracts surrounding hordes. |
| **Dispersal** | `remove_entity(token)` | Removes the tracked horde entity from the overmap; the `HordeEntityToken` becomes stale immediately after commit. |
| **Legacy submap groups** | `legacy_groups(abs_omt, opts?)`, `legacy_group(tok)`, `spawn_legacy_group(opts)`, `update_legacy_group(tok, opts)`, `remove_legacy_group(tok)` | Manages legacy population-based groups keyed by absolute submap coordinates (`abs_sm`) and `LegacyHordeToken`, including `population`, `interest` (`15..100`), and `behavior` (`'none' \| 'city' \| 'roam' \| 'nemesis'`). |

---

## Related Tutorials & API Reference

- **Related Modding Tutorials**:
  - [Content Registration & Data Lua](content-data-lua.md): transactional `ccb.content` builders, load order, and `*.data.lua` conventions.
  - [Runtime Scripting & Services](scripting-and-services.md): generation-safe `GameHandle` rules, `CcbResult` error handling, and writable callback phases.
  - [Local Map, Coords & Mapgen](local-map-and-mapgen.md): coordinate projections, custom terrain/traps, and placing loot/monsters inside procedural buildings.
  - [Overmap, Zones & Weather](overmap-zones-and-weather.md): combining overmap searches and weather events with horde migrations.
  - [NPCs, Factions & Camps](npcs-factions-and-camps.md): human survivor factions, companion NPC templates, and camp defenses.
  - [Native Hooks & Custom Events](native-hooks-and-events.md): synchronous lifecycle hooks including `on_monster_upgraded` and cross-Mod event buses.
- **API Dictionary Volumes**:
  - [Content Builders Reference](../api/lua/v1/reference/content.md#monsterdefinition): full field cards for `MonsterDefinition`, `MonsterAttackDefinition`, `MonsterGroupDefinition`, `WeakpointSetDefinition`, `HarvestDefinition`, and `ItemGroupDefinition`.
  - [Combat, Monsters & Hordes Services](../api/lua/v1/reference/services-combat.md#ccbcreaturesapi): per-function cards for `ccb.services.creatures`, `monsters`, `spawns`, and `hordes`.
  - [Runtime & Events Reference](../api/lua/v1/reference/runtime-and-events.md) · [Lua Platform v1 Cheatsheet](../api/lua/v1/cheatsheet.md).
