---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.spells-and-martial-arts
title: Spells, Enchantments & Martial Arts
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
- data/mods/Lua_First_Example/content/magic_and_spells.lua
source_symbols:
- Spell
- Enchantment
- CcbSpellsApi
- MartialArt
- CcbMartialArtsApi
source_queries: []
source_fingerprint: 9d782c68ee17ab8c90fb119460c1277077788a5f8845bbc533553d603126b7c9
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6db77035902c1c4c9937c7b98570ac7b768dff01b088bd02c09c7f5496c81826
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
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/spells-and-martial-arts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/spells-and-martial-arts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/spells-and-martial-arts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/spells-and-martial-arts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/magic_and_spells.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/magic_and_spells.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.spells-and-martial-arts%29%3A+&body=Document+ID%3A+mods.spells-and-martial-arts%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Spells, Enchantments & Martial Arts

Arcane fireballs, bionic EMP discharges, relic talismans that retaliate when struck, and counter-attacking martial arts styles all build on three tightly connected CCB subsystems: **spells and magic systems** execute targeted or area effects, **enchantments** supply passive stat modifiers and reactive procs, and **martial arts with combat techniques** govern limb blocks, stance buffs, weapon rules, and special melee maneuvers.

Keep these reference volumes open alongside this chapter: [Content Definitions](../api/lua/v1/reference/content.md) · [Combat, Monster & Spell Services](../api/lua/v1/reference/services-combat.md) · [Character, Condition & Progression Services](../api/lua/v1/reference/services-characters.md).

## How Magic, Enchantments, and Martial Arts Work

Before authoring your first spell or fighting style, understand how these three layers compose, when definitions register versus when live services run, and which units each field expects:

- **How the three layers interconnect**:
    - **Spells (`Spell` / `define_spell`)** are not limited to manual player spellcasting — they also serve as the reusable effect payload triggered by periodic enchantment pulses (`:every`), melee counter-procs (`:hit_you` / `:hit_me`), bionic activations (`Bionic:activation_spell`), and activated items (`Item:cast_spell`).
    - **Enchantments (`Enchantment`)** attach seamlessly to items (`:passive_enchantment`), mutations (`enchantments`), bionics (`Bionic:enchantment`), and status effects (`EffectType:enchantment`), aggregating flat addends, percentage multipliers, damage mitigation, and ambient field emissions (`emitter`).
    - **Martial arts and techniques (`MartialArt` & `Technique`)** combine declarative stance buff arrays (`static_buffs`, `onhit_buffs`, `ondodge_buffs`, etc.) with named Lua callbacks invoked on crits, kills, blocks, or technique impacts.
- **Choosing `.data.lua` ordered definitions vs. `main.lua` builders**:
    - When building large spell catalogs with `copy_from` inheritance or full martial arts styles with stance buff tables (`static_buffs`, `onmove_buffs`, `onkill_buffs`), author them inside `*.data.lua` files (`ordered_data_files = true` in `mod.lua`) using `define_magic_type`, `define_spell`, `define_technique`, `define_martial_art`, and `set_martial_art_handler`.
    - When authoring compact scripted abilities in `main.lua`, construct `ccb.content.MagicType`, `Spell`, `Enchantment`, `Technique`, and `MartialArt` handles and submit them with `ccb.content.add` (or override prior definitions via `upsert_spell` / `upsert_enchantment`).
- **Units and read-only evaluation rules**:
    - Casting speed `base_casting_time` uses **native move points**: `100` moves equals `1` standard turn (`1` second) for a character at `100` speed.
    - Spell `min_duration` / `max_duration` uses **1/100-turn move units**: `6000` equals `60` turns (`1` minute).
    - **Read-only evaluation phases**: `MagicType` progression/failure formulas, `Enchantment` stat/condition callbacks, and `Technique:active_when` predicates execute in a read-only evaluation context (including during save-load cache reconstruction before `world_ready`). Never spawn monsters or mutate inventories inside formula predicates — perform world mutations inside `:lua_impact`, martial-art phase handlers, or active item/task callbacks.

## Magic Systems and Casting Rules

To build a custom supernatural or technological tradition — with its own energy resource, custom XP-to-level progression curve, casting restrictions, and backfire behavior — register a `ccb.content.MagicType` (or `ccb.content.define_magic_type` in `.data.lua`):

```lua
local ccb = require("ccb")

-- Register paired inverse XP-to-level formulas and a backfire callback by ID
ccb.runtime.handler("my_mod_cyber_lvl_for_xp", function(p)
    -- Reach level N at 100 * N^2 XP (must return a non-negative level)
    return math.floor(math.sqrt(math.max(0, p.experience or 0) / 100))
end)
ccb.runtime.handler("my_mod_cyber_xp_for_lvl", function(p)
    return (p.level or 0) * (p.level or 0) * 100
end)
ccb.runtime.handler("my_mod_cyber_backfire", function()
    ccb.services.message("Overloaded neural circuits arc harmlessly across your fingertips!", "bad")
end)
```

Next, instantiate the `MagicType` builder, bind its energy pool, restriction flag, and formula IDs, and register it:

```lua
local cyber = ccb.content.MagicType {
    id = "magic_my_cybermancy",
    energy = "mana",                    -- Resource pool: mana / bionic / stamina / hp / vitamin / none
    energy_color = "c_light_cyan",      -- UI color name for resource readouts
    cannot_cast_message = "An electromagnetic dampening field blocks your neural protocol!",
    failure_cost_fraction = 0.5,        -- Failed casts still spend 50% of the energy cost
    failure_experience_fraction = 0.25, -- Failed casts still award 25% of casting XP
}
-- Block casting under SILENT_AURA and bind the progression pair and failure callback
cyber:cannot_cast_when("SILENT_AURA")
cyber:progression("my_mod_cyber_lvl_for_xp", "my_mod_cyber_xp_for_lvl")
cyber:on_failure("my_mod_cyber_backfire")
ccb.content.add(cyber)
```

Key `MagicType` (and `define_magic_type`) options and methods:

- **Energy pools and casting gates**:
    - `energy` (`energy_source` in `define_magic_type`): `'mana'`, `'stamina'`, `'bionic'`, `'hp'`, `'vitamin'`, or `'none'` (default `'none'`); `'vitamin'` requires `vitamin = "<vitamin_id>"`.
    - `max_book_level`: optional cap on the highest spell level trainable from spellbooks for this magic system.
    - `:cannot_cast_when(flag_id)` (`cannot_cast_flags` in `define_magic_type`): blocks casting whenever the character carries `flag_id`, displaying `cannot_cast_message`.
- **Custom formula callbacks**:
    - `:progression(level_for_exp_handler, exp_for_level_handler)`: must be supplied as a consistent inverse pair receiving `{ magic_type_id, spell_id, phase, input, experience, caster }` and `{ ..., level, caster }`.
    - `:casting_experience(handler_id)`, `:failure_chance(handler_id)` (returns a probability in `0..1`), `:failure_cost(handler_id)`, `:failure_experience(handler_id)`, and side-effect handler `:on_failure(handler_id)`.

## Defining Spells and Impact Callbacks

Spells can either run fast native effects (cone/blast damage, healing, summoning, terrain transforms, or field generation) or invoke a Lua handler on every affected map tile.

### Declarative Spells and Level Scaling

In `*.data.lua`, `ccb.content.define_spell` authors complete level-scaling curves for damage, range, area of effect, casting speed, energy cost, chained follow-up spells, and level-up spell unlocks:

```lua
local ccb = require("ccb")

ccb.content.define_spell {
    id = "my_mod_arc_pulse",
    name = ccb.content.text("Cleanwater Arc Pulse"),
    description = ccb.content.text("Projects a cone of high-voltage arcs that shock hostile targets."),
    magic_type = "magic_my_cybermancy",
    spell_class = "NONE",                  -- School Mutation trait ID, or "NONE" for classless spells
    energy_source = "MANA",                -- MANA / BIONIC / STAMINA / HP / NONE
    shape = "cone", effect = "attack", damage_type = "electric",
    valid_targets = { "hostile", "ground" },
    difficulty = 4, max_level = 15,        -- Difficulty 4, trainable up to level 15
    min_damage = 12, damage_increment = 3.5, max_damage = 65,
    min_range = 4,   range_increment = 0.4,  max_range = 10,
    min_aoe = 2,     aoe_increment = 0.2,    max_aoe = 5,
    base_casting_time = 150, casting_time_increment = -4, final_casting_time = 90,
    base_energy_cost = 80,   energy_increment = -2,       final_energy_cost = 50,
    extra_spells = { { spell = "my_mod_arc_aftershock", self = false } },
    learned_spells = { { spell = "my_mod_thunder_lance", level = 10 } },
    flags = { "LOUD", "SOMATIC", "RANDOM_DAMAGE" },
}
```

Core `define_spell` and `ccb.content.Spell` parameters and scaling rules:

| Field (`Spell` Builder Method) | Default / Unit | Role & Level-Scaling Rules |
| --- | --- | --- |
| `shape` | `"line"` | Area geometry: `"blast"` (radius around target), `"cone"` (angular cone), or `"line"` (beam) |
| `effect` / `effect_data` | `"none"` | Built-in spell action: `"attack"` (`effect_data` applies a status effect ID), `"recover_energy"`, `"spawn_item"`, `"summon"`, `"teleport_random"`, `"ter_transform"` |
| `valid_targets` (`:target(t)`) | `{}` (**required**) | Eligible targets: `"self"`, `"ally"`, `"hostile"`, `"ground"`, `"item"`, `"vehicle"`, `"none"`; refine with `targeted_species`, `ignored_species`, and `affected_bodyparts` |
| `min_damage` / `damage_increment` / `max_damage` | `0` | Level-`0` damage, per-level gain, and cap (negative damage heals on `"attack"`; pair with `min_dot` and `min_pierce` for DoT and armor penetration) |
| `min_range` / `range_increment` / `max_range` | `0` (map tiles) | Targetable tile distance across spell levels (`0` for self-centered casts) |
| `min_aoe` / `aoe_increment` / `max_aoe` | `0` (tiles / deg) | Blast radius in tiles (`"blast"`), cone spread (`"cone"`), or beam width (`"line"`) |
| `min_duration` / `duration_increment` / `max_duration` | `0` (`1/100` turn) | Duration for applied status effects, summons, or fields (`6000` = `60` turns) |
| `base_casting_time` / `casting_time_increment` / `final_casting_time` | `0` (moves) | Move-point cost curve (`100` moves ≈ `1` second; negative increments speed up casting at higher levels) |
| `base_energy_cost` / `energy_increment` / `final_energy_cost` | `0` | Resource cost curve paid in mana, stamina, HP, or bionic energy |
| `energy_source` / `magic_type` | None | Resource pool (`"MANA"`, `"BIONIC"`, `"STAMINA"`, `"HP"`, `"NONE"`) or custom `magic_type` ID |
| `spell_class` / `skill` | `"NONE"` / `"spellcraft"` | `spell_class` names a school `Mutation` trait ID (granted on learning, or `"NONE"` for classless spells) |
| `difficulty` / `max_level` | `0` | Base casting difficulty and level ceiling |
| `extra_spells` (`additional_spells` or `:extra_spell` on `Spell`) | `{}` | Chained fake-spell procs `{ spell, level?, max_level?, self?, trigger_once_in? }` fired alongside the primary cast (note: replaces legacy JSON `extra_effects`) |
| `learned_spells` (`:learn_spell(id, lvl)`) | `{}` | Automatically teaches follow-up spells once this spell reaches `level` (replaces legacy JSON `learn_spells`) |
| `flags` (`:flag(id)`) | `{}` | Common flags: `"SILENT"`, `"LOUD"`, `"NO_HANDS"`, `"NO_LEGS"`, `"SOMATIC"`, `"VERBAL"`, `"CONCENTRATE"`, `"NO_FAIL"`, `"IGNORE_WALLS"`, `"RANDOM_DAMAGE"`, `"PERMANENT"` |

> To create a spellbook or scroll that teaches spells from an item menu, call `item:teach_spells({ "my_mod_arc_pulse" })` on your `ItemDefinition`. To build a wand or grenade that casts a spell on activation or countdown expiry, call `item:cast_spell({ spell = "my_mod_arc_pulse", level = 5, no_fail = true })` or `item:cast_spell_on_expiry(...)`.

### Custom Lua Spell Impact Handlers

When native spell effects cannot express a mechanic (such as draining stamina from every enemy inside a blast radius to restore the caster), bind `:lua_impact(handler_id)` on `ccb.content.Spell` (or `impact_handler` on `define_spell`). CCB invokes your handler once for **each tile accepted by the spell's area shape**:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_siphon_impact", function(payload)
    -- payload supplies live caster, optional target_creature, bubble target, and spell level
    local caster, victim = payload.caster, payload.target_creature
    if not caster or not caster:is_valid() then return end
    if victim and victim:is_valid() and victim ~= caster then
        -- Restore stamina to the caster for each valid enemy caught in the blast
        ccb.services.needs.modify(caster, { stamina = 40 + (payload.level or 0) * 15 })
    end
end)

local siphon = ccb.content.Spell {
    id = "my_mod_stamina_siphon",
    name = ccb.content.text("Vitality Siphon"),
    description = ccb.content.text("Drains vigor from creatures in the target area to restore stamina."),
    shape = "blast", energy_source = "MANA",
    base_energy_cost = 60, base_casting_time = 100,
    min_range = 6, max_range = 6, min_aoe = 1, max_aoe = 1, max_level = 10,
}
siphon:target("hostile"):lua_impact("my_mod_siphon_impact")
ccb.content.add(siphon)
```

If you want your callback invoked **once per cast** at the aim center rather than once per AoE tile, call `:lua_effect(handler_id)` instead; for custom caster or target eligibility checks, chain `:caster_when(handler_id, fail_msg)` and `:target_when(handler_id, fail_msg)`.

## Passive and Reactive Enchantments

`ccb.content.Enchantment` packages passive modifiers and reactive combat triggers that can be attached to items, mutations, bionics, or status effects. Each enchantment pairs an **equipment location (`has`)** with an **activation gate (`condition`)**:

```lua
local ccb = require("ccb")

local aegis = ccb.content.Enchantment {
    id = "ench_my_cleanwater_aegis",
    has = "WORN",                   -- Active only while worn (HELD / WIELD / WORN)
    condition = "ALWAYS",           -- Always active in that slot (ALWAYS / ACTIVE / INACTIVE)
    emitter = "emit_glimmer",       -- Continuously emits a registered Emission field aura
}
-- Stat & armor modifiers: add applies a flat delta, multiply adds a percentage (0.10 = +10%)
aegis:value("STRENGTH", { add = 2 })
aegis:value("SPEED", { multiply = 0.10 })
aegis:value("ARMOR_ALL", { add = 3 })
-- Reduce incoming cutting damage by 20% before armor (multiply = -0.20)
aegis:incoming_damage("cut", { multiply = -0.20 })
-- Pulse a level-1 self-targeted spell every 20 turns
aegis:every(20, { spell = "my_mod_stamina_siphon", level = 1, self = true })
-- 1-in-3 chance to zap targets you strike in melee; 100% chance to pulse when enemies hit you
aegis:hit_you({ spell = "my_mod_arc_pulse", level = 2, self = false, trigger_once_in = 3 })
aegis:hit_me({ spell = "my_mod_arc_pulse", level = 1, self = true, trigger_once_in = 1 })
ccb.content.add(aegis)
```

Attach `"ench_my_cleanwater_aegis"` to any item via `item:passive_enchantment("ench_my_cleanwater_aegis")` (or reference it on a `Mutation`, `Bionic`, or `EffectType`). Complete `ccb.content.Enchantment` options and builder methods:

- **Carry location `has` and condition `condition`**:
    - `has`: defaults to `"HELD"` (active anywhere in inventory, wielded, or worn), alongside `"WIELD"` (must be wielded) and `"WORN"` (must be worn). Non-item hosts (mutations, bionics, effects) satisfy location checks automatically.
    - `condition`: defaults to `"ALWAYS"`; `"ACTIVE"` restricts the enchantment to powered-on tools, active mutations, or active CBMs, while `"INACTIVE"` applies only while turned off.
    - Scripted conditions via `:active_when(handler_id)`: sets `condition = "DIALOG_CONDITION"`. Declare `load_character_inputs = { pain = true, effects = { ... }, environment = { outside = true } }` in the constructor table so detached character/weather facts remain available during save-load cache reconstruction!
- **Stat, speed, and armor modifiers (`values` array or builder methods)**:
    - `:value(target, { add?, multiply?, add_handler?, multiply_handler? })` (or constructor `values = { { value = "SPEED", add = 10 }, ... }`): common `target` keys include core stats (`"STRENGTH"`, `"DEXTERITY"`, `"PERCEPTION"`, `"INTELLIGENCE"`), mobility and carry capacity (`"SPEED"`, `"ATTACK_SPEED"`, `"MOVE_COST"`, `"CARRY_WEIGHT"`), magic and bionic power (`"MAX_MANA"`, `"REGEN_MANA"`, `"CASTING_TIME_MULTIPLIER"`, `"BIONIC_POWER"`, `"POWER_TRICKLE"`), and defense/survival (`"ARMOR_ALL"`, `"MAX_HP"`, `"MAX_STAMINA"`, `"REGEN_STAMINA"`, `"DODGE_CHANCE"`, `"MELEE_DAMAGE"`, `"NIGHT_VIS"`, `"CLIMATE_CONTROL_HEAT"`).
    - Damage-type and limb modifiers: `:incoming_damage(damage_type, options)` (`incoming_damage_mod`), `:post_armor_damage(damage_type, options)` (`incoming_damage_mod_post_absorbed`), `:melee_damage(damage_type, options)` (`melee_damage_bonus`), `:skill(skill_id, options)`, `:encumbrance(bodypart, options)`, `:max_hp(bodypart, options)`, and `:limb_score(score_id, options)`.
    - Custom named keys via `:custom(key, options)`: queried at runtime through `ccb.services.characters.enchantment_value(character, key, base?)` (call `characters.recalculate_enchantments(character)` to rebuild the cache immediately after external variable edits).
- **Intermittent pulses, melee procs, and auras**:
    - `:every(turns, fake_spell)` (`intermittent_effects = { { frequency_turns = N, spell = { ... } } }` in constructor tables — note CCB uses `:every` / `intermittent_effects` rather than legacy JSON `intermittent_activation`): fires `{ spell, level?, max_level?, self?, trigger_once_in?, trigger_message?, npc_trigger_message? }` every `turns` turns.
    - `:hit_you(fake_spell)` (`hit_you_effect`) and `:hit_me(fake_spell)` (`hit_me_effect`): proc when the bearer lands a melee hit or is struck in melee (`self = false` targets the attacker/defender; `self = true` targets the bearer).
    - `emitter`: emits a registered `Emission` field aura; `:effect(effect_id, intensity)` maintains a status effect; `:mutation(trait_id)` grants a temporary trait; `:vision(options)` configures custom thermal/sense vision.

## Scripting Spells and Mana at Runtime

At runtime, `ccb.services.spells` manages known spellbooks, levels, experience, casting modifiers, and mana pools, while `ccb.services.characters.cast_spell` (or `spells.queue_cast`) fires spells from script:

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_empower_and_cast", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local pulse_id = types.id("spell", "my_mod_arc_pulse")
    -- Teach the spell at level 3 (bypassing school prerequisites) or grant +250 spell XP
    if not ccb.services.spells.knows(actor, pulse_id).value then
        ccb.services.spells.learn(actor, pulse_id, { force = true, level = 3 })
    else
        ccb.services.spells.gain_experience(actor, pulse_id, 250)
    end
    -- Spend 40 mana when available and fire an immediate level-3 proc cast
    local mana = ccb.services.spells.mana(actor)
    if mana.ok and mana.value.current >= 40 then
        ccb.services.spells.modify_mana(actor, -40)
        ccb.services.characters.cast_spell(actor, pulse_id,
            { min_level = 3, hit_self = false, message = "Your talisman unleashes a crackling arc!" })
    end
    return 1
end, 1)
```

Complete `ccb.services.spells` and scripted casting toolkit:

- **Learning, forgetting, and querying known spells**:
    - `knows(character, spell_id)` / `can_learn(character, spell_id)`: returns `CcbResult<boolean>`.
    - `learn(character, spell_id, { force?, level?, experience? })` (`force = true` bypasses school/trait prerequisites) and `forget(character, spell_id)`.
    - `get(character, spell_id)` / `list(character, { offset?, limit?, query? })`: reads live spell level and XP snapshots; inspect static registry definitions via `definition(spell_id)` and `definitions(options?)`.
    - School totals: `count(character, school_trait_id?)`, `school_level(character, school_trait_id)` (highest effective level in that school, or `-1`), and `level_sum(character, school_trait_id?, min_level?)`.
- **Levels, experience, and temporary casting adjustments**:
    - Direct setters and deltas: `set_level(character, spell_id, level)` (negative levels forget the spell; non-negative levels learn/update without granting the school trait), `gain_levels(character, spell_id, delta)`, `set_experience(character, spell_id, exp, native_assignment?)`, `gain_experience(character, spell_id, amount)`, and pure threshold query `experience_for_level(spell_id, level)`.
    - School and casting modifiers: `adjust_school_levels(character, school_id, delta)`, `set_level_adjustment(character, amount, spell_id?)`, `set_school_level_adjustment(character, school_id, amount)`, and `adjust_casting(character, property, amount, filter_options?)` (temporarily offsets `'caster_level'`, `'casting_time'`, `'damage'`, `'cost'`, `'aoe'`, `'range'`, `'duration'`, `'difficulty'`, `'somatic_difficulty'`, `'sound'`, or `'concentration'` filtered by spell, school, Mod, or flag!).
- **Mana pool management**:
    - `mana(character)`: returns `{ current, maximum }` as integers.
    - `set_mana(character, amount)` / `modify_mana(character, signed_delta)`: updates current mana within normal bounds; `set_mana_raw(character, amount)` writes uncapped/overcharged mana values directly.
- **Two ways to cast spells via script**:
    - **Immediate proc cast (best for items, triggers, and events)**: `ccb.services.characters.cast_spell(character, spell_id, { min_level?, max_level?, hit_self?, target?, targeted?, message?, npc_message? })` (`target = TripointCoord` casts non-interactively at a tile; `targeted = true` opens native targeting; monsters use `ccb.services.monsters.cast_spell`).
    - **Queued character casting activity**: `ccb.services.spells.queue_cast(character, spell_id, target_coord)` schedules a full casting activity paying normal casting time and energy (pair with `set_casting_ignore(character, true)` when temporarily bypassing silence/hand restrictions).

## Martial Arts and Combat Techniques

Close-quarters combat splits cleanly into **combat techniques (`Technique`)** — individual strikes, counters, sweeps, knockbacks, or grapples — and **martial arts styles (`MartialArt`)**, which bundle techniques with limb blocking rules, weapon allowlists, and stance buff triggers.

### Techniques and Stance Buffs

When authoring styles with multi-stack stance buffs (`static_buffs`, `onmove_buffs`, `onhit_buffs`, `ondodge_buffs`, `onkill_buffs`), declare them in `*.data.lua` with `ccb.content.define_technique` and `ccb.content.define_martial_art`:

```lua
local ccb = require("ccb")

-- Define a critical-hit wide sweep in *.data.lua: 1.3x bash, 1-tile knockback, 2-turn stun
ccb.content.define_technique {
    id = "tec_my_tide_breaker",
    name = ccb.content.text("Tide-Breaker Strike"),
    messages = { "You drive a surging palm into %s, knocking them back!", "<npcname> blasts %s back!" },
    crit_tec = true,
    unarmed_allowed = true,
    melee_allowed = true,
    aoe = "wide",
    knockback_dist = 1,
    stun_dur = 2,
    down_dur = 1,
    mult_bonuses = { { stat = "damage", type = "bash", scale = 1.3 } },
}
```

Next, bind that technique into a martial art style in `*.data.lua` with arm and leg blocks, weapon categories, and stance buffs:

```lua
-- Enable arm/leg blocks, allow staves and batons, and configure static + on-dodge buffs
ccb.content.define_martial_art {
    id = "style_my_cleanwater_flow",
    name = ccb.content.text("Cleanwater Flow"),
    description = ccb.content.text("A fluid defensive art practiced empty-handed or with staves and batons."),
    initiate = { "You settle into the flowing Cleanwater stance.", "<npcname> adopts a fluid stance." },
    primary_skill = "unarmed", learn_difficulty = 5,
    arm_block = 2, leg_block = 4, arm_block_with_bio_armor_arms = true,
    weapon_category = { "QUARTERSTAVES", "BATONS" },
    techniques = { "tec_my_tide_breaker" },
    static_buffs = { {
        id = "buff_cw_static", name = "Still-Water Guard", description = "+2 accuracy and +1 dodge attempt.",
        unarmed_allowed = true, melee_allowed = true, bonus_dodges = 1,
        flat_bonuses = { { stat = "hit", scale = 2.0 } },
    } },
    ondodge_buffs = { {
        id = "buff_cw_dodge", name = "Redirected Current", description = "+10 speed for 2 turns on dodge.",
        unarmed_allowed = true, melee_allowed = true, buff_duration = 2, max_stacks = 2,
        flat_bonuses = { { stat = "speed", scale = 10.0 } },
    } },
}
```

Key capabilities across `define_technique` / `ccb.content.Technique` and `define_martial_art` / `ccb.content.MartialArt`:

- **Technique mechanics (`define_technique` / `ccb.content.Technique`)**:
    - **Triggers and counters**: `crit_tec` (automatic critical-only; incompatible with `manual_activation`), `crit_ok`, `defensive`, `dodge_counter`, `block_counter`, `grab_break`, `miss_recovery` (halves miss move cost), `disarms` / `take_weapon`, `side_switch`, `wall_adjacent`, and `reach_tec` / `reach_ok`.
    - **Crowd control, knockback, and AoE**: `down_dur` (knockdown turns), `stun_dur` (stun turns), `knockback_dist`, `knockback_spread`, `knockback_follow`, and `aoe` sweep shapes (`"wide"`, `"impale"`, `"spin"`).
    - **Manual techniques and unarmed grappling**: set `manual_activation = true` with `cooldown_seconds` (`0..86400` s) or `cooldown_turns` to expose the move in the active technique menu; add `grapple_action = "hold" | "drag" | "throw"` (requires `strictly_unarmed = true` plus positive `grapple_power`, `grapple_stamina`, and `grapple_cooldown_turns`) for holds, drags, and throws.
    - **Scaling bonuses**: `define_technique` supports attribute/skill-scaled `flat_bonuses`, `mult_bonuses`, and on-hit status `effects`; the `ccb.content.Technique` builder exposes `:damage_multiplier(dmg_type, mult)` (`(0, 10]`), `:move_cost_multiplier(mult)`, `:accuracy_bonus(bonus)` (`[-20, 20]`), `:requires_skill(skill, lvl)`, `:weapon_category(cat)`, and `:style(style_id)` (which injects the technique into an existing style without clobbering its buffs).
- **Martial art rules (`define_martial_art` / `ccb.content.MartialArt`)**:
    - **Limb blocks and weapon policies**: `arm_block` and `leg_block` (paired with `arm_block_with_bio_armor_arms`, `leg_block_with_bio_armor_legs`, and `prevent_weapon_blocking`), plus `strictly_unarmed`, `strictly_melee`, `allow_all_weapons`, `force_unarmed`, `weapons` (`:weapon(item_id)`), and `weapon_category` (`:weapon_category(cat_id)`).
    - **11 stance buff trigger arrays (`define_martial_art`)**: `static_buffs`, `onmove_buffs`, `onpause_buffs`, `onhit_buffs`, `onattack_buffs`, `ondodge_buffs`, `onblock_buffs`, `ongethit_buffs`, `onmiss_buffs`, `oncrit_buffs`, and `onkill_buffs`, each supporting `buff_duration`, `max_stacks`, `bonus_dodges`, `free_dodges`, `bonus_blocks`, `quiet`, `stealthy`, `flat_bonuses`, and `mult_bonuses`.
    - **Auto-learning and training manuals**: unlock styles automatically via `:autolearn(skill_id, level)` or craft training manuals via `item:book({ martial_art = "style_my_cleanwater_flow", ... }):martial_arts_manual()`.

### Custom Martial Art and Technique Callbacks

To run custom Lua logic on martial-art combat phases or technique hits, register your callback with `ccb.runtime.handler` and bind its ID on the style or technique.

> **Namespace note**: attaching a phase callback to an already-loaded style in `.data.lua` uses **`ccb.content.set_martial_art_handler(style_id, phase, handler_id)`** (or `style:on(phase, handler_id)` on a `ccb.content.MartialArt` builder in `main.lua`), while the callback function itself registers on `ccb.runtime.handler`.

```lua
local ccb = require("ccb")

-- Register a style "kill" phase callback (CcbMartialArtPhaseContext) and a hit callback
ccb.runtime.handler("my_mod_flow_on_kill", function(ctx)
    if ctx.character and ctx.character:is_valid() then
        ccb.services.needs.modify(ctx.character, { stamina = 80 })
    end
end)
ccb.runtime.handler("my_mod_palm_on_apply", function(ctx)
    -- ctx is CcbTechniqueApplicationContext: apply a 2-turn stun to the struck target
    if ctx.target and ctx.target:is_valid() then
        ccb.services.effects.add(ctx.target, ccb.services.types.id("effect", "stunned"),
            ccb.services.time.duration(2, "turns"))
    end
end)
-- Bind named handlers directly on Technique and MartialArt builders in main.lua
local palm = ccb.content.Technique { id = "tec_my_pulse_palm", name = "Pulse-Shatter Palm" }
palm:requires_skill("unarmed", 3):on_apply("my_mod_palm_on_apply")
local style = ccb.content.MartialArt { id = "style_my_pulse", name = "Pulse-Shatter Form" }
style:technique("tec_my_pulse_palm"):on("kill", "my_mod_flow_on_kill")
ccb.content.add(palm)
ccb.content.add(style)
```

When your style is defined in `*.data.lua` via `define_martial_art` (or when hooking an existing vanilla style such as `"style_karate"`), attach the phase callback right after the style loads in `.data.lua`:

```lua
local ccb = require("ccb")

-- Attach a lifecycle phase callback to an already-loaded style inside *.data.lua
ccb.content.set_martial_art_handler("style_my_cleanwater_flow", "kill", "my_mod_flow_on_kill")
```

Summary of style and technique callback hooks:

- **11 martial-art phases (`:on(phase, handler_id)` / `ccb.content.set_martial_art_handler`)**: `"static"`, `"move"`, `"pause"`, `"hit"`, `"attack"`, `"dodge"`, `"block"`, `"gethit"`, `"miss"`, `"crit"`, and `"kill"`, each receiving `{ martial_art_id, phase, character }`.
- **Technique predicates and execution hooks**:
    - Eligibility predicates: `Technique:active_when(handler_id)` receives read-only `CcbTechniqueConditionPayload` (moves, stamina, wielded `weapon_id`, mount/posture flags, and optional `target` snapshot) and returns a boolean; `define_technique`'s `when` receives `CcbTechniqueCombatContext` (attacker/target size and strength).
    - Post-hit callback: `:on_apply(handler_id)` (`on_apply` on `define_technique`) runs after each repetition's native effects with `{ technique_id, attacker, target, repeat_index, repeat_count, total_damage, weapon_id }`.
    - Dynamic planners: `:cooldown_duration(handler_id)` computes dynamic cooldown seconds, `:charge_damage(handler_id)` scales mounted-charge multipliers, `grapple_plan` computes custom grapple stamina/duration/throw damage, and `position_plan` scripts adjacent tile/obstacle maneuvers.

## Managing Martial Arts at Runtime

During gameplay, `ccb.services.martial_arts` teaches or removes styles, switches the active stance, toggles hands-free mode, and inspects style weapon compatibility:

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_adopt_and_check_style", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local style_id = types.id("martial_art", "style_my_cleanwater_flow")
    -- Teach the style first (select throws invalid_argument if the style is unknown!)
    if ccb.services.martial_arts.learn(actor, style_id).ok then
        ccb.services.martial_arts.select(actor, style_id)
        ccb.services.martial_arts.set_hands_free(actor, true)
    end
    -- Inspect the style's static definition to verify allowed weapons and rules
    local def = ccb.services.martial_arts.definition(style_id)
    local staff_ok = def.allow_all_weapons
    for _, item_id in ipairs(def.weapons.items) do
        if item_id.value == "q_staff" then staff_ok = true end
    end
    context:message("Switched to " .. def.name .. " (q_staff ok: " .. tostring(staff_ok) .. ")", "info")
    return 1
end, 1)
```

Core `ccb.services.martial_arts` methods and behavior notes:

| Function | Purpose & Important Edge Cases |
| --- | --- |
| `learn(character, style_id)` | Teaches `GameId<martial_art>` to the character, returning `{ changed, before, after }` (or `{ changed, known }`) |
| `select(character, style_id)` | Switches the active style and refreshes static buffs; **the character must already know `style_id`** (call `learn` or check `get(...).value.known` first) |
| `current(character)` / `get(character, style_id)` | Reads the character's active or per-style state snapshot (`id`, `name`, `known`, `selected`, `strictly_unarmed`, `strictly_melee`, `allow_all_weapons`, `force_unarmed`, `keep_hands_free`) |
| `list(character, { offset?, limit?, teachable_only? })` | Paginates all martial arts styles currently known by `character` |
| `remove(character, style_id)` / `forget(character, style_id)` | Removes a known style and clears active buffs if selected (built-in fallback styles `"style_none"` and `"style_kicks"` cannot be removed) |
| `set_hands_free(character, keep_hands_free)` | Toggles the "keep hands free" inventory preference for unarmed combat |
| `trigger(character, trigger_name)` | Fires a native martial-art trigger pass such as `'onmove'`, `'onpause'`, or `'onhit'` |
| `definition(style_id)` / `definitions(options?)` | Returns detached style rules including `def.weapons.items` (`GameId<item>[]`), `def.weapon_categories.items` (`GameId<weapon_category>[]`), `def.techniques.items`, `allow_all_weapons`, `force_unarmed`, and `strictly_melee` — ideal for checking weapon compatibility |
| `technique_state(character, tec_id)` | Checks live availability and remaining cooldown (`{ available, reason, base_cooldown_seconds, remaining_seconds }`) without side effects; inspect static metadata with `technique_definition(tec_id)`, `technique_name(raw_id)`, and `technique_description(raw_id)` |

## Related Tutorials and API Dictionaries

Combine spells, enchantments, and martial arts with custom gear, mutations, and combat hooks using these sibling guides and reference dictionaries:

- **Related Mod Tutorials**:
    - [Effects, Mutations & Bionics](effects-mutations-and-bionics.md): attach `Enchantment` and `Spell` payloads to multi-tier status effects, evolved traits, and CBMs.
    - [Melee Weapons, Guns & Ammo](weapons-guns-and-ammo.md): assign `weapon_categories`, weapon `techniques`, and on-hit ammunition spells (`AmmoEffect:spell`).
    - [Armor, Clothing & Pockets](armor-and-pockets.md): craft worn relic armor and activated talismans with `:passive_enchantment` and `:cast_spell`.
    - [Scripting Gameplay Logic](scripting-and-services.md) · [Native Hooks & Game Events](native-hooks-and-events.md): intercept melee combat synchronously via `on_creature_melee_attacked`.
- **API Reference Volumes**:
    - [Content Definitions](../api/lua/v1/reference/content.md): complete signatures for `MagicType`, `Spell`, `define_spell`, `Enchantment`, `Technique`, `define_technique`, `MartialArt`, `define_martial_art`, and `set_martial_art_handler`.
    - [Combat, Monster & Spell Services](../api/lua/v1/reference/services-combat.md): full function cards for `ccb.services.spells`, `ccb.services.martial_arts`, and `ccb.services.monsters.cast_spell`.
    - [Character, Condition & Progression Services](../api/lua/v1/reference/services-characters.md): `ccb.services.characters.cast_spell`, `enchantment_value`, and `recalculate_enchantments`.

