---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.content-data-lua
title: Items, Tools & Static Data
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
- data/mods/Lua_First_Example/content/cleanwater_charm.lua
- data/mods/Lua_First_Example/content/items_and_tools.lua
- data/mods/Xedra_Evolved/mod.lua
- data/mods/Xedra_Evolved/items/resources.data.lua
source_symbols:
- CcbPlatformContent.define_item
- CcbPlatformContent.define_monster
- CcbPlatformContent.define_mutation
- CcbPlatformContent.define_spell
- CcbPlatformContent.define_terrain
- CcbPlatformContent.define_furniture
- CcbPlatformContent.define_vehicle
- CcbPlatformContent.text
- CcbPlatformContent.plural_text
- ordered_data_files
source_queries: []
source_fingerprint: 79b18957e0f9cce869ec19229e16a4a052fe958e98c96dcdf1dd693bc6927d9f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f4b41b960bf25f45e0923317b654681fdb94dc39ca1f016496b0e4cab5537c91
prerequisites:
- mods.quickstart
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
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/content-data-lua/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/content-data-lua/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/content-data-lua/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/content-data-lua/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/cleanwater_charm.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/cleanwater_charm.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
- path: data/mods/Xedra_Evolved/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Xedra_Evolved/mod.lua
- path: data/mods/Xedra_Evolved/items/resources.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Xedra_Evolved/items/resources.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.content-data-lua%29%3A+&body=Document+ID%3A+mods.content-data-lua%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Items, Tools & Static Data

In the Quickstart, you drafted a custom charm in `main.lua` with `ccb.content.Item`. Once your Mod grows to dozens of crafting materials, battery-powered tools, custom inventory categories — and eventually firearms, layered armor, crafting recipes, and monsters — declarative `*.data.lua` files make bulk authoring fast and maintainable.

This chapter teaches how CCB discovers and caches ordered `.data.lua` files, how localized text and typed unit conversions (`ccb.services.units`) work, how to define everyday materials and powered tools, how to register custom item categories and adjust runtime spawn rates (`ccb.services.item_categories`), and where each specialized content domain branches into its own dedicated chapter. Keep **[Content Builders](../api/lua/v1/reference/content.md)**, **[Items, Inventory & Trade](../api/lua/v1/reference/services-items.md)**, and the **[Quick Cheatsheet](../api/lua/v1/cheatsheet.md)** open alongside this guide whenever you need an exact signature.

## Ordered Data Loading

Well-structured CCB Mods split definitions across two coordinated phases:

1. **Ordered static data (`*.data.lua`)**: scanned and executed automatically in sorted relative-path order during CCB's native data pass at your Mod's exact load position. Every `ccb.content.define_*` call compiles straight into a fast binary catalog record, supporting cross-file `copy_from` inheritance, deferred ID resolution, and bytecode caching.
2. **Entry script (`main.lua` and `.lua` modules it `require`s)**: executed after ordered static data finishes loading. Use it to register `ccb.runtime.handler` callbacks, stage `ccb.content.ItemCategory` and `ccb.content.Recipe` drafts, and build items that attach custom Lua `:on_use` callbacks.

Enable `.data.lua` discovery by setting `ordered_data_files = true` in `mod.lua`:

```lua
local ccb = require("ccb")

-- Return Mod metadata and enable automatic *.data.lua scanning under data/
return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("Wasteland Supply Expansion"),
    version = "0.1.0",
    dependencies = { "ccb" },
    -- Auto-execute every *.data.lua file in deterministic UTF-8 relative-path order
    ordered_data_files = true,
    -- Restrict static data discovery to data/, keeping runtime/ scripts separate
    data_path = "data",
}
```

How those two metadata options control discovery:

- `ordered_data_files` (`boolean`, default `false`): when `true`, CCB recursively discovers every `*.data.lua` file and executes them in UTF-8 byte order (so `01_templates.data.lua` always runs before `02_tools.data.lua`). Regular `.lua` files are **never** auto-executed as ordered data, so helper modules under `runtime/` or `content/` stay safely under `main.lua`'s control.
- `data_path` (`string`, optional): restricts `.data.lua` scanning to a subfolder relative to your Mod root (such as `"data"`). Notice that `entry` (default `"main.lua"`) and `require(...)` still resolve from the Mod root.
- **Keep `.data.lua` pure for binary caching**: start each `.data.lua` file with `local ccb = require("ccb")` and declare `ccb.content.define_*` tables directly. Avoid `require`-ing external helper scripts inside `.data.lua` so CCB can reuse its compiled static record cache on subsequent launches (see [Mod Layout & Load Rules](layout-and-loading.md)).

## Localizable Content Text

Wrap player-facing names and descriptions in `ccb.content` text constructors so translators can localize your Mod without editing Lua source:

```lua
local ccb = require("ccb")

-- Singular text: text(source, context?), used for descriptions and uncounted headers
local title = ccb.content.text("ceramic filter")
local season = ccb.content.text("spring", "season")

-- Counted singular + plural names: plural_text(singular, plural, context?) for stacked items
local core_name = ccb.content.plural_text("filter core", "filter cores")
local cell_name = ccb.content.plural_text("charge", "charges", "battery")

-- Internal strings excluded from .po translation extraction
local dev_note = ccb.content.text_without_extraction("Debug prototype item.")
```

Four localization rules to remember (full `.po` extraction and translation workflows are covered in [Editing Vanilla & Localization](editing-vanilla-and-i18n.md)):

- **Plain quoted strings are valid**: writing `"filter core"` works, but stays literal and is skipped by translation extractors.
- **Use `plural_text` on counted item names**: when 4 filter cores stack in an inventory, CCB switches automatically from `"1 filter core"` to `"4 filter cores"`. Pass an optional trailing context string (like `"battery"`) whenever one English word has multiple meanings.
- **Never pass `plural_text` to descriptions or uncounted names**: all `description` fields — plus item category headers, vehicles, vehicle parts, NPC classes, and overmap terrains — accept **singular text only**. Passing `plural_text` fails closed immediately at load time.
- **Runtime sentence formatting**: inside live gameplay callbacks, format localized strings dynamically via `ccb.services.translate(text, context?)` and `ccb.services.translate_plural(singular, plural, count, context?)`.

## Unit Values and Conversions

Inside `.data.lua`, `define_item` accepts shorthand unit strings (`"120 g"`, `"1.5 L"`, `"18 cm"`, `"15 USD"`). Whenever you compute measurements programmatically in Lua — feeding integer grams (`mass_grams`), milliliters (`volume_ml`), or cents (`price_cents`) into `ccb.content.Item`, converting fuel or bionic energy to kilojoules (`energy_kj`), or passing temperatures to weather services — `ccb.services.units` prevents off-by-1000 scaling bugs.

`ccb.services.units` is available during both load-time registration and live callbacks, producing dimension-checked `UnitValue` objects:

```lua
local ccb = require("ccb")

-- Build typed mass values (stored canonically in integer milligrams) and add them with +
local body_mass = ccb.services.units.new("mass", 1.2, "kilogram")
local cap_mass = ccb.services.units.new("mass", 50, "gram")
-- Convert the combined mass to integer grams (1250 g) for Item:mass_grams(...)
local mass_grams = math.floor((body_mass + cap_mass):value("gram"))

-- Double a 1.5-liter volume with :scale(2) and convert to integer milliliters (3000 ml)
local volume_ml = math.floor(
    ccb.services.units.new("volume", 1.5, "liter"):scale(2):value("milliliter")
)

-- Convert 450,000 joules to kilojoules (450 kJ) for fuel or bionic power calculations
local energy_kj = ccb.services.units.new("energy", 450000, "joule"):value("kilojoule")

-- Feed converted integer grams, milliliters, and cents (1200 cents = $12.00) into an Item draft
local canister = ccb.content.Item {
    id = "sample_measured_canister",
    name = ccb.content.text("calibrated pressure canister"),
    description = ccb.content.text("Rated for " .. energy_kj .. " kJ thermal cells."),
}
canister:mass_grams(mass_grams)
canister:volume_ml(volume_ml)
canister:price_cents(math.floor(ccb.services.units.new("money", 12, "dollar"):value("cent")))
ccb.content.add(canister)
```

Complete `ccb.services.units` and `UnitValue` capabilities and boundaries:

- **Constructors and discovery**:
    - `ccb.services.units.new(kind, value, unit)`: creates a `UnitValue` for a unit family `kind`, numeric `value`, and full singular unit name `unit` (e.g. `"gram"`, `"milliliter"`, `"kilojoule"` — note full words rather than `.data.lua` abbreviations like `"g"` or `"ml"`).
    - `ccb.services.units.kinds()`: returns all 11 supported unit family names.
    - `ccb.services.units.units(kind)`: returns all valid unit names for `kind` (for `"mass"`, returns `{ "gram", "kilogram", "milligram" }`).
- **`UnitValue` properties and arithmetic**:
    - `u.kind` and `u.canonical_unit`: read-only strings naming the family and canonical storage unit (`"milligram"`, `"milliliter"`, `"millijoule"`).
    - `u:value(unit)`: converts the quantity into any unit within the same family (`:value("gram")`, `:value("milliliter")`, `:value("kilojoule")`, `:value("celsius")`).
    - `u:add(other)` / `u + other`, `u:subtract(other)` / `u - other`, `u:scale(factor)`, `u:compare(other)` (`-1`, `0`, or `1`), and `==` / `<` / `<=`. Mixing incompatible families (such as adding `"volume"` to `"mass"`) throws an immediate error.
    - `u:is_integral()`: integral families require exact integer representability in their canonical unit (for instance, `0.5` `"milligram"` fails closed instead of silently rounding).

| Family `kind` | Canonical unit | Supported unit names in `new` and `:value` |
| --- | --- | --- |
| `"mass"` | `"milligram"` (integer) | `"milligram"`, `"gram"`, `"kilogram"` |
| `"volume"` | `"milliliter"` (integer) | `"milliliter"`, `"liter"` |
| `"length"` | `"millimeter"` (integer) | `"millimeter"`, `"centimeter"`, `"meter"` |
| `"energy"` | `"millijoule"` (integer) | `"millijoule"`, `"joule"`, `"kilojoule"` |
| `"power"` | `"milliwatt"` (integer) | `"milliwatt"`, `"watt"`, `"kilowatt"` |
| `"money"` | `"cent"` (integer) | `"cent"`, `"dollar"` |
| `"memory"` | `"kilobyte"` (integer) | `"kilobyte"`, `"megabyte"` |
| `"temperature"` | `"kelvin"` (float) | `"celsius"`, `"fahrenheit"`, `"kelvin"` |
| `"angle"` | `"radian"` (float) | `"degree"`, `"radian"` |
| `"sound"` / `"specific_energy"` | `"decibel"` / `"joule_per_gram"` (float) | `"decibel"` / `"joule_per_gram"` |

## Everyday Items and Tools

Inside `.data.lua`, spare parts, crafting resources, and battery-powered tools all use `ccb.content.define_item { ... }`.

### General Items and Materials

Start with a stackable crafting component:

```lua
local ccb = require("ccb")

-- Register a stackable ceramic purifier core in *.data.lua
ccb.content.define_item {
    id = "sample_filter_core",
    category = "spare_parts",
    name = ccb.content.plural_text("filter core", "filter cores"),
    -- description accepts singular text only; plural_text is rejected at load time
    description = ccb.content.text("A replaceable porous ceramic core for water purifiers."),
    -- .data.lua accepts shorthand unit strings: 120 grams, 150 milliliters, 12 centimeters
    mass = "120 g",
    volume = "150 ml",
    length = "12 cm",
    -- Pre-Cataclysm price ($15) and post-Cataclysm barter value ($3)
    price = "15 USD",
    survival_price = "3 USD",
    -- Up to 4 cores share the declared 150 ml stack volume
    stack_size = 4,
    materials = { "ceramic", { id = "plastic", portions = 1 } },
    symbol = "o",
    color = "light_cyan",
    flags = { "TRADER_AVOID" },
}
```

Core base fields shared by all `define_item` declarations:

| Field | Type | Default, units, and behavior |
| --- | --- | --- |
| `id` | `string` | **Required**. Globally unique item ID (or template ID when `abstract = true`) |
| `abstract` | `boolean` | When `true`, registers an inheritance-only template that never spawns in the world |
| `copy_from` | `string` | Inherits all fields from an existing item or abstract template |
| `name` | `string \| LocalizedText` | Display name; inherits from `copy_from` or falls back to `id` |
| `description` | `string \| LocalizedText` | Examination text; **singular text only** |
| `category` | `string` | Inventory sorting category (`"spare_parts"`, `"tools"`, `"food"`, `"weapons"`); auto-derived if omitted |
| `mass` | `string` | Mass with unit: `"mg"`, `"g"`, or `"kg"` (`"50 mg"`, `"120 g"`, `"2 kg"`) |
| `volume` | `string` | Volume with unit: `"ml"` or `"L"` (`"250 ml"`, `"2 L"`) |
| `length` | `string` | Longest side with unit (`"mm"`, `"cm"`, `"m"`); governs whether the item fits inside sheaths and pockets |
| `price` / `survival_price` | `string` | Pre-Cataclysm price and post-Cataclysm barter value (`"50 cent"`, `"15 USD"`) |
| `materials` | `table` | Material IDs (`"ceramic"`) or weighted entries (`{ id = "steel", portions = 3 }`) |
| `symbol` / `color` | `string` | ASCII glyph (defaults to `"?"` when uninherited) and native color ID (`"light_cyan"`, `"brown"`) |
| `looks_like` | `string` | Fallback tileset sprite ID when your item does not yet ship custom tile art |
| `phase` | `string` | Physical phase: `"solid"` (default), `"liquid"`, `"gas"`, or `"plasma"` |
| `stackable` / `stack_size` | `boolean` / `integer` | Whether identical items stack, and how many units share the declared `volume` |
| `flags` | `string[]` | Native item flags such as `"NO_SALVAGE"`, `"WATER_DISSOLVE"`, or `"FIREWOOD"` |

### Powered Tools and Qualities

Hand and powered tools combine **tool qualities** (checked by crafting, prying, and construction) with an optional `tool` charge block and detachable battery magazine well:

Define the detachable light-battery magazine well first, then wire it into the UV sterilizer wand:

```lua
-- Detachable 50 ml battery well preloaded with a standard light battery cell
local battery_well = {
    kind = "MAGAZINE_WELL",
    magazine_well = "50 ml",
    allowed_flags = { "MAG_COMPACT" },
    allowed_items = { "light_battery_cell", "light_plus_battery_cell" },
    default_magazine = "light_battery_cell",
}
```

```lua
local ccb = require("ccb")

-- Register a battery-powered tool with both passive and charge-dependent qualities
ccb.content.define_item {
    id = "sample_uv_wand",
    category = "tools",
    name = ccb.content.plural_text("UV sterilizer wand", "UV sterilizer wands"),
    description = ccb.content.text("Handheld ultraviolet lamp powered by standard light batteries."),
    mass = "260 g",
    volume = "300 ml",
    length = "24 cm",
    price = "65 USD",
    materials = { "plastic", "aluminum" },
    symbol = "/",
    color = "yellow",
    -- qualities work without power; charged_qualities require >= charges_per_use (5) charges left
    qualities = { { id = "SCREW", level = 1 } },
    charged_qualities = { { id = "GLARE", level = 1 } },
    -- Omit max_charges when using a MAGAZINE_WELL; capacity comes from the inserted battery cell
    tool = { ammo_types = "battery", charges_per_use = 5 },
    pockets = { battery_well },
}
```

How tool qualities, charges, and actions interact:

- `qualities` (array): always-on tool qualities (`{ id = "CUT", level = 2, speed = 1.0 }`), such as `"HAMMER"`, `"SAW_M"`, `"WRENCH"`, `"SCREW"`, `"BUTCHER"`, or `"COOK"`. To define a brand-new quality ID, stage `ccb.content.ToolQuality { id = "...", name = ... }` in `main.lua`.
- `charged_qualities` (array): qualities active only while the tool holds at least `charges_per_use` charges (or is actively powered).
- `tool` sub-table:
    - `ammo_types` (`string | string[]`): consumed resource type (`"battery"`, `"gasoline"`, `"charcoal"`).
    - `max_charges` and `initial_charges` (`integer`): fixed internal capacity when the tool does not use detachable cells. Omit `max_charges` when pairing with a `"MAGAZINE_WELL"` pocket.
    - `charges_per_use` (`integer`): charges deducted per activation.
    - `turns_per_charge` (`integer`) and `power_draw` (`string`, e.g. `"15 W"`): active drain rate for toggled tools like flashlights; pair with outer `revert_to = "inactive_item_id"` so empty batteries switch the tool off automatically.
- **Built-in `use_actions` vs custom Lua `:on_use`**: built-in actions (`firestarter`, `transform`, `heal`, `repair_item`) can be declared under `use_actions = { ... }` in `.data.lua`. For custom Lua activation callbacks, attach `:on_use` in `main.lua` via `ccb.content.Item { id = "...", copy_from = "..." }` + `ccb.content.upsert_item(...)`.

### Item Categories and Spawn Rates

Where an item sorts in the inventory UI, which loot zone auto-sorts it, and how often its entire category spawns across the world are governed by two complementary APIs:

1. **Load-time category registration (`ccb.content.ItemCategory`)**: creates a custom inventory header in `main.lua`, configuring `sort_rank` (lower numbers appear higher), default `spawn_rate` (non-negative multiplier, default `1.0`), default `zone`, and flag-based `:priority_zone(...)` rules. Both `header` and `noun` accept **singular text only**.
2. **Runtime spawn-rate tuning (`ccb.services.item_categories`)**: reads or updates live world-spawn multipliers (`0..1000000`) inside runtime callbacks using strongly typed `GameId<item_category>` values built via `ccb.services.types.id("item_category", "...")`.

```lua
local ccb = require("ccb")

-- 1. Load time: define a custom inventory category that sorts near the top (sort_rank = -15)
local cat = ccb.content.ItemCategory {
    id = "purifier_gear",
    header = ccb.content.text("PURIFIER GEAR"),
    noun = ccb.content.text("purifier gear"),
    sort_rank = -15,
    spawn_rate = 1.0,
    zone = "LOOT_TOOLS",
}
-- Route clean items carrying TRADER_KEEP into LOOT_CUSTOM during auto-sorting
cat:priority_zone("LOOT_CUSTOM", { "TRADER_KEEP" }, false)
ccb.content.add(cat)

-- 2. Live world: read and batch-adjust category spawn multipliers on a new game
ccb.runtime.handler("my_mod_tune_loot_rates", function(event)
    if not (event and event.new_game) then return end
    local parts_id = ccb.services.types.id("item_category", "spare_parts")
    local gear_id = ccb.services.types.id("item_category", "purifier_gear")

    -- Check cur.ok before reading cur.value in case an unknown category ID was queried
    local cur = ccb.services.item_categories.spawn_rate(parts_id)
    if not cur.ok then return end

    -- Validate all entries up front and commit up to 256 unique category multipliers atomically
    local batch = ccb.services.item_categories.set_spawn_rates {
        { id = parts_id, spawn_rate = cur.value * 1.25 },
        { id = gear_id, spawn_rate = 1.5 },
    }
    if not batch.ok then return end
end, 1)

ccb.runtime.on("world_ready", "my_mod_tune_loot_rates")
```

Runtime `ccb.services.item_categories` methods and contracts:

- `spawn_rate(id)`: takes `ccb.services.types.id("item_category", "...")` and returns a `CcbResult` whose `value` is the active numeric spawn multiplier.
- `set_spawn_rate(id, rate)`: sets one category's runtime multiplier to a finite number in `0..1000000` (`0` suppresses category world spawns); `res.value` contains `{ id, before, after, changed }`.
- `set_spawn_rates(updates)`: validates a dense `1..256` array of unique `{ id = GameId, spawn_rate = number }` entries before committing any change; `res.value` contains `{ items, count }`.

## Gear, Rations, and Recipes

The same `define_item` and `ccb.content.Recipe` workflow powers rations, weapons, armor, storage pouches, and crafting. Use the concise starter templates below, then jump into each topic's dedicated chapter for full mechanics.

### Rations and Medicine Preview

Add a `comestible` sub-table to create food, drinks, or medicine (vitamins, addictions, spoilage, thirst/hunger needs, and limb wound treatment are covered in depth in **[Food, Medicine, Needs & Wounds](food-medicine-and-wounds.md)**):

```lua
local ccb = require("ccb")

-- Define a 2-serving vacuum-packed ration biscuit; calories, quench, and fun apply per serving
ccb.content.define_item {
    id = "sample_nut_biscuit",
    name = ccb.content.plural_text("nut biscuit", "nut biscuits"),
    description = ccb.content.text("Crisp vacuum-packed ration biscuit rich in calories and iron."),
    mass = "80 g",
    volume = "120 ml",
    price = "4 USD",
    materials = { "wheat", "nut" },
    symbol = "%",
    color = "brown",
    comestible = {
        kind = "FOOD",
        servings = 2,
        -- 320 kcal per serving; negative quench (-3) makes dry crackers slightly thirst-inducing
        calories = 320,
        quench = -3,
        fun = 6,
        shelf_life = "90 days",
        vitamins = { { id = "iron", amount = 4 }, { id = "calcium", amount = 2 } },
    },
}
```

### Weapons Preview

Declare `melee_damage`, `length`, `accuracy`, and `techniques` for melee weapons (reach attacks, ranged firearms, dispersion, fire modes, gunmod slots, and custom ammunition are covered in **[Weapons, Guns & Ammo](weapons-guns-and-ammo.md)**):

```lua
local ccb = require("ccb")

-- Define a durable steel wrench with parry/knockback techniques and belt-clip holstering
ccb.content.define_item {
    id = "sample_heavy_wrench",
    name = ccb.content.plural_text("heavy pipe wrench", "heavy pipe wrenches"),
    description = ccb.content.text("Forged steel wrench equally suited for rusted valves and skulls."),
    mass = "1150 g",
    volume = "550 ml",
    length = "38 cm",
    price = "28 USD",
    survival_price = "12 USD",
    materials = { "steel" },
    symbol = ";",
    color = "light_gray",
    -- 16 bash damage paired with a four-axis handling profile for native to-hit calculation
    melee_damage = { bash = 16 },
    accuracy = { grip = "weapon", length = "short", surface = "line", balance = "neutral" },
    techniques = { "WBLOCK_1", "BRUTAL" },
    weapon_categories = { "BLUDGEONS" },
    flags = { "DURABLE_MELEE", "BELT_CLIP" },
}
```

### Armor and Storage Pockets Preview

Attach `armor` portion tables and `pockets` arrays to build protective vests, flasks, and backpacks (body-part layering rules, millimeter material thickness, dynamic encumbrance, watertight sealing, and quick-draw holsters are covered in **[Armor & Multi-Pocket Gear](armor-and-pockets.md)**):

```lua
local ccb = require("ccb")

-- Define a rigid (constant-volume) 1000 ml watertight stainless-steel canteen
ccb.content.define_item {
    id = "sample_steel_canteen",
    name = ccb.content.plural_text("insulated canteen", "insulated canteens"),
    description = ccb.content.text("A rigid stainless-steel flask that keeps clean water fresh."),
    mass = "320 g",
    volume = "1250 ml",
    length = "22 cm",
    price = "22 USD",
    materials = { "steel", "plastic" },
    symbol = ")",
    color = "light_cyan",
    pockets = {
        {
            kind = "CONTAINER",
            -- Capacity, mass_limit, and max_item_length are required; watertight enables liquids
            capacity = "1000 ml",
            mass_limit = "2 kg",
            max_item_length = "20 cm",
            moves = 80,
            rigid = true,
            watertight = true,
            airtight = true,
            spoil_multiplier = 0.5,
        },
    },
}
```

### Crafting Recipes Preview

Stage `ccb.content.Recipe` drafts in `main.lua` once all `.data.lua` items, qualities, proficiencies, and books are loaded (batch discounts, proficiencies, `uncraft = true` salvage tables, and multi-stage tile constructions are covered in **[Recipes, Disassembly & Building](recipes-and-construction.md)**):

```lua
local ccb = require("ccb")

-- Register a crafting recipe requiring cutting quality, welder charges, and secondary survival skill
local filter_recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_PARTS",
    skill = "fabrication",
    difficulty = 3,
    -- 1800 moves = 18 seconds at speed 100; positive disassembly_moves enables reverse uncrafting
    duration_moves = 1800,
    autolearn = false,
    disassembly_moves = 600,
}
-- Unlock automatically at Fabrication 4, or earlier at level 2 from a mechanics manual
filter_recipe:learn_automatically("fabrication", 4)
filter_recipe:book("manual_mechanics", 2)
filter_recipe:requires_skill("survival", 2)
filter_recipe:quality("CUT", 1, 1)
filter_recipe:tool_charges("welder", 10)
filter_recipe:component("ceramic", 2)
-- Mark consumed duct tape recoverable = false so disassembly does not refund used tape
filter_recipe:component_any {
    { id = "plastic_chunk", count = 2 },
    { id = "duct_tape", count = 15, recoverable = false },
}
ccb.content.add(filter_recipe)
```

## Templates and Loot Extensions

Copy-pasting an 80-line vanilla item just to tweak one flag makes Mods fragile whenever base-game stats change. Use `copy_from` inheritance and non-destructive group extensions instead (full load-order and patching rules are covered in **[Editing Vanilla & Localization](editing-vanilla-and-i18n.md)**).

### Cloning and Vanilla Tweaks

Combine `copy_from` with `inheritance` in `.data.lua` to append flags or scale stats proportionally:

```lua
local ccb = require("ccb")

-- Patch vanilla clean water in place (id == copy_from) without wiping inherited vitamins or flags
ccb.content.define_item {
    id = "water_clean",
    copy_from = "water_clean",
    name = ccb.content.plural_text("clean water", "clean water"),
    inheritance = {
        -- Append TRADER_KEEP onto inherited flags rather than replacing the whole flag list
        add = { flags = { "TRADER_KEEP" } },
        -- Scale post-Cataclysm barter price by 1.5x
        scale = { survival_price = 1.5 },
    },
}
```

Three `copy_from` patterns and `inheritance` operators:

- **Abstract base templates (`abstract = true`)**: share materials, categories, and flags across an item family without spawning the template itself. (In `define_spell`, `define_terrain`, `define_furniture`, and `define_vehicle`, write `abstract = "template_id"` and omit `id`.)
- **Derived clones (`copy_from = "parent_id"` with a new `id`)**: clones every stat from a vanilla or earlier-Mod entry and overrides only the fields you write.
- **In-place patches (`id` equals `copy_from`)**: modifies an existing vanilla or dependency-Mod definition at your Mod's load position.
- **Incremental `inheritance` operators** (on `define_item` and `define_monster`): `add` (appends `flags`, `materials`, `qualities`, `techniques`, `vitamins`), `remove` (deletes matching entries), `scale` (multiplies numeric stats like `mass = 0.8`), and `offset` (adds deltas like `mass = "50 g"` or `warmth = 5`).

### Staged Edits and Loot Pools

Pick the right modification tool for each phase:

| Mechanism | Target and exact phase |
| --- | --- |
| `copy_from = "..."` | Inherits from **vanilla, earlier Mods, or your own Mod** inside `.data.lua` `define_*` or `main.lua` builders |
| `ccb.content.edit_item(id)` and other `edit_*` | Re-opens a builder draft staged **earlier by your own Mod** during the current `main.lua` pass; calling `edit_*` on un-staged vanilla IDs fails closed |
| `ccb.content.upsert_item(draft)` and other `upsert_*` | Commits a complete builder draft in `main.lua` at your Mod's load position, adding it if new or replacing an earlier definition |
| `ccb.content.extend_item_group(group)` / `extend_monster_group(group)` | Appends weighted entries to an existing vanilla loot or spawn group **without erasing** vanilla or other Mods' entries |

To inject `sample_filter_core` into the vanilla `"tools_survival"` world-spawn pool from `main.lua` (loot distributions, collections, and monster spawn groups are covered in **[Monsters, Loot Tables & Hordes](monsters-loot-and-hordes.md)**):

```lua
local ccb = require("ccb")

-- Stage a distribution patch matching the existing vanilla "tools_survival" item group
local loot_patch = ccb.content.ItemGroup {
    id = "tools_survival",
    kind = "distribution",
}
-- Append our filter core at weight 15 without overwriting existing survival tools
loot_patch:item("sample_filter_core", 15)
ccb.content.extend_item_group(loot_patch)
```

## Other Static Definitions

Ordered `.data.lua` files use the same clean `ccb.content.define_*` tables for monsters, spells, traits, map tiles, and vehicles. Each snippet below links straight to its dedicated tutorial chapter.

### Monsters and Spells Preview

Use `define_monster` with `copy_from` to customize creature stats, and `define_spell` with `impact_handler` to pair static level-scaling spell data with a `main.lua` tile callback:

- Scripted monster attacks, utility AI, harvest tables, and overmap hordes: **[Monsters, Loot Tables & Hordes](monsters-loot-and-hordes.md)**.
- Level-scaling formulas, per-tile spell impact handlers, passive enchantments, and martial arts: **[Spells, Enchantments & Martial Arts](spells-and-martial-arts.md)**.

```lua
local ccb = require("ccb")

-- Clone mon_manhack's flying body and override faction, 45 HP, speed (100 = human baseline), and armor
ccb.content.define_monster {
    id = "mon_sample_drone",
    copy_from = "mon_manhack",
    name = ccb.content.text("calibration patrol drone"),
    description = ccb.content.text("A hovering maintenance sphere scanning for water leaks."),
    default_faction = "bot",
    symbol = "e",
    color = "light_cyan",
    hp = 45,
    speed = 115,
    melee_skill = 4,
    melee_dice = 2,
    melee_sides = 4,
    melee_damage = { { type = "cut", amount = 4 } },
    dodge = 3,
    armor = { bash = 6, cut = 10, bullet = 8 },
    vision_day = 28,
    vision_night = 12,
    aggression = 10,
    morale = 100,
}

-- Define a 5-level radial blast spell; omitting "self" from valid_targets avoids self-damage
ccb.content.define_spell {
    id = "sample_pulse_ping",
    name = ccb.content.text("Acoustic Diagnostic Ping"),
    description = ccb.content.text("Sends a silent resonance wave that reveals and rattles targets."),
    shape = "blast",
    effect = "attack",
    damage_type = "bash",
    valid_targets = { "hostile", "ground" },
    flags = { "SILENT", "NO_HANDS", "NO_EXPLOSION_SFX" },
    max_level = 5,
    min_damage = 6,
    max_damage = 26,
    damage_increment = 4,
    min_range = 4,
    max_range = 12,
    range_increment = 2,
    -- 85 moves (0.85 s) cast time and 40 mana cost; delegates per-tile hits to main.lua
    base_casting_time = 85,
    base_energy_cost = 40,
    energy_source = "MANA",
    impact_handler = "sample_pulse_impact",
}
```

### Traits, Map Tiles, and Vehicles Preview

Starting traits and mutations (`define_mutation`), indoor/outdoor terrain and interactive furniture (`define_terrain` / `define_furniture`), and vehicle parts and chassis prototypes (`define_vehicle_part` / `define_vehicle`) also live cleanly in `.data.lua`:

- Timed status effects, mutation trees, active traits, and bionic power pools: **[Effects, Mutations & Bionics](effects-mutations-and-bionics.md)**.
- Coordinate conversions, live tile/furniture edits, and scripted room mapgen: **[Local Map, Coords & Mapgen](local-map-and-mapgen.md)**.
- Custom vehicle parts, fuel/battery inspection, and orbital mechanics: **[Vehicles & Orbital Space](vehicles-and-space.md)**.

```lua
local ccb = require("ccb")

-- Register a 2-point positive starting trait that cancels hearing-loss traits
ccb.content.define_mutation {
    id = "SAMPLE_KEEN_EAR",
    name = ccb.content.text("Acoustic Sense"),
    description = ccb.content.text("Subtle hums of pumps and relays stand out clearly to you."),
    points = 2,
    starting_trait = true,
    valid = true,
    purifiable = true,
    categories = { "BIRD", "LUPINE" },
    cancels = { "BADHEARING", "DEAF" },
}

-- Base floor terrain: move_cost = 2 means 100 moves per step (0 creates an impassable wall)
ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated steel grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}

-- Interactive console furniture: pressing 'e' invokes "sample_examine_terminal" in main.lua
ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("purification diagnostic console"),
    move_cost_mod = 4,
    required_strength = 7,
    examine_handler = "sample_examine_terminal",
}

-- Define a 180-liter center-slot cargo bin, then mount structural frames before attached parts
ccb.content.define_vehicle_part {
    id = "sample_cargo_bin",
    copy_from = "trunk",
    name = ccb.content.text("bolted water-tank crate"),
    description = ccb.content.text("A reinforced cargo bay sized for standard water drums."),
    item = "steel_plate",
    location = "center",
    categories = { "cargo" },
    durability = 240,
    size = "180 L",
}

ccb.content.define_vehicle {
    id = "sample_utility_cart",
    name = ccb.content.text("Purifier Handcart"),
    mounts = {
        { x = 0, y = 0, parts = { "frame", "sample_cargo_bin", "hand_rims" } },
        { x = -1, y = 0, parts = { "frame", "wheel_caster" } },
    },
}
```

## Next Steps

Now that you have mastered `.data.lua` loading, powered tools, category spawn multipliers, and `ccb.services.units` conversions, dive straight into the dedicated gear, crafting, and creature chapters:

- **[Weapons, Guns & Ammo](weapons-guns-and-ammo.md)**: design melee techniques and reach weapons, ranged firearms, detachable magazines, gunmod slots, and custom ammunition.
- **[Armor & Multi-Pocket Gear](armor-and-pockets.md)**: configure body-part layered armor thickness, watertight flasks, quick-draw holsters, and dynamic backpack encumbrance.
- **[Recipes, Disassembly & Building](recipes-and-construction.md)**: author crafting proficiencies, recipe-book unlocks, salvage disassembly tables, and multi-stage terrain constructions.
- **[Monsters, Loot Tables & Hordes](monsters-loot-and-hordes.md)**: build custom monsters with scripted attacks and utility AI, extend loot pools, and control overmap hordes.
