---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.effects-mutations-and-bionics
title: Effects, Mutations & Bionics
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
- data/mods/Lua_First_Example/content/mutations_and_traits.lua
source_symbols:
- EffectType
- CcbEffectsApi
- Mutation
- CcbMutationsApi
- CcbBionicsApi
source_queries: []
source_fingerprint: 66f3dc35413a03e48bfd8cfb9d251d79d0ababff9774d8604f26cb4ad8af1c05
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b0e4c227e2c7812c7c725d2d016555b02d357200c44532eadc75be2300e0e4cb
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/effects-mutations-and-bionics/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/effects-mutations-and-bionics/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/effects-mutations-and-bionics/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/effects-mutations-and-bionics/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/mutations_and_traits.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/mutations_and_traits.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.effects-mutations-and-bionics%29%3A+&body=Document+ID%3A+mods.effects-mutations-and-bionics%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Effects, Mutations & Bionics

Three complementary subsystems govern how characters evolve, suffer status ailments, and install cybernetic upgrades in CCB: turn-based **status effects**, biological **mutations and traits**, and energy-driven **bionics (CBMs)**.

Keep these API reference volumes nearby while authoring your Mod: [Content Definitions](../api/lua/v1/reference/content.md) · [Character, Condition & Progression Services](../api/lua/v1/reference/services-characters.md) · [Return Contracts & Pitfalls](../api/lua/v1/reference/services-contracts.md).

## How Character Conditions Work

When designing a new character capability or hazard, start by picking the subsystem whose underlying data model matches your gameplay lifecycle:

| Dimension | Status Effects | Mutations & Traits | Bionics (CBMs) |
| --- | --- | --- | --- |
| **Target entity** | Any `Creature` (avatar, NPCs, and monsters) | `Character` only (avatar and NPCs) | `Character` only (avatar and NPCs) |
| **Granularity** | Whole-body or per `body_part` (e.g. bleeding left arm) | Character trait set with exclusive slots and category trees | Individual installed instances tracked by integer `uid` |
| **Lifecycle** | Counts down over turns or decays across intensity tiers | Persistent traits evolved via mutagens or removed by purifier | Installed via Autodoc or script; draws `millijoule` / `kilojoule` power |
| **Load-time builders** | `ccb.content.EffectType` | `Mutation` / `define_mutation` / `MutationCategory` / `MutationType` | `ccb.content.Bionic` + `define_item` CBM package |
| **Runtime service** | `ccb.services.effects` | `ccb.services.mutations` | `ccb.services.bionics` |

All three subsystems follow four platform-wide contracts:

- **Load-time definitions vs. live runtime services**: `ccb.content.*` builders and ordered `.data.lua` `define_*` calls run strictly during Mod content loading inside an atomic validation transaction — if a single referenced enchantment or prerequisite trait ID is missing, every staged definition from that Mod rolls back cleanly. Live mutations via `ccb.services.*` run inside named `ccb.runtime.handler` callbacks once `world_ready` has fired.
- **Generation-safe handles and typed IDs**: always guard live entities with `handle:is_valid()`, construct typed IDs with `ccb.services.types.id(kind, value)`, and check `res.ok` on returned `CcbResult` envelopes before reading `res.value`.
- **Explicit units**: static effect durations and decay ticks are authored in **turns** (`1` standard turn = `1` second) and passed at runtime via `ccb.services.time.duration(n, unit)`. Static bionic energy costs and capacities are authored in **millijoules** (`1,000,000 mJ = 1 kJ`), while runtime power queries and updates convert seamlessly between `"millijoule"`, `"joule"`, and `"kilojoule"` through `ccb.services.units.new("energy", value, unit)`.
- **Full descriptive option names**: Lua Platform v1 uses explicit option names (`maximum_intensity`, `intensity_decay_step`, `activation_energy_millijoules`, `over_time_energy_millijoules`, `charge_time_turns`) rather than legacy CDDA JSON abbreviations (`max_intensity`, `int_decay_step`, `act_cost`, `power_cost`, `time`).

## Defining Status Effects

Timed combat stimulants, limb-specific bleeding, poison stacks, and aura debuffs are authored with `ccb.content.EffectType` and registered via `ccb.content.add` (or `ccb.content.upsert_effect_type` when replacing an earlier definition in Mod load order).

### Intensity Stacking and Modifiers

The example below registers a 3-tier adrenaline stimulant in `main.lua` (or a required content module) that stacks up to intensity `3`, decays by `1` tier every `30` turns, boosts speed and strength, and prints tiered messages:

```lua
local ccb = require("ccb")

-- Build a 3-tier buff; intensity 1 name and description live in the constructor table
local stim = ccb.content.EffectType {
    id = "my_mod_combat_surge",
    name = ccb.content.text("Adrenaline Surge I"),
    description = ccb.content.text("Your pulse races and pain fades into the background."),
    rating = "good",
    maximum_intensity = 3,          -- Maximum stack count (defaults to 1)
    intensity_add_value = 1,        -- Re-applying adds +1 intensity tier
    intensity_decay_tick = 30,      -- Step intensity every 30 turns (30 seconds)
    intensity_decay_step = -1,      -- Drop by 1 tier per decay tick (native default -1)
    maximum_duration_turns = 300,   -- Cap total duration at 300 turns (5 minutes)
}
-- Append display names for intensity tiers 2 and 3 in order
stim:name(ccb.content.text("Adrenaline Surge II")):name(ccb.content.text("Adrenaline Surge III"))
stim:apply_message(ccb.content.text("A hot surge floods your limbs!"), "good")
-- Grant +10 speed at tier 1 and +5 per extra tier (+20 speed at tier 3)
stim:modifier("speed", "amount", { base = 10, per_intensity = 5 })
stim:modifier("strength", "amount", { base = 1, per_intensity = 1 })
ccb.content.add(stim)
```

Key `ccb.content.EffectType` constructor fields and defaults:

| Field | Type | Default & Behavior |
| --- | --- | --- |
| `id` | `string` | **Required**. Stable effect-type identifier |
| `name` / `description` | `string \| LocalizedText` | Tier-1 name and description; append labels for tiers `2..N` via chained `:name(...)` and `:description(...)` calls |
| `speed_name` | `string \| LocalizedText` | Label displayed in the character sheet's Speed breakdown |
| `rating` | `'neutral' \| 'good' \| 'bad' \| 'mixed'` | Defaults to `'neutral'`; controls log coloring and positive/negative effect classification |
| `apply_message` / `remove_message` | `string \| LocalizedText` | Single player log message printed when the effect starts or expires |
| `maximum_intensity` | `integer` | Defaults to `1`; positive upper bound on intensity tiers |
| `maximum_effective_intensity` | `integer` | Defaults to `0` (uncapped); caps the tier count used in modifier math |
| `maximum_duration_turns` | `integer` | Defaults to `31536000` (`1` year in turns); ceiling on remaining turns |
| `duration_add_percent` | `integer` | Defaults to `100`; percentage of incoming duration added when re-applied |
| `intensity_add_value` | `integer` | Defaults to `0`; intensity tiers added when stacking an existing effect |
| `intensity_duration_turns` | `integer` | Defaults to `0`; when positive, derives intensity directly from remaining duration |
| `intensity_decay_tick` | `integer` | Defaults to `0` (disabled); turns between automatic intensity decay ticks |
| `intensity_decay_step` | `integer` | Defaults to `-1` (loses `1` tier per tick); positive values model escalating infections |
| `intensity_decay_removes` | `boolean` | Defaults to `false`; when `true`, decaying below tier `1` removes the effect immediately |
| `main_parts_only` | `boolean` | Defaults to `false`; redirects sub-limb applications to primary body parts |
| `pain_sizing` / `hurt_sizing` | `boolean` | Defaults to `false`; scales pain or direct damage by creature body size |
| `show_in_info` / `show_intensity` | `boolean` | `show_in_info` defaults to `false`; `show_intensity` defaults to `true` |

Rules for `:modifier(kind, action, options)`:

- `kind`: attributes and speed (`'strength'`, `'dexterity'`, `'intelligence'`, `'perception'`, `'speed'`), combat and recovery (`'dodge'`, `'hit'`, `'bash'`, `'cut'`, `'stamina'`, `'healing'`, `'healing_head'`, `'healing_torso'`), and physiology (`'pain'`, `'hurt'`, `'painkiller'`, `'sleepiness'`, `'hunger'`, `'thirst'`, `'focus'`, `'radiation'`, `'stimulant'`, `'health'`, `'cough'`, `'vomiting'`).
- `action`: stats, speed, and healing accept `'amount'` only; periodic triggers such as `'pain'`, `'hurt'`, `'cough'`, and `'vomiting'` also accept `'minimum'`, `'maximum'`, `'tick'`, `'chance_numerator'`, and `'chance_denominator'`.
- `options` (`EffectModifierOptions`): `base` (value at tier `1`, default `0`), `per_intensity` (added for each tier above `1`, default `0`), plus `resisted_base` and `resisted_per_intensity` used while the target resists the effect.

### Immunities, Resistances, and Removal

Effects can automatically purge rival effects, block incoming ailments, declare resistance triggers, and attach passive enchantments:

```lua
local ccb = require("ccb")

local antidote = ccb.content.EffectType {
    id = "my_mod_purifier_shield",
    name = ccb.content.text("Purifier Antitoxin Barrier"),
    description = ccb.content.text("Circulating nano-agents neutralize toxins in your bloodstream."),
    rating = "good",
    show_in_info = true,
}
-- Purge active poison on tick and prevent new poison or optional cross-Mod fungal effects
antidote:removes_effect("poison")
antidote:blocks_effect("poison"):blocks_optional_effect("fungus")
-- Attach native effect flags
antidote:flag("EFFECT_IMPEDING_IMMUNE")
ccb.content.add(antidote)
```

Additional `EffectTypeDefinition` builder methods:

- **Purging and blocking**:
    - `:removes_effect(id)` / `:removes_optional_effect(id)`: strips matching active effects during native processing. Use `*_optional_effect` when referencing an effect ID defined by another optional Mod so missing IDs skip cleanly.
    - `:blocks_effect(id)` / `:blocks_optional_effect(id)`: prevents the target from gaining the blocked effect while this effect remains active.
- **Resistance and immunity gates**:
    - `:resist_trait(trait_id)` / `:resist_effect(effect_id)` / `:resist_optional_effect(effect_id)`: switches modifiers and death rolls to their `resisted_*` values whenever the creature holds that trait or effect.
    - `:immune_character_flag(flag_id)` / `:immune_bodypart_flag(flag_id)`: grants full immunity when the character or targeted limb carries the specified flag (such as cybernetic limbs immune to biological bleeding).
- **Tiered messages and cross-system hooks**:
    - `:apply_message(text, rating)` / `:decay_message(text, rating)`: appends per-tier messages starting at intensity `1` (overriding the single constructor `apply_message`); `:miss_message(text, weight)` adds weighted melee-miss reasons.
    - `:enchantment(enchantment_id)` attaches a full [Enchantment](spells-and-martial-arts.md); `:limb_score(score_id, options)` scales limb scores; `:vitamin(vitamin_id, options)` adjusts vitamin rates/absorption; `:on_hit_effect_duration(effect_id, multiplier, same_body_part?)` scales incoming hit-effect durations.
    - Call `ccb.content.edit_effect_type(id)` to reopen and extend an effect staged earlier by the same Mod.

## Managing Effects at Runtime

During gameplay, `ccb.services.effects` inspects and mutates effects on any live `Creature` (`avatar`, `npc`, or `monster`). Pay special attention to how omitted `body_part` arguments distinguish **whole-body effects** from **any-limb queries**:

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_apply_limb_treatment", function(context)
    local actor = context.character
    -- Always verify live handles before calling runtime services
    if not actor or not actor:is_valid() then return 0 end
    local surge_id = types.id("effect", "my_mod_combat_surge")
    local bleed_id, left_arm = types.id("effect", "bleed"), types.id("body_part", "arm_l")
    -- Apply a whole-body buff for 90 turns (1.5 minutes) starting at intensity 2
    if ccb.services.effects.add(actor, surge_id,
        ccb.services.time.duration(90, "turns"), { intensity = 2 }).ok then
        -- Read back the detached snapshot to inspect intensity and remaining turns
        local snap = ccb.services.effects.get(actor, surge_id)
        if snap.ok then context:message("Turns left: " .. snap.value.duration.turns, "good") end
    end
    -- If the left arm is bleeding, remove bleeding from that limb only
    if ccb.services.effects.has(actor, bleed_id, left_arm).value then
        ccb.services.effects.remove(actor, bleed_id, left_arm)
    end
    return 1
end, 1)
```

Complete `ccb.services.effects` reference and body-part semantics:

| Function | Body-Part & Option Semantics | Return Value (`CcbResult`) |
| --- | --- | --- |
| `add(creature, effect, duration, options?)` | `duration` is a `TimeDuration` (zero/negative durations still apply and expire on the next native pass); `options` accepts `body_part` (omit for whole-body), `intensity` (default `0` uses native stacking), `permanent` (default `false`), and `force` (default `false`, bypasses immunity) | `ok = true` when applied or refreshed |
| `has(creature, effect, body_part?, intensity?)` | **Omitting `body_part` matches the effect on any limb or whole-body** (`bp_null`); `intensity` enforces a minimum tier | `value` is `boolean` |
| `exact_intensity(creature, effect, body_part?)` | Reads the exact tier on one limb; **omitting `body_part` inspects whole-body effects only** | `value` is integer tier, or `nil` when absent |
| `get(creature, effect, body_part?)` | Returns a detached `CcbEffectSnapshot` (`intensity`, `effective_intensity`, `duration.turns` / `duration:value("seconds")`, `permanent`, `body_part`, `resisted_by`) | `value` is `CcbEffectSnapshot`; **returns `ok = false` with `error.code == "not_found"` when absent** |
| `update(creature, effect, options)` | Updates `duration`, `intensity`, `permanent`, `body_part`, or `force` in place | Updated effect result |
| `adjust_intensity(creature, effect, delta, body_part?)` | Adds signed integer `delta` (e.g. `+1` or `-1`) to current intensity | Adjusted result |
| `remove(creature, effect, body_part?)` | Passing `body_part` clears that limb only; **omitting `body_part` removes every instance across all limbs** | `value` is `boolean` (`true` if any instance was removed) |
| `remove_with_pain_delta(character, effect, delta, options?)` | Atomically removes an effect and applies signed `delta` pain on a `Character` (`options`: `body_part`, `exact_base`) | `value` is `boolean` |
| `list(creature, limit?)` | Lists active effect snapshots on the creature with bounded pagination | `value` is `{ items, total, ... }` |

## Defining Mutations and Thresholds

Mutations and traits reshape a character's anatomy, diet, natural armor, and active abilities over the long haul. You can author traits programmatically in `main.lua` with `ccb.content.Mutation`, or declare large inheritance trees in `.data.lua` files with `ccb.content.define_mutation`.

### Types, Categories, and Threshold Gates

A complete mutation branch combines three building blocks:

1. **Exclusive slot (`MutationType`)**: traits sharing a `MutationType` (such as `"MY_DERMAL_SLOT"`) are mutually exclusive — mutating into a new dermal trait automatically replaces the old one.
2. **Evolution branch (`MutationCategory`)**: configures the mutagen category name, consumption message, memorial log, mutagen `vitamin` ID, `threshold_minimum` vitamin requirement (default `2200`), and the category's **`threshold_mutation` ID**.
3. **Threshold gate mutation**: CCB does **not** use a separate `MutationThreshold` builder — a threshold is simply a `Mutation` configured with `threshold = true`, `valid = false` (so ordinary random mutagen rolls never pick it directly), and `purifiable = false` (irreversible once crossed). Linking its `id` in `MutationCategory.threshold_mutation` lets post-threshold traits require it via `threshold_requirement`:

```lua
local ccb = require("ccb")

-- Register an exclusive slot so scales and carapace cannot coexist
ccb.content.add(ccb.content.MutationType { id = "MY_DERMAL_SLOT" })
-- Register the threshold gate trait: threshold=true, valid=false, purifiable=false
ccb.content.add(ccb.content.Mutation {
    id = "THRESH_CLEANWATER",
    name = ccb.content.text("Cleanwater Symbiote"),
    description = ccb.content.text("Your cells have permanently bonded with purifying nano-symbionts."),
    points = 1, threshold = true, valid = false, purifiable = false,
})
-- Register the category and link threshold_mutation (requires 2,200 vitamin units to cross)
ccb.content.add(ccb.content.MutationCategory {
    id = "CLEANWATER_CAT",
    name = ccb.content.text("Cleanwater Adaptation"),
    threshold_mutation = "THRESH_CLEANWATER",
    threshold_minimum = 2200,
    mutagen_message = ccb.content.text("A cool, crystalline clarity spreads through your veins."),
    memorial_message = "Crossed the Cleanwater symbiosis threshold.",
})
```

### Active Traits, Natural Armor, and Attacks

Once your category and threshold exist, you can wire up post-threshold mutations with prerequisites (`prereq`), threshold gates (`threshold_requirement`), conflicting trait cancellation (`cancel`), onward evolution paths (`lead_to`), and powered activation handlers:

```lua
local ccb = require("ccb")

local carapace = ccb.content.Mutation {
    id = "MY_NANO_CARAPACE",
    name = ccb.content.text("Reactive Lattice Carapace"),
    description = ccb.content.text("Translucent plates armor your torso and harden on command."),
    points = 4,                        -- Character-creation point value (negative for flaws)
    visibility = 5, ugliness = 2,      -- Visual prominence and NPC reaction penalty
    purifiable = true,                 -- Removable by purifier (defaults to true)
    active = true, activation_cost = 15,
    consumes_stamina = true,           -- Draw from stamina (or consumes_kcal / consumes_mana)
    cooldown_turns = 30,               -- 30-turn cooldown between activations
    activation_stays_on = true,        -- Keep trait powered on after on_activate finishes
    on_activate = "my_mod_carapace_on",
}
-- Wire category, exclusive slot, prerequisite, threshold gate, canceled trait, and next tier
carapace:relationship("category", "CLEANWATER_CAT"):relationship("type", "MY_DERMAL_SLOT")
carapace:relationship("prereq", "THICKSKIN"):relationship("threshold_requirement", "THRESH_CLEANWATER")
carapace:relationship("cancel", "FLIMSY"):relationship("lead_to", "MY_APEX_SHELL")
```

Attach natural limb resistances, integrated virtual armor, passive enchantments, and a `1-in-10` natural spine attack onto the same builder before registering it:

```lua
-- Grant +6 cut and +4 bash natural torso armor, integrated gear, and an enchantment
carapace:armor("torso", "cut", 6.0):armor("torso", "bash", 4.0)
carapace:relationship("integrated_armor", "integrated_chitin_armguard")
carapace:relationship("enchantment", "ench_my_cleanwater_aegis")
-- Add a 1-in-10 melee counter-spike dealing 8 stab damage from the torso
carapace:attack {
    player_message = ccb.content.text("Your carapace spines impale %s!"),
    npc_message = ccb.content.text("<npcname>'s carapace spines impale %s!"),
    body_part = "torso", chance = 10,
    base_damage = { { damage_type = "stab", amount = 8 } },
}
ccb.content.add(carapace)
```

Core `ccb.content.Mutation` (and ordered `.data.lua` `ccb.content.define_mutation`) capabilities:

- **Scoring and availability flags**:
    - `points` (default `0`), `vitamin_cost` (mutagen vitamin cost, default `100`), `visibility` (default `0`), `ugliness` (default `0`).
    - `starting_trait` (default `false`), `purifiable` (default `true`), `valid` (default `true`, eligible for random mutagen rolls), `threshold` (default `false`), `profession` (default `false`).
- **Evolution graph links (`Mutation:relationship(kind, id)` or array fields on `define_mutation`)**:
    - Prerequisites: `"prereq"` (`prerequisites`, OR-group 1), `"prereq2"` (`secondary_prerequisites`, OR-group 2 required alongside group 1), and `"threshold_requirement"` (`threshold_requirements`).
    - Conflicts and branches: `"type"` (`types` exclusive slot), `"cancel"` (`cancels` opposing traits), `"replace_with"` (`replacements`), `"lead_to"` (`additions` downstream evolutions), and `"category"` (`categories`).
- **Active traits and callbacks**:
    - Set `active = true` alongside `starts_active`, `activation_cost`, `cooldown_turns` (`cooldown` in `define_mutation`), and `consumes_kcal` / `consumes_thirst` / `consumes_sleepiness` / `consumes_mana` / `consumes_stamina`.
    - `on_activate` and `on_deactivate` invoke named handlers with `MutationActivationPayload` (`{ character, mutation }`). Set `activation_stays_on = true` on `Mutation` (`activation_setup_only = true` on `define_mutation`, which also supports periodic `on_process`) so toggled traits remain powered after your setup callback runs.
    - Built-in active actions also include `spawn_item`, `ranged_mutation`, and `:transform({ target = "...", message = "...", active = true, moves = 100 })`.
- **Natural armor, integrated gear, natural attacks, and enchantments**:
    - `:armor(bodypart, damage_type, amount)` adds flat natural resistances; `:relationship("integrated_armor", item_id)` (`integrated_armor = { ... }`) equips a full virtual armor item (pair with `destroys_gear` or `restricts_gear` when limbs reshape).
    - `:attack({ player_message = ..., npc_message = ..., body_part = ..., chance = 8, base_damage = ... })` (`attacks = { ... }`) adds `1-in-chance` natural fang, claw, or tail strikes in melee.
    - `:relationship("enchantment", enchantment_id)` (`enchantments = { ... }`) attaches passive stat/speed/counter-hit enchantments, while `:integer_value("bionic_slot_bonus", bodypart, slots)` adjusts CBM slot limits.

## Controlling Mutations at Runtime

Inside live callbacks, `ccb.services.mutations` supports both deterministic trait grants and native mutagen rolls along a category tree:

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_trigger_cleanwater_evolution", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local cat_id = types.id("mutation_category", "CLEANWATER_CAT")
    local thresh_id, shell_id = types.id("mutation", "THRESH_CLEANWATER"), types.id("mutation", "MY_NANO_CARAPACE")
    -- Count traits currently held in CLEANWATER_CAT (owned_only must be true!)
    local count_res = ccb.services.mutations.category_count(actor, cat_id, "ALL", true)
    if ccb.services.mutations.has(actor, thresh_id).value then
        -- Post-threshold: grant the carapace if missing, then power it on
        if not ccb.services.mutations.has(actor, shell_id).value then
            ccb.services.mutations.grant(actor, shell_id)
        end
        ccb.services.mutations.set_active(actor, shell_id, true)
    elseif count_res.ok then
        -- Pre-threshold: roll one category mutation without requiring stored primer vitamins
        ccb.services.mutations.mutate_category(actor, cat_id, false)
    end
    return 1
end, 1)
```

Essential `ccb.services.mutations` functions and common pitfalls:

- **Querying traits, category counts, and thresholds**:
    - `has(character, mutation_id)`: checks whether the character holds a trait (**to check whether a threshold has been crossed, pass the threshold mutation's `GameId` to `has`**). Raw unvalidated ID lookups can use `has_id_text(character, raw_str)`.
    - `get(character, mutation_id)` / `list(character, { offset?, limit?, query? })`: returns detached trait snapshots including active state and cosmetic `variant`.
    - `category_count(character, category_id, count_type?, owned_only?)`: `count_type` accepts `"POSITIVE"`, `"NEGATIVE"`, or `"ALL"` (default `"ALL"`). **Watch out: `owned_only` defaults to `false` (which counts total definitions registered in that category) — always pass `true` when counting traits actually held by the character!**
    - `is_purifiable(character, mutation_id)` / `set_purifiable(character, mutation_id, bool)`: inspects or overrides per-character purifiability without bypassing non-purifiable static definitions.
- **Direct grants and removals**:
    - `grant(character, mutation_id, variant?)`: grants a permanent trait and emits gain events without clearing other traits of the same `MutationType` (returns `"already_present"` if already owned).
    - `replace(character, mutation_id, variant?)`: clears conflicting traits sharing any `MutationType` first, then applies the new trait quietly.
    - `remove(character, mutation_id)`: removes a permanent trait and emits loss events (returns `"not_permanent"` if absent); `erase(character, mutation_id)` clears state quietly.
    - Bulk removal: `remove_category(character, category_id)` strips every trait in a branch; `remove_type(character, type_string)` clears all traits occupying a `MutationType` slot.
- **Mutating along a category or prerequisite chain**:
    - `mutate_category(character, category_id?, use_vitamins?, true_random?)`: runs native weighted mutation selection in `category_id`. **Note that `use_vitamins` defaults to `true`** — pass `false` for scripted surges so the roll does not silently abort when the character lacks stored mutagen vitamins!
    - `mutate_towards(character, mutation_id, category_id?, use_vitamins?)`: steps through missing prerequisites toward `mutation_id`.
    - `mutate(character, true_random_chance?, use_vitamins?)`: runs general random mutation selection.
- **Toggling powered traits**:
    - `set_active(character, mutation_id, active, retrigger?)`: switches an owned active permanent trait on (`true`) or off (`false`), skipping no-op transitions unless `retrigger = true`. Low-level `invoke_activation(character, mutation_id, active)` runs the native activation/deactivation action directly.

## Defining Bionics and CBM Items

A lootable, surgically installable Compact Bionic Module (CBM) consists of two linked definitions: the **installed bionic capability** (`ccb.content.Bionic`) and the **sterile physical CBM item** (`ccb.content.define_item` with a `bionic` block).

### Bionic Capabilities and Energy Costs

Author installed capabilities with `ccb.content.Bionic`. Every energy parameter uses integer **millijoules (`mJ`)**, where `1 J = 1,000 mJ` and `1 kJ = 1,000,000 mJ`. Here is a hybrid torso implant that adds `50 kJ` of battery storage, burns ethanol fuel, cures asthma on installation, and toggles an antitoxin field:

```lua
local ccb = require("ccb")

local filter_cbm = ccb.content.Bionic {
    id = "bio_my_cleanwater_core",
    name = ccb.content.text("Cleanwater Micro-Reactor Filter"),
    description = ccb.content.text("A thoracic power core and blood scrubber that purges toxins while active."),
    capacity_energy_millijoules = 50000000,    -- Adds 50 kJ (50,000,000 mJ) storage capacity
    activation_energy_millijoules = 2000000,   -- Costs 2 kJ each time the player toggles it on
    over_time_energy_millijoules = 500000,     -- Draws 0.5 kJ per upkeep tick while active
    charge_time_turns = 10,                    -- Upkeep or fuel-generation period (10 turns)
    fuel_options = { "chem_ethanol" },         -- Generates power from stored ethanol fuel
    fuel_efficiency = 0.45,                    -- 45% active fuel-to-power conversion efficiency
    canceled_mutations = { "ASTHMA" },         -- Automatically removes Asthma upon installation
    included_bionics = { "bio_purifier_sub" }, -- Bundled sub-bionic installed alongside this CBM
}
-- Occupy 4 torso bionic slots and mark the implant as player-toggleable
filter_cbm:occupies("torso", 4):flag("BIONIC_TOGGLED", "always")
ccb.content.add(filter_cbm)
```

`ccb.content.Bionic` options, builder methods, and passive vs. toggleable behavior:

| Option or Method | Default / Unit | Purpose & Notes |
| --- | --- | --- |
| `capacity_energy_millijoules` | `0` (`mJ`) | Expands the character's maximum bionic power bank (`100,000,000` = `100 kJ`) |
| `activation_energy_millijoules` | `0` (`mJ`) | Energy paid on activation (replaces legacy JSON `act_cost`); paired with `deactivation_energy_millijoules` and `trigger_energy_millijoules` |
| `over_time_energy_millijoules` | `0` (`mJ`) | Periodic upkeep draw while active (replaces legacy JSON `power_cost`) |
| `charge_time_turns` | `0` (`turns`) | Turn interval between upkeep draws or fuel-generation ticks (replaces legacy JSON `time`) |
| **Passive vs. toggleable** | Derived | Implants with zero activation/upkeep costs, no `"BIONIC_TOGGLED"` / `"BIONIC_WEAPON"` flag, no `toggled_pseudo_items`, and no `activation_spell` act as **always-on passive bionics**; otherwise they appear as toggleable entries (set `activated_on_install = true` to start active) |
| `fuel_options` / `:fuel(mat_id)` | `{}` | Material IDs burned for power; pair with `fuel_efficiency`, `passive_fuel_efficiency`, `is_remote_fueled`, and `exothermic_power_gen` |
| `canceled_mutations` / `:cancel_mutation(id)` | `{}` | Trait IDs automatically purged when this bionic is installed |
| `mutation_conflicts` / `:conflict_mutation(id)` | `{}` | Trait IDs that **block installation** while present; `give_mutation_on_removal` restores traits on uninstall |
| `included_bionics` / `:include_bionic(id)` | `{}` | Companion bionics automatically installed/removed with the parent (mark child definitions with `included = true`) |
| `occupied_bodyparts` / `:occupies(bp, slots)` | `{}` | Bionic slot capacity consumed on `bodypart` |
| `:armor(bp, dmg_type, amount)` | None | Subdermal limb protection; pair with `:environment_protection(bp, amount)` and `:encumbers(bp, amount)` |
| `:enchantment(id)` / `:passive_item(id)` / `:toggled_item(id)` | None | Attaches passive enchantments, passive pseudo-tools, or toggled tools/weapons (`fake_weapon` for weapon CBMs) |
| `:flag(flag_id, state)` | `"always"` | `state` accepts `"always"`, `"active"` (granted only while powered), or `"inactive"` |
| `upgraded_bionic` / `:available_upgrade(id)` | None | Links upgrade chains replacing older installed CBMs |

### Sterile CBM Installation Items

To spawn a physical CBM canister in labs that players can install at an Autodoc, declare an item in `.data.lua` sharing the bionic's `id` and attach a `bionic` subtype block:

```lua
local ccb = require("ccb")

-- Define the physical CBM item in *.data.lua with matching id = "bio_my_cleanwater_core"
ccb.content.define_item {
    id = "bio_my_cleanwater_core",
    copy_from = "bionic_general",
    name = ccb.content.plural_text("Cleanwater Micro-Reactor Filter CBM", "Cleanwater Micro-Reactor Filter CBMs"),
    description = ccb.content.text("A sterile thoracic bionic module ready for Autodoc implantation."),
    price = "4500 USD",
    survival_price = "1200 USD",
    bionic = {
        difficulty = 6,   -- Autodoc / surgery installation difficulty rating
        upgrade = false,  -- Set true when this CBM upgrades an existing implant
    },
}
```

## Managing Bionics and Power at Runtime

At runtime, `ccb.services.bionics` manages bionic power pools (using typed `energy` `UnitValue` objects), installs or removes implants, and toggles individual installed instances by `uid`:

```lua
local ccb = require("ccb")
local types, units = ccb.services.types, ccb.services.units

ccb.runtime.handler("my_mod_boost_and_activate_cbm", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local cbm_id, uid = types.id("bionic", "bio_my_cleanwater_core"), nil
    -- Install the CBM if missing and capture its unique instance uid
    if not ccb.services.bionics.has(actor, cbm_id).value then
        local inst = ccb.services.bionics.install(actor, cbm_id)
        if inst.ok then uid = inst.value.uid end
    end
    -- Read power summary, add 25 kJ (25,000,000 mJ) clamped to maximum_power, and save
    local sum = ccb.services.bionics.summary(actor)
    if sum.ok and sum.value.has_capacity then
        local target = sum.value.power + units.new("energy", 25, "kilojoule")
        if target > sum.value.maximum_power then target = sum.value.maximum_power end
        ccb.services.bionics.set_power(actor, target)
    end
    if uid then ccb.services.bionics.activate(actor, uid) end
    return 1
end, 1)
```

Key `ccb.services.bionics` workflows and edge cases:

- **Reading and modifying bionic energy (`UnitValue` conversions)**:
    - `summary(character)`: returns `{ installed_count, has_capacity, power, maximum_power }` without scanning every installed instance. Call `sum.value.power:value("kilojoule")` for kilojoules or `sum.value.power:value("millijoule")` / `:value("joule")` for exact millijoules/joules, and combine values directly with `+`, `-`, `<`, and `==`.
    - `set_power(character, energy_unit_value)`: sets stored bionic energy to an `energy` `UnitValue` built via `ccb.services.units.new("energy", amount, "kilojoule" | "joule" | "millijoule")` (raw numbers are rejected).
- **Instance `uid` vs. type `GameId` operations**:
    - Instance-exact management: `install(character, bionic_id)` enforces duplicate checks and returns the new instance snapshot (including integer `uid`); `list(character, limit?)` and `get(character, uid)` inspect installed state (`uid`, `id`, `active`, `activatable`, `powered`, `included`, `auto_shutdown`); `remove(character, uid)` uninstalls that exact `uid` (note: child implants with `included = true` cannot be removed directly — remove their parent `uid`).
    - Type-level helpers: `has(character, bionic_id)` checks ownership; `grant(character, bionic_id)` and `remove_type(character, bionic_id)` grant or remove the first matching instance under native gameplay rules.
    - Weighted random unlocks: `ccb.services.progression.grant_random_missing(character, "bionic", { id1, id2, ... })` picks one missing CBM (or `"mutation"`, `"spell"`, `"recipe"`) using the deterministic game RNG and grants it.
- **Activating, configuring, and repairing bionics**:
    - `activate(character, uid)` / `deactivate(character, uid)`: **takes the installed instance's integer `uid`, not a `GameId`**! When activating an already-installed CBM whose `uid` you don't have yet, scan `bionics.list(character)` to find the matching `entry.uid`.
    - `configure(character, uid, { auto_shutdown?, safe_fuel_threshold?, show_sprite? })`: updates per-implant power-saving and sprite flags.
    - `quote_limb_repairs(character)` and `repair_limbs(character)`: quotes and executes bionic limb repairs.
- **Vetoing surgery and reacting to condition changes**: subscribe to `ccb.runtime.on("game:befor_installs_cbm", handler_id)` and `return false` to cancel an Autodoc or manual CBM installation before surgery costs are paid, or subscribe to `ccb.runtime.on("character_conditions_changed", handler_id)` to react whenever traits or bionics change (see [Native Hooks & Game Events](native-hooks-and-events.md)).

## Related Tutorials and API Dictionaries

Continue building out character abilities and combat mechanics with these sibling guides and reference volumes:

- **Related Mod Tutorials**:
    - [Spells, Enchantments & Martial Arts](spells-and-martial-arts.md): author passive/reactive `Enchantment` packages attached to effects, mutations, and bionics, alongside spells and martial arts.
    - [Food, Medicine & Wounds](food-medicine-and-wounds.md): connect status effects and vitamins to drugs, bandages, addictions, and limb wounds.
    - [Armor, Clothing & Pockets](armor-and-pockets.md): build armor items usable as mutation `integrated_armor`.
    - [Scripting Gameplay Logic](scripting-and-services.md) · [Native Hooks & Game Events](native-hooks-and-events.md): schedule turn pulses with `ccb.tasks` and intercept `game:befor_installs_cbm`.
- **API Reference Volumes**:
    - [Content Definitions](../api/lua/v1/reference/content.md): full signatures for `EffectType`, `Mutation`, `MutationCategory`, `MutationType`, `Bionic`, and `define_mutation`.
    - [Character, Condition & Progression Services](../api/lua/v1/reference/services-characters.md): complete cards for `ccb.services.effects`, `ccb.services.mutations`, `ccb.services.bionics`, and `ccb.services.progression`.
    - [Time, Prompts & Utilities](../api/lua/v1/reference/services-utility.md): `ccb.services.types`, `ccb.services.time`, and `ccb.services.units` energy/duration conversions.

