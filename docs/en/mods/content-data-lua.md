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
translation_source_fingerprint: d360e0a1f025d550828f753a2fc9e6d5bb63e5b999e2a01391c3f96391d0ef34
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

# Declarative Content with `.data.lua`

In CCB Lua Platform v1, static content — items, recipes, monsters, spells, mutations, terrain, furniture, and vehicles — enters the engine as typed native definitions through `ccb.content`.

Paired dictionary: [Content Dictionary](../api/lua/v1/reference/content.md) · [Cheat Sheet: Content Builders](../api/lua/v1/cheatsheet.md#content-builders-and-data-lua).

## Two Complementary Content-Loading Modes

Both modes feed the same transactional native registration pipeline:

| Mode | Best for | How to enable | Typical API |
| --- | --- | --- | --- |
| **Ordered `.data.lua` files** | Large declarative catalogs, cross-Mod inheritance (`copy_from`), interleaving with core/companion load order | Set `ordered_data_files = true` in `mod.lua` | `ccb.content.define_item`, `define_monster`, `define_mutation`, `define_spell`, `define_terrain`, `define_furniture`, `define_vehicle`, `define_vehicle_part`, etc. |
| **Builder objects (`main.lua` / `content/*.lua`)** | Fluent chaining, computed fields, and types exposed via builders such as `Recipe` | Call inside `main.lua` or modules it `require`s | `ccb.content.Item { ... }` + `ccb.content.add(...)`, `ccb.content.Recipe { ... }`, `ccb.content.Monster { ... }`, `ccb.content.EffectType { ... }`, etc. |

Enable ordered `.data.lua` loading in `mod.lua`:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("My Content Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
    -- Optional: data_path = "data" relative to the Mod root
}
```

## 1. Items

Use `ccb.content.define_item` inside a `.data.lua` file:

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

To attach Lua activation callbacks (`:on_use`) or chain builder methods, use `ccb.content.Item { ... }` inside `main.lua` or `content/*.lua` (see [Chapter 1](./quickstart.md)).

## 2. Recipes

Recipes are authored with the `ccb.content.Recipe` builder and staged via `ccb.content.add` (`ccb_platform_v1.d.lua` provides `define_recipe_category` for categories, and no `define_recipe`):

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

Additional builder methods include `:quality(...)`, `:requires_skill(...)`, `:proficiency(...)`, `:byproduct(...)`, `:book(...)`, and `reversible = true` for disassembly.

## 3. Monsters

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

For custom special attacks and utility behavior trees, combine `ccb.content.MonsterAttack`, `ccb.content.Species`, and `ccb.content.Behavior` (see CCB `data/mods/Lua_First_Example/content/monsters_and_ai.lua`).

## 4. Spells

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

`impact_handler` references a named callback registered via `ccb.runtime.handler`.

## 5. Mutations & Traits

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

-- Inherit and tweak an existing mutation:
ccb.content.define_mutation {
    id = "ANIMALEMPATH",
    copy_from = "ANIMALEMPATH",
    starting_trait = true,
}
```

## 6. Terrain & Furniture

Both share `StaticMapTileOptions` (`id` / `abstract` / `copy_from`, `symbol`, `color`, `looks_like`, `connect_groups`, etc.):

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
```

## 7. Vehicles & Vehicle Parts

```lua
local ccb = require("ccb")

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

## 8. Inheritance & Patching: `copy_from`, `abstract`, `edit_*`, `extend_item_group`

- **`copy_from`**: Supported across static `define_*` calls and builders like `Item`. Setting `copy_from` equal to `id` patches the preceding native definition in place.
- **`abstract = true`** (or `abstract = "template_id"` depending on the specific `Static*Options` class): defines an inheritance template without spawning it directly.
- **Fingerprint semantics**: omitting a field inherits the parent value; explicitly passing a default value overrides the parent and enters the static fingerprint.
- **Same-Mod vs cross-Mod patching**:
  - `ccb.content.edit_item(id)` (plus `edit_recipe`, `edit_mutation`, `edit_spell`, etc.) only clones a definition **staged earlier by the same Mod** in the current candidate.
  - `ccb.content.upsert(def)` / `upsert_item(def)` adds or replaces at the owning Mod's load position.
  - `ccb.content.extend_item_group(def)` appends entries to an existing native or earlier-Mod item group without overwriting defaults, and rolls back transactionally.

## 9. Static Content i18n Helpers

`ccb.content` exposes three deferred-translation constructors verified against `ccb_platform_v1.d.lua` (pass gettext context as the optional parameter):

```lua
-- Singular deferred text: text(source, context?)
name = ccb.content.text("filter core")
name = ccb.content.text("spring", "season")

-- Singular/plural deferred text: plural_text(singular, plural, context?)
name = ccb.content.plural_text("filter core", "filter cores")
name = ccb.content.plural_text("charge", "charges", "battery")

-- Excluded from catalog extraction: text_without_extraction(singular, plural?, context?)
description = ccb.content.text_without_extraction("Internal debug tag.")
```

- Plain strings in `LocalizedText`-capable fields stay literal and untranslated.
- Description fields reject `plural_text` (singular only).
- For runtime strings, use `ccb.services.translate(text, context?)` and `ccb.services.translate_plural(singular, plural, count, context?)`.
- Extract literal calls into translation templates using `python3 tools/lua_api/extract_translations.py`.

Next: **[Chapter 3: Gameplay Logic with `require("ccb")`](./scripting-and-services.md)**.
