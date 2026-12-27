---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.active-items-buffs-and-tasks
title: Items, Spells & Effects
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
- data/mods/Lua_First_Example/content/magic_and_spells.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
- data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- data/mods/dda/bionics.lua
- data/mods/dda/mutations.lua
source_symbols:
- on_use
- lua_impact
- EffectType
- define_spell
source_queries:
- ccb.tasks
- CcbPlatformContent.Bionic
- define_mutation
source_fingerprint: a4efcd2914065cfbb2e48a277b683b7e15a69b2613106b6eebb07bd50214772c
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8648ca2a1e9ea5a75a929ee9641d087b068254481004eedf8c242c578bc4b674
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/active-items-buffs-and-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/magic_and_spells.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/magic_and_spells.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/tasks_and_state.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- path: data/mods/dda/bionics.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/bionics.lua
- path: data/mods/dda/mutations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/mutations.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Active Items, Effects, Abilities, and Tasks

Building tools that consume battery charges and enforce cooldowns, stacking status effects that decay over time, toggleable mutations, bionic implants (CBMs), level-scaling spells, and multi-turn pulses that survive save/reload combines static `ccb.content` prototypes with `ccb.runtime`, `ccb.services`, `ccb.state`, and `ccb.tasks`.

---

## Persistence and Callback Model

Four architectural rules govern every active gameplay mechanic in CCB (see [Load Order & Save Rules](../lifecycle-and-architecture.md) for full lifecycle details):

1. **Register callbacks by string ID**: Item `:on_use`, mutation `on_activate`, spell `:lua_impact`, and timer `ccb.tasks.after` store string handler names registered via `ccb.runtime.handler(id, fn, payload_version?)`—never anonymous Lua closures. Pass an explicit integer `payload_version` (such as `1`) so future Mod updates can migrate saved tasks cleanly.
2. **Validate and discard `GameHandle` values per callback**: Every character, monster, item, or vehicle `GameHandle` is generation-checked. Always guard with `actor and actor:is_valid()`, and **never cache `GameHandle` userdata in module tables across turns**.
3. **Typed IDs, durations, and `CcbResult` envelopes**: Runtime services take typed `GameId` tokens built with `ccb.services.types.id(kind, raw_id)` (for example `id("effect", "bleed")`, `id("mutation", "NIGHTVISION")`, `id("bionic", "bio_ads")`, `id("spell", "my_pulse")`) and `TimeDuration` values built with `ccb.services.time.duration(n, "turn")`. Mutations return a `CcbResult` envelope—check `res.ok` before reading `res.value` or `res.error.message`.
4. **Never keep cooldowns or timers in Lua locals**: Module-level tables reset whenever the player reloads a save or hot-reloads scripts. Persist character state in `ccb.state.character`, world state in `ccb.state.world`, per-entity state (such as per-item cooldowns) in `ccb.services.variables`, and delayed or repeating turn callbacks in `ccb.tasks`.

---

## Active Tools and Cooldowns

### Charges, Drains, and Ticking

Active tools fall into two patterns: **instant-use tools** that deduct charges per click, and **sustained active tools** (flashlights, jammers, beacons) that transform into an active state, drain power over time, and run `:on_tick` callbacks. Configure battery capacity with `:tool` and `:magazine_pocket`:

```lua
local ccb = require("ccb")
local content = ccb.content

local scanner = content.Item { id = "my_pulse_scanner", name = "biometric pulse scanner", symbol = ";" }
scanner:mass_grams(340):volume_ml(260) -- 340 g, 260 mL
scanner:tool {
    ammo_types = { "battery" },
    max_charges = 100,
    initial_charges = 50,
    charges_per_use = 10, -- pre-activation gate requiring >= 10 charges before Lua runs
}
-- Attach a rigid battery pocket so the scanner can physically store 100 charges
scanner:magazine_pocket { ammo_capacities = { battery = 100 }, rigid = true }
scanner:on_use("my_use_scanner", content.text("Emit scan pulse"))
content.add(scanner)
```

Inside the `on_use` callback, the **integer return value** controls how many charges are actually consumed—returning `0` aborts cleanly without draining power:

```lua
-- Register use handler (version 1); return non-negative integer charges to deduct
ccb.runtime.handler("my_use_scanner", function(ctx)
    local actor = ctx.character
    -- ctx.character can be nil if triggered without an actor; always check :is_valid()
    if not actor or not actor:is_valid() then return 0 end
    local count = ccb.services.monsters.count_nearby(ctx.item_position, nil, { radius = 25 })
    if not count.ok then return 0 end -- abort with 0 charge drain if the query fails
    ctx:message(string.format("Detected %d hostiles within 25 tiles.", count.value), "info")
    return 10 -- deduct 10 battery charges
end, 1)
```

For a sustained tool that ticks every turn and reverts automatically when depleted, pair `ctx:transform(..., true)` on the inactive item with `turns_per_charge`, `:transform_into`, and `:on_tick` on the active item:

```lua
local beacon_on = content.Item {
    id = "my_beacon_on", copy_from = "my_pulse_scanner",
    name = content.text("biometric pulse scanner - active"), light = 12, -- emits radius-12 light
}
beacon_on:tool { turns_per_charge = 5 } -- drains 1 battery charge every 5 active turns
beacon_on:transform_into { target = "my_pulse_scanner" } -- reverts automatically at 0 charges
beacon_on:clear_use_actions() -- replace inherited turn-on action with turn-off action
beacon_on:on_use("my_turn_off_beacon", content.text("Deactivate scanner"))
-- Fires each active turn; note ctx.character is nil when ticking on the ground, so use ctx.item_position
beacon_on:on_tick("my_tick_beacon")
content.add(beacon_on)
```

Tool charge and active-processing rules:

- `charges_per_use` vs return value: `charges_per_use` in `:tool` acts as the **pre-activation gate** checked before Lua runs; the integer returned by your `on_use` handler determines the **actual charges deducted**.
- `ctx:transform(target_id, true)`: Passing `true` as the second argument starts native active-item processing so CCB drains 1 charge every `turns_per_charge` turns and reverts the item to `:transform_into` when charges or `countdown_turns` expire.
- `:on_tick(handler_id)`: Runs whenever native processing ticks the active item—**including when dropped on the ground, where `ctx.character` is `nil`**. Always rely on `ctx.item` and `ctx.item_position` inside `:on_tick`, and return `0` or `nil` for normal ticking.

### Character and Item Cooldowns

Choose where to store a turn deadline (`ccb.services.time.now().turn + cooldown_turns`) based on whether the cooldown belongs to the user or the physical device:

- **Character-wide cooldown (`ccb.state.character`)**: Blocks the character from using *any* copy of the item until the turn deadline passes.
- **Per-item-instance cooldown (`ccb.services.variables`)**: Tracks heat or recharge on `ctx.item` individually so carrying a second device still works immediately.

```lua
ccb.runtime.handler("my_use_nano_tonic", function(ctx)
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end
    -- Read current absolute game turn (1 turn = 1 s); turn deadlines stay exact across sleep
    local now = ccb.services.time.now().turn
    local item_cd = ccb.services.variables.get_number(ctx.item, "ready_turn")
    if item_cd.ok and (item_cd.value.value or 0) > now then
        ctx:message("This injector is still cooling down.", "bad"); return 0
    end
    -- Atomically consume 1 capacitor cell (ok is false if missing, leaving inventory untouched)
    local cell = ccb.services.types.id("item", "my_cleanwater_cell")
    if not ccb.services.inventory.consume(actor, cell, 1).ok then
        ctx:message("Requires one purification capacitor cell.", "bad"); return 0
    end
    -- Persist a 60-turn cooldown deadline directly on this specific item instance
    ccb.services.variables.set(ctx.item, "ready_turn", now + 60, { include_before = false })
    ctx:message("Nano-tonic sequence initiated.", "good")
    return 0
end, 1)
```

*(See `data/mods/Lua_First_Example/runtime/nano_tonic.lua` for the character-wide `ccb.state.character` pattern.)*

- `ccb.services.time.now().turn` (or `time.snapshot().turn`): Returns the current absolute game turn (`integer`, 1 turn = 1 second). Comparing `ready_turn > now` has zero per-turn overhead and remains exact across sleep and fast travel.
- `ccb.services.inventory.consume(character, item_id, count)`: Atomically consumes `count` items from the character's inventory (`ok == false` when insufficient, leaving inventory untouched).

---

## Status Effects and Modifiers

### Stacks and Intensity Decay

`ccb.content.EffectType` defines buffs, debuffs, poisons, and medical conditions for both characters and monsters. Multi-stack effects (`maximum_intensity > 1`) support per-intensity names, descriptions, and automatic tick-by-tick intensity decay:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Constructor name and description define intensity 1
local surge = content.EffectType {
    id = "my_stim_surge",
    name = content.text("Adrenaline Warmth"),
    description = content.text("Your pulse quickens slightly."),
    apply_message = content.text("Warmth floods through your limbs!"),
    remove_message = content.text("The stimulant rush fades completely."),
    rating = "good", -- UI/log tone (defaults to 'neutral')
    maximum_intensity = 3, -- caps at 3 stacks (defaults to 1)
    intensity_add_value = 1, -- re-applying adds +1 stack automatically (defaults to 0)
    duration_add_percent = 50, -- re-applying adds 50% of incoming duration (defaults to 100)
    intensity_decay_tick = 20, -- drops 1 stack every 20 turns (intensity_decay_step = -1)
    intensity_decay_step = -1,
}
-- Append per-intensity names and descriptions for stacks 2 and 3
surge:name(content.text("Adrenaline Surge")):name(content.text("Adrenaline Overload"))
surge:description(content.text("Reflexes sharpen.")):description(content.text("Muscles strain at peak output."))
surge:decay_message(content.text("The rush settles back to a mild warmth."), "neutral")
content.add(surge)
```

Exact defaults for `EffectType` stacking and decay fields (use `content.upsert_effect_type(surge)` when sharing or overriding an effect across Mods):

| Field | Exact Default | Behavior |
| --- | --- | --- |
| `rating` | `'neutral'` | UI and log color tone: `'neutral'`, `'good'`, `'bad'`, or `'mixed'` |
| `maximum_intensity` | `1` | Highest stack intensity allowed (positive integer) |
| `maximum_effective_intensity` | `0` | Caps intensity used in stat calculations; `0` means uncapped |
| `maximum_duration_turns` | `31536000` | Maximum duration cap in turns (1 standard year by default) |
| `duration_add_percent` | `100` | Percentage of incoming duration added when re-applied |
| `intensity_add_value` | `0` | Intensity added automatically on re-application (`1` adds +1 stack) |
| `intensity_duration_turns` | `0` | When `> 0`, derives current intensity from `duration / intensity_duration_turns` |
| `intensity_decay_tick` | `0` | Turns per decay step; `0` disables periodic tick decay |
| `intensity_decay_step` | `-1` | Intensity delta per decay tick (`-1` drops 1 stack; positive values ramp up) |
| `intensity_decay_removes` | `false` | Whether decaying below intensity 1 removes the effect immediately |
| `show_intensity` / `show_in_info` | `true` / `false` | Show stack count in status UI / list effect in character & item info |
| `main_parts_only` / `part_descriptions` | `false` / `false` | Restrict body-part targeting to major limbs / vary text per body part |

- **Per-intensity text series**: `name` and `description` in the constructor table supply **intensity 1**; each chained `:name(text)`, `:description(text)`, `:apply_message(text, rating)`, or `:decay_message(text, rating)` appends text for intensity 2, 3, and so on (higher intensities repeat the final entry).

### Stat Modifiers and Resistances

`EffectType` can modify stats, speed, stamina, pain, limb scores, and resistances natively without running per-turn Lua hooks:

```lua
-- Clone the staged effect to attach linear stat modifiers, resistances, and immunities
local edited = content.edit_effect_type("my_stim_surge")
-- Unresisted speed bonus = 10 + (intensity - 1) * 5; resisted drops to 4 + (intensity - 1) * 2
edited:modifier("speed", "amount", {
    base = 10, per_intensity = 5,
    resisted_base = 4, resisted_per_intensity = 2,
})
edited:modifier("strength", "amount", { base = 1, per_intensity = 1 })
edited:modifier("stamina", "amount", { base = 15, per_intensity = 10 })
edited:limb_score("reaction", { multiplier = 1.1, per_intensity = 0.05 }) -- scales limb score
edited:resist_trait("CHEMIMBALANCE") -- switches to resisted_* values if the trait is present
-- *_optional_effect safely tolerates effect IDs from uninstalled optional Mods
edited:removes_optional_effect("winded")
edited:blocks_optional_effect("sleep")
edited:immune_character_flag("PARAIMMUNE")
content.edit(edited)
```

Modifier, resistance, and flag methods on `EffectTypeDefinition`:

- `:modifier(kind, action, options)`:
    - `kind`: Supports core stats and combat rolls (`'strength'`, `'dexterity'`, `'intelligence'`, `'perception'`, `'speed'`, `'dodge'`, `'hit'`, `'bash'`, `'cut'`) plus physiology (`'stamina'`, `'pain'`, `'hurt'`, `'healing'`, `'healing_head'`, `'healing_torso'`, `'cough'`, `'vomiting'`, `'sleepiness'`, `'thirst'`, `'hunger'`, `'focus'`, `'radiation'`, `'health'`, `'stimulant'`).
    - `action`: Stats and healing accept `'amount'` only; periodic symptoms (`'cough'`, `'vomiting'`, `'hurt'`, `'stamina'`, `'pain'`) also accept `'minimum'`, `'maximum'`, `'tick'`, `'chance_numerator'`, and `'chance_denominator'`.
    - **Scaling formula**: Unresisted effects evaluate `base + (intensity - 1) * per_intensity`; resisted effects evaluate `resisted_base + (intensity - 1) * resisted_per_intensity` (all four fields **default to `0`**).
- `:limb_score(score_id, options)`: Multiplies a limb score by `multiplier + (intensity - 1) * per_intensity` (`multiplier` **defaults to `1.0`**, `per_intensity` to **`0.0`**).
- `:enchantment(ench_id)` and `:vitamin(vit_id, options)`: Attach passive enchantments or per-intensity vitamin rate/absorption curves.
- **Resistances, immunities, and exclusions**:
    - `:resist_trait(trait_id)` / `:resist_effect(effect_id)` / `:resist_optional_effect(id)`: Switch to `resisted_*` values when the creature has the named mutation or effect (`*_optional_effect` safely tolerates IDs from uninstalled optional Mods).
    - `:immune_character_flag(flag_id)` / `:immune_bodypart_flag(flag_id)`: Grant complete immunity based on character or limb flags.
    - `:removes_effect(id)` / `:blocks_effect(id)` (plus `*_optional_effect` variants): Purge existing effects when applied and block them while active.
    - `:flag(flag_id)`: Appends a native effect flag.

### Runtime Effect Queries

Manage active effects on any character or monster via `ccb.services.effects` (full reference in [Character & Attribute Services](../reference/services-characters.md)):

```lua
-- Upgrade an existing stack >= 2 by +1, or apply a fresh 45-turn stack 1 effect
local function boost_or_refresh_surge(creature)
    local types = ccb.services.types
    local eff = types.id("effect", "my_stim_surge") -- kind tag is "effect", never "effect_type"
    -- 3rd arg nil matches any body part; 4th arg 2 checks for minimum intensity >= 2
    local has_res = ccb.services.effects.has(creature, eff, nil, 2)
    if has_res.ok and has_res.value then
        return ccb.services.effects.adjust_intensity(creature, eff, 1)
    end
    local dur = ccb.services.time.duration(45, "turn")
    return ccb.services.effects.add(creature, eff, dur, { intensity = 1 })
end
```

- `effects.add(creature, effect_id, duration, options?)`: Applies an effect (non-positive durations still apply once before expiring on the next tick). `options` accepts `{ intensity = 1, body_part = GameId, permanent = false, force = false }`.
- `effects.has(creature, effect_id, body_part?, min_intensity?)` and `effects.exact_intensity(creature, effect_id, body_part?)`: Check presence (`body_part = nil` matches any part) or read the exact stack integer (`nil` when absent).
- `effects.get(creature, effect_id, body_part?)` and `effects.list(creature, limit?)`: Return detached `CcbEffectSnapshot` tables (`get` returns `not_found` when absent).
- `effects.update(creature, effect_id, options)`, `effects.adjust_intensity(creature, effect_id, delta, body_part?)`, and `effects.remove(creature, effect_id, body_part?)`: Mutate duration/intensity in place or remove the effect (`body_part = nil` removes all body-part instances).

---

## Mutations and Active Traits

### Categories and Evolution Trees

A mutation line pairs a `MutationCategory` (mutagen vitamin and threshold rules) with `Mutation` nodes linked by prerequisites, cancellations, replacements, and additions:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Register a custom mutation category and threshold rule
content.add(content.MutationCategory {
    id = "MY_CYBER_CAT",
    name = content.text("Cybernetic Resonance"),
    threshold_mutation = "MY_THRESH_CYBER", -- trait granted upon crossing the threshold
    mutagen_message = content.text("Current hums along your spine and sharpens your sight."),
    memorial_message = "Crossed the cybernetic resonance threshold.",
    vitamin = "mutagen_alpha",
    threshold_minimum = 2200, -- minimum mutagen vitamin units for threshold roll (default 2200)
    skip_consistency_test = true, -- skip vanilla full-tree balance checks on compact custom trees
})
```

When authoring mutations with `content.Mutation` in `main.lua`, **declare prerequisite, cancellation, replacement, and addition links via `:relationship(kind, target_id)`**:

```lua
local optic = content.Mutation {
    id = "MY_OPTIC_FILTER",
    name = content.text("Polarized Optic Filter"),
    description = content.text("Dampens glare and can evolve into thermal imaging."),
    points = 2, -- character-creation point cost (defaults to 0)
    vitamin_cost = 100, -- mutagen vitamin units consumed when mutating (defaults to 100)
    visibility = 1,
    ugliness = 0,
    starting_trait = true, -- selectable during character creation (defaults to false)
    purifiable = true, -- removable by purifier (defaults to true)
    categories = { "MY_CYBER_CAT" },
    types = { "VISION" }, -- traits sharing a type slot are mutually exclusive
}
-- Wire evolution graph links: prerequisite, cancellation, replacement (changes_to), and addition (leads_to)
optic:relationship("prereq", "NIGHTVISION")
optic:relationship("cancel", "MYOPIC")
optic:relationship("replace_with", "MY_OPTIC_THERMAL")
optic:relationship("lead_to", "MY_NEURAL_REFLEX")
content.add(optic)
```

Mutation category defaults, trait fields, and builder vs static syntax:

- `MutationCategory` defaults: `name` **defaults to `id`**, `memorial_message` to **`"Crossed a threshold"`**, `vitamin` to **`"null"`**, `threshold_minimum` to **`2200`**, `base_removal_chance` to **`100`**, `base_removal_cost_multiplier` to **`3.0`**, and `skip_consistency_test` to **`false`** (set `true` on compact custom categories to skip vanilla full-tree balance assertions).
- `Mutation` scalar defaults: `points` **defaults to `0`**, `vitamin_cost` to **`100`**, `visibility` and `ugliness` to **`0`**, `starting_trait` to **`false`**, `chargen_allow_npc` and `random_start_allowed` to **`true`**, `valid` to **`true`**, `purifiable` to **`true`**, `threshold` to **`false`**, and `player_display` to **`true`**.
- **Evolution graph links (`:relationship` vs `define_mutation`)**:
    - On `MutationDefinition:relationship(kind, id)` in `main.lua`:
        - `"prereq"` / `"prereq2"`: First and second prerequisite OR-groups (when both groups are populated, the character needs at least one trait from each group).
        - `"threshold_requirement"`: Threshold mutation required before unlocking post-threshold traits.
        - `"cancel"`: Incompatible traits removed automatically when this mutation is gained.
        - `"replace_with"`: **Upgrades that replace this trait** when mutating forward (maps to native `changes_to`).
        - `"lead_to"`: **Follow-up traits unlocked alongside this trait** without removing it (maps to native `leads_to`).
        - Also accepts `"enchantment"`, `"restricts_gear"`, `"integrated_armor"`, and `"martial_art"`.
    - In `ccb.content.define_mutation { ... }` (`*.data.lua`): Pass table arrays directly—`prerequisites`, `secondary_prerequisites`, `threshold_requirements`, `cancels`, `replacements` (`changes_to`), and `additions` (`leads_to`)—plus optional `on_process` tick handlers.

### Active Traits and Services

Combine `active = true` with `on_activate` and `on_deactivate` to build toggleable or triggered active mutations:

```lua
-- Register activation handler (version 1); validate character handle before messaging
ccb.runtime.handler("my_optic_activate", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then return end
    -- payload.mutation is a typed GameId<mutation>; read .value for the raw string ID
    ccb.services.characters.add_msg_if_player(
        actor, "Thermal filter online (%s).", payload.mutation.value
    )
end, 1)
```

Wire the activation and deactivation callbacks, resource drain, and cooldown onto `content.Mutation`:

```lua
local active_optic = content.Mutation {
    id = "MY_OPTIC_THERMAL",
    name = content.text("Thermal Optic Filter"),
    description = content.text("Toggleable infrared vision powered by metabolic heat."),
    points = 4,
    -- on_activate / on_deactivate require active = true; activation_stays_on = true keeps it toggled on
    active = true, activation_stays_on = true,
    -- Drains 15 kcal (consumes_kcal = true) with a 10-turn cooldown
    activation_cost = 15, cooldown_turns = 10, consumes_kcal = true,
    on_activate = "my_optic_activate",
    on_deactivate = "my_optic_deactivate",
    categories = { "MY_CYBER_CAT" },
}
active_optic:armor("eyes", "bash", 2.0) -- grants 2.0 passive bash protection to the eyes
content.add(active_optic)
```

- **Activation requirements**: Both `on_activate` and `on_deactivate` **require `active = true`**.
- `activation_stays_on` (`boolean`, **defaults to `false`**): When `false`, activating fires once and turns right back off; set **`activation_stays_on = true`** for sustained toggles that remain powered until deactivated (in `define_mutation`, the equivalent field is `activation_setup_only = true`).
- **Resource drains**: `activation_cost` (default `0`) and `cooldown_turns` (default `0`) pair with five boolean resource selectors—`consumes_kcal`, `consumes_thirst`, `consumes_sleepiness`, `consumes_mana`, and `consumes_stamina` (all **default to `false`**). Handlers receive `MutationActivationPayload` (`{ character = GameHandle, mutation = GameId<mutation> }`).
- **Runtime service (`ccb.services.mutations`)**: Inspect traits with `has`, `get`, `list`, and `category_count(character, cat_id, count_type?, owned_only?)`; grant traits additively with `grant(character, mut_id, variant?)` (emits `gains_mutation`), or overwrite conflicting `types` cleanly with `replace(character, mut_id, variant?)`.

---

## Bionics and Power Storage

### Energy Costs and Fuel

Author bionic implants (CBMs) with `ccb.content.Bionic { ... }`. **Every bionic energy field is measured in integer millijoules (`1 kJ = 1,000,000 mJ`)**:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Every CBM energy field uses integer millijoules (1 kJ = 1,000,000 mJ)
content.add(content.Bionic {
    id = "my_bio_micro_reactor",
    name = content.text("Micro Electrolyte Reactor"),
    description = content.text("Burns standard battery cells to charge internal bionic reserves."),
    capacity_energy_millijoules = 250000000, -- adds 250 kJ of bionic power storage
    activation_energy_millijoules = 0,
    charge_time_turns = 1, -- 1-turn generation cycle while toggled on
    fuel_options = { "battery" },
    fuel_efficiency = 0.85, -- converts 85% of fuel energy into stored bionic power
    flags = { "BIONIC_POWER_SOURCE", "BIONIC_TOGGLED", "BIONIC_NPC_USABLE" },
    occupied_bodyparts = { { bodypart = "torso", slots = 8 } }, -- occupies 8 torso CBM slots
    encumbrance = { { bodypart = "torso", amount = 2 } },
    protection = { { bodypart = "torso", damage_type = "electric", amount = 5 } },
})
```

To execute custom Lua logic whenever a player triggers a CBM, point `activation_spell` at a spell carrying a `:lua_impact` or `:lua_effect` handler:

```lua
content.add(content.Bionic {
    id = "my_bio_emp_burst",
    name = content.text("Subdermal EMP Emitter"),
    description = content.text("Discharges bionic reserves into a short-range calming pulse."),
    activation_energy_millijoules = 50000000, -- costs 50 kJ (50,000,000 mJ) per burst
    -- Casts level-2 my_spell_pacify centered on self, invoking that spell's Lua impact callback
    activation_spell = { id = "my_spell_pacify", level = 2, self = true },
    flags = { "BIONIC_NPC_USABLE" },
    occupied_bodyparts = { { bodypart = "arm_r", slots = 4 } },
})
```

`Bionic` energy, mode, fuel, and slot options (all five energy fields and `charge_time_turns` **default to `0`**):

- **Five millijoule energy fields**:
    - `activation_energy_millijoules`: Upfront cost paid on activation.
    - `over_time_energy_millijoules` + `charge_time_turns`: Periodic upkeep drained every `charge_time_turns` turns while toggled on.
    - `trigger_energy_millijoules`: Reactive cost paid per defensive/offensive proc (for example deflecting an incoming projectile).
    - `deactivation_energy_millijoules`: Cost paid when toggling off.
    - `capacity_energy_millijoules`: Bionic power storage added to the character (`250000000` mJ = 250 kJ).
- **Mode flags (`flags`, `active_flags`, `inactive_flags`)**:
    - `"BIONIC_TOGGLED"`: Makes the CBM a sustained on/off toggle rather than a one-shot trigger or passive implant.
    - `"BIONIC_POWER_SOURCE"`: Marks a generator CBM, paired with `fuel_options` (fuel/item IDs), `fuel_efficiency` (default `0.0`), `passive_fuel_efficiency` (default `0.0`), `is_remote_fueled` (`false`), and `exothermic_power_gen` (`false`).
    - `"BIONIC_WEAPON"`: Deploys `fake_weapon = "item_id"` in the character's hands while active.
    - Common flags: `"BIONIC_NPC_USABLE"`, `"BIONIC_SLEEP_FRIENDLY"`, `"BIONIC_SHOCKPROOF"`, `"BIONIC_FAULTY"`.
- **Slots, armor, and links**: `occupied_bodyparts = { { bodypart = "torso", slots = 4 } }`, `encumbrance`, `protection`, `environment_protection`, `canceled_mutations`, `mutation_conflicts`, `upgraded_bionic`, `available_upgrades`, `enchantments`, `passive_pseudo_items`, and `toggled_pseudo_items`. Pair installable CBMs with a corresponding CBM item (`bionic` subtype in `define_item`) if players find them as surgical loot.

### Runtime Bionic Queries

Inspect stored power and installed CBMs through `ccb.services.bionics`, and gate surgical installation via `game:befor_installs_cbm`:

```lua
-- Check whether stored bionic energy (power.value in millijoules) meets needed_mj
local function has_enough_bionic_power(actor, needed_mj)
    local sum = ccb.services.bionics.summary(actor)
    if not sum.ok or not sum.value then return false end
    return sum.value.has_capacity and sum.value.power.value >= needed_mj
end

-- Synchronous pre-surgery hook: veto manual installation unless an Autodoc is used
ccb.runtime.on("game:befor_installs_cbm", function(ev)
    if ev.data.bionic == "my_bio_emp_burst" and not ev.data.autodoc then
        return false -- returning false cancels surgery before consuming supplies
    end
end)
```

- `bionics.summary(character)`: Returns `installed_count`, `power` (`power.value` in millijoules), `maximum_power`, and `has_capacity`.
- `bionics.has(character, bionic_id)`, `bionics.grant(character, bionic_id)`, and `bionics.remove_type(character, bionic_id)`: Query, grant (respecting capacity and `dupes_allowed`), or remove CBMs using `services.types.id("bionic", "...")`.
- `ccb.runtime.on("game:befor_installs_cbm", fn)`: Fires synchronously before surgery costs; returning `false` vetoes installation.

---

## Magic Systems and Spells

### Energy Sources and Progression

`ccb.content.MagicType` defines a shared magic school/system governing energy pools, casting blocks, failure penalties, and XP progression curves:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Define a custom magic school governing energy pools, casting blocks, and failure penalties
local pulse_magic = content.MagicType {
    id = "my_magic_pulse",
    energy = "bionic", -- draws from bionic power by default (defaults to 'none')
    energy_color = "c_light_cyan",
    cannot_cast_message = "Electromagnetic interference disrupts your pulse circuit!",
    max_book_level = 8, -- caps book study progression at level 8
    failure_cost_fraction = 0.5, -- failed casts still drain 50% energy (defaults to 0.0)
    failure_experience_fraction = 0.25, -- failed casts still award 25% XP (defaults to 0.2)
}
pulse_magic:cannot_cast_when("EMP_DISABLED") -- blocks casting while this character flag is set
pulse_magic:on_failure("my_pulse_backfire") -- named backfire callback run on failed casts
content.add(pulse_magic)
```

- `MagicType` defaults:
    - `energy` (`'hp'` | `'mana'` | `'stamina'` | `'bionic'` | `'vitamin'` | `'none'`): **Defaults to `'none'`**. Setting `energy = 'vitamin'` **requires providing `vitamin`**.
    - `energy_color` **defaults to `'cyan'`**, `failure_cost_fraction` **defaults to `0.0`**, and `failure_experience_fraction` **defaults to `0.2`**.
- Custom formula hooks: Chain `:cannot_cast_when(flag_id)`, `:progression(level_for_exp_handler, exp_for_level_handler)`, `:casting_experience(handler)`, `:failure_chance(handler)` (returns `0..1`), `:failure_cost(handler)`, `:failure_experience(handler)`, and `:on_failure(handler)`.

### Shapes, Targets, and Scaling

Build spells in `main.lua` with `ccb.content.Spell { ... }` + `ccb.content.add` (or `ccb.content.upsert_spell` to override), or statically in `*.data.lua` with `ccb.content.define_spell { ... }`:

```lua
local spell = content.Spell {
    id = "my_spell_pacify",
    name = content.text("Pacifying Wave"),
    description = content.text("Projects a neural pulse whose radius and duration scale with level."),
    magic_type = "my_magic_pulse",
    energy_source = "mana", -- overrides the school's default pool to spend mana
    skill = "spellcraft",
    shape = "blast", -- circular burst around target tile (note shape defaults to 'line'!)
    valid_targets = { "hostile", "ground" }, -- include "ground" so AoE blasts can target empty floor
    flags = { "SILENT", "NO_HANDS" },
    max_level = 10,
    difficulty = 3,
    min_range = 4, range_increment = 0.5, max_range = 9, -- range scales from 4 to 9 tiles
    min_aoe = 1, aoe_increment = 0.4, max_aoe = 5, -- blast radius scales from 1 to 5 tiles
    min_duration = 1000, duration_increment = 500, max_duration = 6000, -- duration in moves (100 = 1 turn)
    -- Always specify final_energy_cost and final_casting_time; omitting final_* clamps it to base_*!
    base_energy_cost = 120, energy_increment = -5, final_energy_cost = 70,
    base_casting_time = 150, casting_time_increment = -10, final_casting_time = 50,
}
content.add(spell)
```

Spell shapes, target filters, and exact level-scaling rules:

- **Core defaults**:
    - `skill` **defaults to `'spellcraft'`** (accepted even in worlds without that skill), `spell_class` **defaults to `'NONE'`**, and `teachable` **defaults to `true`**.
    - `message` **defaults to `"You cast %s!"`** (pass `""` to silence casting text); `sound_type` **defaults to `'combat'`**.
    - `energy_source`: Overrides or supplies `'hp'`, `'mana'`, `'stamina'`, `'bionic'`, `'vitamin'`, or `'none'` directly on the spell (or pass `energy = { source = "vitamin", vitamin = "...", color = "..." }`).
- **Area shapes (`shape`) — note `shape` defaults to `'line'`**:
    - `'blast'`: Circular burst centered on the target tile with radius `aoe` (use `'blast'` with `min_aoe = 0, max_aoe = 0` for single-tile targeted spells).
    - `'cone'`: Sector cone from the caster toward the target with spread angle `aoe` in degrees.
    - `'line'`: Beam from the caster to the target with width controlled by `aoe`.
- **Target filtering (`valid_targets`)**: Array of `'self'`, `'ally'`, `'hostile'`, `'ground'` (include `'ground'` whenever AoE blasts, summons, or field spells should be aimable at empty floor tiles!), `'item'`, `'field'`, or `'none'`. Refine targeting further with `targeted_monsters`, `targeted_species`, `ignored_species`, `affected_bodyparts`, `:caster_when(handler, fail_msg)`, and `:target_when(handler, fail_msg)`.
- **Level-scaling formulas and the `final_*` clamping pitfall**:
    - For `damage`, `range`, `aoe`, `duration`, `dot`, `pierce`, `bash_scaling`, `field_intensity`, and `accuracy` (all defaulting to `0.0` except `field_chance = 1.0` and `min_accuracy = max_accuracy = 20.0`), CCB computes:
      `effective = clamp(min_<stat> + level * <stat>_increment, min/max bounds)` (negative increments scale downward toward `max_<stat>`).
    - **Critical pitfall — always set `final_energy_cost` and `final_casting_time` when scaling cost or speed!** Energy cost and casting time use `base_energy_cost` / `energy_increment` / `final_energy_cost` and `base_casting_time` / `casting_time_increment` / `final_casting_time`. Whenever `final_*` is omitted, CCB **automatically sets `final_* = base_*`**, clamping any `*_increment` back to a flat value!
    - Dynamic formulas: Bind `spell:dynamic_stat("min_damage", "my_damage_fn")` (or `{ handler = "my_damage_fn", fallback = 10 }` in `define_spell`) to compute live stat baselines from caster attributes.

### Impact Handlers and Casting

Attach a Lua impact callback whenever a spell needs custom creature, map, or status logic beyond built-in `effect` types:

```lua
-- :lua_impact fires once for every accepted tile inside the spell's resolved AoE
ccb.runtime.handler("my_pacify_impact", function(impact)
    local victim = impact.target_creature
    -- target_creature is nil on empty ground tiles; always verify :is_valid() before mutating
    if not victim or not victim:is_valid() then return end
    if victim.subtype == "monster" then
        ccb.services.monsters.set_friendly(victim, true) -- pacify impacted monsters
    elseif victim.subtype == "avatar" or victim.subtype == "npc" then
        -- Scale buff duration in turns with effective cast level (impact.level)
        local dur = ccb.services.time.duration(10 + impact.level * 5, "turn")
        ccb.services.effects.add(victim, ccb.services.types.id("effect", "my_stim_surge"), dur)
    end
end, 1)

-- Clone the staged spell and attach the per-tile Lua impact handler
local edit_pacify = content.edit_spell("my_spell_pacify")
edit_pacify:lua_impact("my_pacify_impact")
content.edit(edit_pacify)
```

- **`:lua_impact` vs `:lua_effect` vs `impact_handler`**:
    - `spell:lua_impact(handler_id)` (or **`impact_handler = "handler_id"`** in `*.data.lua` `define_spell`): Invokes your handler **once per accepted tile** in the spell's resolved area, passing any creature standing on that tile as `impact.target_creature`.
    - `spell:lua_effect(handler_id)`: Invokes your handler **only once** at the aimed center point with `impact.target_creature == nil`.
- **Exact `impact` payload fields**:
    - `impact.caster` (`GameHandle`): Live caster creature handle.
    - `impact.target_creature` (`GameHandle | nil`): Victim creature on the impacted tile (`victim.subtype` is `"monster"`, `"avatar"`, or `"npc"`).
    - `impact.target` (`TripointCoord`): Impacted tile coordinate in `"bubble"` map-square space.
    - `impact.spell` (`GameId<spell>`) and `impact.level` (`integer` effective cast level).
- **Casting and adjusting spells from Lua**: Trigger casts directly with `ccb.services.characters.cast_spell(character, spell_id, { targeted = true, message = "..." })` or `ccb.services.monsters.cast_spell(monster, spell_id, opts)`, and apply temporary modifiers with `ccb.services.spells.adjust_casting` (see [Combat, Monsters & Spells Services](../reference/services-combat.md)).

---

## Persistent Timers and Migrations

### One-Shot and Recurring Timers

`ccb.tasks` schedules turn-based timers directly inside world or character save data. Use `after` for delayed or self-chaining pulses, `every` for fixed-interval loops, and `cancel` to stop pending tasks:

```lua
local ccb = require("ccb")

-- Register recurring pulse handler (payload version 1)
ccb.runtime.handler("my_regen_pulse", function(task)
    local actor = task.actor
    -- Cancel the repeating loop immediately if the target character is gone or invalid
    if not actor or not actor:is_valid() then
        ccb.tasks.cancel(task.id); return
    end
    ccb.services.needs.modify(actor, { stamina = task.payload.bonus or 600 })
    -- every() reuses its initial saved payload snapshot, so track mutable step counts in ccb.state
    local step = ccb.state.character.get("my_regen_steps", 0) + 1
    if step >= 3 then
        ccb.tasks.cancel(task.id) -- stop future cycles after 3 pulses and clear saved ID
        ccb.state.character.set("my_regen_task_id", nil)
    else
        ccb.state.character.set("my_regen_steps", step)
    end
end, 1)
```

Cancel any previous active loop before scheduling a fresh recurring task:

```lua
local function start_regen_loop(actor)
    -- Cancel any pre-existing loop so overlapping triggers do not stack timers
    local old_id = ccb.state.character.get("my_regen_task_id")
    if old_id then ccb.tasks.cancel(old_id) end
    ccb.state.character.set("my_regen_steps", 0)
    -- Fire every 10 turns (version 1; "character" scope persists actor by stable UID)
    local tid = ccb.tasks.every(10, "my_regen_pulse", { bonus = 600 }, 1, "character", actor)
    ccb.state.character.set("my_regen_task_id", tid)
end
```

`ccb.tasks` signatures and serialization boundaries:

- `ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?) -> integer`: Fires once after `turns` (non-negative integer) and returns `task_id`. When carrying decreasing counters inside `payload` (such as `{ remaining = left - 1 }`), re-chain `after` from inside the callback.
- `ccb.tasks.every(interval_turns, handler_id, payload?, payload_version?, scope?, actor?, participants?) -> integer`: Repeats every `interval_turns` turns using its saved `payload` snapshot (mutating `task.payload` in memory does not rewrite the persisted table; track mutable counters in `ccb.state` or `ccb.services.variables`, or chain `after`).
- `ccb.tasks.cancel(task_id) -> boolean`: Cancels a queued task—including from inside an `every` callback (`ccb.tasks.cancel(task.id)`) to stop its next cycle immediately.
- `ccb.tasks.get(task_id)`, `ccb.tasks.list(handler_id?, scope?, limit?)`, and `ccb.tasks.next(handler_id, scope?)`: Inspect detached `CcbPlatformTaskSnapshot` records without mutating the queue.
- **Strict payload and handle serialization rules**:
    - `payload` **accepts plain values only**: booleans, numbers, strings, `ccb.services.types.null`, absolute map-square `TripointCoord`, and bounded dense arrays. **Passing any `GameHandle` or function throws an error immediately**.
    - `scope`: `'character'` (bound to a character's save and callback context) or `'world'`.
    - `actor` and `participants`: `actor` accepts a live `Character`, `Item`, `Monster`, or `Vehicle` `GameHandle`; `participants` accepts up to **4** named required handles (`{ patient = npc_handle }`, keys matching `[A-Za-z_][A-Za-z0-9_]{0,31}`). CCB persists **only their stable IDs/UIDs** and resolves fresh `task.actor` and `task.participants[role]` handles right before invoking your callback.
- **Character-turn queues**: When work must run strictly on a character's own turn pass, use `ccb.tasks.after_character_turn(character, turns, handler_id, data?)`, `ensure_avatar_turn(turns, handler_id)`, or `ccb.runtime.character_recurring(effect_handler, interval_handler)`.

### Offline Catch-Up and Retries

Players routinely sleep for 28,800 turns, travel far outside a reality bubble, or log out in co-op sessions. CCB handles overdue and unloaded tasks deterministically without callback storms:

```lua
ccb.runtime.handler("my_solar_trickle", function(task)
    local item = task.actor
    if not item or not item:is_valid() then return end -- verify handle re-resolved from item UID
    -- Sleep/fast-forward coalesces overdue ticks into 1 call; compute elapsed cycles from overdue_turns
    local cycles = 1 + math.floor((task.overdue_turns or 0) / math.max(1, task.interval_turns))
    ccb.services.variables.set(item, "trickle_total", cycles, { include_before = false })
end, 1)
```

1. **Coalesced catch-up via `task.overdue_turns`**:
   When sleep, long activities, or offline time advance past `task.due_turn`, `task.overdue_turns` reports `now - task.due_turn` (`>= 0`). For `ccb.tasks.every`, CCB schedules the next cycle at **`now + interval_turns`** (not `due_turn + interval_turns`), firing **once** instead of stalling the game with thousands of backlogged calls. Compute proportional catch-up directly from `1 + math.floor(task.overdue_turns / task.interval_turns)` whenever elapsed cycles matter.
2. **Automatic `3600`-turn retry for unloaded entities**:
   If a task's `actor` (such as an off-bubble `Item`, `Monster`, `Vehicle`, or unloaded co-op `Character`) or any entry in `participants` is currently outside loaded memory, CCB marks it `pending = true`, **skips invoking the callback without advancing recurring cycles**, and automatically retries **`3600` turns (1 in-game hour)** later until the entity is loaded again.

### Payload and Handler Migrations

Whenever a Mod update changes a task's saved `payload` layout or renames/removes an old task handler ID, register load-time migrations so existing player saves upgrade cleanly instead of discarding mismatched tasks:

```lua
-- 1. Upgrade saved payload v1 ({ remaining = 3 }) to v2 ({ pulses_left = 3, power = 600 })
ccb.runtime.migrate_task_payload("my_stim_pulse", 1, 2, function(old_payload, meta)
    return {
        pulses_left = old_payload.remaining or 1,
        power = 600, -- backfill the new v2 stamina recovery field for older saves
    }
end)

-- Pass version 2 as the 3rd argument so migrated v2 payloads match this handler
ccb.runtime.handler("my_stim_pulse", function(task)
    if task.actor and task.actor:is_valid() then
        ccb.services.needs.modify(task.actor, { stamina = task.payload.power })
    end
end, 2)
```

When renaming or retiring an obsolete task handler across versions, register `migrate_task_handler`:

```lua
-- 2. Rewrite a renamed task handler (or pass nil / return { retire = true } to retire silently)
ccb.runtime.migrate_task_handler("my_mod_id", "my_legacy_pulse", function(saved)
    return {
        handler_id = "my_stim_pulse", -- reroute saved tasks to the current handler ID
        args = { pulses_left = 1, power = 400 }, -- supply the migrated payload table
    }
end)
```

- `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, fn)`: Transforms persisted payloads before dispatch so tasks saved under `v1` run seamlessly on a `v2` handler. Tasks whose version lacks a valid migration path are discarded and logged to `debug.log`.
- `ccb.runtime.migrate_task_handler(old_owner, old_handler, fn?)`: Runs at load time before invalid-task cleanup. Return `{ owner?, handler_id?, hook_id?, args? }` to reroute saved tasks to a new handler, or pass `nil` (or return `nil`, `false`, or `{ retire = true }`) to retire removed tasks silently without warning popups.

> **Where to look next:** Check full timer, state, and prompt contracts in the [State, Tasks & Presentation API Dictionary](../reference/state-tasks-presentation.md) and event hooks in [Runtime & Events API](../reference/runtime-and-events.md), or continue to [Monsters, Loot Groups, and Mapgen](monsters-and-mapgen.md).
