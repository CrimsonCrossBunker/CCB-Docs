---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.food-medicine-and-wounds
title: Food, Medicine, Needs & Wounds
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
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- CcbNeedsApi
- CcbMoraleApi
- CcbVitaminsApi
- CcbAddictionsApi
- CcbPlatformWoundsApi
source_queries: []
source_fingerprint: 448640614834e1e256a9388ea36ec79f7d89f8d2c679b47a7a8950ca562c3f9e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4f9a63107967b748afa3a7837c0f3cfd2639b7679d51803cddc1deb18d7464a4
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/food-medicine-and-wounds/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/food-medicine-and-wounds/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/food-medicine-and-wounds/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/food-medicine-and-wounds/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.food-medicine-and-wounds%29%3A+&body=Document+ID%3A+mods.food-medicine-and-wounds%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Food, Medicine, Needs & Wounds

Survival in Cataclysm goes far deeper than watching a single hit-point bar: rations enter the stomach before digesting into stored body kilocalories, monotonous diets trigger vitamin deficiencies, painkillers and stimulants carry tolerance and withdrawal cycles, and combat trauma—from arterial bleeding and infected bites to fractured limbs and embedded shrapnel—demands targeted per-limb treatment.

This chapter walks through authoring comestible rations, drinks, bandages, and drugs, writing custom activation callbacks that control charge consumption, and driving all five live runtime physiology and medical services: `ccb.services.needs`, `ccb.services.morale`, `ccb.services.vitamins`, `ccb.services.addictions`, and `ccb.services.wounds`.

## How Metabolism, Medicine and Wounds Work

Before authoring rations or trauma scripts, keep four engine fundamentals in mind:

- **Load-Time Definitions vs Live World Services**: Nutrition profiles, first-aid healing multipliers, custom `MoraleType` entries, `Vitamin` / toxin trackers, `AddictionType` rules, and discrete `Wound` / `WoundFix` definitions register and validate during Mod data loading (rolling back atomically on invalid units or unknown IDs). Once `world_ready` has fired, runtime callbacks mutate live characters through `ccb.services.*`.
- **Stomach Fullness vs Stored Body Kilocalories**: Perceived hunger depends on both immediate stomach contents (`hunger` and unabsorbed `gut_calories`) and long-term body reserves (`stored_kcal`, where a healthy adult baseline sits around `55000` kcal). Modify gut volume/calories for short-term satiety, and modify `stored_kcal` to treat long-term starvation or emaciation.
- **Three Cooperating Limb Medical Layers**:
    1. **Per-Limb Hit Points and Fractures**: Each body part (`"torso"`, `"head"`, `"arm_l"`, `"leg_r"`, etc.) tracks its own current and maximum HP. A non-vital limb reduced to `0` HP becomes broken/fractured and requires worn `"SPLINT"` gear (or direct surgical HP restoration) to mend.
    2. **Body-Part Medical Status Effects**: Bleeding (`"bleed"`), zombie bites (`"bite"`), deep infection (`"infected"`), bandaging (`"bandaged"`), and antiseptic protection (`"disinfected"`) operate as body-part-scoped status effects.
    3. **Discrete Typed Wounds**: Specific trauma instances with individual pain attenuation and healing progress—such as shrapnel, burns, or lacerations—live in `ccb.services.wounds`.
- **Explicit Handle and Result Safety**: No runtime physiology service implicitly defaults to the player avatar. Always verify `character:is_valid()`, construct typed `GameId` values with `ccb.services.types.id(...)`, and check `res.ok` before reading `res.value`.

## Defining Food, Drinks and Medical Supplies

Food, beverages, pills, and bandages are ordinary item definitions equipped with a comestible slot and/or medical activation actions. Declare large catalogs of static rations in `.data.lua` with `ccb.content.define_item` (using human-readable unit strings like `"200 ml"` and `"14 d"`), or use the programmatic `ccb.content.Item` builder in `main.lua` modules.

### Food, Drinks, Spoilage, Smoking and Parasites

Every comestible belongs to one of three primary categories: `"FOOD"`, `"DRINK"`, or `"MED"`. The `.data.lua` example below defines cured river jerky that carries a raw parasite risk, can be smoked on a smoking rack into safe smoked fish, and supplies iron, B-vitamins, and mild caffeine:

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "cleanwater_spiced_jerky",
    name = ccb.content.plural_text("spiced river jerky", "spiced river jerky"),
    description = ccb.content.text("Strips of cured fish seasoned with wild herbs. Best smoked before eating."),
    -- Package weighs 160 g, occupies 200 ml, and trades for 400 post-Cataclysm cents ($4.00)
    mass = "160 g", volume = "200 ml", price = "6 USD", survival_price = "400 cent",
    symbol = "%", color = "brown", materials = { "flesh" },
    comestible = {
        kind = "FOOD",
        -- 2 servings per pack; each serving grants 280 kcal while salty seasoning reduces quench by 6
        servings = 2, calories = 280, quench = -6, fun = 4, healthy = 1,
        -- Spoils in 14 days, freezes at -4 C, 1-in-16 parasite chance raw, smokes into fish_smoked
        shelf_life = "14 d", freezing_point = -4, parasites = 16,
        smoking_result = "fish_smoked",
        vitamins = { { id = "iron", amount = 8 }, { id = "vitB", amount = 12 } },
        addictions = { { id = "caffeine", potential = 2 } },
    },
}
```

When using the programmatic `ccb.content.Item` builder instead, call `item:comestible { ... }` and `item:vitamin(id, amount)`. Compare the exact option names and defaults across both styles:

| Feature | `.data.lua` (`comestible` table) | Programmatic (`item:comestible`) | Units, Defaults and Pitfalls |
| --- | --- | --- | --- |
| Comestible Type | `kind = "FOOD" \| "DRINK" \| "MED"` | `type = "FOOD" \| "DRINK" \| "MED"` | Controls Eat vs Drink vs Medical menu grouping and consumption verbs. |
| Energy & Thirst | `calories`, `quench` | `calories`, `quench` (default `0`) | `calories` in kcal per serving (required for food/drink, `0` for `MED`); positive `quench` hydrates, negative dries. |
| Enjoyment & Health | `fun`, `healthy` | `fun`, `healthy` (default `0`) | `fun` sets taste morale bonus/penalty; `healthy` nudges hidden daily health. |
| Servings & Stacks | `servings` (with top-level `stack_size`) | `charges`, `stack_size` | Defaults to `1` serving for food/drink; `stack_size` sets how many servings fit inside one `volume`. |
| Shelf Life | `shelf_life` (`"36 h"`, `"14 d"`) | `spoils_in_turns` (non-negative turns) | In `item:comestible`, `0` never spoils. Rotten food loses value and can spawn `rot_spawn` pests. |
| Freezing Point | `freezing_point` (`°C` number) | `freezing_point_celsius` (default `0`) | Degrees Celsius. Frozen solid food becomes hard to eat; frozen drinks cannot be drunk cold. |
| Vitamins | `vitamins = { { id, amount }, ... }` | Chained `item:vitamin(id, amount)` | Vitamin, allergen, or toxin units delivered per serving (`define_item` also accepts mass unit strings). |
| Parasite Risk | `parasites = integer` | Inherited via `copy_from` or `.data.lua` | `0` is parasite-free; a positive integer `N` rolls a `1 / N` parasite infection chance per raw serving. |
| Addictions | `addiction` or `addictions` + `addiction_potential` | Declare in `.data.lua` or call `addictions.expose` | `addictions` takes `{ { id = "alcohol", potential = 6 }, ... }` and is mutually exclusive with `addiction`. |
| Smoking Data | `smoking_result`, `tool` | Pair with `:activate_effects` or `.data.lua` | `smoking_result` sets the smoking-rack output item ID (or leftover cigarette butt ID); `tool = "lighter"` requires an igniter. |

### Bandages, Antiseptics and Drug Effects

For bandages, antiseptic swabs, trauma gels, and timed pharmaceutical drugs, attach `:heal(options)` or `:activate_effects(options)` on `ccb.content.Item`. The engine automatically provides body-part targeting prompts, `firstaid` skill scaling, drug tolerance handling, and charge consumption:

```lua
local ccb = require("ccb")
local gel = ccb.content.Item {
    id = "cleanwater_hemostatic_gel",
    name = ccb.content.plural_text("cleanwater hemostatic gel", "cleanwater hemostatic gels"),
    description = ccb.content.text("Sterile bio-polymer gel that seals bleeding wounds and disinfects bites."),
    symbol = "+",
}
-- Tube weighs 45 g, takes 40 ml, costs 1800 cents ($18.00), and holds 3 medical applications
gel:mass_grams(45):volume_ml(40):price_cents(1800)
gel:comestible { type = "MED", charges = 3 }
-- Attach native first-aid targeting: 250 moves, bandaging, antiseptic, bleed stop, and empty tube drop
gel:heal {
    move_cost = 250,
    bandages_power = 4, disinfectant_power = 4,
    bleed = 8, bite = 0.85, infect = 0.25,
    used_up_item = { id = "plastic_chunk", quantity = 1 },
}
ccb.content.add(gel)
```

Key `ItemDefinition:heal` and `:activate_effects` parameters (matching `kind = "heal"` and `kind = "consume_drug"` in `.data.lua` `use_actions`):

- **Direct HP Restoration and Skill Scaling**: `limb_power` sets base limb healing (default `0`), `head_power` defaults to 80% of `limb_power`, and `torso_power` defaults to 150%; each level of `firstaid` adds `limb_scaling` (default 25% of base power).
- **Bandaging, Antiseptic, Bleeding, and Infection Cure**: `bandages_power` and `disinfectant_power` apply `"bandaged"` and `"disinfected"` intensity (scaling by +25% per skill level by default); `bleed` reduces bleeding intensity; `bite` (`0..1` probability) attempts to cure fresh bite wounds; `infect` (`0..1` probability) attempts to clear deep infection.
- **Timed Drug Activation `item:activate_effects { message, move_cost, effects, damage_over_time }`**: Runs the native drug action (default `100` moves), applying `effects = { { id = "pkill1", duration_turns = 240, intensity = 1 }, ... }` and optional `damage_over_time` entries (negative `amount` heals targeted `bodyparts` over time).

### Custom Use Callbacks and Charge Consumption

When native healing or drug actions are not flexible enough—such as enforcing a cooldown without wasting charges, requiring an auxiliary power cell, or transforming a full injector into an empty casing—bind a named `ccb.runtime.handler` via `item:on_use(handler_id, label?, description?, options?)` (or `item:on_consume(handler_id, label?)` for hooks triggered specifically along the eating/drinking path):

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_use_emergency_autoinjector", function(context)
    local user = context.character
    -- Return 0 charges consumed if triggered without a valid live Character
    if not user or not user:is_valid() then
        return 0
    end
    local needs_res = ccb.services.needs.get(user)
    if needs_res.ok and needs_res.value.stamina >= needs_res.value.stamina_max then
        context:message("Your stamina is already full; you save the autoinjector.", "info")
        return 0
    end
    -- Restore 2500 stamina points and relieve 15 pain points immediately
    ccb.services.needs.modify(user, { stamina = 2500 })
    ccb.services.needs.modify_pain(user, -15)
    context:message("Cool electrolyte serum floods your veins and steadies your breathing!", "good")
    -- Return positive integer 1 so the engine deducts 1 charge/serving from the used item
    return 1
end)
```

Understanding `ItemUseContext` and its return value contract:

- **Return Value Controls Charge Deduction**: Returning `0` (or `nil`) aborts charge deduction so the item stays untouched; returning a positive integer `N` consumes `N` servings/charges (destroying a `MED` comestible once charges hit `0`).
- **`ItemUseContext` Properties and Methods**:
    - `context.character` (`GameHandle?`): Live handle for the acting avatar or NPC (`nil` when triggered by an uncarried map action; the avatar is never silently substituted).
    - `context.item` (`GameHandle`), `context.item_id` (`string`), `context.charges` (current charges), `context.damage_level` (discrete damage), `context.position` (bubble map-square coordinate).
    - `context:message(text, severity?)`: Prints feedback when the user is the player (`"good"`, `"bad"`, `"warning"`, `"info"`, `"neutral"`).
    - `context:require_wielded()`: Prompts and returns `false` unless the character physically wields this exact item.
    - `context:transform(target_game_id, active?)`: Converts this exact item instance into another item ID (e.g. spent syringe) and **immediately invalidates `context.item`**.

## Managing Hunger, Thirst, Fatigue and Pain

`ccb.services.needs` is the central runtime API for character physiology, covering hunger, stomach contents, stored kilocalories, thirst, sleepiness, sleep deprivation, stamina, focus, pain, radiation, and underwater oxygen.

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_metabolic_stabilize", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    -- Read a detached physiology snapshot covering thirst, stamina, oxygen, radiation, and stored kcal
    local snap = ccb.services.needs.get(actor)
    if not snap.ok then return 0 end
    -- Apply signed deltas: negative lowers thirst/sleepiness/radiation; positive boosts stamina/oxygen
    ccb.services.needs.modify(actor, {
        thirst = -60, sleepiness = -40, radiation = -25,
        stamina = 1500, oxygen = 20,
    })
    -- If stored body energy sits below the healthy baseline (~55000 kcal), add 600 kcal without weariness
    if snap.value.stored_kcal < snap.value.healthy_kcal then
        ccb.services.needs.modify_calories(actor, 600, true)
    end
    return 1
end)
```

Overview of `ccb.services.needs` operations:

| Group | Function Signatures | Sign Conventions and Key Details |
| --- | --- | --- |
| Full Snapshot | `needs.get(character)` | Returns `CcbCharacterNeedsSnapshot`: `hunger`, `thirst`, `sleepiness`, `sleep_deprivation`, `stamina`/`stamina_max`, `oxygen`/`oxygen_max`, `stored_kcal`/`healthy_kcal`/`kcal_percent`, `focus`/`effective_focus`, `radiation`, `painkiller`, `stimulant`, `morale`, `daily_health`. |
| Batch Deltas & Setters | `needs.modify(character, deltas)` / `needs.set(character, values)` | Fields: `hunger`, `thirst`, `sleepiness`, `sleep_deprivation`, `stamina`, `focus`, `radiation`, `painkiller`, `oxygen`, `stimulant`. Higher `hunger`/`thirst`/`sleepiness`/`radiation` means **worse** deprivation (pass negative deltas to relieve); higher `stamina`/`focus`/`oxygen` means **more** reserves. |
| Calories & Stomach | `needs.modify_calories(char, delta, ignore_weariness?)` / `set_calories(char, kcal)` | Adjusts or sets stored body kcal. Manage unabsorbed stomach energy with `get_gut_calories`, `set_gut_calories`, `modify_gut_calories`, or `fill_stomach(char, fraction, kcal_per_ml)`; inspect calorie diary buckets via `daily_calories(char, day?, kind?)`. |
| Pain & Relief | `needs.modify_pain(char, delta)` / `modify_raw_pain(char, delta)` | `modify_pain` respects pain-resistance traits; `modify_raw_pain` writes raw pain directly. Creature-wide base pain helpers: `get_base_pain`, `set_base_pain`, `modify_base_pain`. `relieve_pain(char, amount, effect_id, dur)` lowers base pain first and spills excess relief into a thermal relief effect. |
| Sleep, Health & Vomit | `needs.fall_asleep(char, dur)` / `modify_sleep` / `reset_sleep` / `vomit(char)` | `fall_asleep` puts the character to sleep for `TimeDuration`; `reset_sleep` clears `'daily'`, `'continuous'`, or `'all'` counters; `modify_health` / `set_health` updates `lifestyle` and `daily_health`; `vomit` triggers native vomiting. |

## Morale Types and Mood Modifiers

Morale governs crafting eligibility, focus equilibrium, and survival immersion. Define custom mood reasons at load time with `ccb.content.MoraleType`, then add or clear stacked bonuses at runtime via `ccb.services.morale`:

```lua
local ccb = require("ccb")
-- Register a custom morale type during content registration (supports one optional %s item-name placeholder)
ccb.content.add(ccb.content.MoraleType {
    id = "morale_cleanwater_tea_ceremony",
    text = ccb.content.text("Savored a crisp cup of purified herbal tea"),
    permanent = false,
})
```

Once registered, grant or stack the mood modifier inside any runtime callback with `ccb.services.morale.add`:

```lua
local ccb = require("ccb")
-- Grant +10 morale (capped at +18 across stacks) lasting 120 minutes and decaying after 60 minutes
ccb.runtime.handler("cleanwater_sip_tea_morale", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local m_id = ccb.services.types.id("morale", "morale_cleanwater_tea_ceremony")
    local res = ccb.services.morale.add(actor, m_id, 10, 18, {
        duration = ccb.services.time.duration(120, "minute"),
        decay_start = ccb.services.time.duration(60, "minute"),
        capped = true,
    })
    if res.ok then
        context:message("Warm tea lifts your spirits; net bonus is now " .. tostring(res.value.after), "good")
    end
    return 1
end)
```

Key `MoraleType` and `ccb.services.morale` rules:

- **`ccb.content.MoraleType { id, text, permanent? }`**: `text` appears in the player's morale screen (`v`) and may include a single `%s` placeholder; `permanent` defaults to `false`. Use `ccb.content.edit_morale_type(id)` to refine a morale type staged earlier by your Mod.
- **`ccb.services.morale.add(character, id, bonus, max_bonus, options?)`**:
    - `id` is `GameId<morale>`; pass negative `bonus` and negative `max_bonus` for penalties.
    - `options`: `duration` (default `1` hour), `decay_start` (default `30` minutes), and `capped` (default `false` for native diminishing-returns stacking; `true` clamps strictly to `max_bonus`). Returns `{ before, after }` net bonus for that morale type.
- **Removing and Querying Morale**: `ccb.services.morale.remove(character, id)` strips all instances of `id` and returns `{ before, after, changed }`. To query aggregate character morale (or inspect one morale type without mutating) or wipe every morale modifier at once, call `ccb.services.needs.morale(character, optional_id?)` and `ccb.services.needs.clear_morale(character)`.

## Vitamins, Toxins and Deficiency States

CCB's `Vitamin` subsystem acts as a general-purpose **long-horizon metabolic accumulator**: besides dietary micronutrients (`'vitamin'`), it powers chronic heavy-metal or fungal toxins (`'toxin'`), blood drug concentrations (`'drug'`), and custom corruption meters (`'counter'`). The engine automatically ticks each registered vitamin at its configured `rate_turns` interval and applies or removes deficiency and excess `EffectType` symptoms.

First, register a blood-concentration tracker that naturally clears one unit every five minutes (`300` turns):

```lua
local ccb = require("ccb")

-- Define a drug-concentration tracker bounded to 0..1200 that naturally clears 1 unit every 300 turns
local chelate = ccb.content.Vitamin {
    id = "vit_cleanwater_chelate",
    name = ccb.content.text("Nano-Chelate Blood Concentration"),
    kind = "drug",
    excess = "nanite_overload_symptom",
    minimum = 0,
    maximum = 1200,
    -- Positive rate_turns consumes 1 unit per interval; negative generates 1 unit; 0 disables ticking
    rate_turns = 300,
}
-- Automatically apply the excess symptom effect when accumulation enters 800..1200
chelate:excess_range(800, 1200)
ccb.content.add(chelate)
```

At runtime, inspect `severity` and flush accumulated levels with `ccb.services.vitamins`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_check_and_flush_toxin", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local vit_id = ccb.services.types.id("vitamin", "vit_cleanwater_chelate")
    local st = ccb.services.vitamins.get(actor, vit_id)
    if not st.ok then
        return 0
    end
    -- Non-zero severity indicates deficiency (negative) or excess overload (positive)
    if st.value.severity > 0 or st.value.amount > 400 then
        ccb.services.vitamins.modify(actor, vit_id, -400)
        ccb.services.vitamins.reset_daily(actor, vit_id)
        context:message("The dialysis cartridge flushes excess chelate from your bloodstream!", "good")
        return 1
    end
    context:message("Chelate blood level is nominal: " .. tostring(st.value.amount), "info")
    return 0
end)
```

Complete `Vitamin` builder and `ccb.services.vitamins` reference:

| Method or Function | Parameters | Return Value and Behavior |
| --- | --- | --- |
| `Vitamin` Chained Methods | `:deficiency_range(start, finish)`, `:excess_range(start, finish)`, `:decays_into(other_vit_id, rate)`, `:weight_micrograms(ug)`, `:flag("NO_DISPLAY")` | `deficiency` and `excess` reference `EffectType` IDs; multiple range calls configure multi-intensity symptom tiers. |
| `vitamins.definitions(opts?)` / `definition(id)` | `opts`: `offset`, `limit`, `query`, `order` (`"id"` or `"native"`); `id` is `GameId<vitamin>` | Returns detached definition tables directly (not wrapped in `CcbResult`), including `minimum`, `maximum`, `rate`, `deficiency_effect`, `excess_effect`, and `decays_into`. |
| `vitamins.get(character, id)` | Queries absorbed state for one vitamin on `character` | `CcbResult` whose `value` contains `amount`, `minimum`, `maximum`, `severity`, `daily_actual`, `daily_estimated`, and `rate`. |
| `vitamins.list(character, opts?)` | `opts`: `offset`, `limit`, `query` | Paginates live vitamin/toxin snapshots across all registered vitamins for `character`. |
| `vitamins.modify(character, id, delta)` / `set(character, id, amount)` | Applies a signed delta or target level (clamped to `minimum..maximum`) | Returns `CcbResult`. To inspect or mutate unabsorbed **stomach** vitamins before digestion, use `needs.get_gut_vitamin` / `modify_gut_vitamin`. |
| `vitamins.reset_daily(character, id)` | Resets daily intake tracking counters for `id` | Returns `CcbResult`. |

## Addiction Types, Cravings and Withdrawal

Custom pharmaceuticals and mutagenic elixirs can define their own addiction tracks via `ccb.content.AddictionType` (or `ccb.content.define_addiction_type` in `.data.lua`), including custom Lua withdrawal tick callbacks, while `ccb.services.addictions` inspects cravings, rolls exposure, adjusts sated timers, or cures addictions outright:

```lua
local ccb = require("ccb")
-- Custom withdrawal tick callback; return true when an observable withdrawal effect was applied
ccb.runtime.handler("cleanwater_stim_withdrawal_tick", function(payload)
    if not payload.character or not payload.character:is_valid() then return false end
    -- Drain focus proportional to current addiction intensity during withdrawal ticks
    ccb.services.needs.modify(payload.character, { focus = -(payload.intensity * 2) })
    return true
end)
-- Register the custom addiction type (1800-turn sated window) and attach the withdrawal callback
local stim_add = ccb.content.AddictionType {
    id = "add_cleanwater_neurostim",
    name = "Neurostim Withdrawal",
    type_name = "neurostimulants",
    description = "Splitting migraines and scattered focus make you crave another neurostim dose.",
    sated_turns = 1800,
    satisfying_effects = { "stim" },
}
stim_add:tick_policy("cleanwater_stim_withdrawal_tick")
ccb.content.add(stim_add)
```

At runtime, use `ccb.services.addictions` to detect withdrawal (`withdrawing`) and administer detoxification therapy:

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_cure_neurostim_craving", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local add_id = ccb.services.types.id("addiction", "add_cleanwater_neurostim")
    local st = ccb.services.addictions.get(actor, add_id)
    if not st.ok or not st.value.present then
        context:message("You show no signs of neurostimulant dependency.", "info")
        return 0
    end
    -- Cure mild dependency outright; otherwise lower intensity by 2 and grant 3600 turns of relief
    if st.value.intensity <= 3 then
        ccb.services.addictions.remove(actor, add_id)
        context:message("Detox complete—your neurostimulant addiction is gone!", "good")
    else
        ccb.services.addictions.set(actor, add_id, { intensity = st.value.intensity - 2, sated = 3600 })
        context:message("Your tremors subside and your dependency weakens.", "good")
    end
    return 1
end)
```

`ccb.services.addictions` method reference:

| Function Signature | Arguments | Return Shape and Notes |
| --- | --- | --- |
| `addictions.definitions(opts?)` / `definition(id)` | `opts`: `offset`, `limit`, `query`; `id` is `GameId<addiction>` | Returns detached definition snapshots directly for medical UIs and diagnostics. |
| `addictions.list(character, opts?)` | Paginates active addictions on `character` | `CcbResult` with `value.items` sorted deterministically by addiction ID. |
| `addictions.get(character, id)` | Reads one addiction state on `character` | `value` includes `present`, `intensity`, `active` (meets `minimum_active_intensity`), `maximum_intensity`, `sated` (`TimeDuration?`), and `withdrawing` (`true` whenever `sated < 0` turns). |
| `addictions.expose(character, id, strength)` | `strength` in `0..100000` | Rolls native addiction exposure accounting for traits and existing intensity. |
| `addictions.set(character, id, adjustments)` | `{ intensity?, sated? }` | Directly sets target intensity level and/or sated duration ticks. |
| `addictions.remove(character, id)` | Cures one addiction | Removes the entry cleanly with no side effects. |
| `addictions.run_effect(character, id)` | Runs one immediate withdrawal tick | Useful for psychic hazards or scripted withdrawal spikes. |

## Limb Health, Bleeding, Fractures and Wounds

Full battlefield surgery combines three runtime interfaces: discrete typed wounds (`ccb.services.wounds`), per-limb hit points and fractures (`ccb.services.characters`), and body-part-targeted bleeding, bite, infection, bandage, and antiseptic status effects (`ccb.services.effects`).

### Custom Wound Types and Surgical Fixes

To introduce specific injuries—such as embedded alloy shrapnel or chemical blisters—with rolled pain ranges, limb-score penalties, progression chances, and dedicated surgical treatments, pair `ccb.content.Wound` with `ccb.content.WoundFix`:

```lua
local ccb = require("ccb")
-- Define a cut-induced arm wound penalizing manipulation limb score, capped at 2 instances per arm
local shrapnel = ccb.content.Wound {
    id = "wound_cleanwater_alloy_shrapnel",
    name = ccb.content.text("embedded alloy shrapnel"),
    plural_name = "embedded alloy shrapnel",
    description = ccb.content.text("Jagged metal splinters lodge in shallow muscle and sting with every motion."),
    pain_min = 6, pain_max = 14,
    -- Natural healing window of 14400..28800 turns (4..8 hours), rolled on 8..40 incoming cut damage
    healing_min_turns = 14400, healing_max_turns = 28800,
    damage_min = 8, damage_max = 40, per_part_limit = 2,
}
shrapnel:damage_type("cut"):limb_score("manip", 0.15):require_body_part_type("arm")
ccb.content.add(shrapnel)
```

Next, register the matching `ccb.content.WoundFix` treatment (which can also chain `:requires(req_id, count)` for sterile supplies, `:proficiency` for surgical training, and `:adds` for post-op sutures):

```lua
local ccb = require("ccb")
-- Define surgical extraction requiring firstaid level 2, taking 120 turns and costing 2 limb HP
local fix = ccb.content.WoundFix {
    id = "wound_fix_extract_alloy_shrapnel",
    name = ccb.content.text("Extract embedded alloy shrapnel"),
    description = ccb.content.text("Draw out the splinters with hemostats and irrigate the wound."),
    success_message = ccb.content.text("You extract the alloy splinters cleanly."),
    duration_turns = 120,
    health_delta = -2,
}
fix:skill("firstaid", 2):removes("wound_cleanwater_alloy_shrapnel")
ccb.content.add(fix)
```

### Runtime Wound Inspection and Thermal Rewind

During gameplay, `ccb.services.wounds` reads exact per-limb wound arrays, adds or removes typed wounds while resynchronizing perceived pain, and manages named thermal-damage rewind slots:

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_autodoc_extract_wounds", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local left_arm = ccb.services.types.id("body_part", "arm_l")
    local shrapnel_id = ccb.services.types.id("wound", "wound_cleanwater_alloy_shrapnel")
    -- Inspect all active wounds and their healing_fraction (0..1) on the exact left arm
    local snap = ccb.services.wounds.snapshot(actor, left_arm)
    if snap.ok and #snap.value > 0 then
        -- Remove every shrapnel instance on arm_l and immediately resynchronize perceived pain
        local rem = ccb.services.wounds.remove(actor, left_arm, shrapnel_id)
        if rem.ok and rem.value.changed then
            context:message("The autodoc arm extracts every alloy splinter from your left arm!", "good")
            return 1
        end
    end
    return 0
end)
```

Complete `ccb.services.wounds` function reference:

| Function Signature | Targeting and Fallback Rules | Return Value and Use Case |
| --- | --- | --- |
| `wounds.snapshot(character, body_part)` | Exact current-anatomy `GameId<body_part>` (**no nearest-part fallback**) | `value` is `CcbPlatformWoundSnapshot[]` (`id`, `base_pain`, `current_pain`, `healing_time`, `healing_progress`, `healing_fraction` in `0..1`). |
| `wounds.count(character, wound, body_part?)` | `wound` is `GameId<wound>`; omit `body_part` to count whole-body instances | `value` is the integer count of matching wound instances. |
| `wounds.add(character, body_part, wound)` | Exact body part, honoring `per_part_limit` | `value` is `{ changed, before, after }`; automatically resynchronizes perceived pain when `changed` is `true`. |
| `wounds.remove(character, body_part, wound)` / `remove_all_parts(character, wound, body_part?)` | `remove` clears one exact part; `remove_all_parts` clears all limbs when `body_part` is omitted | `remove` returns `{ changed, before, after }`; `remove_all_parts` returns `boolean` and resynchronizes thermal pain. |
| `wounds.add_unbounded(char, part, wound)` / `remove_all_direct(char, part, wound)` | Uses native next-best part fallback, bypasses `per_part_limit`, and **skips** pain resync | Low-level direct mutation helpers; prefer `add` and `remove` for standard gameplay scripts. |
| `wounds.save_thermal_snapshot(char, slot, include_hp?)` / `restore_thermal_snapshot(char, slot, opts?)` | `slot` is a named string key; `include_hp` also captures limb HP baselines | Captures and rewinds thermal burns and limb HP (paired with `record_last_damage` and `revert_last_damage` for single-hit reversal). |

### Per-Limb Hit Points, Bleeding, Infection and Splints

Combine `ccb.services.characters` and `ccb.services.effects` to treat limb bleeding, bites, infections, bandages, disinfectant, and broken bones (`0` HP limbs) in a single surgical routine:

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_trauma_pod_treat_limb", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local types = ccb.services.types
    local leg = types.id("body_part", "leg_l")
    -- Clear bleeding, fresh bite, and deep infection on leg_l, then apply bandaged and disinfected status
    for _, bad in ipairs({ "bleed", "bite", "infected" }) do
        ccb.services.effects.remove(actor, types.id("effect", bad), leg)
    end
    local dur = ccb.services.time.duration(300, "turn")
    ccb.services.effects.add(actor, types.id("effect", "bandaged"), dur, { body_part = leg, intensity = 3 })
    ccb.services.effects.add(actor, types.id("effect", "disinfected"), dur, { body_part = leg, intensity = 2 })
    -- If leg_l is fractured (HP <= 0), set raw HP to 10 to mend the break; otherwise heal 25 HP normally
    local hp_res = ccb.services.characters.hp(actor, leg)
    if hp_res.ok and hp_res.value <= 0 then
        ccb.services.characters.set_hp(actor, leg, 10)
    else
        ccb.services.characters.heal(actor, leg, 25)
    end
    return 1
end)
```

Essential per-limb HP and medical status rules:

- **Per-Limb Hit Points, Healing, and Targeted Damage (`ccb.services.characters`)**:
    - **Querying Limbs**: Read current and max HP via `characters.hp(character, body_part)` and `characters.hp_max(character, body_part)`; aggregate totals via `characters.hp_group(character, "ALL" | "ALL_MAJOR" | "ALL_MINOR")`; or randomly pick an injured main limb without UI prompts via `characters.pick_body_part(character, { wounded = true })`.
    - **Healing and Damaging Limbs**: Call `characters.heal(character, body_part, amount)` (`1..10000`, returning `{ before, after, maximum, healed }`) or `characters.heal_all(character, amount)`. Apply armor-mitigated damage to a specific limb via `characters.damage(character, types.id("damage_type", "cut"), 12, { body_part = leg })`, or unmitigated whole-body hurt via `characters.hurt_all(character, amount)`.
    - **Fractures and Splints**: When a non-vital limb (`arm_l`, `arm_r`, `leg_l`, `leg_r`) drops to `0` HP, it becomes broken—ordinary sleep will not heal it unless the character wears armor carrying the `"SPLINT"` flag covering that limb. For advanced autodoc surgery scripts, calling `characters.set_hp(character, body_part, 10)` assigns raw HP directly to mend a `0`-HP fracture immediately.
- **Standard Body-Part Medical Effect IDs (via `ccb.services.effects` with `body_part`)**:
    - `"bleed"`: Active bleeding on that limb (reduce via `effects.adjust_intensity(actor, bleed_id, -2, part)` or stop completely with `effects.remove`).
    - `"bite"`: Contaminated bite wound that progresses into `"infected"` if left uncleaned.
    - `"infected"`: Systemic-risk deep wound infection normally requiring antibiotics or surgical `effects.remove`.
    - `"bandaged"` and `"disinfected"`: Stack independently on a `body_part` to multiply natural sleep and rest healing rates.

## Related Tutorials and API Reference

- Runtime Callback Fundamentals: [Scripting & Runtime Services](scripting-and-services.md) · Static Item Declarations: [Adding Items, Recipes & Monsters](content-data-lua.md)
- Chemical Synthesis and Splint Armor: [Recipes, Disassembly & Building](recipes-and-construction.md) · [Armor & Pockets](armor-and-pockets.md)
- Status Effects, Mutations, and Bionics: [Effects, Mutations & Bionics](effects-mutations-and-bionics.md)
- API Dictionary Volumes: [Content Builders Reference](../api/lua/v1/reference/content.md) · [Characters, Needs, Skills & Effects Services](../api/lua/v1/reference/services-characters.md) · [Items, Inventory, Crafting & Trade Services](../api/lua/v1/reference/services-items.md)
