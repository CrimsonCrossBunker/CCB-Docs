---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.content-data-lua
title: Declarative Content with .data.lua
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
translation_source_fingerprint: 74f55900d4c3355c5773424f19e87170358c0b3446bac563de98e9f959c86eee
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

# Adding Bulk Content with `.data.lua`

Want to add dozens of items, snacks, sturdy weapons, monsters, or spells? One simple rule keeps your Mod tidy:

- **Static definitions** (items, food, weapons, monsters, terrain, vehicles) go in `*.data.lua` files.
- **Live behavior** (item activations, welcome messages, timers) goes in `main.lua`.

Need every optional field for a type? Open the **[Content Dictionary](../api/lua/v1/reference/content.md)** or the **[Cheat Sheet](../api/lua/v1/cheatsheet.md#content-builders-and-data-lua)**.

## Turn On `.data.lua` Loading in `mod.lua`

Add `ordered_data_files = true` to `mod.lua`, and CCB loads your `*.data.lua` files automatically in filename order:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("My Content Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
```

- `ordered_data_files` (boolean, optional, default `false`): loads `*.data.lua` files in sorted filename order.
- `data_path` (string, optional): set this (e.g. `"data"`) only if you want to restrict scanning to a subfolder.

Every asset below sits in its own short snippet you can paste straight into any `.data.lua` file (only recipes belong in `main.lua` or a `.lua` file it `require`s).

## 1. A Basic Item

`define_item` declares a standard item; omitting `symbol` falls back to `"?"` when nothing is inherited:

```lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "sample_filter_core",
    category = "spare_parts",
    name = ccb.content.plural_text("filter core", "filter cores"),
    description = ccb.content.text("A replaceable ceramic core for water purifiers."),
    mass = "120 g",
    volume = "150 ml",
    price = "15 USD",
    stack_size = 4,
    materials = { "ceramic" },
    symbol = "o",
    color = "light_cyan",
}
```

| Field | Required? | Default / notes |
| --- | --- | --- |
| `id` | **Required** | Unique stable ID across the whole game |
| `name` | Optional | Use `plural_text("singular", "plural")` for counted names; otherwise inherits or falls back |
| `description` | Optional | Singular text only — passing `plural_text` is rejected |
| `mass` / `volume` / `price` | Optional | Strings with units (`"120 g"`, `"150 ml"`, `"15 USD"`) |
| `symbol` / `color` | Optional | ASCII symbol (`"?"` default when not inherited) and native color ID |

Need a custom Lua `:on_use` button? Define it with `ccb.content.Item { ... }` in `main.lua` (see [Chapter 1](./quickstart.md)).

## 2. Food or a Drink

Add a `comestible` table to `define_item` to make something edible or drinkable:

```lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "sample_nut_biscuit",
    name = ccb.content.plural_text("nut biscuit", "nut biscuits"),
    description = ccb.content.text("Crisp, filling, and surprisingly tasty."),
    mass = "80 g",
    volume = "120 ml",
    price = "4 USD",
    symbol = "%",
    color = "brown",
    comestible = {
        kind = "FOOD",
        calories = 320,
        quench = -2,
        fun = 6,
        shelf_life = "90 days",
    },
}
```

- `comestible.kind`: `"FOOD"`, `"DRINK"`, or `"MED"`.
- `calories`, `quench` (negative makes you thirsty), and `fun` (morale bonus) inherit from `copy_from` or default to `0`.
- `shelf_life`: friendly duration string such as `"90 days"`.

## 3. A Melee Weapon

Add `melee_damage` and an optional `accuracy` bonus to `define_item`:

```lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "sample_heavy_wrench",
    name = ccb.content.plural_text("heavy wrench", "heavy wrenches"),
    description = ccb.content.text("Good for loose bolts and uninvited zombies."),
    mass = "950 g",
    volume = "500 ml",
    price = "25 USD",
    materials = { "steel" },
    symbol = ";",
    color = "light_gray",
    melee_damage = { bash = 14 },
    accuracy = 1,
}
```

- `melee_damage`: table mapping damage types to numbers, such as `{ bash = 14 }` or `{ cut = 10, stab = 6 }`.
- `accuracy` (optional): melee to-hit modifier; inherits or defaults to `0`.

## 4. A Crafting Recipe (in `main.lua` or a Regular `.lua` File)

Recipes use `ccb.content.Recipe` plus `ccb.content.add` (there is no `define_recipe`; category extensions use `define_recipe_category`):

```lua
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    skill = "fabrication",
    difficulty = 2,
    duration_moves = 1500,
}
recipe:component_any {
    { id = "scrap", count = 2 },
    { id = "steel_chunk", count = 1 },
}
recipe:tool_any {
    { id = "hammer", count = 1 },
    { id = "rock", count = 1 },
}
ccb.content.add(recipe)
```

- `category` / `subcategory` (optional): default to `"CC_OTHER"` and `"CSC_OTHER_OTHER"`.
- `difficulty` (default `0`), `duration_moves` (default `100`), and `autolearn` (default `true`).
- `:component_any` / `:tool_any`: accepts any one entry from the list (2 `scrap` **or** 1 `steel_chunk`).
- Chain `:quality(...)`, `:requires_skill(...)`, `:byproduct(...)`, `:book(...)`, or set `reversible = true` for disassembly.

## 5. A New Monster

Use `copy_from` to borrow a vanilla monster's baseline body stats and override only what changes:

```lua
local ccb = require("ccb")

ccb.content.define_monster {
    id = "mon_sample_drone",
    copy_from = "mon_zombie",
    name = ccb.content.text("calibration drone"),
    description = ccb.content.text("A salvaged maintenance drone on patrol."),
    default_faction = "bot",
    vision_day = 24,
    vision_night = 8,
    aggression = 20,
    morale = 100,
}
```

- `id` (**required**): unique monster ID.
- `copy_from` (optional): `"mon_zombie"` supplies baseline HP, speed, and size so you skip repeating dozens of fields.
- Pair with `ccb.content.MonsterAttack`, `Species`, and `Behavior` for custom attacks or AI (see `data/mods/Lua_First_Example/content/monsters_and_ai.lua`).

## 6. A New Spell

Put static spell fields in `.data.lua` and point `impact_handler` at a function registered in `main.lua`:

```lua
local ccb = require("ccb")

ccb.content.define_spell {
    id = "sample_pulse_ping",
    shape = "blast",
    name = ccb.content.text("Acoustic Ping"),
    description = ccb.content.text("Emits a harmless diagnostic pulse."),
    flags = { "SILENT", "NO_EXPLOSION_SFX" },
    valid_targets = { "self", "hostile", "ally" },
    min_range = 0,
    min_aoe = 1,
    max_aoe = 1,
    max_level = 1,
    base_casting_time = 75,
    impact_handler = "sample_pulse_impact",
}
```

- `id` or `abstract` (**required**, pick one): use `id` for a playable spell, or `abstract` for an inheritance-only template.
- `shape`: `"blast"` radiates from the target; `valid_targets` controls allowed targets.
- `impact_handler` (optional): name of a handler registered via `ccb.runtime.handler` in `main.lua`.

## 7. A Mutation or Starting Trait

`define_mutation` creates either a mutation gained in play or a selectable character-creation trait:

```lua
local ccb = require("ccb")

ccb.content.define_mutation {
    id = "SAMPLE_KEEN_EAR",
    name = ccb.content.text("Keen Ear"),
    description = ccb.content.text("You notice faint machinery hums early."),
    points = 1,
    valid = true,
    purifiable = true,
}
```

- `points` (integer, optional): creation-point cost (negative values grant points as drawbacks).
- `valid` (boolean, optional): `true` allows acquiring it through mutation.
- `purifiable` (boolean, optional): `true` allows purifier to remove it; omitted fields inherit or use native defaults.

## 8. Terrain, Furniture, Vehicle Parts & Vehicles

Each tile or vehicle asset has its own focused constructor.

### Terrain (`define_terrain`)

```lua
local ccb = require("ccb")

ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}
```

- `move_cost`: movement cost to cross the tile; `transforms_into`: terrain left behind if broken. Everything else inherits from `t_metal_floor`.

### Furniture (`define_furniture`)

```lua
local ccb = require("ccb")

ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("diagnostic console"),
    move_cost_mod = 4,
    required_strength = 6,
}
```

- `move_cost_mod`: extra movement cost; `required_strength`: minimum strength to drag it. Everything else inherits from `f_console`.

### Vehicle Part (`define_vehicle_part`)

```lua
local ccb = require("ccb")

ccb.content.define_vehicle_part {
    id = "sample_cargo_bin",
    copy_from = "trunk",
    name = ccb.content.text("reinforced cargo bin"),
    description = ccb.content.text("A bolted metal cargo bin."),
    categories = { "cargo" },
    location = "center",
    durability = 200,
    size = "150 L",
}
```

- `categories` / `location`: part category and mount slot layer; `durability`: HP; `size`: cargo volume.

### Vehicle (`define_vehicle`)

```lua
local ccb = require("ccb")

ccb.content.define_vehicle {
    id = "sample_cart",
    name = ccb.content.text("Utility Cart"),
    mounts = {
        { x = 0, y = 0, parts = { "frame", "seat", "sample_cargo_bin" } },
        { x = 0, y = -1, parts = { "frame", "wheel" } },
        { x = 0, y = 1, parts = { "frame", "wheel" } },
    },
}
```

- `mounts` works like Lego bricks: each `{ x, y, parts = { ... } }` installs parts on one vehicle tile in order (optional `z` sets deck level).

## Shortcut: Tweak Vanilla Content with `copy_from`

Patch a vanilla definition without retyping its entire table:

```lua
local ccb = require("ccb")

ccb.content.define_mutation {
    id = "ANIMALEMPATH",
    copy_from = "ANIMALEMPATH",
    starting_trait = true,
}
```

- **`copy_from` another ID**: clone a template and change only the fields you supply.
- **`copy_from` the same `id`**: patch a vanilla (or earlier-Mod) entry in place.
- **`abstract = true`**: create a reusable template that never spawns directly (spells and vehicles take `abstract = "template_id"`).
- **Three handy patching helpers**:
  - `ccb.content.edit_item(id)` (also `edit_mutation`, `edit_spell`, etc.): adjusts an entry added earlier by **your own Mod**.
  - `ccb.content.upsert_item(def)`: adds or replaces an item at your Mod's load position.
  - `ccb.content.extend_item_group(def)`: appends your items to an existing loot table without wiping out existing entries.

## Translatable Text with `ccb.content.text(...)`

Wrap static strings in these three helpers so translators can localize your Mod (pass an optional context string as the last argument when a word needs disambiguation):

```lua
-- Singular text: text(source, context?)
name = ccb.content.text("filter core")
name = ccb.content.text("spring", "season")

-- Singular + plural: plural_text(singular, plural, context?)
name = ccb.content.plural_text("filter core", "filter cores")
name = ccb.content.plural_text("charge", "charges", "battery")

-- Skip translation extraction: text_without_extraction(singular, plural?, context?)
description = ccb.content.text_without_extraction("Internal debug tag.")
```

- Plain quoted strings work too; they simply stay literal and out of translation catalogs.
- `description` fields accept singular text only — passing `plural_text` triggers an error (`item description does not accept plural text`).
- For text assembled at runtime, use `ccb.services.translate(text, context?)` and `ccb.services.translate_plural(singular, plural, count, context?)`.
- Export your strings anytime with `python3 tools/lua_api/extract_translations.py <mod_dir>`.

Next up: bring your Mod to life during play in **[Chapter 3: Effects, Healing & Choice Popups](./scripting-and-services.md)**.
