---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.items-and-recipes
title: Items, Armor & Recipes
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
- data/mods/Lua_First_Example/content/items_and_tools.lua
- data/mods/Lua_First_Example/content/recipes_and_crafting.lua
source_symbols:
- container_pocket
- magazine_pocket
- file_storage_pocket
- armor_portion
source_queries:
- define_item
- define_recipe
- define_construction
source_fingerprint: cf5d9e7a583f2a578c5f1f4dd8ffe2ce694840b452de2c83e2b4a953badacec8
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e77a05dd195f673ae2735b1674e3f4ad26774000b851c5421677e1620ed91476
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/items-and-recipes/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/items-and-recipes/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/items-and-recipes/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/items-and-recipes/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
- path: data/mods/Lua_First_Example/content/recipes_and_crafting.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/recipes_and_crafting.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.items-and-recipes%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.items-and-recipes%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Items, Armor, Recipes, and Construction

In CCB, every item prototype—from survival tools, multi-layer ballistic vests, and sealed hydration packs to crafting recipes, disassembly rules, and terrain construction blueprints—is registered through `ccb.content`. This guide explains how CCB validates, inherits, and converts item and recipe data before walking through every builder, option field, exact default, and runtime boundary.

---

## Architecture and Authoring Rules

Understanding four core rules of the `ccb.content` pipeline before writing definitions prevents almost every load-time validation failure and unintended inheritance quirk.

### Static Files vs Builders

CCB loads Mod content in two distinct stages (see [Load Order & Save Rules](../lifecycle-and-architecture.md) for the full lifecycle):

| Dimension | `*.data.lua` Ordered Static Files | `main.lua` Transactional Builders |
| --- | --- | --- |
| **Activation** | Set `ordered_data_files = true` and `data_path` in `mod.lua` | Executed in `main.lua` (and modules loaded via `require`) |
| **Item API** | `ccb.content.define_item { ... }` (single table, no `add` call) | `ccb.content.Item { ... }` builder + `ccb.content.add(def)` |
| **Construction API** | `ccb.content.define_construction { ... }` | `ccb.content.Construction { ... }` + `ccb.content.add(def)` |
| **Recipe API** | **No** `define_recipe` function exists | Always `ccb.content.Recipe` + `add` or `upsert_uncraft` in `main.lua` |
| **Exclusive strengths** | Full `gun` / `gunmod` tables, static `CABLE` / `CORPSE` pockets, binary load caching | Chained methods, `edit_item(id)` cloning, atomic per-Mod validation and rollback |

In `main.lua`, calling `content.Item { ... }` or `content.Recipe { ... }` only creates an in-memory draft handle. **Nothing enters the game until you submit that handle**:

- `content.add(def)`: Stages a brand-new definition; raises an error if the ID already exists.
- `content.upsert_item(item_def)` / `content.upsert(def)`: Adds the entry when absent or replaces an earlier definition at your Mod's load position.
- `content.edit_item(id)` / `content.edit_recipe(id)`: Clones an entry **staged earlier by the same Mod in the current transaction** so you can chain changes and commit them with `content.edit(clone)`.
- **Atomic rollback on bad fields**: CCB validates every staged item, material, tool quality, requirement, and recipe in your Mod together—checking value ranges, cross-referenced IDs, registered `ccb.runtime.handler` names, and global finalization. If **any single field or reference fails**, CCB rolls back every phase of your Mod's transaction cleanly so half-built definitions never pollute the registry.

### Inheritance and Pocket Reset

When building variants or patching existing items, combine `abstract` templates with `copy_from`:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Register an inheritance-only template (abstract = true never spawns as a physical item)
local base_pouch = content.Item {
    id = "my_abstract_pouch",
    abstract = true,
    name = "Tactical Pouch Template",
    symbol = "[",
    color = "c_dark_gray",
}
base_pouch:material("canvas", 2)
-- Attach a 1000 mL (1 L), 2,000,000 mg (2 kg) base storage pocket
base_pouch:container_pocket { max_volume_ml = 1000, max_weight_milligrams = 2000000 }
content.add(base_pouch) -- stage into this Mod's atomic content transaction
```

By default, calling pocket builders on a child item **appends** new pockets after inherited ones. Pass `replace_pockets = true` whenever you want to discard inherited pockets first:

```lua
-- Inherit from the template while wiping parent pockets and qualities (replace_pockets defaults to false)
local med_pouch = content.Item {
    id = "my_med_pouch",
    copy_from = "my_abstract_pouch",
    name = "Rigid Trauma Pouch",
    replace_pockets = true,
    replace_qualities = true,
}
-- Scale inherited mass by 1.2x (truncated to integer milligrams)
med_pouch:adjust_measurements { mass_milligrams = { factor = 1.2 } }
-- Mount a 1200 mL, 2.5 kg rigid pocket (rigid = true keeps outer volume fixed when full)
med_pouch:container_pocket {
    max_volume_ml = 1200, max_weight_milligrams = 2500000, rigid = true,
}
content.add(med_pouch)
```

Key inheritance rules:

- `abstract = true`: Registers an inheritance-only template that never spawns as an actual item (`false` by default).
- `copy_from`: Inherits all omitted scalar fields from an existing native item, an earlier template, or the item's own `id` (self-copy patching when paired with `upsert_item`).
- `replace_pockets = true`: Clears all inherited pockets before attaching pockets staged on the child (`false` by default).
- `replace_qualities = true` / `remove_qualities = { "CUT" }`: Clears or selectively deletes inherited tool qualities. Use `:clear_flags()`, `:clear_melee_damage()`, and `:clear_use_actions()` to reset inherited flags, melee stats, or activation actions.
- `:adjust_measurements(changes)`: Scales (`{ factor = 0.8 }`, positive multiplier truncated to integer units) or shifts (`{ offset = -50000 }`) inherited `mass_milligrams`, `volume_ml`, `longest_side_mm`, `price_cents`, `price_postapoc_cents`, or `melee_to_hit`. `factor` and `offset` are mutually exclusive per field.

### Units and Localized Text

`main.lua` builders enforce **explicit integer units** so there is never unit-string ambiguity, whereas `*.data.lua` `define_item` tables accept native unit strings (`mass = "450 g"`, `volume = "350 ml"`, `price = "45 USD"`):

- **Mass**: `:mass_grams(g)` uses **grams**; `:mass_milligrams(mg)` and pocket `max_weight_milligrams` use **milligrams** (`1000` mg = 1 g, `1000000` mg = 1 kg). You cannot supply both `mass_grams` and `mass_milligrams` inside one `content.Item { ... }` constructor table; chaining `:mass_milligrams(mg)` later overrides any previously staged gram value.
- **Volume and length**: Volume uses **milliliters** (`volume_ml`, `max_volume_ml`). Lengths and armor thickness use **millimeters** (`longest_side_mm`, `max_item_length_mm`, `material_thickness`).
- **Currency, memory, power, and time**: Prices use **cents** (`price_cents = 4500` equals \$45.00); digital storage uses **kilobytes** (`electronic_size_kb`, `memory_kb`); tool draw uses **milliwatts** (`power_milliwatts`); durations use **moves** (`100` moves = 1 turn = 1 second at base speed `100`) or **turns**.
- **`content.text` vs `content.plural_text`**:
    - `content.text(str, context?)`: Creates a deferred `LocalizedText` value that re-translates dynamically if the player switches UI languages.
    - `content.plural_text(singular, plural, context?)`: Supplies singular and plural forms for counted names. **Only counted name fields** (such as `Item.name`) accept plural text; passing `plural_text` to any `description`, `Recipe.name`, `Requirement.name`, or message field raises an immediate runtime error.

---

## Base Items and Physics

### Minimal Item Definition

A minimal item requires only a unique `id`; all presentation fields fall back to safe defaults:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Minimal item draft: counted names accept plural_text; descriptions require singular text()
local charm = content.Item {
    id = "my_cleanwater_charm",
    name = content.plural_text("cleanwater charm", "cleanwater charms"),
    description = content.text("A stamped metal tag carrying a filtration serial code."),
    symbol = "*", -- defaults to "?" if omitted
    color = "c_light_cyan", -- defaults to "white" if omitted
    category = "spare_parts",
}
content.add(charm) -- nothing enters the registry until add() is called
```

Core identity and display options on `content.Item(options)`:

- `id` (`string`, **required**): Globally unique item ID (up to 256 bytes, no `#` or NUL bytes). Prefix IDs with your Mod namespace.
- `name` (`string | LocalizedText`, optional): Display name. **Defaults to `id`** when `copy_from` is absent. Accepts `content.plural_text`.
- `description` (`string | LocalizedText`, optional): Player-facing tooltip text. **Rejects `plural_text`**.
- `symbol` (`string`, optional): Single ASCII/Unicode map glyph. **Defaults to `"?"`**.
- `color` (`string`, optional): Native color ID (`"c_light_cyan"`, `"yellow"`, etc.). **Defaults to `"white"`**.
- `category` (`string`, optional): Item category ID (`"tools"`, `"armor"`, `"weapons"`, `"drugs"`). Derived from item subtypes when omitted.
- `looks_like` (`string`, optional): Fallback tileset sprite ID when a tileset has no dedicated icon for `id`.
- `stackable` / `stack_size` / `phase` / `light`: Control stack merging, units per `volume_ml`, physical phase (`'solid'`, `'liquid'`, `'gas'`, `'plasma'`), and passive light emission.

### Mass, Volume, and Materials

Chain physical measurement, material, and flag methods onto the `ItemDefinition` before calling `content.add`:

```lua
local knife = content.Item {
    id = "my_field_knife",
    name = content.plural_text("field utility knife", "field utility knives"),
    description = content.text("A locking stainless-steel blade built for cutting and prying."),
    symbol = "/",
    color = "c_light_gray",
    longest_side_mm = 210, -- 210 millimeters (governs pocket length checks)
}
-- Builders use explicit integer units: grams (g), milliliters (ml), and cents (3500 = $35.00)
knife:mass_grams(320)
knife:volume_ml(250)
knife:price_cents(3500)
knife:price_postapoc_cents(1200) -- $12.00 post-apocalypse barter value
-- 3 parts steel to 1 part plastic sets resistance weights and repair materials
knife:material("steel", 3)
knife:material("plastic", 1)
knife:flag("DURABLE_MELEE")
knife:flag("BELT_CLIP") -- allows clipping onto belt-loop holsters
content.add(knife)
```

Physical and material rules:

- `:mass_grams(grams)` / `:mass_milligrams(mg)` / `:volume_ml(ml)` / `:price_cents(cents)` / `:price_postapoc_cents(cents)`: Require non-negative integers within native range; negative numbers throw immediately.
- `longest_side_mm` (`integer`, optional): Longest dimension in millimeters. Omit to inherit or derive from volume; pass `-1` to force volume-based length derivation on an inherited item.
- `:material(id, portions)`: Appends a material with a positive integer `portions` weight (e.g., 3 parts steel to 1 part plastic), governing resistances, repair compatibility, flammability, and conductivity.
- `:replace_material(original, replacement)`: Swaps an inherited material in call order and automatically rescales the item's mass by the two materials' density ratio.
- `:flag(id)` / `:clear_flags()`: Appends native item flags (`"DURABLE_MELEE"`, `"WATERPROOF"`, `"TRADER_AVOID"`) or clears all inherited flags before adding replacements.

### Tool Qualities and Power

Grant passive tool capabilities with `:quality`, power-dependent capabilities with `charged_qualities`, and battery or fuel charge handling with `:tool`:

```lua
local welder = content.Item {
    id = "my_micro_welder",
    name = content.plural_text("micro-arc welding pen", "micro-arc welding pens"),
    symbol = ";",
    color = "c_yellow",
    -- charged_qualities apply only while the tool holds sufficient battery charges
    charged_qualities = {
        { id = "WELD", level = 2, speed = 1.0 },
    },
}
welder:mass_grams(480):volume_ml(400) -- 480 g, 400 mL
welder:quality("SCREW", 1, 1.0) -- passive always-on quality (no power drain; speed defaults to 1.0)
welder:tool {
    ammo_types = { "battery" },
    max_charges = 200,
    initial_charges = 100, -- newly spawned pens start half-charged
    charges_per_use = 10, -- pre-activation gate requiring at least 10 charges
}
-- Pair :tool with a :magazine_pocket (or :magazine_well) so it can physically store battery charges
welder:magazine_pocket { ammo_capacities = { battery = 200 }, rigid = true }
content.add(welder)
```

- `:quality(id, level, speed?)`: Grants an always-on tool quality (`"CUT"`, `"BUTCHER"`, `"PRY"`, `"HAMMER"`). `speed` is a positive speed multiplier that **defaults to `1.0`**. Use `:adjust_quality(id, level_offset)` to shift an inherited quality level without changing its speed.
- `charged_qualities` (`ItemChargedQualityOptions[]`, optional): Tool qualities active only while the tool holds enough charges; pass `{}` to clear inherited charged qualities.
- `:tool(options?)`: Ensures the item has a tool slot (omitted fields inherit or keep native defaults):
    - `ammo_types` (`string[]`): Accepted ammunition or power IDs (such as `{ "battery" }`). Pair this with `:magazine_pocket` or `:magazine_well` so the item can physically hold those charges.
    - `max_charges` / `initial_charges` / `charges_per_use` (non-negative integers): Capacity cap, starting charge count on newly spawned items, and minimum charge threshold checked before activation.
    - `turns_per_charge` / `power_milliwatts` (non-negative integers): Active-drain rate in turns per charge, or power draw in milliwatts.
    - `charge_factor` (positive integer): Charge multiplier for crafting/component accounting; `crafting_subtype` (`string`) aliases another item ID for recipe tool checks.

---

## Weapons, Firearms, and Comestibles

### Melee and Thrown Weapons

Any item can define melee damage types, accuracy profiles, martial techniques, and thrown projectile ballistics:

```lua
local baton = content.Item {
    id = "my_shock_baton",
    name = content.plural_text("tactical baton", "tactical batons"),
    symbol = "/",
    color = "c_blue",
    -- Derive to-hit bonus from weapon geometry (mutually exclusive with integer melee_to_hit)
    melee_accuracy = { grip = "weapon", length = "short", surface = "line", balance = "good" },
    techniques = { "WBLOCK_1", "RAPID" },
    weapon_categories = { "BATONS" },
    throwing_recovery_chance = 90, -- 90% chance (0..100) to survive intact after being thrown
}
baton:mass_grams(620):volume_ml(380):material("steel", 1) -- 620 g, 380 mL
baton:melee_damage("bash", 22) -- 22 base bash melee damage
baton:throwing_damage {
    { type = "bash", amount = 14, armor_penetration = 2 },
}
content.add(baton)
```

Melee and throwing details:

- **Mutually exclusive accuracy fields**: Provide either an integer `melee_to_hit` modifier or a `melee_accuracy` profile table (`grip` defaults to `'weapon'`, `length` to `'hand'`, `surface` to `'any'`, `balance` to `'neutral'`). **Supplying both throws an error**.
- `:melee_damage(damage_type, amount)`: Sets melee damage for `"bash"`, `"cut"`, `"stab"`, or custom damage types. Reset inherited values with `:clear_melee_damage()`, or scale and offset them via `:adjust_melee_damage { factors = { bash = 1.2 }, bonuses = { bash = 4 } }`.
- `techniques` / `weapon_categories` / `minimum_skills`: Replace martial technique IDs, weapon category IDs for martial arts, and skill requirements (e.g., `{ melee = 2 }`).
- `:throwing_damage(entries)`: Replaces thrown damage entries (`type`, `amount` default `0`, `armor_penetration` default `0`, `armor_multiplier` default `1.0`, `damage_multiplier` default `1.0`). `throwing_recovery_chance` (`0..100`) sets post-throw survival odds.
- `:mounted_charge(options)`: Configures cavalry/mounted lances (`max_steps` required; `damage_type` defaults to `'stab'`, `multiplier_per_step` to `0.10` in `0..0.5`, and `max_multiplier` to `1.5` in `1..2`).

### Ammo, Magazines, and Guns

In `main.lua`, `:ammunition` creates or patches ammunition types on `ItemDefinition`. Full firearm action profiles (`gun`) and firearm attachments (`gunmod`)—including firing modes, mod slots, barrel length, and bolt/chamber mechanics—are authored via `ccb.content.define_item` in `*.data.lua` (and can still be inherited in `main.lua` via `copy_from`):

```lua
-- main.lua: custom 9mm ammunition
local ammo = content.Item {
    id = "my_9mm_clean",
    name = content.plural_text("9mm purifier round", "9mm purifier rounds"),
    symbol = "=",
    color = "c_cyan",
}
ammo:mass_grams(12):volume_ml(5):material("brass", 1):material("powder", 1) -- per-unit mass/volume
ammo:ammunition {
    type = "9mm",
    count = 50, -- 50 rounds per spawned box (defaults to 1; stack_size derives from count)
    damage = { { type = "bullet", amount = 26, armor_penetration = 6 } },
    dispersion = 95,
    loudness = 135,
}
content.add(ammo)
```

Define a magazine-fed pistol with chamber and bolt-hold-open behavior in `*.data.lua`:

```lua
-- data/guns.data.lua: static firearm and magazine well
local ccb = require("ccb")
ccb.content.define_item {
    id = "my_service_pistol",
    name = ccb.content.plural_text("service pistol", "service pistols"),
    description = ccb.content.text("A compact semi-automatic 9mm sidearm."),
    symbol = "(", color = "c_dark_gray",
    -- Static .data.lua definitions use unit strings (grams, milliliters, USD)
    mass = "780 g", volume = "520 ml", price = "650 USD",
    materials = { "steel", "plastic" },
    gun = {
        skill = "pistol", ammunition = { "9mm" },
        range = 2, dispersion = 420, durability = 8, reload_time = 100, -- 100 moves base reload
        bolt_hold_open = true, chamber_capacity = 1, -- 1-round chamber + slide lock on empty
        damage = { type = "bullet", amount = 2 },
        modes = { { id = "DEFAULT", label = "semi-auto", quantity = 1 } },
        mod_locations = { { id = "sights", count = 1 }, { id = "muzzle", count = 1 } },
    },
    -- Entry 1 of allowed_items ("glockmag") automatically becomes default_magazine
    pockets = { { kind = "MAGAZINE_WELL", allowed_items = { "glockmag" } } },
}
```

Ammunition and firearm reference points:

- `:ammunition(options)` (`ItemDefinition`): `type` names the ammo caliber ID (register new calibers with `define_ammunition_type`). For a new ammo slot, `count` (default rounds per box) **defaults to `1`** and `stack_size` derives from `count`; also accepts `damage`, `dispersion`, `loudness`, and `recovery_chance`.
- `:magazine_ammo(ammo_type, capacity)` and `:magazine_capacity(capacity)`: Configure legacy magazine subtype fields, paired with `:magazine_pocket` or `:ammo_pocket(ammo_type, capacity)` for actual round storage.
- `gun` in `define_item` (`StaticItemGun`): Supports `skill`, `ammunition`, `damage`, `range`, `dispersion`, `sight_dispersion`, `recoil`, `handling`, `durability`, `loudness`, `clip_size`, `reload_time`, `modes`, `mod_locations`, and realistic action flags (`open_bolt`, `open_bolt_auto`, `chamber_capacity`, `reload_fills_chamber`, `bolt_hold_open`, `clip_eject`).
- `gunmod` in `define_item` (`StaticOrderedGunmod`): Supports `location`, `targets` (such as `{ "pistol", "rifle" }`), `dispersion_modifier`, `sight_dispersion`, `loudness_modifier`, `damage_modifier`, `added_pockets`, and `magazine_adapters`.

### Food, Drink, and Medicine

Configure consumables with `:comestible` and `:vitamin`, and wire medical supplies into native first-aid targeting or drug tolerance via `:heal` and `:activate_effects`:

```lua
local ration = content.Item {
    id = "my_energy_gel",
    name = content.plural_text("electrolyte gel pack", "electrolyte gel packs"),
    symbol = "%",
    color = "c_light_green",
    default_container = "wrapper", -- newly spawned gel packs come sealed in a wrapper
}
ration:mass_grams(90):volume_ml(80) -- 90 g, 80 mL
ration:comestible {
    type = "FOOD",
    calories = 320, -- kcal per serving (required on FOOD and DRINK; defaults to 0 on MED)
    quench = 15,
    fun = 4,
    healthy = 1,
    spoils_in_turns = 864000, -- 864,000 turns (10 days; 0 means never spoils)
    charges = 2, -- 2 servings per pack (stack_size defaults to charges)
}
-- :vitamin must be chained after :comestible
ration:vitamin("calcium", 10):vitamin("iron", 8)
content.add(ration)
```

For bandages, trauma patches, or disinfectants, attach `:heal`:

```lua
local patch = content.Item { id = "my_trauma_patch", name = "hemostatic patch", symbol = "!" }
patch:mass_grams(30):volume_ml(40) -- 30 g, 40 mL
-- Install native body-part targeting and first-aid scaling (25% bonus per skill level by default)
patch:heal {
    move_cost = 150, -- 150 moves to apply (required)
    bandages_power = 4,
    disinfectant_power = 2,
    bleed = 15, -- reduces bleeding intensity by 15
}
content.add(patch)
```

Comestible and medical options with exact defaults:

- `:comestible(options)` (**cannot be combined with `:book` on the same item**):
    - `type` (`'FOOD'` | `'DRINK'` | `'MED'`, **required**): Consumable class.
    - `calories` (`integer`): Kilocalories per serving. **Required for `'FOOD'` and `'DRINK'`** (omitting fails validation unless inherited); **defaults to `0`** for `'MED'`.
    - `charges` (`integer`): Default servings. **Defaults to `1`** for `'FOOD'`/`'DRINK'` and **`0`** (native type default) for `'MED'`. `stack_size` **defaults to `charges`**.
    - `quench`, `fun`, `healthy`, and `spoils_in_turns` (`0` = never spoils): All **default to `0`**.
    - `freezing_point_celsius` (`number`): **Defaults to `0.0`**.
- `:vitamin(vitamin_id, amount)`: Sets vitamin units per serving; **must be called after `:comestible`**.
- `:heal(options)`: Installs native body-part selection and first-aid skill scaling. `move_cost` is **required**; `limb_power` defaults to `0`, `head_power` **defaults to 80% of `limb_power`**, `torso_power` **defaults to 150% of `limb_power`**, and per-skill-level `limb_scaling`, `bandages_scaling`, and `disinfectant_scaling` each **default to 25% of their base power**. Also accepts `bleed`, `bite`, `infect`, and `used_up_item`.
- `:activate_effects(options)`: Applies drugs through native tolerance and charge rules (`move_cost` **defaults to `100`**; `effects` takes `{ id, duration_turns = 0, intensity = 0, permanent = false }`, plus optional `damage_over_time`).
- `:on_consume(handler_id, label?)`: Runs a named Lua callback whenever a character eats or drinks the item.

---

## Item Pocket Types

Every container, rig, magazine, or digital device in CCB stores contents inside an ordered list of pockets. `ItemDefinition` provides four primary pocket builders plus `:ammo_pocket`, while specialized native pockets can also be declared in `define_item`.

### Storage and Sealed Bladders

`:container_pocket` appends a standard `CONTAINER` pocket for backpacks, holsters, liquid bladders, or airtight canisters:

```lua
local pack = content.Item { id = "my_hydration_pack", name = "hydration field pack", symbol = "[" }
pack:mass_grams(650):volume_ml(1200) -- 650 g empty mass, 1200 mL base volume
-- Pocket 1: 8000 mL (8 L), 15 kg (15,000,000 mg) soft main cargo compartment
pack:container_pocket {
    description = content.text("Main cargo compartment"),
    max_volume_ml = 8000,
    max_weight_milligrams = 15000000,
    volume_encumber_modifier = 0.8, -- filled volume adds only 80% normal encumbrance (default 1.0)
}
-- Pocket 2: 2000 mL (2 L) rigid liquid bladder (watertight + sealable at 25% spoilage rate)
pack:container_pocket {
    description = content.text("Integrated sealed bladder"),
    max_volume_ml = 2000,
    max_weight_milligrams = 2500000,
    watertight = true,
    rigid = true,
    sealed_spoil_multiplier = 0.25,
}
content.add(pack)
```

Complete options and exact defaults for `:container_pocket` and all sized pockets (`ItemSizedPocketOptions`):

| Field | Type & Requirement | Exact Default | Purpose |
| --- | --- | --- | --- |
| `max_volume_ml` | Non-negative integer (**required** on `:container_pocket`) | `0` on other pockets | Maximum pocket volume in milliliters |
| `max_weight_milligrams` | Non-negative integer (**required** on `:container_pocket`) | `0` on other pockets | Maximum carried mass in milligrams (`1000000` = 1 kg) |
| `max_item_length_mm` | Non-negative integer (optional) | `default_length * sqrt(2)` | Longest item accepted (mm), derived from volume if omitted |
| `min_item_length_mm` | Non-negative integer (optional) | `0` | Minimum item length (mm), useful for rifle slings |
| `max_item_volume_ml` | Non-negative integer (optional) | Unrestricted | Per-item maximum volume cap (mL) |
| `min_item_volume_ml` | Non-negative integer (optional) | `0` | Per-item minimum volume threshold (mL) |
| `magazine_well_ml` | Non-negative integer (optional) | `0` | Content volume (mL) that does not expand a soft pocket |
| `moves` | Non-negative integer (optional) | `100` | Base move cost to insert or retrieve an item |
| `rigid` | `boolean` (optional) | `false` | Fixed outer volume; contents do not enlarge the container |
| `watertight` / `airtight` | `boolean` (optional) | `false` | Permits holding liquids (`watertight`) or gases (`airtight`) |
| `open_container` | `boolean` (optional) | `false` | Contents spill out when nested inside another bag or tipped |
| `transparent` | `boolean` (optional) | `false` | Contents remain visible without opening |
| `fire_protection` | `boolean` (optional) | `false` | Shields ammo and fuel inside from cooking off in fire |
| `holster` | `boolean` (optional) | `false` | Restricts the pocket to holding **at most one item** |
| `forbidden` | `boolean` (optional) | `false` | Internal pocket inaccessible to normal player insertion |
| `sealed_spoil_multiplier` | Non-negative number (optional) | Unsealable | Makes the pocket **sealable** and scales spoilage while sealed |
| `spoil_multiplier` | Non-negative number (optional) | `1.0` | Unsealed spoilage rate multiplier |
| `weight_multiplier` | Non-negative number (optional) | `1.0` | Multiplier applied to the mass of stored contents |
| `volume_multiplier` | Non-negative number (optional) | `1.0` | Multiplier applied to the expansion volume of stored contents |
| `volume_encumber_modifier` | Non-negative number (optional) | `1.0` | Encumbrance scaling from filled volume (`0` adds no extra encumbrance) |
| `insulation` | Non-negative number (optional) | `1.0` | Thermal insulation factor for temperature-sensitive contents |
| `allowed_items` | `string[]` (optional) | Unrestricted | Whitelist of item IDs (`>= 1` entries; entry 1 sets `default_magazine`) |
| `allowed_flags` / `allowed_materials` | `string[]` (optional) | Unrestricted | Restricts contents to items with matching flags or base materials |
| `description` | `string \| LocalizedText` | `""` | Pocket label displayed in the item info panel |

### Magazines and Magazine Wells

CCB separates **direct round/charge storage** (`:magazine_pocket` and `:ammo_pocket`) from **detachable magazine wells** (`:magazine_well`—note the method name has no `_pocket` suffix):

```lua
-- 1) Detachable magazine holding 30 rounds of 9mm directly via :magazine_pocket
local mag = content.Item { id = "my_smg_mag", name = "9mm polymer magazine", symbol = "#" }
mag:mass_grams(110):volume_ml(180):material("plastic", 1)
mag:magazine_pocket {
    description = content.text("Ammunition feed"),
    ammo_capacities = { ["9mm"] = 30 }, -- capacities must be strictly positive integers
    rigid = true,
}
content.add(mag)

-- 2) Magazine slot: note the method is :magazine_well (no _pocket suffix); item 1 becomes default_magazine
local adapter = content.Item { id = "my_mag_adapter", name = "spare mag carrier", symbol = "(" }
adapter:mass_grams(220):volume_ml(160)
adapter:magazine_well {
    allowed_items = { "my_smg_mag", "glockbigmag" },
    rigid = true,
    moves = 80, -- 80 moves to draw/insert (defaults to 100)
}
content.add(adapter)
```

- `:magazine_pocket(options)`: Creates a `MAGAZINE` pocket. `ammo_capacities` (`table<string, integer>`, **required**) must contain at least one ammo type mapped to a strictly positive integer capacity (`<= 0` or `{}` throws). Does not use `max_volume_ml` or `max_weight_milligrams`.
- `:ammo_pocket(ammo_type, capacity)`: Convenience accumulator that merges one or more ammo types into a single appended rigid `MAGAZINE` pocket without altering the item's native magazine subtype.
- `:magazine_well(options)`: Creates a `MAGAZINE_WELL` pocket accepting detachable magazines or battery packs. Supports all `ItemSizedPocketOptions` fields plus `flags` as a shorthand alias for `allowed_flags`. When `allowed_items` is given, its first element automatically becomes `default_magazine`; otherwise you can set `default_magazine` explicitly (cannot be empty).

### Digital, Cable, and Corpse Pockets

Electronic devices use `:file_storage_pocket` to store e-books, photos, and digital recipes, while power/data cable compartments (`CABLE`) and embedded corpse bionics (`CORPSE`) are declared via `pockets = { { kind = "..." } }` in `define_item` alongside `:link_cable` and `source_monster`:

```lua
-- main.lua: electronic file storage pocket (memory_kb in KB; file items consume electronic_size_kb)
local tablet = content.Item {
    id = "my_field_tablet", name = "rugged field tablet", symbol = ",", electronic_size_kb = 0,
}
tablet:mass_grams(360):volume_ml(240)
tablet:file_storage_pocket {
    description = content.text("Onboard flash storage"),
    memory_kb = 65536, -- 64 MB flash storage (65,536 KB, required)
    max_volume_ml = 10, -- small physical bounds (10 mL / 10 g) for virtual software entries
    max_weight_milligrams = 10000,
    rigid = true,
}
content.add(tablet)
```

Declare specialized static pockets such as `CABLE` or `CORPSE` in `*.data.lua`:

```lua
-- data/cables.data.lua: static CABLE pocket (note static tables use capacity / mass_limit strings)
local ccb = require("ccb")
ccb.content.define_item {
    id = "my_jumper_unit",
    name = ccb.content.text("portable jumper reel"),
    symbol = "&", color = "c_yellow",
    mass = "500 g", volume = "400 ml",
    -- rigid = true prevents stored cable length from expanding the reel casing
    pockets = { { kind = "CABLE", capacity = "250 ml", mass_limit = "1 kg", rigid = true } },
}
```

- `:file_storage_pocket(options)`: Appends an `E_FILE_STORAGE` pocket. `memory_kb` (non-negative integer, **required**) sets memory capacity in kilobytes; set `electronic_size_kb` on software/file items to specify how much memory they occupy.
- `:link_cable(options)` (`ItemDefinition`): Installs the native power/tow cable connection menu. `cable_length` **defaults to `-1`** (uses the tool's `max_charges` as maximum tile reach), `charge_milliwatts` sets power transfer rate, `efficiency` **defaults to `0.85`**, `move_cost` **defaults to `5`**, and `targets` **defaults to `{ "no_link", "vehicle_port" }`** (other valid endpoints: `'ups'`, `'solarpack'`, `'vehicle_battery'`, `'bio_cable'`, `'vehicle_tow'`, `'automatic'`).
- Static `pockets` `kind` values in `define_item`: Supports `"CONTAINER"`, `"MAGAZINE"`, `"MAGAZINE_WELL"`, `"E_FILE_STORAGE"`, `"CABLE"` (manages cable reels and active link endpoints), `"CORPSE"` (holds CBMs embedded inside corpses; pair corpse items with `source_monster = "mon_..."`), `"MOD"` (gunmod/toolmod slot), and `"MIGRATION"` (oversized save-migration spillover pocket). Note that static pocket tables use unit-string keys `capacity`, `mass_limit`, `memory_capacity`, and `sealed_data = { spoil_multiplier = 0.25 }`.

---

## Wearable Armor and Activation

### Armor and Body Portions

Configure overall garment warmth and wear limits with `:armor`, then call `:armor_portion` once per body zone to set coverage, encumbrance, materials, and thickness:

```lua
local jacket = content.Item {
    id = "my_hazmat_jacket",
    name = content.plural_text("light hazmat jacket", "light hazmat jackets"),
    symbol = "[", color = "c_green", category = "armor",
}
jacket:mass_grams(1450):volume_ml(3200) -- 1450 g, 3200 mL
jacket:material("kevlar", 2):material("neoprene", 2)
-- VARSIZE supports tailoring fit; OUTER places the garment on the outer armor layer
jacket:flag("VARSIZE"):flag("WATERPROOF"):flag("OUTER")
jacket:armor { warmth = 15, max_worn = 1 } -- warmth defaults to 0; at most 1 worn at once
-- Torso portion: 95% coverage, 2.2 mm composite thickness, 6 environmental hazard protection
jacket:armor_portion {
    covers = { "torso" }, encumbrance = 10, coverage = 95,
    materials = { "kevlar", "neoprene" },
    material_thickness = 2.2, environmental_protection = 6,
}
-- Arm portion: 1.5 mm neoprene sleeves
jacket:armor_portion {
    covers = { "arm_l", "arm_r" }, encumbrance = 8, coverage = 90,
    materials = { "neoprene" },
    material_thickness = 1.5, environmental_protection = 6,
}
content.add(jacket)
```

Armor builder rules and exact defaults:

- `:armor(options?)`: `options` is optional (`jacket:armor()` creates a wearable item covering no body parts, such as jewelry or badges). On new armor, `warmth` **defaults to `0`** and `max_worn` uses the engine default; on inherited armor, omitted fields preserve parent values.
- `:armor_portion(options)`: Automatically activates the item's armor slot (`has_armor = true`). During finalization, CCB combines layer flags (`PERSONAL`, `SKINTIGHT`, `NORMAL`, `WAIST`, `OUTER`, `BELTED`), sub-body-parts, and material resistances:
    - `covers` (`string[]`, **required**): Covered body-part IDs (`{"torso"}`, `{"leg_l", "leg_r"}`, `{"head"}`). An empty table `{}` is valid (covers nothing), whereas omitting `covers` raises an error.
    - `sub_parts` (`string[]`, optional): Explicit sub-body-part IDs; when omitted, CCB automatically expands all sub-parts under `covers`.
    - `encumbrance`, `coverage` (melee and ranged coverage percentage `0..100`), and `environmental_protection`: All integers, **all defaulting to `0`**.
    - `material_thickness` (`number`, optional): Average thickness in millimeters; **defaults to `0.0`**.
    - `materials` (`string[]`, optional): Material IDs contributing full protection on this portion.

### Use Callbacks and Actions

To run custom Lua code when a character activates an item, register a named handler via `ccb.runtime.handler` and bind it with `:on_use`:

```lua
-- Register use callback (version 1); return integer charges to deduct (0 consumes nothing)
ccb.runtime.handler("my_fold_baton", function(ctx)
    if not ctx:require_wielded() then return 0 end -- shows native prompt and aborts if not wielded
    ctx:message("You snap the tactical baton shut.", "info")
    -- Transform in place without active drain (active = false); invalidates ctx.item immediately
    ctx:transform(ccb.services.types.id("item", "my_shock_baton_folded"), false)
    return 0
end, 1)

local active_baton = content.Item { id = "my_shock_baton_open", copy_from = "my_shock_baton" }
active_baton:clear_use_actions() -- wipe inherited actions before binding the collapse handler
active_baton:on_use("my_fold_baton", content.text("Collapse baton"), content.text("Fold for storage"))
content.add(active_baton)
```

`:on_use` signature and `ItemUseContext` (`ctx`) contract:

- `:on_use(handler_id, label?, description?, options?)`:
    - `handler_id` (`string`, **required**): Non-empty callback ID registered in the same Mod via `ccb.runtime.handler`.
    - `label` (`string | LocalizedText`, optional): Action menu button text; **defaults to `handler_id`** when omitted. Wrap in `content.text(...)` for dynamic localization.
    - `description` (`string | LocalizedText`, optional): Action description shown on the item info screen.
    - `options` (`ItemUseActionOptions`, optional): `id` sets an explicit action ID (max 128 chars: lowercase letters, digits, `_`, `:`); `ammo_scale` (non-negative integer) scales the pre-activation charge requirement check.
- **`ItemUseContext` (`ctx`) members**:
    - Properties: `ctx.character` (`GameHandle` of the actual user—player or NPC—or `nil` when invoked without a Character; **never silently substituted with the avatar**), `ctx.item` (`GameHandle` for the exact item instance), `ctx.item_id` (`string`), `ctx.player_name` (`string | nil`), `ctx.position` (reality-bubble `TripointCoord`), `ctx.item_position` (absolute map-square `TripointCoord`), `ctx.charges` (`integer`), and `ctx.damage_level` (`integer`).
    - Methods: `ctx:message(text, severity?)` (sends a log message if used by the player; safe no-op when `character` is `nil`; defaults to `'neutral'`), `ctx:require_wielded()` (returns `false` and shows the native prompt if not wielded), `ctx:expand_text(text)`, and `ctx:transform(target_game_id, active?)` (converts the item into `GameId<item>` in place, invalidating `ctx.item`; `active` defaults to `false`).
    - **Lifetime and return value**: `ctx` is borrowed for the duration of the callback—**never cache it in a Lua table**. Return a non-negative integer indicating how many charges to deduct (`0` consumes nothing).
- **Zero-script native action builders**: When no custom Lua callback is needed, `ItemDefinition` also provides `:transform_on_use(opts)`, `:deploy_furniture(furn_id)`, `:deploy_appliance(item_id)`, `:deploy_monster(opts)`, `:place_trap(opts)`, `:firestarter(opts)`, `:capture_creature(max_size)`, `:reveal_map(opts)`, `:cast_spell(opts)`, `:teach_spells(spells)`, and `:book(opts)` / `:martial_arts_manual()`. Call `:clear_use_actions()` first when replacing actions inherited via `copy_from`.

---

## Crafting, Disassembly, and Construction

### Reusable Material Requirements

Factor common material, tool, and tool-quality alternatives into a `ccb.content.Requirement` so multiple crafting recipes and constructions can share one definition:

```lua
-- Reusable requirement package shared across recipes and constructions (singular text() only)
local req_wiring = content.Requirement {
    id = "my_req_wiring",
    name = content.text("basic wiring kit"),
}
-- Either 4 wires OR 6 cables satisfies this component group
req_wiring:component_any {
    { id = "wire", count = 4 },
    { id = "cable", count = 6 },
}
-- Drain 10 charges from either tool (charges and count are mutually exclusive per entry)
req_wiring:tool_any {
    { id = "soldering_iron", charges = 10 },
    { id = "integrated_welder", charges = 10 },
}
req_wiring:quality("SCREW", 1, 1) -- plus 1 tool providing level 1 SCREW quality
content.add(req_wiring)
```

`RequirementDefinition` methods and rules:

- `content.Requirement { id?, name? }`: Supply a unique `id` when registering globally (`name` rejects `plural_text`); omit `id` only when passing an inline builder directly to `Construction.requirements`.
- `:component(item_id, count, is_req?)` and `:component_any(choices)`: `:component_any` takes a non-empty dense array where having **any one** option satisfies the group (`count` **defaults to `1`**; setting `requirement = true` expands `id` as another nested `Requirement`). Note that `Requirement` entries have **no** `recoverable` field and no 128-entry limit.
- `:tool(item_id, count, is_req?)`, `:tool_charges(item_id, charges, is_req?)`, and `:tool_any(choices)`: `:tool` requires non-consumed tool instances while `:tool_charges` consumes charges. Inside a single `:tool_any` entry, **`count` (defaults to `1`) and `charges` are mutually exclusive—specifying both raises an error**.
- `:quality(quality_id, level, count)` and `:quality_any(choices)`: Require `count` tools providing at least `level` quality (`level` and `count` both **default to `1`** inside `:quality_any`).
- **Extending existing requirements**: Call `content.merge_requirement(patch_def, alternatives_def?)` to replace specific groups or append new alternatives (using a second unnamed `Requirement` builder) onto a requirement from base data or an earlier Mod.

### Crafting Recipes and Books

CCB has **no** `define_recipe` function; author all crafting recipes in `main.lua` with `ccb.content.Recipe { ... }` and register them via `ccb.content.add(...)`:

```lua
local craft_jacket = content.Recipe {
    id = "my_hazmat_jacket", result = "my_hazmat_jacket",
    category = "CC_ARMOR", subcategory = "CSC_ARMOR_TORSO",
    skill = "tailor", difficulty = 5,
    duration_moves = 18000, -- 18,000 moves (3 minutes at base speed 100)
    -- autolearn defaults to true! Set false explicitly for book- or disassembly-learned recipes
    autolearn = false, reversible = true, disassembly_moves = 6000,
}
craft_jacket:requires_skill("fabrication", 3) -- secondary skill gate: fabrication 3
craft_jacket:requirement("my_req_wiring", 1) -- include 1x shared wiring requirement
craft_jacket:quality("SEW", 2, 1)
craft_jacket:component_any { { id = "kevlar_plate", count = 2 } }
craft_jacket:component_any {
    { id = "neoprene", count = 4 },
    -- recoverable = false destroys plastic_sheet on disassembly (defaults to true)
    { id = "plastic_sheet", count = 6, recoverable = false },
}
content.add(craft_jacket)
```

Chain proficiencies, recipe books, disassembly learning, byproducts, batch savings, and completion callbacks cleanly:

```lua
-- Clone the recipe staged earlier in this Mod's transaction, attach rules, and commit via edit()
local edit_jacket = content.edit_recipe("my_hazmat_jacket")
edit_jacket:proficiency("prof_polymer_working", {
    required = false, -- false allows crafting without it at 1.5x time and 0.5 skill penalty
    time_multiplier = 1.5,
    skill_penalty = 0.5,
})
edit_jacket:book("textbook_tailor", 4, { hidden = false }) -- unlocked from book at tailor 4
edit_jacket:learn_by_disassembly("tailor", 4)
edit_jacket:byproduct("rag", 2) -- yields 2 extra rags per craft
edit_jacket:batch_discount(30, 5) -- up to 30% time savings at batch size 5
edit_jacket:on_complete("my_on_jacket_crafted")
content.edit(edit_jacket)
```

`Recipe` defaults, options, and common pitfalls:

- **Critical pitfall — `autolearn` defaults to `true`!** Unless you explicitly write `autolearn = false`, characters automatically learn the recipe as soon as their primary skill reaches `difficulty`. Always set `autolearn = false` for book-only, disassembly-learned, or quest-unlocked recipes (or set `never_learn = true` to prevent memorization altogether).
- **Constructor defaults**:
    - `category` / `subcategory`: Default to **`"CC_OTHER"` and `"CSC_OTHER_OTHER"`** on crafting recipes; default to `""` when `uncraft = true`.
    - `difficulty` **defaults to `0`**, `duration_moves` **defaults to `100`**, `result_multiplier` **defaults to `1`**, and `activity_level` **defaults to `1.0`**.
    - `reversible` **defaults to `false`**, but setting `disassembly_moves > 0` **automatically enables `reversible = true`**, allowing disassembly to recover all components where `recoverable ~= false`.
    - Packaging and resources: `container` wraps the output in a container item (automatically setting `contained = true`), with `sealed` **defaulting to `true`**; `character_resources = { mana = 0, stamina = 0 }` charges character pools during crafting.
    - Scripted-only recipes: Omit `result` and supply `name`, `:on_complete("handler_id")`, and `scripted_output = true` when a Lua handler spawns custom results directly.
- **Builder methods**:
    - `:component(id, count, is_req?, recoverable?)` / `:component_any(choices)`: Unlike `Requirement`, `Recipe:component_any` and `:tool_any` enforce a **1–128 entry** array cap, and component entries support `recoverable` (`boolean`, **defaults to `true`**; `false` destroys that material on disassembly).
    - `:requires_skill(skill_id, level)` and `:requires_stat(stat_name, min)`: Add secondary skill thresholds or stat minimums (`"strength"`, `"dexterity"`, `"intelligence"`, `"perception"`; `0` clears a stat requirement).
    - `:proficiency(prof_id, options?)`: Attaches a crafting proficiency (`required` **defaults to `false`**, `time_multiplier` **defaults to `0.0`**, `learning_time_multiplier` **defaults to `1.0`**, plus optional `skill_penalty` and `max_experience_turns`).
    - `:book(book_item_id, skill_level?, options?)`: Lists the recipe inside a book item (equivalent to JSON `book_learn`). Omitting `skill_level` derives the unlock level from the book and recipe difficulty; `options` accepts `{ name = ..., hidden = false }`.
    - `:learn_automatically(skill_id, level)` and `:learn_by_disassembly(skill_id, level)`: Add multi-skill autolearn thresholds (implicitly setting `autolearn = true`) or disassembly-discovery thresholds.
    - `:byproduct(item_id, count)`, `:byproducts_from_group(group_id)`, and `:result_charges(charges)`: Add fixed or randomized byproducts or override output charges.
    - `:batch_discount(max_percent, at_batch)`, `:batch_setup(setup_moves, max_batch?)`, and `:step(step_opts)`: Configure batch time curves, shared setup overhead, or multi-stage crafting (including `attention = "unattended"` fermentation or baking steps).
    - `content.retire_recipe(id, result)`: Retires an obsolete recipe in Mod load order without breaking existing saves.

### Standalone Disassembly Recipes

For scavenged-only items that cannot be crafted—or items whose salvage differs from crafting inputs—register a separate recipe with `uncraft = true`:

```lua
-- uncraft = true writes only to the disassembly dictionary (keyed by result; no category needed)
local uncraft_baton = content.Recipe {
    id = "my_shock_baton_uncraft",
    result = "my_shock_baton",
    uncraft = true,
    skill = "fabrication",
    difficulty = 2,
    duration_moves = 900, -- 900 moves (9 seconds at speed 100)
}
uncraft_baton:quality("SCREW", 1, 1)
uncraft_baton:component("steel_chunk", 1) -- salvages 1 steel chunk and 2 scrap metal
uncraft_baton:component("scrap", 2)
-- upsert_uncraft safely adds or replaces any earlier disassembly rule for this result item
content.upsert_uncraft(uncraft_baton)
```

- `uncraft = true`: Targets the native uncraft dictionary (keyed by `result`) rather than the crafting menu, so `category` and `subcategory` can be omitted.
- `content.add` vs `content.upsert_uncraft`: Use `content.add` when no prior disassembly exists for `result`; use `content.upsert_uncraft` to safely replace an existing disassembly definition from base data or an earlier Mod.

### Construction Groups and Blueprints

Terrain and furniture building entries (`*` construction menu) pair a player-facing `ConstructionGroup` label with one or more `Construction` stage definitions:

```lua
-- Register or share the '*' construction menu group label (singular text() only)
local group = content.ConstructionGroup {
    id = "my_build_purifier_pad",
    name = content.text("Pour Cleanwater Beacon Concrete Pad"),
}
content.upsert_construction_group(group)

local build = content.Construction {
    id = "my_constr_purifier_pad",
    group = "my_build_purifier_pad",
    category = "CONSTRUCT",
    post_terrain = "t_concrete", -- places t_concrete on completion (f_* IDs place furniture)
    byproducts = "trash_forest", -- spawns items from this ItemGroup when finished
    duration_moves = 12000, -- 12,000 moves (2 minutes at base speed 100)
    activity_level = 1.5, -- exertion multiplier (defaults to 1.0)
}
build:requires_skill("fabrication", 2)
build:pre_terrain("t_dirt") -- tile must start as dirt
build:precheck("check_empty") -- tile must be clear of creatures and blocking items
build:using_requirement("my_req_wiring", 1)
content.add(build)
```

Construction options and static comparison:

- `ConstructionGroup` + `content.upsert_construction_group(group)`: `name` **defaults to `id`** (rejects `plural_text`). Prefer `upsert_construction_group` so multiple stages or optional Mods can contribute blueprints under the same menu group without duplicate-ID errors.
- `Construction { ... }` fields:
    - `id` and `group` are **required**; `category` selects the construction tab (`"CONSTRUCT"`, `"FURN"`, `"REPAIR"`, `"UTILITY"`).
    - `post_terrain` (`string`, optional): Resulting terrain (`t_*`) or furniture (`f_*`) ID placed on completion.
    - `duration_moves` **defaults to `0`**, `activity_level` **defaults to `1.0`**, `byproducts` names an `ItemGroup` spawned on completion, `pre_note` displays an extra requirement note, and `requirements` accepts an unnamed inline `content.Requirement {}` builder.
- Chained prerequisites: `:requires_skill(skill_id, level)`, `:using_requirement(req_id, multiplier)`, `:pre_terrain(ter_or_furn_id)`, `:pre_flag(flag_id, force_terrain?)`, `:post_flag(flag_id)`, and `:precheck(name)` (built-in checks such as `"check_empty"`, `"check_support"`, or `"check_deconstruct"`).
- **Static alternative in `*.data.lua`**: Pure data tables can call `ccb.content.define_construction { id = ..., group = ..., duration = "30 m", skill = "fabrication", difficulty = 2, pre_terrain = { "t_dirt", "t_grass" }, post_terrain = "t_concrete", pre_checks = { "check_empty" }, components = { { { id = "concrete", count = 5 } } } }` during ordered static data loading.

> **Where to look next:** Browse every builder signature in the [Content API Dictionary](../reference/content.md) and runtime inventory helpers in [Items, Inventory & Trade Services](../reference/services-items.md). To wire active tools, cooldowns, status effects, mutations, CBMs, spells, and save-persistent timers onto your items, continue to [Active Items, Effects, Abilities, and Tasks](active-items-buffs-and-tasks.md).
