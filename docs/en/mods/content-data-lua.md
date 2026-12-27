---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.content-data-lua
title: Items, Recipes & Monsters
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
translation_source_fingerprint: 52849bc764ebf383f41815fab155a4d894fdaf0c7c1383e828d10ef6543bf726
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

# Items, Recipes & Monsters

In Chapter 1, you drafted a custom charm in `main.lua` with `ccb.content.Item`. Once your Mod expands to dozens of rations, melee weapons, protective vests, water canteens, powered tools, monsters, and spells — or needs clean proportional tweaks to vanilla items — declarative `*.data.lua` files make bulk authoring fast and maintainable.

This chapter explains how CCB discovers and caches ordered `.data.lua` files, how localizable text and unit strings work, how to define every major item subtype, how `copy_from` inheritance and `edit_*` / `extend_item_group` differ, and how to pair static items with `ccb.content.Recipe` in `main.lua`. For exhaustive field listings across every content type, keep the **[Content Dictionary](../api/lua/v1/reference/content.md)** and **[Cheat Sheet](../api/lua/v1/cheatsheet.md)** open alongside this guide.

## Ordered Data Loading

Well-structured CCB Mods split definitions across two distinct load phases:

1. **Ordered static data (`*.data.lua`)**: scanned and executed automatically in sorted relative-path order during the native data pass at your Mod's exact load position. Every `ccb.content.define_*` call compiles straight into a fast native binary catalog record, supporting cross-file `copy_from` inheritance, deferred ID resolution, and bytecode caching.
2. **Entry script (`main.lua` and `.lua` modules it `require`s)**: executed after ordered static data finishes loading. Use it to register `ccb.runtime.handler` callbacks, author crafting recipes via `ccb.content.Recipe`, and build items that attach custom Lua `:on_use` or `:on_tick` callbacks.

Enable `.data.lua` discovery by setting `ordered_data_files = true` in `mod.lua`:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("Wasteland Supply Expansion"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
    data_path = "data",
}
```

How those two metadata options control discovery:

- `ordered_data_files` (`boolean`, default `false`): when `true`, CCB recursively discovers every `*.data.lua` file and executes them in deterministic UTF-8 byte order (so `01_templates.data.lua` always runs before `02_weapons.data.lua`). Regular `.lua` files are **never** auto-executed as ordered data, so helper modules under `runtime/` or `content/` stay safely under `main.lua`'s control.
- `data_path` (`string`, optional): restricts `.data.lua` scanning to a subfolder relative to your Mod root (such as `"data"`). Notice that `entry` (default `"main.lua"`) and `require(...)` still resolve from the Mod root.
- **Keep `.data.lua` pure for binary caching**: start each `.data.lua` file with `local ccb = require("ccb")` and declare `ccb.content.define_*` tables directly. Avoid `require`-ing external helper scripts inside `.data.lua` so CCB can reuse its untainted static record cache on subsequent launches.

## Localizable Content Text

Wrap player-facing names and descriptions in `ccb.content` text constructors so translators can localize your Mod without touching Lua code:

```lua
local ccb = require("ccb")

-- Singular text: text(source, context?)
local title = ccb.content.text("ceramic filter")
local season = ccb.content.text("spring", "season")

-- Counted singular + plural names: plural_text(singular, plural, context?)
local core_name = ccb.content.plural_text("filter core", "filter cores")
local cell_name = ccb.content.plural_text("charge", "charges", "battery")

-- Internal strings excluded from translation catalogs
local dev_note = ccb.content.text_without_extraction("Debug prototype item.")
```

Four localization rules to remember:

- **Plain quoted strings are valid**: writing `"filter core"` works, but stays literal and is skipped by translation extractors.
- **Use `plural_text` on counted item names**: when 4 filter cores stack in an inventory, CCB switches automatically from `"1 filter core"` to `"4 filter cores"`. Pass an optional trailing context string (like `"battery"`) whenever one English word has multiple meanings.
- **Never pass `plural_text` to descriptions**: all `description` fields — as well as uncounted names on vehicles, vehicle parts, NPC classes, and overmap terrains — accept **singular text only**. Passing `plural_text` fails closed immediately at load time (`item description does not accept plural text`).
- **Extracting catalogs vs runtime formatting**: run `python3 tools/lua_api/extract_translations.py <mod_dir>` to export static strings; for dynamic sentences assembled during live gameplay, call `ccb.services.translate(text, context?)` and `ccb.services.translate_plural(singular, plural, count, context?)`.

## Defining Item Types

Inside `.data.lua`, spare parts, snacks, melee weapons, body armor, canteens, and battery-powered tools all use `ccb.content.define_item { ... }` with human-readable **unit strings** (`"120 g"`, `"1.5 L"`, `"18 cm"`, `"15 USD"`).

### General Everyday Items

Start with a standard crafting component or everyday item:

```lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "sample_filter_core",
    category = "spare_parts",
    name = ccb.content.plural_text("filter core", "filter cores"),
    description = ccb.content.text("A replaceable porous ceramic core for water purifiers."),
    mass = "120 g",
    volume = "150 ml",
    length = "12 cm",
    price = "15 USD",
    survival_price = "3 USD",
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

### Food, Drinks, and Medicine

Add a `comestible` sub-table to make an item edible, drinkable, or medicinal:

```lua
local ccb = require("ccb")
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
        calories = 320,
        quench = -3,
        fun = 6,
        shelf_life = "90 days",
        vitamins = { { id = "iron", amount = 4 }, { id = "calcium", amount = 2 } },
    },
}
```

Important `comestible` fields and conventions:

- `kind` (`string`): `"FOOD"`, `"DRINK"`, or `"MED"` (omit when inheriting via `copy_from`).
- `servings` (`integer`): default portions per item. Note that `calories`, `quench`, `fun`, and `vitamins` are all awarded **per serving**.
- `calories` (`integer`): kilocalories per serving (use `0` for zero-calorie drinks or pills).
- `quench` (`integer`): hydration change per serving; positive hydrates, negative dries your throat (`-3` for dry crackers).
- `fun` and `healthy` (`integer`): morale modifier and hidden health-stat adjustment; inherit or default to `0`.
- `shelf_life` (`string | integer`): spoilage time such as `"12 hours"`, `"14 days"`, or `"90 days"`; omit for non-perishable rations. Pair with `freezing_point` (degrees Celsius, e.g. `-4`) for cold-weather freezing rules.
- `stimulation`, `sleepiness`, `parasites` (`integer`): stimulant kick, fatigue delta, and one-in-N parasite risk (`0` means parasite-free).
- `addiction` (`string`) and `addiction_potential` (`integer`): single addiction type and weight (or use `addictions = { { id = "caffeine", potential = 2 } }` for multi-addiction drugs; the two forms are mutually exclusive).
- `vitamins` (array): per-serving nutrients or allergens, each `{ id = "vitamin_id", amount = integer_or_mass_string }`.
- `on_consume` (`string`): handler ID registered via `ccb.runtime.handler` in `main.lua`, invoked right before charges are decremented.
- **Liquid drink tip**: add `phase = "liquid"` and `default_container = "bottle_plastic"` on the outer item table so newly spawned drinks arrive bottled instead of spilling onto the floor.

### Melee and Thrown Weapons

Any item becomes an effective melee weapon by declaring `melee_damage`, realistic `length`, and an `accuracy` profile:

```lua
local ccb = require("ccb")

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
    melee_damage = { bash = 16 },
    accuracy = { grip = "weapon", length = "short", surface = "line", balance = "neutral" },
    techniques = { "WBLOCK_1", "BRUTAL" },
    weapon_categories = { "BLUDGEONS" },
    flags = { "DURABLE_MELEE", "BELT_CLIP" },
}
```

Key combat fields on `define_item`:

- `melee_damage` (table): maps damage type IDs (`"bash"`, `"cut"`, `"stab"`) to numbers, such as `{ cut = 14, bash = 4 }`. Avoid combining both `"cut"` and `"stab"` on the same blade; pick the primary edge style.
- `accuracy` (integer or profile table): melee to-hit modifier. Pass either a flat integer (`1`, `-2`) or a four-part handling profile from which CCB computes the native to-hit bonus:
    - `grip`: `"bad"`, `"none"`, `"solid"`, or `"weapon"` (default `"weapon"`).
    - `length`: `"hand"` (default), `"short"`, or `"long"`.
    - `surface`: `"point"`, `"line"`, `"any"` (default), or `"every"`.
    - `balance`: `"clumsy"`, `"uneven"`, `"neutral"` (default), or `"good"`.
- `techniques` (`string[]`): weapon technique IDs such as `"WBLOCK_1"` (parry), `"SWEEP"` (downing sweep), or `"RAPID"` (quick strike).
- `weapon_categories` (`string[]`): martial-arts weapon categories (`"BLUDGEONS"`, `"KNIVES"`, `"LONG_SWORDS"`).
- `thrown_damage` and `throwing_recovery_chance`: explicit thrown damage array (`{ { type = "stab", amount = 12 } }`) and recovery percentage (`0..100`).
- Common weapon `flags`: `"DURABLE_MELEE"` (resists combat wear), `"REACH_ATTACK"` (2-tile reach strike via `f`; add `"REACH3"` for 3 tiles), and `"BELT_CLIP"` / `"SHEATH_SWORD"` / `"SHEATH_KNIFE"` (holster compatibility).

### Wearable Armor and Clothing

CCB computes protection per body part, clothing layer, and material thickness. In the `armor` sub-table, outer fields define shared warmth and hazard resistance while `portions` configures each covered body region:

Draft the torso protection layer in its own clean `torso_portion` table first:

```lua
local torso_portion = {
    covers = { "torso" },
    layers = { "OUTER" },
    coverage = 85,
    encumbrance = { 6, 12 },
    breathability = "GOOD",
    materials = {
        { id = "canvas", coverage = 100, thickness = 1.5 },
        { id = "kevlar", coverage = 80, thickness = 2.0 },
    },
}
```

Then mount `torso_portion` inside the item's `armor` block:

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_field_vest",
    name = ccb.content.plural_text("purifier field vest", "purifier field vests"),
    description = ccb.content.text("Canvas utility vest reinforced with thin aramid plates."),
    mass = "1400 g",
    volume = "3500 ml",
    price = "120 USD",
    survival_price = "45 USD",
    materials = { "canvas", "kevlar" },
    symbol = "[",
    color = "dark_gray",
    flags = { "VARSIZE", "STURDY", "OUTER" },
    armor = {
        warmth = 15,
        environmental_protection = 2,
        portions = { torso_portion },
    },
}
```

How `armor` and `portions` entries work:

- Outer `warmth` (`integer`), `environmental_protection` (`integer`), and `filtered_protection` (`integer`): cold-weather insulation and gas/acid hazard defense.
- Outer `sided` (`boolean`): `true` lets asymmetric gear (single kneepads, holsters) swap between left and right limbs; `power_armor` (`boolean`) flags powered suits; `valid_mods` (`string[]`) lists compatible tailoring mods.
- Portion `covers` (`string[]`): covered main body parts (`"torso"`, `"head"`, `"eyes"`, `"mouth"`, `"arm_l"`, `"arm_r"`, `"hand_l"`, `"hand_r"`, `"leg_l"`, `"leg_r"`, `"foot_l"`, `"foot_r"`); add `subparts` when targeting specific sub-regions.
- Portion `layers` (`string[]`): clothing layer (`"PERSONAL"`, `"SKINTIGHT"`, `"NORMAL"`, `"WAIST"`, `"OUTER"`, `"BELTED"`). Stacking two garments on the same body part and layer incurs a layering encumbrance penalty — keep outer `flags` aligned with `layers`.
- Portion `coverage` (`0..100`): base hit-interception percentage, optionally refined with `melee_coverage`, `ranged_coverage`, and `vitals_coverage`.
- Portion `encumbrance` (integer or `[min, max]` pair): pass an integer (`6`) for fixed armor, or `{ empty_enc, full_enc }` (`{ 6, 12 }`) on vests and backpacks so encumbrance scales smoothly as storage pockets fill up.
- Portion `materials`: per-layer thickness in millimeters (`{ id = "kevlar", coverage = 80, thickness = 2.0 }`) from which bash, cut, and ballistic resistances derive. Uniform garments can omit per-material breakdowns and set `thickness = 2.0` directly.
- Common armor `flags`: `"VARSIZE"` (can be refitted to halve encumbrance penalties), `"STURDY"`, `"WATERPROOF"`, `"RAINPROOF"`, and `"PADDED"`.

### Containers and Storage Pockets

Backpacks, flasks, quivers, and holsters all declare their compartments inside `pockets = { ... }`. A single tactical vest can mix cargo pouches, a watertight hydration bladder, and a quick-draw holster in one array:

Declare a `1000 ml` rigid watertight chamber first, then attach it to the canteen's `pockets` list:

```lua
local flask_pocket = {
    kind = "CONTAINER",
    capacity = "1000 ml",
    mass_limit = "2 kg",
    max_item_length = "20 cm",
    moves = 80,
    rigid = true,
    watertight = true,
    airtight = true,
    spoil_multiplier = 0.5,
}
```

```lua
local ccb = require("ccb")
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
    pockets = { flask_pocket },
}
```

Essential `pockets` fields and frequent pitfalls:

- `kind` (`string`): `"CONTAINER"` for general items and liquids, `"MAGAZINE_WELL"` for detachable magazines or battery cells, `"MAGAZINE"` for internal ammo/charge storage, and `"E_FILE_STORAGE"` for electronic memory (paired with `memory_capacity = "16 GB"`).
- **Capacity triad** (required on `"CONTAINER"`): `capacity` (volume limit, e.g. `"1000 ml"` or `"15 L"`), `mass_limit` (weight limit, e.g. `"2 kg"`), and `max_item_length` (longest item accepted, e.g. `"20 cm"` — forgetting a generous length prevents long tools or rifles from fitting!).
- `moves` (`integer`): base move cost to draw an item from this pocket (`20`–`40` for belt holsters, `100`–`300` for deep backpacks).
- **Rigidity and sealing**:
    - `rigid` (`boolean`): `true` keeps the outer item's volume constant whether empty or full (bottles, hard cases); `false` (default soft pouch) expands outer volume as contents are inserted.
    - `watertight` and `airtight` (`boolean`): liquids **cannot** enter a pocket unless `watertight = true`; gases require `airtight = true`.
    - `open_container` (`boolean`): `true` causes liquids to spill if stashed inside a backpack (mugs, bowls).
    - `holster` (`boolean`): `true` restricts the pocket to holding at most 1 item.
- **Multipliers and sealing**: `weight_multiplier`, `volume_multiplier`, and `spoil_multiplier` (default `1.0`; `0.5` halves spoilage speed). For factory-sealed cans that preserve food until opened, combine `sealed_data = { spoil_multiplier = 0.05 }` with outer `sealed_container = true`.
- **Restrictions**: filter accepted contents with `allowed_flags` (e.g. `{ "SHEATH_KNIFE" }`), `allowed_items`, or `allowed_materials`.

### Tools, Qualities, and Charges

Powered and hand tools combine **tool qualities** (used by crafting, prying, and construction) with an optional `tool` power block and battery magazine well:

Define the detachable light-battery magazine well first, then wire it into the UV sterilizer wand:

```lua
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
    qualities = { { id = "SCREW", level = 1 } },
    charged_qualities = { { id = "GLARE", level = 1 } },
    tool = { ammo_types = "battery", charges_per_use = 5 },
    pockets = { battery_well },
}
```

How tool qualities, charges, and actions interact:

- `qualities` (array): always-on tool qualities (`{ id = "CUT", level = 2, speed = 1.0 }`), such as `"HAMMER"`, `"SAW_M"`, `"WRENCH"`, `"SCREW"`, `"BUTCHER"`, or `"COOK"`.
- `charged_qualities` (array): qualities active only while the tool holds enough charge for one activation (or is actively powered).
- `tool` sub-table:
    - `ammo_types` (`string | string[]`): consumed resource type (`"battery"`, `"gasoline"`, `"charcoal"`).
    - `max_charges` and `initial_charges` (`integer`): fixed internal capacity when the tool does not use detachable battery cells. Omit `max_charges` when pairing with a `"MAGAZINE_WELL"` pocket.
    - `charges_per_use` (`integer`): charges required per activation.
    - `turns_per_charge` (`integer`) and `power_draw` (`string`, e.g. `"15 W"`): active drain rate for toggled tools like flashlights; pair with outer `revert_to = "inactive_item_id"` so dead batteries switch the tool off automatically.
- **Built-in `use_actions` vs custom Lua `:on_use`**: built-in actions (`firestarter`, `transform`, `heal`, `repair_item`) can be listed directly under `use_actions = { ... }` in `.data.lua`. When you want custom Lua logic on activation, either build the tool in `main.lua` with `ccb.content.Item` (`:tool(...)`, `:quality(...)`, `:magazine_well(...)`, `:on_use(...)`) or define the static stats in `.data.lua` and attach `:on_use` via `ccb.content.Item { id = "...", copy_from = "..." }` + `ccb.content.upsert_item(...)` in `main.lua`.

## Inheritance and Vanilla Tweaks

Copy-pasting an entire 80-line vanilla item just to tweak one flag makes Mods brittle whenever base-game balance updates. CCB gives you non-destructive inheritance and surgical group-extension helpers instead.

### Cloning and Patching Entries

Combine `copy_from` with the `inheritance` sub-table in `.data.lua` to add or remove flags and scale stats proportionally:

```lua
local ccb = require("ccb")

-- Patch vanilla clean water in place without wiping its inherited flags or vitamins
ccb.content.define_item {
    id = "water_clean",
    copy_from = "water_clean",
    name = ccb.content.plural_text("clean water", "clean water"),
    inheritance = {
        add = { flags = { "TRADER_KEEP" } },
        scale = { survival_price = 1.5 },
    },
}
```

Three `copy_from` patterns plus `inheritance` operators:

- **Abstract base templates (`abstract = true`)**: put shared materials, flags, and category defaults for a 10-weapon family onto an `abstract = true` entry, then let each concrete weapon set `copy_from = "my_weapon_base"`. (Note: in `define_spell`, `define_terrain`, `define_furniture`, and `define_vehicle`, write `abstract = "template_id"` and omit `id`.)
- **Derived clones (`copy_from = "parent_id"` with a new `id`)**: clones every stat from a vanilla or earlier-Mod entry and overrides only the fields you write.
- **In-place patches (`id` equals `copy_from`)**: modifies an existing vanilla or dependency-Mod definition at your Mod's load position while preserving everything else.
- **Incremental `inheritance` sub-table** (supported on `define_item` and `define_monster` so you never clobber arrays modified by earlier Mods):
    - `add`: appends `flags`, `materials`, `qualities`, `techniques`, `vitamins`, or `contamination`.
    - `remove`: deletes specific `flags`, `materials`, `qualities`, or `vitamins`.
    - `scale`: multiplies numeric stats (`mass = 0.8`, `volume = 0.9`, `price = 2.0`, `melee_damage = { bash = 1.25 }`).
    - `offset`: adds signed deltas (`mass = "50 g"`, `warmth = 5`, `accuracy = 1`, `melee_damage = { cut = 3 }`).

### Staged Edits and Loot Groups

`ccb.content` exposes four distinct modification tools — picking the right one prevents load-time rejections:

| Mechanism | Target and exact phase |
| --- | --- |
| `copy_from = "..."` | Inherits from **vanilla, earlier Mods, or your own Mod** inside `.data.lua` `define_*` or `main.lua` builders |
| `ccb.content.edit_item(id)` (plus `edit_monster`, `edit_recipe`, `edit_spell`, etc.) | Re-opens a builder draft staged **earlier by your own Mod** during the current `main.lua` pass; calling `edit_*` on a vanilla ID your Mod did not stage fails closed |
| `ccb.content.upsert_item(draft)` (plus `upsert`, `upsert_spell`, `upsert_effect_type`, etc.) | Commits a complete builder draft in `main.lua` at your Mod's load position, adding it if new or replacing an earlier definition if present |
| `ccb.content.extend_item_group(group)` / `extend_monster_group(group)` | Appends entries to an existing vanilla loot or spawn group **without erasing** vanilla or other Mods' entries |

For example, to inject `sample_filter_core` into the vanilla `"tools_survival"` world-spawn pool from `main.lua` without overwriting existing survival tools:

```lua
local ccb = require("ccb")

local loot_patch = ccb.content.ItemGroup {
    id = "tools_survival",
    kind = "distribution",
}
loot_patch:item("sample_filter_core", 15)
ccb.content.extend_item_group(loot_patch)
```

## Defining Monsters and Spells

Ordered `.data.lua` files handle creatures and magic with the same concise table syntax.

### Monster Definitions

Borrow baseline anatomy and movement rules from a similar vanilla creature with `copy_from`, then customize faction, senses, armor, combat dice, and drops:

```lua
local ccb = require("ccb")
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
```

Key `define_monster` field groups:

- **Identity and body**: `id` (required), `abstract`, `copy_from`, `name`, `description` (singular text), `symbol`, `color`, `looks_like`, `volume` (`"15 L"`), `mass` (`"8 kg"`), `body_type` (`"human"`, `"flying"`, `"spider"`), and `materials` (`{ "steel" }`).
- **Faction, senses, and temperament**: `default_faction` (`"zombie"`, `"bot"`, `"wildlife"`), `species` (`{ "ROBOT" }`), `vision_day` / `vision_night` (sight radius in tiles), `aggression` (`-100..100`, paired with `anger_triggers`), `morale` (flee threshold resistance), `tracking_distance`, and `pathing` (`open_doors`, `climb_stairs`, `bash_strength`).
- **Combat and protection**: `hp`, `speed` (`100` equals baseline human speed), `attack_cost` (moves per basic swing, default `100`), `melee_skill`, `melee_dice` / `melee_sides` (base bash roll such as `2d4`), `melee_damage` (bonus typed damage entries), `dodge`, `armor` (`{ bash = 6, cut = 10 }`), and `regenerates` (HP per turn).
- **Special attacks, death, and harvest**: `attacks` (references or inline overrides, including `kind = "scripted", action = "handler_id", cooldown = 5`), `harvest`, `dissect`, `death = { drops = "group_id", outcome = { corpse = "BROKEN", on_death = "handler_id" } }`, `flags` (`"SEES"`, `"HEARS"`, `"ELECTRONIC"`, `"FLIES"`, `"NOHEAD"`), and incremental `inheritance`.
- For custom utility-AI behavior trees, combine `ccb.content.Behavior` and `ccb.content.Monster` in `main.lua` (see `data/mods/Lua_First_Example/content/monsters_and_ai.lua`).

### Spells and Impact Handlers

Declare spell targeting, level scaling, and energy costs in `.data.lua` with `define_spell`, and point `impact_handler` at a named Lua callback registered in `main.lua`:

```lua
local ccb = require("ccb")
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
    base_casting_time = 85,
    base_energy_cost = 40,
    energy_source = "MANA",
    impact_handler = "sample_pulse_impact",
}
```

Core `define_spell` mechanics:

- `id` or `abstract` (**required**, choose one): pass `id` for a castable spell, or `abstract = "base_spell_id"` for an inheritance template.
- **Shape and targeting**:
    - `shape`: `"blast"` (radial burst around target), `"line"`, `"cone"`, or `"projectile"` (blocked by obstacles).
    - `valid_targets` (`string[]`): `"self"`, `"ally"`, `"hostile"`, `"ground"`, `"item"`, or `"none"`. Omitting `"self"` lets an area blast hit nearby enemies without hurting the caster.
    - `effect` (`string`): native spell effect (`"attack"`, `"target_attack"`, `"spawn_item"`, `"teleport_random"`, `"recover_energy"`), configured further with `effect_data` and `damage_type`.
- **Level-scaling triads (`min_*` / `max_*` / `*_increment`)**: `damage` (negative values heal!), `range`, `aoe`, `duration` (in moves, `100` = 1 turn), `pierce`, and `dot` scale linearly by `min + level * increment` and clamp between `min` and `max`. Any numeric stat also accepts `{ handler = "handler_id", fallback = number }` for dynamic Lua formulas.
- **Cost and school**: `max_level`, `difficulty`, `base_casting_time` / `final_casting_time` / `casting_time_increment` (in moves), `base_energy_cost` / `final_energy_cost` / `energy_increment`, `energy_source` (`"MANA"`, `"STAMINA"`, `"BIONIC"`, `"HP"`, `"NONE"`), `magic_type`, and `spell_class`.
- **Lua hooks**: `impact_handler` runs once per valid impacted tile (registered via `ccb.runtime.handler` in `main.lua`); `caster_when` and `target_when` attach custom Lua eligibility predicates paired with `caster_condition_fail_message`.

## Traits, Tiles, and Vehicles

Static `.data.lua` helpers also cover character traits, map tiles, and custom vehicles.

### Mutations and Starting Traits

`ccb.content.define_mutation` authors both character-creation traits and mid-game mutations:

```lua
local ccb = require("ccb")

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
```

- `points` (`integer`): positive values cost character-creation points; negative values grant points as drawbacks; `0` creates neutral flavor or background traits.
- `starting_trait` (`boolean`): `true` exposes the trait during character creation.
- `valid` and `purifiable` (`boolean`): `valid = true` allows random mutation rolls to grant it; `purifiable = true` lets purifier remove it (`false` locks permanent lineage or post-threshold traits).
- Advanced hooks: `categories`, `prerequisites`, `threshold_requirements`, `cancels`, `enchantments` (passive stat modifiers), and powered-mutation fields (`active = true`, `cost`, `cooldown`, `consumes_mana`, plus `on_activate`, `on_process`, and `on_deactivate` Lua handlers).

### Terrain and Furniture

Each map square pairs a base **terrain** (`define_terrain`, such as floors, walls, or water) with an optional **furniture** piece (`define_furniture`, such as consoles, racks, or beds):

```lua
local ccb = require("ccb")

ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated steel grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}

ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("purification diagnostic console"),
    move_cost_mod = 4,
    required_strength = 7,
    examine_handler = "sample_examine_terminal",
}
```

- **Terrain `move_cost`**: each point equals 50 moves; flat indoor floors use `2` (100 moves per step), dense brush uses `4`–`8`, and **`0` creates an impassable solid wall or ledge**.
- **Furniture movement and storage**: `move_cost_mod` adds extra move cost on top of the floor (`-1` blocks movement completely); `required_strength` sets the minimum Strength needed to grab and drag it with `G` (`-1` bolts it down permanently); `max_volume = "400 L"` turns racks and crates into high-capacity storage.
- **Interaction and destruction**: configure `open` / `close`, `transforms_into`, `bash`, `deconstruct`, `workbench`, `flags` (`"TRANSPARENT"`, `"INDOORS"`), and `examine_handler` (a named Lua callback triggered when a player presses `e` on the tile!).

### Vehicle Parts and Vehicles

Register installable components with `define_vehicle_part`, then assemble complete vehicle prototypes tile-by-tile with `define_vehicle`:

```lua
local ccb = require("ccb")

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

- `define_vehicle_part` essentials: `item` (base item consumed on install), `location` (slot layer — two parts cannot share the same tile and slot layer, e.g. `"structure"`, `"center"`, `"under"`, `"on_roof"`), `categories`, `durability` (part HP), `size` (cargo or tank capacity like `"180 L"`), `power` / `epower` / `fuel_type`, and `requirements = { install = ..., removal = ..., repair = ... }`.
- `define_vehicle` essentials: `mounts` lists `{ x, y, z?, parts = { ... } }` entries in **exact installation order** (always mount structural `"frame"` parts before seats, cargo bins, or wheels on that tile), alongside optional `item_spawns`, `drive_layout` (`"FWD"`, `"RWD"`, `"AWD"`), and `curb_mass`.

## Pairing With Crafting Recipes

Once `.data.lua` declares your items, food, weapons, and armor, wire up crafting and disassembly recipes in `main.lua` (or a dedicated `content/recipes.lua` module `require`d by `main.lua`) using `ccb.content.Recipe` and `ccb.content.add`.

Running recipes in `main.lua` guarantees that every item, tool quality, proficiency, and recipe book from `.data.lua` and dependency Mods is already finalized before recipe validation runs. (If you want a brand-new crafting tab first, declare it in `.data.lua` via `ccb.content.define_recipe_category`.)

Here is a full crafting recipe combining interchangeable ingredients, tool qualities, welding charges, and secondary skills:

```lua
local ccb = require("ccb")
local filter_recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_PARTS",
    skill = "fabrication",
    difficulty = 3,
    duration_moves = 1800,
    autolearn = false,
    disassembly_moves = 600,
}
filter_recipe:requires_skill("survival", 2)
filter_recipe:quality("CUT", 1, 1)
filter_recipe:tool_charges("welder", 10)
filter_recipe:component("ceramic", 2)
filter_recipe:component_any {
    { id = "plastic_chunk", count = 2 },
    { id = "duct_tape", count = 15, recoverable = false },
}
ccb.content.add(filter_recipe)
```

Before calling `ccb.content.add(filter_recipe)`, you can also attach delayed autolearn levels, book sources, crafting proficiencies, and batch time discounts:

```lua
-- Chain these before ccb.content.add(filter_recipe):
filter_recipe:learn_automatically("fabrication", 4)
filter_recipe:book("manual_mechanics", 2)
filter_recipe:proficiency("prof_plasticworking", {
    required = false,
    time_multiplier = 1.5,
    skill_penalty = 0.5,
})
filter_recipe:batch_discount(40, 5)
```

For salvaged loot that **cannot be crafted from scratch** but can be taken apart for parts, pass `uncraft = true` to register a dedicated disassembly entry:

```lua
local uncraft_drone = ccb.content.Recipe {
    id = "sample_broken_drone_uncraft",
    result = "broken_manhack",
    uncraft = true,
    skill = "electronics",
    difficulty = 2,
    duration_moves = 900,
}
uncraft_drone:quality("SCREW", 1, 1)
uncraft_drone:component("scrap", 3)
uncraft_drone:component("RAM", 1)
ccb.content.add(uncraft_drone)
```

Summary of `ccb.content.Recipe` options, verified defaults, and builder methods:

| Field or method | Default | Purpose and rules |
| --- | --- | --- |
| `id` / `result` | `id` required | Unique recipe ID and output item ID; scale yield with `result_multiplier` (default `1`) or `:result_charges(n)` |
| `category` / `subcategory` | `"CC_OTHER"` / `"CSC_OTHER_OTHER"` | Crafting UI tabs (default to empty strings when `uncraft = true`) |
| `skill` / `difficulty` | `""` / `0` | Primary skill ID and target level; add extra skill gates with `:requires_skill(skill_id, level)` |
| `duration_moves` | `100` | Base craft duration in moves (`100` ≈ 1 second); add batch speedups with `:batch_discount(max_pct, batch_size)` |
| `autolearn` | `true` | Learned automatically at `difficulty`; set `false` and chain `:learn_automatically(skill, lvl)` for higher unlock thresholds |
| `:book(book_id, level?, opts?)` | None | Teaches or references the recipe from an existing book item (usually paired with `autolearn = false`) |
| `reversible` / `disassembly_moves` | `false` / `0` | Enables reverse disassembly; any positive `disassembly_moves` automatically sets `reversible = true` |
| `uncraft` | `false` | `true` stages an uncraft-only disassembly definition outside the crafting menu |
| `container` / `sealed` | `""` / `true` | Packages liquid or loose outputs inside a container item (e.g. `"bottle_plastic"`), sealed by default |
| `:component(id, count, req?, rec?)` | `rec = true` | Required single ingredient; pass `rec = false` for unrecoverable consumables like tape or solder |
| `:component_any(choices)` | None | `1..128` interchangeable ingredient choices (`{ id, count = 1, requirement?, recoverable = true }`) |
| `:tool(id, n)` / `:tool_charges(id, c)` | None | Non-consumed tool count, or tool consuming `c` fuel/battery charges per craft |
| `:tool_any(choices)` | None | Interchangeable tools accepting either `count` (unconsumed) or `charges` (consumed) |
| `:quality(id, level, count)` | None | Matches any `count` tools providing at least `level` of tool quality `id` (e.g. `"HAMMER", 1, 1`) |
| `:requirement(req_id, mult)` | None | Reuses a shared `Requirement` bundle multiplied by `mult` |
| `:proficiency(prof_id, opts?)` | None | Links a crafting proficiency with `time_multiplier`, `skill_penalty`, or `required = true` |

With static content and crafting recipes mastered, it is time to make your Mod react dynamically during gameplay — finding characters, checking results, healing HP, applying buffs, saving persistent state, scheduling turn timers, and opening replay-safe choice menus in **[Chapter 3: Scripting Gameplay Logic](./scripting-and-services.md)**.
