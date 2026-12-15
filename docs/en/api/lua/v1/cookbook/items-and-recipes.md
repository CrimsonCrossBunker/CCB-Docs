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
source_fingerprint: c4a2fb6b53c2efa140ecebaa02ec52b608c8fa5e5196f0dd5dac606bc766bc43
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: bda11ed2883e22e7c5cfd18f5ff3d2f6835ffea078d158f4864f192583531671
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/items_and_tools.lua
- path: data/mods/Lua_First_Example/content/recipes_and_crafting.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/recipes_and_crafting.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.items-and-recipes%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.items-and-recipes%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook: Items, Weapons, Armor, Multi-Pocket Containers, Recipes & Construction

This guide demonstrates pure **Lua Platform v1** (`ccb.content`) authoring for melee weapons, layered armor, multi-pocket containers, crafting/uncrafting recipes, and construction blueprints. Every option and method below is verified against `data/lua/types/ccb_platform_v1.d.lua`.

---

## 1. Melee Weapons & Tools

Create an `ItemDefinition` with `ccb.content.Item`, chain physical metrics, melee damage, tool qualities, and flags, and stage it via `ccb.content.add(...)`:

```lua
local ccb = require("ccb")
local content = ccb.content

local vibro_blade = content.Item {
    id = "cb_vibro_utility_blade",
    name = content.plural_text("vibro utility blade", "vibro utility blades"),
    description = content.text("A compact high-frequency blade for field salvage and close defense."),
    symbol = "/",
    color = "c_light_cyan",
    category = "weapons",
    weapon_categories = { "SHORT_BLADES" },
    melee_accuracy = {
        grip = "weapon",
        length = "hand",
        surface = "line",
        balance = "good",
    },
}
vibro_blade:mass_grams(420)
vibro_blade:volume_ml(300)
vibro_blade:price_cents(4500)
vibro_blade:material("steel", 2)
vibro_blade:melee_damage("cut", 14)
vibro_blade:melee_damage("stab", 6)
vibro_blade:quality("CUT", 3)
vibro_blade:quality("BUTCHER", 18)
vibro_blade:flag("DURABLE_MELEE")
content.add(vibro_blade)
```

---

## 2. Armor & Multi-Pocket Containers

Enable armor metadata with `:armor { ... }`, append covered regions via `:armor_portion { ... }`, and attach multiple pockets in deterministic order using `:container_pocket`, `:magazine_pocket`, and `:file_storage_pocket`:

```lua
local ccb = require("ccb")
local content = ccb.content

local rig = content.Item {
    id = "cb_modular_field_rig",
    name = content.text("modular field rig"),
    description = content.text("An armored chest rig with a sealed fluid pocket, magazine slot, and data pouch."),
    symbol = "[",
    color = "c_dark_gray",
    category = "armor",
}
rig:mass_grams(1100)
rig:volume_ml(1800)
rig:price_cents(12000)
rig:material("kevlar", 2)
rig:material("plastic", 1)

rig:armor {
    warmth = 10,
    max_worn = 1,
}
rig:armor_portion {
    covers = { "torso" },
    encumbrance = 8,
    coverage = 85,
    materials = { "kevlar", "cotton" },
    material_thickness = 2.0,
    environmental_protection = 2,
}

-- 1) Standard storage pocket
rig:container_pocket {
    description = content.text("Main utility pouch"),
    max_volume_ml = 1500,
    max_weight_milligrams = 4000000,
    max_item_length_mm = 250,
    moves = 80,
    rigid = false,
}

-- 2) Watertight, sealable liquid pocket
rig:container_pocket {
    description = content.text("Sealed coolant bladder"),
    max_volume_ml = 500,
    max_weight_milligrams = 1000000,
    watertight = true,
    rigid = true,
    sealed_spoil_multiplier = 0.25,
}

-- 3) Ammunition magazine & electronic storage pockets
rig:magazine_pocket {
    description = content.text("Sidearm magazine slot"),
    ammo_capacities = { ["9mm"] = 15 },
    holster = true,
    rigid = true,
}
rig:file_storage_pocket {
    description = content.text("Diagnostics memory chip"),
    max_volume_ml = 50,
    max_weight_milligrams = 100000,
    memory_kb = 4096,
}

content.add(rig)
```

> **Inheritance Tip**: When patching an existing item with `copy_from = "parent_id"`, pass `replace_pockets = true` in the constructor options to clear inherited pockets before appending your own.

---

## 3. Recipes, Reusable Requirements, Proficiencies & Uncrafting

Compose `ccb.content.Requirement` and `ccb.content.Recipe` (set `uncraft = true` for disassembly recipes):

```lua
local ccb = require("ccb")
local content = ccb.content

local req_wiring = content.Requirement {
    id = "cb_req_field_wiring",
    name = "field wiring kit",
}
req_wiring:component_any {
    { id = "wire", count = 4 },
    { id = "cable", count = 4 },
}
req_wiring:tool_any {
    { id = "soldering_iron", charges = 10 },
}
content.add(req_wiring)

local craft_rig = content.Recipe {
    id = "cb_modular_field_rig",
    result = "cb_modular_field_rig",
    category = "CC_ARMOR",
    subcategory = "CSC_ARMOR_STORAGE",
    skill = "tailor",
    difficulty = 4,
    duration_moves = 3600,
    autolearn = true,
}
craft_rig:component_any {
    { id = "kevlar_plate", count = 2 },
    { id = "rag", count = 6 },
}
craft_rig:quality("SEW", 2, 1)
craft_rig:requirement("cb_req_field_wiring", 1)
craft_rig:proficiency("prof_tailoring_basic", { required = false, time_multiplier = 1.5 })
craft_rig:byproduct("scrap", 1)
content.add(craft_rig)

-- Reversible disassembly recipe
local uncraft_rig = content.Recipe {
    id = "cb_modular_field_rig_uncraft",
    result = "cb_modular_field_rig",
    uncraft = true,
    category = "CC_ARMOR",
    subcategory = "CSC_ARMOR_STORAGE",
    skill = "tailor",
    difficulty = 2,
    duration_moves = 1200,
    autolearn = true,
}
uncraft_rig:component_any {
    { id = "kevlar_plate", count = 1 },
    { id = "rag", count = 4 },
}
uncraft_rig:quality("CUT", 1, 1)
content.add(uncraft_rig)
```

To run Lua logic on craft completion, register a handler with `ccb.runtime.handler` and call `craft_rig:on_complete("handler_id")`.

---

## 4. Construction Groups & Constructions

Define a construction blueprint with `ccb.content.ConstructionGroup` (shared via `upsert_construction_group`) and `ccb.content.Construction`:

```lua
local ccb = require("ccb")
local content = ccb.content

local group = content.ConstructionGroup {
    id = "cb_build_field_beacon",
    name = content.text("Build Cleanwater Field Beacon"),
}
content.upsert_construction_group(group)

local build = content.Construction {
    id = "cb_constr_field_beacon",
    group = "cb_build_field_beacon",
    category = "UTILITY",
    pre_note = "Requires flat cleared ground.",
    post_terrain = "t_concrete",
    duration_moves = 2000,
}
build:requires_skill("fabrication", 2)
build:pre_terrain("t_dirt")
build:precheck("check_empty")
build:using_requirement("cb_req_field_wiring", 1)
content.add(build)
```

Inside ordered `*.data.lua` files, you can also use the declarative `ccb.content.define_construction { ... }` API.
