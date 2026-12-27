---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.recipes-and-construction
title: Recipes, Disassembly & Building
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
- data/mods/Lua_First_Example/content/recipes_and_crafting.lua
source_symbols:
- Requirement
- Recipe
- Construction
- CcbRecipesApi
- CcbCraftingApi
source_queries: []
source_fingerprint: b4342c5c7ac26c6c557c7ceb4d3886a895008b835afe54ed7a26d2feda27a662
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ab3ac81813f9521d2239c68ad4918ae3d9aa8c6d029eb324d8eae6a70b4f4967
prerequisites:
- mods.content-data-lua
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/recipes-and-construction/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/recipes-and-construction/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/recipes-and-construction/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/recipes-and-construction/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/recipes_and_crafting.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/recipes_and_crafting.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.recipes-and-construction%29%3A+&body=Document+ID%3A+mods.recipes-and-construction%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Recipes, Disassembly & Building

Crafting and construction turn scattered wasteland salvage into a cohesive progression loop: survivors gather components, assemble tool qualities, study technical manuals or disassemble salvaged gear to learn blueprints, and use the construction menu to turn bare ground into workbenches, walls, wired appliances, and vehicle frames.

This chapter covers reusable ingredient bundles with `ccb.content.Requirement`, crafting and disassembly definitions with `ccb.content.Recipe`, retiring and patching vanilla recipes, terrain, furniture, and appliance blueprints with `ccb.content.Construction`, and the three live runtime crafting services: `ccb.services.recipes`, `ccb.services.requirements`, and `ccb.services.crafting`.

## How Crafting and Construction Work

Before writing your first blueprint, keep five engine rules in mind regarding static content registration and live runtime execution:

- **Load-Time Validation and Atomic Rollback**: `ccb.content.Requirement`, `Recipe`, `ConstructionGroup`, and `Construction`—alongside ordered `.data.lua` declarations `ccb.content.define_construction` and `define_recipe_category`—register and validate during Mod data loading. Referencing an unknown item ID, invalid skill level, or non-positive count raises a load diagnostic and cleanly rolls back that candidate without corrupting the native recipe dictionary.
- **Explicit Recipe IDs Instead of Implicit Suffixes**: Legacy JSON recipes relied on an implicit `id_suffix` concatenated onto `result`. In CCB Lua, every `ccb.content.Recipe` takes an explicit, globally unique `id` alongside `result`. When multiple recipes produce the same item (such as `"water_clean"`), simply give each recipe a descriptive suffixed `id`—for example `"my_mod_water_clean_solar"` and `"my_mod_water_clean_chemical"`—pointing at `result = "water_clean"`.
- **Move Points vs Duration Strings**: `Recipe` and programmatic `Construction` builders express base time in integer move points via `duration_moves` (`100` moves = `1` turn = `1` second at base speed `100`; `6000` moves = `1` minute). Ordered `.data.lua` calls to `define_construction` accept human-readable duration strings such as `"6 m"` or `"2 h"`.
- **Crafting Inventory Reach**: During runtime availability checks and crafting activities, the engine automatically aggregates the character's **crafting inventory**, combining worn/carried items with reachable nearby floor tiles, workbenches, and vehicle cargo spaces.
- **Explicit Handles and Result Envelopes**: Every function in `ccb.services.recipes`, `requirements`, and `crafting` requires an explicit live `GameHandle` (verify `character:is_valid()` first; no call silently falls back to the avatar), typed `GameId` tokens (`ccb.services.types.id(...)`), and `res.ok` checks before reading `res.value`.

## Reusable Ingredient and Tool Bundles

When a dozen electronics recipes or construction stages all require "any welding tool + solder + a fine bolt-turning tool quality," avoid pasting the same lists everywhere. Package shared tool qualities, tools, and consumables once into `ccb.content.Requirement`, then reference that bundle with a multiplier from recipes, crafting stages, constructions, or wound treatments.

### Defining and Merging Requirements

Across `Requirement` and `Recipe`, tool and component lists follow a strict **"AND across calls, OR within an array"** rule: each call to `:quality_any`, `:tool_any`, or `:component_any` adds a mandatory group that must be satisfied, while entries inside a single `*_any` array act as interchangeable alternatives.

```lua
local ccb = require("ccb")

-- Define a reusable field-welding bundle that recipes can scale by a multiplier
local weld_req = ccb.content.Requirement {
    id = "req_cleanwater_field_welding",
    name = ccb.content.text("field leak-proof welding supplies"),
}
-- Quality requirement: at least 1 tool with FINE_BOLT level 1 nearby (not consumed)
weld_req:quality("FINE_BOLT", 1, 1)
-- Interchangeable tools (OR): consume 15 welder charges or 25 soldering iron charges
weld_req:tool_any {
    { id = "welder", charges = 15 },
    { id = "soldering_iron", charges = 25 },
}
-- Interchangeable components (OR): consume 2 scrap metal or 1 steel chunk
weld_req:component_any {
    { id = "scrap", count = 2 },
    { id = "steel_chunk", count = 1 },
}
ccb.content.add(weld_req)
```

Key `ccb.content.Requirement` builder methods and patching helpers:

| Method or Function | Parameters and Defaults | Behavior and Notes |
| --- | --- | --- |
| `ccb.content.Requirement(opts)` | `id?` (`string`, omit for inline builders), `name?` (singular text; `plural_text` is rejected) | Creates a named reusable requirement or an unnamed inline requirement for `Construction`. |
| `:quality(id, level, count)` | `id` tool quality ID, `level` positive integer, `count` positive tool count | Requires `count` tools providing at least `level` of quality `id`; tools are never consumed. |
| `:quality_any(choices)` | `{ { id, level = 1, count = 1 }, ... }` nonempty dense array | Satisfied when the crafter has any one of the listed tool qualities. |
| `:tool(id, count, requirement?)` | `id` item ID, `count` instances, `requirement` default `false` | Requires non-consumed tool instances; pass `requirement = true` to expand another `Requirement` ID (`LIST` semantics). |
| `:tool_charges(id, charges, requirement?)` | `id` tool ID, `charges` positive integer consumed | Deducts battery, fuel, or ammo charges from the tool during crafting. |
| `:tool_any(choices)` | `{ { id, count = 1, charges?, requirement? }, ... }` | Interchangeable tool alternatives; set `charges` for charge consumption or `count` for non-consumed presence. |
| `:component(id, count, requirement?)` | `id` item ID, `count` consumed, `requirement` default `false` | Adds a single mandatory ingredient consumed by crafting. |
| `:component_any(choices)` | `{ { id, count = 1, requirement? }, ... }` | Up to 128 interchangeable ingredient alternatives for one component slot. |
| `ccb.content.edit_requirement(id)` | Requirement `id` staged earlier by this Mod | Clones a requirement staged earlier in the same load candidate for mutation, followed by `ccb.content.edit`. |
| `ccb.content.merge_requirement(def, alt?)` | `def` primary builder, `alt?` unnamed alternatives builder | Creates or updates a requirement in Mod load order: nonempty groups on `def` replace existing groups, while `alt` appends new OR choices by group index onto vanilla requirements. |

## Crafting Recipes and Multi-Stage Steps

With shared requirements ready, use `ccb.content.Recipe` to define recipes shown in the crafting menu (bound to `&` by default). If your Mod introduces a brand-new top-level crafting tab, register its `CC_*` category and `CSC_*` subcategories first with `ccb.content.RecipeCategory` or `ccb.content.define_recipe_category` in `.data.lua`.

### Core Recipe Options and Result Packaging

The example below registers a chemical purification recipe that outputs four servings of clean water sealed inside a plastic bottle:

```lua
local ccb = require("ccb")
-- Register a lab-grade water purification recipe; suffix the id for alternate routes
local filter_recipe = ccb.content.Recipe {
    id = "cleanwater_reagent_pack_lab",
    result = "water_clean",
    category = "CC_CHEM",
    subcategory = "CSC_CHEM_CHEM",
    skill = "cooking",
    difficulty = 3,
    -- 18000 move points equals 3 minutes at speed 100; activity_level 1.0 is light exertion
    duration_moves = 18000,
    activity_level = 1.0,
    autolearn = true,
    container = "bottle_plastic",
    sealed = true,
}
-- Produce 4 servings per craft and mark charcoal as non-recoverable on disassembly
filter_recipe:result_charges(4)
filter_recipe:component_any { { id = "water", count = 4 } }
filter_recipe:component("charcoal", 6, false, false)
ccb.content.add(filter_recipe)
```

Common `RecipeDefinitionOptions` fields and defaults:

| Field | Type and Default | Meaning and Edge Cases |
| --- | --- | --- |
| `id` | `string` (required) | Stable recipe ID. Append a descriptive suffix (such as `_forge` or `_solar`) when multiple recipes craft the same `result`. |
| `result` | `string` (optional) | Produced item ID. Omit only for named completion-handler recipes (`name` + `scripted_output = true` + `:on_complete`). |
| `result_multiplier` | `integer` (default `1`) | Positive multiplier for whole produced items; for charge-counted outputs, call `:result_charges(n)` to set servings per craft. |
| `category` / `subcategory` | `string` | Native crafting tab (`"CC_WEAPON"`, `"CC_FOOD"`, `"CC_CHEM"`, `"CC_OTHER"`) and matching `CSC_*` subcategory. |
| `skill` / `difficulty` | `string` / `integer` | Primary skill ID (`"fabrication"`, `"cooking"`, `"firstaid"`) and difficulty from `0` up to the native skill cap. |
| `duration_moves` | `integer` (non-negative) | Base crafting time in move points (`100` moves = `1` standard turn). Also settable via `:duration_moves(moves)`. |
| `activity_level` | `number` (positive) | Native physical exertion multiplier controlling weariness and calorie burn during crafting. |
| `autolearn` / `never_learn` | `boolean` (default `false`) | `autolearn = true` unlocks automatically at `difficulty`; `never_learn = true` blocks memorization (reference-book only). |
| `reversible` / `disassembly_moves` | `boolean` / `integer` | `reversible = true` enables disassembly using recoverable components; a positive `disassembly_moves` implies `reversible` with an explicit uncraft duration. |
| `contained` / `container` / `sealed` | `boolean` / `string` / `boolean` | `contained = true` wraps in the result's default container; `container` picks an explicit item ID; `sealed` defaults to `true`. |
| `character_resources` | `{ mana?, stamina? }` | Optional non-negative native mana or stamina cost charged through crafting progress. |
| `practice` | `boolean \| RecipePracticeOptions` | Configures a skill-training practice recipe via `{ min_difficulty, max_difficulty?, skill_limit? }`. |

### Learning Paths, Proficiencies, Byproducts and Batching

Advanced recipes frequently require secondary skills and minimum stats, appear inside technical manuals, apply time or skill penalties when a proficiency is missing, discount large batch runs, and drop extra byproducts:

```lua
local ccb = require("ccb")
local adv = ccb.content.Recipe {
    id = "cleanwater_membrane_cartridge",
    result = "water_purifier",
    category = "CC_ELECTRONIC",
    subcategory = "CSC_ELECTRONIC_PARTS",
    skill = "electronics",
    difficulty = 4,
    duration_moves = 36000,
    disassembly_moves = 9000,
}
-- Reuse the shared welding bundle at 2x cost, plus secondary skill and stat gates
adv:requirement("req_cleanwater_field_welding", 2)
adv:requires_skill("mechanics", 2):requires_stat("intelligence", 9)
-- Book learning, disassembly discovery, and proficiency penalties when unpracticed
adv:book("manual_electronics", 3):learn_by_disassembly("electronics", 4)
adv:proficiency("prof_plasticworking", { time_multiplier = 1.5, skill_penalty = 1.0 })
-- Batch savings: up to 50% time reduction at batch size 10, plus 2 plastic scrap byproducts
adv:batch_discount(50, 10):byproduct("plastic_chunk", 2)
ccb.content.add(adv)
```

Chained `RecipeDefinition` progression and production methods:

- **Skill, Stat, and Shared Requirement Gates**:
    - `:requires_skill(skill_id, level)`: Adds a secondary skill requirement. To require multiple skill thresholds for automatic learning instead of `autolearn = true`, call `:learn_automatically(skill_id, level)` for each required skill.
    - `:requires_stat(name, minimum)`: Requires a minimum primary stat (`"strength"`, `"dexterity"`, `"intelligence"`, or `"perception"`; pass `0` to clear).
    - `:requirement(requirement_id, multiplier)`: Imports a registered `Requirement` scaled by a positive integer `multiplier`.
- **Books, Disassembly Discovery, and Proficiencies**:
    - `:book(item_id, skill_level?, options?)`: Lists this recipe inside an existing book item. Omit `skill_level` to use the native book/recipe default; `options` accepts `{ name = ..., hidden = true }` (hidden recipes stay secret until the reader meets the level threshold).
    - `:learn_by_disassembly(skill_id, level)`: Teaches the crafting recipe when a character with at least `level` in `skill_id` disassembles the result item.
    - `:proficiency(prof_id, options?)`: Attaches a crafting proficiency. `options` supports `required` (`true` forbids crafting without it), `time_multiplier`, `skill_penalty`, `learning_time_multiplier`, and `max_experience_turns`.
- **Batch Time Savings, Byproducts, Multi-Stage Steps, and Callbacks**:
    - `:batch_discount(maximum_percent, at_batch)` and `:batch_setup(setup_moves, max_batch?)`: Replace legacy JSON `batch_time_factors`. `:batch_discount` scales up to `maximum_percent`% time savings at `at_batch` units, while `:batch_setup` amortizes fixed `setup_moves` across up to `max_batch` units.
    - `:byproduct(item_id, count)` and `:byproducts_from_group(item_group_id)`: Spawns fixed byproduct items or rolls an item group per crafted unit.
    - `:step(options)`: Appends a multi-stage crafting phase with its own `name`, `duration_moves`, `activity_level`, `tools`, and `qualities`—including unattended boiling or fermentation stages via `attention = "unattended"`, `max_time_turns`, and `grace_period_turns`.
    - `:on_complete(handler_id)`: Invokes a named `ccb.runtime.handler` callback upon craft completion.

## Disassembly Recipes and Patching Vanilla

Setting `reversible = true` works well when disassembling an item yields its exact crafting inputs, but many looted pre-Cataclysm artifacts have no crafting recipe at all—or yield different salvage parts than raw fabrication ingredients. CCB provides dedicated uncraft definitions along with load-order-safe helpers to retire or edit recipes.

### Standalone Disassembly Definitions

Passing `uncraft = true` to `ccb.content.Recipe` stages the definition into the native **uncraft dictionary** rather than the crafting menu. Here `result` names the **item being disassembled**, `:component` / `:component_any` lists the **recovered items produced on disassembly**, and `:quality` / `:tool_any` specifies tools required to take it apart:

```lua
local ccb = require("ccb")

-- Define an explicit disassembly blueprint for a looted capacitor cell (uncraft = true)
local cell_uncraft = ccb.content.Recipe {
    id = "lua_first_cleanwater_cell_uncraft",
    result = "lua_first_cleanwater_cell",
    uncraft = true,
    skill = "electronics",
    difficulty = 1,
    -- Disassembly takes 600 move points (6 seconds at base speed 100)
    duration_moves = 600,
}
-- Require a level-1 screwdriver quality tool nearby
cell_uncraft:quality("SCREW", 1, 1)
-- Recover both 1 scrap metal and 1 electronic scrap upon disassembly
cell_uncraft:component("scrap", 1)
cell_uncraft:component("e_scrap", 1)
-- Use upsert_uncraft so our definition cleanly overrides any earlier Mod's uncraft entry
ccb.content.upsert_uncraft(cell_uncraft)
```

Three important details when authoring disassembly rules:

- **Non-Recoverable Consumables on Reversible Crafts**: On an ordinary crafting recipe with `reversible = true`, pass `recoverable = false` (default is `true`) as the fourth argument to `:component(id, count, req, recoverable)`—or inside a `:component_any` entry—for glue, charcoal, or water so disassembly never refunds consumed fuel or adhesives.
- **`ccb.content.add` vs `ccb.content.upsert_uncraft`**: Use `ccb.content.add` for brand-new items introduced by your Mod. When overriding disassembly yields for a vanilla item or an item shared across optional Mods, call `ccb.content.upsert_uncraft(definition)` so nonempty requirement groups replace the earlier uncraft definition cleanly.
- **Categories Are Optional**: Standalone `uncraft = true` definitions do not appear in crafting tabs, so `category` and `subcategory` can be omitted.

### Retiring Vanilla Recipes and Editing Staged Recipes

Total-conversion and balance Mods often need to disable vanilla recipes or refine recipes staged earlier in their own load sequence:

```lua
local ccb = require("ccb")

-- Retire a vanilla recipe in Mod load order while preserving its ID and result for savegame lookup
ccb.content.retire_recipe("cudgel", "cudgel")

-- Clone a recipe staged earlier by this same Mod, append a chemistry tool quality, and commit
local patched = ccb.content.edit_recipe("cleanwater_reagent_pack_lab")
patched:quality("CHEM", 2, 1)
ccb.content.edit(patched)
```

Keep the ownership boundary between these two helpers clear:

- **Retiring Vanilla or Earlier-Mod Recipes with `ccb.content.retire_recipe(id, result)`**: Pass the exact recipe ID and its associated result item ID. Retiring marks the recipe obsolete (hiding it from crafting menus and autolearn pools) while keeping its ID valid for in-progress savegame activities and native lookups. To rebalance a vanilla recipe's ingredients or difficulty, call `retire_recipe` on the vanilla ID and register your replacement `ccb.content.Recipe` under a new Mod-prefixed `id` pointing to the same `result`.
- **Mutating Same-Mod Staged Recipes with `ccb.content.edit_recipe(id)`**: Clones a recipe staged earlier **by this same Mod** in the current load transaction so optional sub-modules can append books, proficiencies, or tool qualities, then commits the modified builder via `ccb.content.edit(patched)`. Calling `edit_recipe` on a recipe owned by vanilla or another Mod raises an ownership error.

## Terrain, Furniture and Appliance Blueprints

When players build stationary workbenches, reinforced walls, wired solar panels, or new vehicle frames directly onto map tiles, they use the **construction menu** (opened with `*` by default).

### Construction Groups and Declarative Blueprints

The construction UI organizes entries in two tiers: `ConstructionCategory` controls top-level filter tabs (you can target vanilla tabs like `"CONSTRUCT"`, `"FURN"`, `"APPLIANCE"`, `"REPAIR"`, `"DIG"`, `"OTHER"`, or define new tabs via `ccb.content.ConstructionCategory`), while `ConstructionGroup` defines the player-visible menu entry (such as "Build Cleanwater Workbench"). Multiple sequential stages can share one `group`—for instance digging a pit first and pouring concrete second—and the engine automatically picks the stage matching the target tile's `pre_terrain`.

In `.data.lua` files, pair a registered `ConstructionGroup` with declarative `ccb.content.define_construction` entries:

```lua
local ccb = require("ccb")

-- Declare a 20-minute furniture construction blueprint inside an ordered .data.lua file
ccb.content.define_construction {
    id = "constr_cleanwater_bench",
    group = "build_cleanwater_bench",
    category = "FURN",
    required_skills = { { "fabrication", 2 }, { "mechanics", 1 } },
    -- Ordered .data.lua accepts human-readable duration strings with units
    duration = "20 m",
    activity_level = "MODERATE_EXERCISE",
    -- Require an unobstructed tile ("check_empty") with the "FLAT" surface flag
    pre_checks = "check_empty",
    pre_flags = "FLAT",
    post_terrain = "f_cleanwater_bench",
    qualities = { { { id = "HAMMER", level = 2 }, { id = "WRENCH", level = 1 } } },
    components = {
        { { "2x4", 4 }, { "plank", 4 } },
        { { "pipe", 2 } },
        { { "nail", 12, "LIST" } },
    },
}
```

Key `define_construction` (`StaticConstructionOptions`) fields:

| Field | Type | Purpose and Common Values |
| --- | --- | --- |
| `id` / `group` | `string` (required) | Unique stage `id` and `ConstructionGroup` ID displayed in the `*` menu. |
| `category` | `string` (optional) | Construction tab ID such as `"FURN"`, `"CONSTRUCT"`, `"APPLIANCE"`, or `"OTHER"`. |
| `required_skills` | `{ { skill_id, level }, ... }` | Multi-skill requirements; single-skill entries may also use `skill` and `difficulty`. |
| `duration` / `activity_level` | `string` | Duration string with unit (`"15 m"`, `"1 h"`) and exertion name (`"LIGHT_EXERCISE"`, `"MODERATE_EXERCISE"`). |
| `pre_terrain` / `post_terrain` | `string \| string[]` / `string` | Required starting terrain/furniture IDs (`t_*` or `f_*`) and resulting terrain/furniture ID placed on completion. |
| `pre_flags` / `post_flags` | `string \| string[]` | Required tile flags before building (e.g. `"FLAT"`, `"DIGGABLE"`, or `{ flag = "...", force_terrain = true }`) and flags applied afterward. |
| `pre_checks` | `string \| string[]` | Built-in placement validators such as `"check_empty"`, `"check_support"`, or `"check_deconstruct"`. |
| `qualities` / `tools` / `components` | 2D alternative arrays | Outer array entries are mandatory groups (AND); inner array entries are interchangeable alternatives (OR). |
| `using_requirements` | `string \| array` | Reuses registered `Requirement` IDs with multipliers, e.g. `{ { "req_cleanwater_field_welding", 1 } }`. |
| `byproducts` | `string \| array` | Item group ID or explicit item drop table spawned upon completion. |
| `pre_note` / `dark_craftable` | `string \| LocalizedText` / `boolean` | Note displayed beside requirements; `dark_craftable = true` allows building without light. |

### Appliances, Vehicle Frames and Chained Builders

Beyond walls and static furniture, CCB's construction system handles **power-grid appliance installation** and **new vehicle frame placement**; you can also assemble blueprints programmatically in `main.lua` using `ccb.content.Construction`:

```lua
local ccb = require("ccb")
-- Register a shared construction menu group safe across optional Mods
ccb.content.upsert_construction_group(ccb.content.ConstructionGroup {
    id = "place_cleanwater_appliance",
    name = ccb.content.text("Install Cleanwater High-Pressure Pump"),
})
-- Build an inline unnamed Requirement and attach it to a Construction builder (36000 moves = 6 min)
local inline_req = ccb.content.Requirement {}
inline_req:quality("WRENCH", 1, 1):component("water_purifier", 1)
local build_pump = ccb.content.Construction {
    id = "constr_cleanwater_pump_inline",
    group = "place_cleanwater_appliance",
    category = "APPLIANCE",
    post_terrain = "f_cleanwater_bench",
    requirements = inline_req,
    duration_moves = 36000,
    activity_level = 1.0,
}
build_pump:requires_skill("mechanics", 2):precheck("check_empty"):pre_flag("FLAT")
ccb.content.add(build_pump)
```

Choose the right placement pattern for furniture, appliances, and vehicles:

- **Wiring Base Power-Grid Appliances via Construction**: In `.data.lua` `define_construction`, set `category = "APPLIANCE"`, `components = { { { "your_appliance_item_id", 1 } } }`, `pre_checks = "check_empty"`, and `completion_actions = "done_appliance"` (omitting `post_terrain`). Completing the build spawns a live grid appliance connectable to base batteries, solar arrays, and cables.
- **One-Key Item Deployment from Inventory**: For fold-out camp furniture or portable appliances activated directly from inventory with `a` rather than the `*` menu, attach `item:deploy_furniture("f_your_furniture")` or `item:deploy_appliance("your_base_item")` on the item definition (see [Adding Items, Recipes & Monsters](content-data-lua.md)).
- **Starting a New Vehicle Chassis**: Set `vehicle_start = true` in `define_construction` alongside the built-in vehicle-start completion action so players can lay down a initial frame on an empty tile and continue adding parts in the vehicle interaction UI.

## Runtime Recipe Queries, Requirement Checks and Crafting

Interactive workshop terminals, quest rewards that unlock secret blueprints, and automated camp tools often need to inspect or mutate recipe knowledge, diagnose missing ingredients, or kick off a crafting batch during live gameplay. Three runtime services divide these responsibilities cleanly: `ccb.services.recipes`, `ccb.services.requirements`, and `ccb.services.crafting`.

### Querying and Teaching Character Recipes

`ccb.services.recipes` inspects registered recipes, evaluates per-character craftability, and mutates a character's permanently memorized recipe set:

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_grant_blueprint", function(context)
    local actor = context.character
    -- Always validate live entity handles before invoking runtime services
    if not actor or not actor:is_valid() then
        return 0
    end
    local rec_id = ccb.services.types.id("recipe", "cleanwater_membrane_cartridge")
    local known_res = ccb.services.recipes.knows(actor, rec_id)
    if known_res.ok and not known_res.value then
        -- Permanently teach the recipe (honoring native never_learn restrictions)
        local learn_res = ccb.services.recipes.learn(actor, rec_id)
        if learn_res.ok and learn_res.value.changed then
            context:message("You decode the data chip and memorize the membrane cartridge blueprint!", "good")
            return 1
        end
    end
    context:message("You already know this cartridge blueprint by heart.", "info")
    return 0
end)
```

Complete `ccb.services.recipes` method reference:

| Function Signature | Key Arguments and Filters | Return Value (`CcbResult` or `boolean`) |
| --- | --- | --- |
| `recipes.get(character, id, batch?)` | `id` is `GameId<recipe>`, `batch` defaults to `1` | `value` is a detached recipe snapshot containing `result`, `difficulty`, `time`, `books`, `proficiencies`, and `availability` (`known`, `has_required_skills`, `has_required_proficiencies`, `has_materials`, `has_morale`, `craftable`, `startable`). |
| `recipes.list(character, options?)` / `recipes.all(character, options?)` | `options`: `offset`, `limit`, `batch`, `known`, `craftable`, `include_obsolete`, `skill` (`GameId<skill>`), `result` (`GameId<item>`), `flag` | `value` is a bounded `CcbRecipePage` (`items`, `total`, `returned`, `has_more`). Call `recipes.limits()` to inspect pagination bounds. |
| `recipes.by_skill(skill, character, opts?)` | `skill` is `GameId<skill>` (passed first) | Returns a paginated `CcbRecipePage` filtered by primary crafting skill. |
| `recipes.by_flag(flag, character, opts?)` | `flag` is a recipe flag string | Paginates recipes carrying `flag`; call `recipes.has_flag(id, flag)` for a direct `boolean` flag test. |
| `recipes.knows(character, id)` | Queries permanent learned memory | `value` is `true` only if memorized (temporary access from a nearby book returns `false`). |
| `recipes.learn(character, id)` / `recipes.forget(character, id)` | Teaches or forgets one recipe | `value` is `{ changed = boolean, known = boolean }`. Recipes flagged `never_learn` stay unlearned. |
| `recipes.forget_category(character, category, subcategory?)` | `category` is `GameId<crafting_category>` | Forgets all memorized recipes in a category (or `CSC_*` subcategory), returning `forgotten_count`, `known_before`, and `known_after`. |

> [!TIP]
> Building a mystery schematic scroll that teaches one random unlearned recipe from a curated pool? Call `ccb.services.progression.grant_random_missing(character, "recipe", { rec_id_1, rec_id_2, ... })` to pick and grant a missing entry in one deterministic draw.

### Validating Ingredients and Starting Crafts

To check whether a character's reachable crafting inventory satisfies every tool quality, tool charge, and ingredient for a given batch—and then start the native crafting activity—pair `ccb.services.requirements` with `ccb.services.crafting`:

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_auto_craft_batch", function(context)
    local avatar = ccb.services.handles.avatar()
    -- crafting.start only operates on the live avatar handle
    if not avatar or not avatar:is_valid() then return 0 end
    local rec_id = ccb.services.types.id("recipe", "cleanwater_reagent_pack_lab")
    -- Inspect tools, components, skills, and proficiencies for a batch of 3 units
    local req_res = ccb.services.requirements.for_recipe(avatar, rec_id, 3)
    if not req_res.ok or not req_res.value.can_make then
        local missing = req_res.ok and req_res.value.missing_text or "unknown supplies"
        context:message("Missing tools or ingredients for batch synthesis:\n" .. missing, "warning")
        return 0
    end
    -- Start a native batch of 3 units; false stops after this batch finishes
    local start_res = ccb.services.crafting.start(avatar, rec_id, 3, false)
    if start_res.ok and start_res.value.craft_activity_active then
        context:message("The lab bench begins synthesizing three reagent packs!", "good")
    end
    return 0
end)
```

Essential contracts for `ccb.services.requirements` and `ccb.services.crafting`:

- **`requirements.get(character, requirement_id, batch?)`**: Evaluates a standalone registered `Requirement` against `character`'s crafting inventory (note that `requirement_id` is a plain `string` such as `"req_cleanwater_field_welding"`, returning `value = nil` if unregistered). The snapshot provides `can_make`, formatted `all_text` and `missing_text`, and detailed `tools`, `qualities`, and `components` group pages where each group reports `satisfied` and each alternative reports `available` plus batch-scaled `count_for_batch`.
- **`requirements.for_recipe(character, recipe_id, batch?)`**: Takes a `GameId<recipe>` and optional `batch` (`1..1000`, default `1`). In addition to all material/tool fields above, it reports `has_required_skills`, `has_required_proficiencies`, and `deduped_alternative_count`. Use `requirements.list(character, options?)` and `requirements.limits()` for paginated enumeration.
- **`crafting.start(character, recipe_id, batch?, continue_while_possible?)`**:
    - **Avatar Handle Only**: `character` must be the exact live avatar handle (`ccb.services.handles.avatar()`). Assign follower or camp NPC tasks through `ccb.services.activities.assign_npc_job` instead.
    - **Batching and Continuous Crafting**: `batch` accepts `1..1000` (default `1`); `continue_while_possible` defaults to `false` and repeats crafting automatically while supplies last when `true`.
    - **Inspect `craft_activity_active`**: When multiple valid component alternatives exist in reach, the native component chooser may prompt the player. If the player cancels that prompt, `start_res.ok` is still `true`, while `start_res.value.craft_activity_active` will be `false`—always check `craft_activity_active` before assuming the craft began.

## Related Tutorials and API Reference

- Foundational Data Authoring: [Adding Items, Recipes & Monsters](content-data-lua.md) · Patching Vanilla Content: [Editing Vanilla & Localization](editing-vanilla-and-i18n.md)
- Equipment and Consumable Chapters: [Weapons, Guns & Ammo](weapons-guns-and-ammo.md) · [Armor & Pockets](armor-and-pockets.md) · [Food, Medicine, Needs & Wounds](food-medicine-and-wounds.md)
- Map Furniture and Camp Construction: [Local Map & Mapgen](local-map-and-mapgen.md) · [NPCs, Factions & Camps](npcs-factions-and-camps.md)
- API Dictionary Volumes: [Content Builders Reference](../api/lua/v1/reference/content.md) · [Items, Inventory, Crafting & Trade Services](../api/lua/v1/reference/services-items.md) · [Characters, Needs, Skills & Effects Services](../api/lua/v1/reference/services-characters.md)
