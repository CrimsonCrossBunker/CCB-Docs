---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.items-and-recipes
title: 'Cookbook: Items, Armor, Multi-Pockets, Recipes & Construction'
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
translation_source_fingerprint: 4f9e8c7252817ee34d5061b70acd5ce6841050e142108e490aa0bc2421f8aa5d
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

# Items, Armor, Pockets, Recipes, and Construction (Cookbook)

In CCB, adding a new item, sewing a watertight pocket onto a backpack, or setting up crafting, disassembly, and construction blueprints all go through `ccb.content`.

This page breaks those jobs into **7 small, single-task steps** so you can learn one piece at a time—starting from the simplest possible item.

> **Tip:** Sections 1–6 belong in `main.lua` (or a module loaded from it). For pure static construction tables in `*.data.lua`, see Section 7.

---

## 1. Create a Minimal Item

To add a new item to the game, build it with `ccb.content.Item { ... }` and register it with `ccb.content.add(...)`.

```lua
local ccb = require("ccb")
local content = ccb.content

local charm = content.Item {
    id = "my_cleanwater_charm",
    name = "Cleanwater Charm",
    description = "A tiny tag marking a Lua example item.",
    symbol = "*",
}
content.add(charm)
```
*(Based on `data/mods/Lua_First_Example/content/cleanwater_charm.lua`.)*

### What Each Line Does

- **`content.Item { ... }`**: Builds an `ItemDefinition` handle. The item is not in the game yet until you pass it to `content.add(...)`.
  - **`id` (`string`, required)**: Globally unique item ID. Prefix it with your Mod name (such as `my_`) to avoid collisions.
  - **`name` (`string | LocalizedText`, optional)**: Display name. **Defaults to `id`** if omitted. Use `content.plural_text("singular", "plural")` when plural forms differ.
  - **`description` (`string | LocalizedText`, optional)**: Item description. **Rejects `plural_text`**—passing plural text raises an error.
  - **`symbol` (`string`, optional)**: Single display glyph on maps and lists. **Defaults to `"?"`** if omitted.
- **`content.add(charm)`**: Stages the item in your Mod's pending load list. Everything takes effect together once validated; if any entry fails, the whole Mod load rolls back cleanly with an error.

---

## 2. Add Weight, Tool Qualities, and a Use Action

Before calling `content.add(...)`, chain methods onto the item builder to set its weight, materials, melee damage, tool qualities, and activation callback.

```lua
local tool = content.Item {
    id = "my_field_knife", name = "Field Utility Knife",
    symbol = "/", color = "c_light_cyan", category = "tools",
}
tool:mass_grams(420)
tool:volume_ml(300)
tool:price_cents(4500)
tool:material("steel", 2)
tool:melee_damage("cut", 14)
tool:quality("CUT", 3)
tool:flag("DURABLE_MELEE")
tool:on_use("my_mod_use_knife", "Toggle blade mode")
content.add(tool)
```
*(Based on `data/mods/Lua_First_Example/content/items_and_tools.lua`.)*

### What Each Line Does

- **`color` / `category` (optional)**: Display color name and item category ID; omitted values use default rendering and categorization.
- **`:mass_grams(grams)` / `:volume_ml(ml)` / `:price_cents(cents)`**: Weight (g), volume (mL), and pre-cataclysm price (cents). Must be non-negative integers; negative values error.
- **`:material(id, portions)`**: Adds a material and portion count (`portions` must be a positive integer).
- **`:melee_damage(damage_type, amount)`**: Adds melee damage (`"cut"`, `"stab"`, `"bash"`, etc.). Can be called multiple times.
- **`:quality(id, level, speed?)`**: Grants a tool quality (such as `"CUT"` level 3). The optional `speed` multiplier **defaults to `1.0`**.
- **`:flag(id)`**: Appends a native item flag (such as `"DURABLE_MELEE"`).
- **`:on_use(handler_id, label?, description?, options?)`**: Binds a Lua callback run when a character uses the item.
  - `handler_id` (required): Name registered via `ccb.runtime.handler`; cannot be empty.
  - `label` (optional): Menu button label. **Defaults to `handler_id`** if omitted.
  - `options.id` (optional): Custom action ID (max 128 chars: lowercase letters, digits, `_`, or `:`).

---

## 3. Add Pockets to Bags, Magazines, and Devices

In CCB, what an item can hold is defined by the pockets attached to it, appended in the order you call them.

### 3.1 General Storage & Watertight Pockets (`:container_pocket`)

A simple pouch only needs volume and weight limits:

```lua
local pack = content.Item { id = "my_field_pack", name = "Field Pouch", symbol = "[" }

pack:container_pocket {
    description = "Main utility pouch",
    max_volume_ml = 1500,
    max_weight_milligrams = 4000000,
}
content.add(pack)
```

For a sealed liquid bladder, enable `watertight` and `sealed_spoil_multiplier`:

```lua
local bladder = content.Item { id = "my_water_bladder", name = "Sealed Bladder", symbol = "(" }

bladder:container_pocket {
    description = "Sealed water bladder",
    max_volume_ml = 500,
    max_weight_milligrams = 1000000,
    watertight = true,
    rigid = true,
    sealed_spoil_multiplier = 0.25,
}
content.add(bladder)
```

### `:container_pocket` Fields & Defaults

- **Required (omitting either errors immediately)**:
  - `max_volume_ml` (non-negative integer, **required**): Maximum volume in milliliters.
  - `max_weight_milligrams` (non-negative integer, **required**): Maximum weight in milligrams (`1000000` mg = 1 kg).
- **Optional fields with exact defaults**:
  - `max_item_length_mm` (integer): Longest item that fits (mm). **Derived from volume as `default_length_from_volume * sqrt(2)`** if omitted.
  - `moves` (integer): Retrieval/insertion move cost. **Defaults to `100`**.
  - `rigid` (boolean): Keeps fixed shape instead of expanding. **Defaults to `false`**.
  - `watertight` / `airtight` / `open_container` / `transparent` / `fire_protection` / `holster` / `forbidden`: All **default to `false`**.
  - `weight_multiplier` / `volume_multiplier` / `spoil_multiplier` / `insulation` / `volume_encumber_modifier`: All **default to `1.0`**.
  - `sealed_spoil_multiplier` (number): Makes the pocket **sealable** and multiplies spoilage speed while sealed (`0.25` keeps food fresh 4x longer). Omitting it leaves the pocket unsealable.

### 3.2 Magazine & Electronic Storage Pockets

Attach dedicated ammo slots or digital memory pockets on the same item:

```lua
local rig = content.Item { id = "my_tactical_rig", name = "Tactical Terminal Rig", symbol = "[" }
rig:magazine_pocket {
    description = "Spare pistol magazine slot",
    ammo_capacities = { ["9mm"] = 15 },
    holster = true,
    rigid = true,
}
rig:file_storage_pocket {
    description = "Built-in memory chip",
    max_volume_ml = 50,
    max_weight_milligrams = 100000,
    memory_kb = 4096,
}
content.add(rig)
```

- **`:magazine_pocket { ... }`**: `ammo_capacities` (`table<string, integer>`, **required**) must list at least one ammo type with a positive integer capacity; empty tables or values `<= 0` error.
- **`:file_storage_pocket { ... }`**: `memory_kb` (non-negative integer, **required**) sets storage size in KB; negative values error.

---

## 4. Configure Wearable Armor & Per-Part Protection

Enable armor properties with `:armor` and define encumbrance, coverage, and thickness per body region with `:armor_portion`:

```lua
local vest = content.Item { id = "my_vest", name = "Light Ballistic Vest", symbol = "[", category = "armor" }

vest:armor {
    warmth = 10,
    max_worn = 1,
}
vest:armor_portion {
    covers = { "torso" },
    encumbrance = 8,
    coverage = 85,
    materials = { "kevlar", "cotton" },
    material_thickness = 2.0,
    environmental_protection = 2,
}
content.add(vest)
```

### What Each Line Does

- **`:armor(options?)`**: The entire `options` table is optional (`vest:armor()` works). For new armor, `warmth` **defaults to `0`** (inherited armor keeps its parent's value when omitted); `max_worn` uses the engine default when omitted.
- **`:armor_portion(options)`**: Automatically marks the item as armor (`has_armor = true`). Call it once per body-part group:
  - `covers` (`string[]`, **required**): Covered body parts (e.g., `{"torso"}`). `{}` is valid (covers nothing), but omitting the field errors.
  - `encumbrance` (integer, optional): **Defaults to `0`**.
  - `coverage` (integer, optional): **Defaults to `0`**.
  - `material_thickness` (number, optional): Thickness in mm. **Defaults to `0.0`**.
  - `environmental_protection` (integer, optional): **Defaults to `0`**.
  - `materials` / `sub_parts` (optional `string[]`): Expanded using engine defaults when omitted.

---

## 5. Shared Requirements, Crafting Recipes & Disassembly

> **Note:** CCB has **no** `define_recipe` function. Both crafting and disassembly recipes go through `content.Recipe { ... }` and `content.add(...)`.

### 5.1 Reusable Material Lists (`content.Requirement`)

```lua
local req_wiring = content.Requirement {
    id = "my_req_wiring",
    name = "Basic wiring kit",
}
req_wiring:component_any {
    { id = "wire", count = 4 },
    { id = "cable", count = 4 },
}
req_wiring:tool_any {
    { id = "soldering_iron", charges = 10 },
}
content.add(req_wiring)
```

- **`component_any(choices)`**: Satisfied if the player has **any one** option. `id` is required and `count` **defaults to `1`**. Unlike `Recipe`, `Requirement` options have **no** `recoverable` field and no 128-entry cap.
- **`tool_any(choices)`**: Provide either `count` (non-consumed, **defaults to `1`**) or `charges` (consumed), **never both** in the same entry.

### 5.2 Crafting Recipe (`content.Recipe`)

```lua
local craft_vest = content.Recipe {
    id = "my_vest", result = "my_vest",
    category = "CC_ARMOR", subcategory = "CSC_ARMOR_TORSO",
    skill = "tailor", difficulty = 4, duration_moves = 3600,
}
craft_vest:component_any {
    { id = "kevlar_plate", count = 2 },
    { id = "rag", count = 6, recoverable = false },
}
craft_vest:quality("SEW", 2, 1)
craft_vest:requirement("my_req_wiring", 1)
content.add(craft_vest)
```

### `Recipe` Fields & Defaults

- **Defaults**:
  - `category` / `subcategory`: For normal recipes, default to **`"CC_OTHER"` and `"CSC_OTHER_OTHER"`**. Only `uncraft = true` recipes may omit them (default `""`).
  - `difficulty` **defaults to `0`**, `duration_moves` **defaults to `100`**, `result_multiplier` **defaults to `1`**.
  - `autolearn` **defaults to `true`**! Set `autolearn = false` explicitly if players should learn it only from books.
  - `reversible` **defaults to `false`** (setting `disassembly_moves > 0` turns it on automatically).
- **Entry cap & `recoverable`**:
  - `Recipe:component_any(choices)` and `:tool_any(choices)` require **1–128** dense array entries.
  - Unlike `Requirement`, `Recipe` component entries support **`recoverable`** (boolean, **defaults to `true`**).
- Extras: `:proficiency(id, { required = false, time_multiplier = 1.5 })`, `:byproduct(item_id, count)`, and `:on_complete("handler_id")`.

### 5.3 Separate Disassembly Recipe (`uncraft = true`)

```lua
local uncraft_vest = content.Recipe {
    id = "my_vest_uncraft",
    result = "my_vest",
    uncraft = true,
    skill = "tailor",
    difficulty = 2,
    duration_moves = 1200,
}
uncraft_vest:component_any {
    { id = "kevlar_plate", count = 1 },
    { id = "rag", count = 4 },
}
uncraft_vest:quality("CUT", 1, 1)
content.add(uncraft_vest)
```

- **`uncraft = true`**: Registers in the disassembly table rather than the crafting menu, and lets you omit `category` / `subcategory`. Use `content.upsert_uncraft(uncraft_vest)` if other Mods should be able to replace it.

---

## 6. Construction Groups & Blueprints

Every construction entry belongs to a `ConstructionGroup` and describes its skill, starting terrain, and material requirements:

```lua
local group = content.ConstructionGroup { id = "my_build_beacon", name = "Build Cleanwater Beacon Base" }
content.upsert_construction_group(group)

local build = content.Construction {
    id = "my_constr_beacon",
    group = "my_build_beacon",
    category = "UTILITY",
    post_terrain = "t_concrete",
    duration_moves = 2000,
}
build:requires_skill("fabrication", 2)
build:pre_terrain("t_dirt")
build:precheck("check_empty")
build:using_requirement("my_req_wiring", 1)
content.add(build)
```

### What Each Line Does

- **`ConstructionGroup` + `upsert_construction_group`**: Lets multiple Mods add entries under one shared group without duplicate-ID errors. `name` defaults to `id`.
- **`Construction { ... }`**: `duration_moves` **defaults to `0`** and `activity_level` **defaults to `1.0`**. Chain `:pre_terrain`, `:precheck("check_empty")`, and `:using_requirement` to link the kit from Section 5.1.

---

## 7. Quick Comparison: `main.lua` Builders vs `*.data.lua` Static Files

| Aspect | `main.lua` Builders (Sections 1–6) | `*.data.lua` Static Definitions |
| --- | --- | --- |
| **Load stage** | Main script stage (validated per Mod, applied together) | Static data stage (ordered files, cached when purely static) |
| **Construction API** | `content.Construction { ... }` + chaining + `content.add` | `content.define_construction { ... }` |
| **Recipe API** | `content.Recipe` + `content.add` | **No** `define_recipe`; submit recipes in `main.lua` |
| **Inheriting pockets** | Pass `replace_pockets = true` with `copy_from` to clear parent pockets | Override fields explicitly or use `extend` |

> **Next steps:** Look up every field in the [Content API Dictionary](../reference/content.md), or continue to [Active Items, Effects, Mutations, CBMs, Spells & Tasks](active-items-buffs-and-tasks.md).
