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
translation_source_fingerprint: 5825a5de55b09bec96db7719862d234ae89bb33e333afd27949d9bc48cce55ab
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

Want to add dozens of new items, snacks, sturdy weapons, monsters, or spells? One simple rule keeps your Mod tidy:

- **Static definitions** (items, food, weapons, monsters, terrain, vehicles) go in `.data.lua` files.
- **Live behavior** (what happens when you activate an item, enter a world, or run a timer) goes in `main.lua`.

Need every optional field for a type? Check the **[Content Dictionary](../api/lua/v1/reference/content.md)** or the **[Cheat Sheet](../api/lua/v1/cheatsheet.md#content-builders-and-data-lua)**.

## Turn On `.data.lua` Loading in `mod.lua`

Add `ordered_data_files = true` to your `mod.lua`, and CCB will load your `*.data.lua` files automatically in filename order:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("My Content Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
    -- Optional: data_path = "data" to read only from one subfolder
}
```

Every example below can be pasted straight into any `.data.lua` file (only recipes belong in `main.lua` or a `.lua` file it `require`s).

## 1. A Basic Item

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

- `id`: Unique internal name across the game.
- `name`: `plural_text("singular", "plural")` lets the game display `1 filter core` vs `3 filter cores` naturally.
- `mass` / `volume` / `price`: Human-readable strings with units like `"120 g"`, `"150 ml"`, or `"15 USD"`.
- Need an item with a custom Lua activation button (`:on_use`)? Define it with `ccb.content.Item { ... }` in `main.lua`, just like in [Chapter 1](./quickstart.md).

## 2. Food and a Melee Weapon

Add `comestible` to make something edible, or `melee_damage` to make it hit hard:

```lua
local ccb = require("ccb")

-- A crunchy morale-boosting snack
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

-- A trusty heavy wrench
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

- `comestible.kind` can be `"FOOD"`, `"DRINK"`, or `"MED"`.
- `calories` feeds you, `quench` hydrates you (negative makes you thirsty), `fun` boosts morale, and `shelf_life` accepts friendly durations like `"90 days"`.
- `melee_damage` maps damage types to numbers (for example `{ bash = 14 }` or `{ cut = 10, stab = 6 }`); `accuracy` adjusts to-hit bonus.

## 3. A Crafting Recipe (in `main.lua` or a Regular `.lua` File)

Recipes use the `ccb.content.Recipe` builder and `ccb.content.add` (there is no `define_recipe`; category extensions use `define_recipe_category`):

```lua
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 2,
    duration_moves = 1500,
    autolearn = true,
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

- `component_any`: Accepts any one ingredient from the list (2 `scrap` **or** 1 `steel_chunk`).
- `tool_any`: Accepts any one tool from the list (`hammer` **or** `rock`).
- For extra flair, try `:quality(...)`, `:requires_skill(...)`, `:proficiency(...)`, `:byproduct(...)`, `:book(...)`, or `reversible = true` for disassembly.

## 4. A New Monster

```lua
local ccb = require("ccb")

ccb.content.define_monster {
    id = "mon_sample_drone",
    copy_from = "mon_zombie",
    name = ccb.content.text("calibration drone"),
    description = ccb.content.text("A salvaged maintenance drone running simple patrol loops."),
    default_faction = "bot",
    vision_day = 24,
    vision_night = 8,
    aggression = 20,
    morale = 100,
}
```

- `copy_from = "mon_zombie"` borrows baseline body stats so you only override what makes your drone unique.
- Want custom special attacks or smarter AI? Combine `ccb.content.MonsterAttack`, `ccb.content.Species`, and `ccb.content.Behavior` (see CCB `data/mods/Lua_First_Example/content/monsters_and_ai.lua`).

## 5. A New Spell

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

- `shape = "blast"` radiates out from the target; `valid_targets` decides who can be targeted.
- `impact_handler` names a callback you registered in `main.lua` with `ccb.runtime.handler`.

## 6. A Mutation or Starting Trait

```lua
local ccb = require("ccb")

ccb.content.define_mutation {
    id = "SAMPLE_KEEN_EAR",
    name = ccb.content.text("Keen Ear"),
    description = ccb.content.text("You notice faint machinery hums sooner than most."),
    points = 1,
    valid = true,
    purifiable = true,
}
```

- `points = 1` costs 1 character-creation point (negative numbers grant points as a drawback).
- `valid = true` allows mutating into it; `purifiable = true` lets purifier remove it.

## 7. Terrain, Furniture & a Utility Cart

```lua
local ccb = require("ccb")

ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}

ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("diagnostic console"),
    move_cost_mod = 4,
    required_strength = 6,
}

ccb.content.define_vehicle_part {
    id = "sample_cargo_bin",
    copy_from = "trunk",
    name = ccb.content.text("reinforced cargo bin"),
    description = ccb.content.text("A bolted metal cargo bin with moderate durability."),
    categories = { "cargo" },
    location = "center",
    durability = 200,
    size = "150 L",
}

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

- `mounts` works like Lego bricks: each `{ x, y, parts = { ... } }` places parts on one vehicle tile.

## 8. Shortcut: Tweak Vanilla Content with `copy_from`

You rarely need to write every field from scratch — `copy_from` saves most of the typing:

```lua
local ccb = require("ccb")

-- Make the vanilla Animal Empathy trait selectable at character creation
ccb.content.define_mutation {
    id = "ANIMALEMPATH",
    copy_from = "ANIMALEMPATH",
    starting_trait = true,
}
```

Four quick tips to remember:

- **`copy_from` another ID**: Clone an existing template and change only the fields you list.
- **`copy_from` the same `id`**: Patch a vanilla (or earlier-Mod) definition right in place, just like above.
- **`abstract = true`**: Create a reusable template that never spawns directly in the world (some types take `abstract = "template_id"`).
- **Three handy patching helpers**:
  - `ccb.content.edit_item(id)` (also `edit_recipe`, `edit_mutation`, `edit_spell`, etc.): tweaks a definition **your own Mod** added earlier.
  - `ccb.content.upsert(def)` / `upsert_item(def)`: adds or replaces a definition at your Mod's load position.
  - `ccb.content.extend_item_group(def)`: appends your new items to an existing loot table without wiping out what was already there.

## 9. Translatable Text with `ccb.content.text(...)`

Want volunteers to translate your Mod into other languages? Wrap static text in these three helpers (pass an optional context string as the last argument when a word needs disambiguation):

```lua
-- Singular text: text(source, context?)
name = ccb.content.text("filter core")
name = ccb.content.text("spring", "season")

-- Singular + plural text: plural_text(singular, plural, context?)
name = ccb.content.plural_text("filter core", "filter cores")
name = ccb.content.plural_text("charge", "charges", "battery")

-- Skip translation extraction: text_without_extraction(singular, plural?, context?)
description = ccb.content.text_without_extraction("Internal debug tag.")
```

- Plain quoted strings work too; they simply stay literal and out of translation catalogs.
- `description` fields only accept singular text — do not pass `plural_text` there.
- For sentences built while playing, use `ccb.services.translate(text, context?)` and `ccb.services.translate_plural(singular, plural, count, context?)`.
- Ready to share strings with translators? Run `python3 tools/lua_api/extract_translations.py`.

Next up: let's make your Mod do fun things while playing in **[Chapter 3: Effects, Healing & Choice Popups](./scripting-and-services.md)**.
