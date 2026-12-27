---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.editing-vanilla-and-i18n
title: Editing Vanilla & Localization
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
- data/lua/reference/ccb_platform_api_v1.json
- src/scripting/lua_platform/runtime/transaction_lifecycle.cpp
source_symbols:
- edit_item
- upsert_item
- retire_recipe
- plural_text
- CcbPlatformTextApi
source_queries: []
source_fingerprint: 2ca636ca97b2aa3fe3e8cfdf7f78d52b9dbe73745d39febbcf0cf25447783e45
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e3841846c3df17672835eb39d6d956768fbed0610aa05e2c0e7a7f0362f432c9
prerequisites:
- mods.layout-and-loading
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/editing-vanilla-and-i18n/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/editing-vanilla-and-i18n/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/editing-vanilla-and-i18n/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/editing-vanilla-and-i18n/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: src/scripting/lua_platform/runtime/transaction_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/runtime/transaction_lifecycle.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.editing-vanilla-and-i18n%29%3A+&body=Document+ID%3A+mods.editing-vanilla-and-i18n%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Editing Vanilla & Localization

Few Mods build an entire game from scratch. Most real-world projects forge lighter alloy variants from vanilla tools, add new resistances to existing zombies, inject loot into vanilla item groups, retire an unbalanced base recipe, and ship clean translations so players can enjoy the Mod in Simplified Chinese, English, or any other supported locale.

Copying entire vanilla definitions verbatim makes your Mod brittle across upstream balance updates and causes hard collisions whenever two Mods touch the same ID. This chapter covers prototype inheritance (`copy_from`), CCB's ownership-aware patching and registration verbs (`edit_*`, `replace`, `upsert_*`, `extend_*`, and `retire_recipe`), and the complete localization pipeline from static `LocalizedText` markers and runtime `gettext` lookups to `.pot` extraction and `.mo` packaging.

## How Inheritance, Patching, and Localization Work

Four engine guarantees shape every content patch and localized string in CCB:

- **Deterministic load-order resolution**: Every inheritance chain and override applies strictly in the topological `active_mod_order` resolved from `mod.lua`. Listing `"ccb"` (or another parent Mod) in `dependencies` guarantees its definitions exist before your patches run.
- **Omit to inherit, supply to overwrite**: On any `copy_from` draft or patch, **omitted** fields preserve the parent's values (including the parent's deferred `LocalizedText` objects), while **explicitly supplied** values (even explicit defaults or plain strings) overwrite the parent field and enter the static content fingerprint.
- **Deferred static markers vs live catalog lookups**: Static content builders accept immutable `LocalizedText` objects created with `ccb.content.text` and `ccb.content.plural_text`, which re-translate automatically whenever the UI language changes. Inside active callbacks after `world_ready`, `ccb.services.translate`, `translate_plural`, `format`, and `ccb.services.text.expand_for` query the live catalog on demand.
- **Fail-closed atomic rollback**: Missing `copy_from` parents, `replace` calls targeting nonexistent IDs, or passing plural text into singular-only `description` fields abort and roll back the entire candidate transaction cleanly.

## Inheriting Prototypes with Copy From

When a new item, monster, or spell shares most of its behavior with an existing prototype, `copy_from` (optionally paired with `abstract = true` base templates that never spawn in the world) keeps your code concise and resilient to upstream changes.

### Deriving Items with Proportional and Additive Changes

Passing `copy_from = "parent_item_id"` to `ccb.content.Item` in `main.lua` inherits every unmentioned pocket, armor layer, flag, quality, and price from the parent. Instead of hardcoding fragile recalculated numbers, chain `:adjust_measurements`, `:adjust_melee_damage`, `:adjust_quality`, and density-aware `:replace_material` calls:

```lua
local ccb = require("ccb")

-- Derive a high-carbon tactical prybar from vanilla "crowbar", inheriting volume and base qualities
local prybar = ccb.content.Item {
    id = "cleanwater_tactical_prybar",
    copy_from = "crowbar",
    name = ccb.content.plural_text("tactical prybar", "tactical prybars", "cleanwater_item"),
    description = ccb.content.text("A weight-relieved high-carbon steel prybar.", "cleanwater_desc"),
    color = "dark_gray",
}
-- Scale mass to 85% (truncated to integer mg) and add 2500 cents (+$25.00) to pre-Cataclysm price
prybar:adjust_measurements {
    mass_milligrams = { factor = 0.85 },
    price_cents = { offset = 2500 },
    melee_to_hit = { offset = 1 },
}
-- Multiply bash melee damage by 1.15 then add +2 flat bash, and bump inherited PRY quality by +1
prybar:adjust_melee_damage { factors = { bash = 1.15 }, bonuses = { bash = 2 } }
prybar:adjust_quality("PRY", 1)
-- Swap regular steel for high-carbon steel, scaling mass automatically by material density ratio
prybar:replace_material("steel", "hc_steel")
ccb.content.add(prybar)
```

In ordered `*.data.lua` files, `ccb.content.define_item` expresses additive, subtractive, proportional, and flat delta rules declaratively through its `inheritance` table (`add`, `remove`, `scale`, `offset`):

```lua
local ccb = require("ccb")

-- Register a non-spawning abstract vest template in *.data.lua using abstract = true
ccb.content.define_item {
    id = "cleanwater_vest_base",
    abstract = true,
    name = ccb.content.plural_text("cleanwater vest", "cleanwater vests", "cleanwater_item"),
    symbol = "[",
    color = "cyan",
    mass = "900 g",
    volume = "2500 ml",
    price = "60 USD",
    flags = { "STURDY", "WATER_FRIENDLY" },
}

-- Inherit the abstract template, scale mass and price by 1.2x, add +15 warmth, and append BELTED
ccb.content.define_item {
    id = "cleanwater_winter_vest",
    copy_from = "cleanwater_vest_base",
    name = ccb.content.plural_text("insulated cleanwater vest", "insulated cleanwater vests", "cleanwater_item"),
    inheritance = { scale = { mass = 1.2, price = 1.2 }, offset = { warmth = 15 }, add = { flags = { "BELTED" } } },
}
```

Evaluation order, units, and validation boundaries for item adjustments:

- **Deterministic application order**: On `ItemDefinition`, CCB resolves the `copy_from` base measurements (or explicit `mass_grams` / `volume_ml` overrides) first, applies `:adjust_measurements` next (truncating scaled floats to integer native units), and runs `:replace_material(original, replacement)` density-ratio mass adjustments **last** in call order.
- **`factor` vs `offset` mutual exclusion**: `:adjust_measurements` supports `mass_milligrams` (`mg`), `volume_ml` (`ml`), `longest_side_mm` (`mm`), `price_cents` (`cents`), `price_postapoc_cents` (`cents`), and `melee_to_hit`. Each subtable must specify **either** a positive multiplier `factor` **or** an integer delta `offset` — supplying both or neither raises a load-time error.
- **Melee multipliers before flat bonuses**: `:adjust_melee_damage { factors = ..., bonuses = ... }` runs after any explicit `:melee_damage(...)` calls, multiplying each damage type by `factors` (default `1`) before adding `bonuses` (default `0`) with native melee rounding.
- **Quality level offsets**: `:adjust_quality(id, level_offset)` shifts an inherited or staged tool quality level by a signed integer while preserving its crafting speed multiplier.

### Clearing Inherited Lists and Flags

Inherited prototypes often carry battery pockets, activation menus, techniques, or flags that do not belong on your derived item. Never pass empty strings like `:flag("")` — use the dedicated reset methods and constructor flags instead:

```lua
local ccb = require("ccb")

-- Derive an inert display shell from vanilla "heavy_flashlight", stripping pockets, actions, and flags
local prop_lamp = ccb.content.Item {
    id = "cleanwater_display_flashlight",
    copy_from = "heavy_flashlight",
    name = ccb.content.plural_text("display flashlight shell", "display flashlight shells", "cleanwater_item"),
    -- replace_pockets = true clears inherited battery/magazine pockets before applying new ones
    replace_pockets = true,
    -- default_container = "null" explicitly disables any inherited default packaging
    default_container = "null",
    -- countdown_turns = 0 disables an inherited countdown interval
    countdown_turns = 0,
}
-- Wipe inherited flags, active use actions, and per-turn tick actions, then attach TRADER_KEEP
prop_lamp:clear_flags()
prop_lamp:clear_use_actions()
prop_lamp:clear_tick_actions()
prop_lamp:flag("TRADER_KEEP")
ccb.content.add(prop_lamp)
```

Quick reference for clearing or selectively removing inherited item properties:

| Target property | Fluent `ccb.content.Item` option or method | Ordered `*.data.lua` (`define_item`) syntax |
| --- | --- | --- |
| **Clear all flags** | Call `item:clear_flags()`, then re-add desired `:flag(...)` | Pass `flags = {}` to replace, or remove specific flags via `inheritance.remove.flags` |
| **Remove specific flags or materials** | Rebuild after `clear_flags()`, or use `.data.lua` removals | `inheritance = { remove = { flags = { "FILTHY" }, materials = { "cotton" } } }` |
| **Clear or remove tool qualities** | Constructor `replace_qualities = true` to reset, `remove_qualities = { "CUT" }` to strip by ID, or `charged_qualities = {}` | `inheritance = { remove = { qualities = { "CUT" } } }` |
| **Replace or strip martial techniques** | Constructor `techniques = { ... }` to replace, or `remove_techniques = { "WBLOCK_1" }` | `techniques = { ... }` to replace, or `inheritance.add.techniques` to append |
| **Clear inherited pockets** | Constructor `replace_pockets = true` | Supply a fresh `pockets = { ... }` array |
| **Clear melee damage, mounted charge, or throw profile** | `item:clear_melee_damage()`, `item:clear_mounted_charge()`, `item:throw_correction(nil)` | `mounted_charge = false` removes an inherited mounted charge profile |
| **Clear activation and tick actions** | `item:clear_use_actions()`, `item:clear_tick_actions()` | Supply replacement `use_actions` / `tick_actions` |

### Inheriting Monsters and Spells

Monsters (`define_monster` / `ccb.content.Monster`) and spells (`define_spell` / `ccb.content.Spell`) follow the same prototype model. In `*.data.lua`, `define_monster` accepts `inheritance = { add, remove, scale, offset }` plus `upgrade = false` to cancel inherited evolution chains, while `define_spell` supports `abstract = "template_id"` base spells paired with `copy_from` and `extend_flags`:

```lua
local ccb = require("ccb")

-- Derive a brine-crusted zombie from vanilla "mon_zombie", scaling HP, adding armor, and stopping revival
ccb.content.define_monster {
    id = "mon_cleanwater_brine_zombie",
    copy_from = "mon_zombie",
    name = ccb.content.text("brine-crusted zombie", "cleanwater_monster"),
    description = ccb.content.text("Encased in crystalline salt; slower, tougher, and unable to revive.", "cleanwater_monster_desc"),
    -- upgrade = false removes the evolution schedule inherited from mon_zombie
    upgrade = false,
    inheritance = {
        scale = { hp = 1.4, speed = 0.9 },
        offset = { melee_skill = 1, armor = { bash = 4, cut = 6 } },
        add = { flags = { "NO_BREATHE", "ACIDPROOF" } },
        remove = { flags = { "REVIVES" } },
    },
}
```

Spells similarly declare non-castable `abstract` templates and derive specialized variants with `copy_from` and `extend_flags`:

```lua
local ccb = require("ccb")

-- Define a non-castable abstract spell base (abstract without id), then derive an upgraded blast spell
ccb.content.define_spell {
    abstract = "cleanwater_pulse_base",
    name = ccb.content.text("Cleanwater Pulse Base"),
    description = ccb.content.text("Shared template for cleanwater cryogenic blast spells."),
    effect = "attack", shape = "blast", valid_targets = { "hostile" },
    damage_type = "cold", flags = { "LOUD", "SOMATIC" },
}
ccb.content.define_spell {
    id = "cleanwater_greater_pulse",
    copy_from = "cleanwater_pulse_base",
    name = ccb.content.text("Greater Cleanwater Pulse", "cleanwater_spell"),
    min_damage = 25, max_damage = 65, max_level = 10,
    -- extend_flags appends NO_HANDS onto the parent's LOUD and SOMATIC flags instead of overwriting them
    extend_flags = { "NO_HANDS" },
}
```

Two helpful nuances on monster and spell inheritance:

- On `StaticMonsterInheritance`, `scale` multiplies `hp`, `speed`, `morale`, `melee_skill`, `dodge`, `attack_cost`, `vision_day`, `vision_night`, `aggression`, `regenerates`, `mass`, `volume`, `armor`, and `melee_damage`; `remove` can strip `flags`, `species`, `categories`, `anger_triggers`, `fear_triggers`, `placate_triggers`, and even named `attacks = { "BITE" }` or `weakpoints`.
- On `define_spell`, setting `flags = { ... }` replaces the inherited flag array wholesale, whereas `extend_flags = { ... }` appends new flags onto the inherited set.

## Patching, Upserting, and Retiring Content

Beyond creating new IDs, Mods regularly need to **modify existing definitions in place** — refining a draft staged earlier in your own Mod, attaching a new callback or flag to a vanilla item, sharing a flag or construction group safely across optional companion Mods, or retiring an overpowered vanilla recipe.

CCB separates these operations into distinct registration verbs with explicit ownership contracts:

| Registration API | Target ownership | Exact semantics and when to use |
| --- | --- | --- |
| `ccb.content.add(def)` | ID must not exist yet | **Insert new**: aborts and rolls back if vanilla, an earlier Mod, or this Mod already registered `id` |
| `ccb.content.edit_*(id)` + `ccb.content.edit(def)` | Staged earlier **by this same Mod** | **Intra-Mod clone & rewrite**: clones a draft staged earlier in your current transaction and updates it in place |
| `copy_from = "same_id"` + `ccb.content.replace(def)` | Must exist in vanilla or an earlier dependency Mod | **In-place patch / replacement**: inherits the preceding definition of `id`, applies changes, and replaces it |
| `ccb.content.upsert(def)` / `ccb.content.upsert_*(def)` | Either absent or already defined | **Insert or replace**: conflict-free registration when optional companion Mods share the same ID |
| `extend_item_group` / `extend_monster_group` / `merge_requirement` / `patch_*` | Existing group, requirement, profession, or sidebar | **Non-destructive extension**: appends loot/spawn entries or merges alternatives without wiping prior Mods |
| `ccb.content.retire_recipe(id, result)` | Existing crafting recipe | **Safe deprecation**: marks a recipe `obsolete` in load order while preserving save and lookup compatibility |

### Editing Staged Drafts vs Patching Vanilla

A common question is how `ccb.content.edit_item(id)`, `edit_monster(id)`, `edit_recipe(id)`, `edit_spell(id)`, and the 120+ sibling `edit_*` helpers relate to `ccb.content.replace`.

In CCB's transaction model, **`edit_*` + `ccb.content.edit(draft)` clones and rewrites a definition staged earlier in the current Mod's own transaction** — ideal when `content/base_recipes.lua` registers your baseline recipes and an optional module `content/hardmode.lua` clones and tweaks several of them before commit. Calling `edit_item` on a vanilla ID owned by `"ccb"` raises `edit_item requires an item staged earlier by this Mod`.

To **patch a vanilla or dependency item, monster, or technique in place without retyping every stat**, construct a builder with **`id` and `copy_from` both set to that target ID**, apply your changes, and commit with `ccb.content.replace(draft)` — or call `ccb.content.extend_item_group` to inject drops into a vanilla loot table without touching earlier entries:

```lua
local ccb = require("ccb")

-- Stage a baseline recipe in our own transaction (600 moves = 6 seconds at base speed 100)
local base_rec = ccb.content.Recipe {
    id = "cleanwater_tablet_craft",
    result = "water_clean",
    skill = "cooking",
    difficulty = 1,
    duration_moves = 600,
}
base_rec:component("water", 1)
ccb.content.add(base_rec)

-- edit_recipe clones our own staged draft; commit the modified clone back with ccb.content.edit
local tuned_rec = ccb.content.edit_recipe("cleanwater_tablet_craft")
tuned_rec:duration_moves(900)
tuned_rec:requires_skill("firstaid", 1)
ccb.content.edit(tuned_rec)
```

In contrast, patching a vanilla item and appending to a vanilla loot group use self-`copy_from` + `replace` and `extend_item_group`:

```lua
local ccb = require("ccb")

-- Self-copy vanilla "calculator_watch" and commit via replace, keeping all unmentioned stats intact
local watch = ccb.content.Item { id = "calculator_watch", copy_from = "calculator_watch" }
watch:flag("BELTED")
ccb.content.replace(watch)

-- Non-destructively append an entry to vanilla "tools_survival", preserving vanilla and prior Mod drops
local loot_patch = ccb.content.ItemGroup { id = "tools_survival", kind = "distribution" }
loot_patch:item("water_clean", 15)
ccb.content.extend_item_group(loot_patch)
```

For shared game systems where full replacement would clobber other Mods, prefer CCB's targeted incremental patch helpers:

- `ccb.content.extend_item_group(group)` and `ccb.content.extend_monster_group(group)`: append entries to an existing group of matching `collection` or `distribution` kind, leaving ammo/magazine probabilities and prior entries untouched.
- `ccb.content.merge_requirement(definition, alternatives?)`: create or selectively update a reusable crafting `Requirement`; pass a second nameless `Requirement` builder as `alternatives` to append interchangeable tool or component choices by slot position across every recipe using that requirement.
- `ccb.content.bind_monster_death(monster_id, handler_id)`: attach a named Lua death callback to an existing vanilla monster without redefining its stats or drops (at most one binding per monster ID per transaction).
- `ccb.content.patch_profession(id, options)` and `ccb.content.patch_overmap_terrain(options)`: patch gendered titles or remove flags on an existing profession, or batch-patch overmap terrains during ordered data loading.
- `ccb.content.extend_sidebar(id, children)` and `ccb.content.append_speech_pool(pool)`: append custom HUD widgets to an existing sidebar layout or add lines to a speech pool.

### Cross-Mod Upserts and Shared Groups

Suppose you maintain two standalone companion Mods — say *Cleanwater Weapons* and *Cleanwater Armor* — that players can enable individually or together, and both Mods rely on a shared JSON flag `"CLEANWATER_SEALED"`, a shared construction group `"cleanwater_purifier_build"`, and a shared scout drone. Using `add` crashes when both Mods are active; using `replace` crashes when only the second Mod is active.

`ccb.content.upsert(definition)` and the 10 typed `upsert_*` helpers solve this cleanly by **inserting the definition when absent or replacing it at the owning Mod's load position when already present**:

```lua
local ccb = require("ccb")

-- Safe across standalone or combined Mod load orders: creates CLEANWATER_SEALED or updates it in place
local shared_flag = ccb.content.JsonFlag {
    id = "CLEANWATER_SEALED",
    info = ccb.content.text("Protected by a cleanwater anti-corrosion seal.", "cleanwater_flag"),
}
shared_flag:conflicts_with("FILTHY")
ccb.content.upsert_json_flag(shared_flag)

-- Multiple companion Mods can share construction groups and definitions via upsert_* and upsert
local build_grp = ccb.content.ConstructionGroup {
    id = "cleanwater_purifier_build",
    name = ccb.content.text("Assemble Cleanwater Purifier", "cleanwater_build"),
}
ccb.content.upsert_construction_group(build_grp)
local drone = ccb.content.Monster { id = "mon_cleanwater_drone", copy_from = "mon_eyebot", hp = 60 }
ccb.content.upsert(drone)
```

All 10 dedicated `upsert_*` registrars alongside generic `ccb.content.upsert(definition)`:

- **Items, flags, and crafting**: `upsert_item(item_def)`, `upsert_item_group(group_def)`, `upsert_json_flag(flag_def)`, `upsert_ammunition_type(ammo_def)` (preserves fields from subsequent JSON overlays), `upsert_uncraft(recipe_def)` (requires `uncraft = true`, letting Mods refine disassembly outputs even when another Mod defined the item), and `upsert_construction_group(cg_def)`.
- **Spells, effects, and emissions**: `upsert_spell(spell_def)`, `upsert_enchantment(ench_def)`, `upsert_effect_type(eff_def)`, and `upsert_emission(em_def)`.

### Retiring Vanilla Crafting Recipes

When an overhaul replaces an easy vanilla crafting recipe with a balanced multi-tool alternative, **never try to erase the recipe ID outright** — existing saves whose characters already memorized that recipe still resolve its `(id, result)` entry on load.

Calling `ccb.content.retire_recipe(id, result)` (or passing `obsolete = true` on `ccb.content.Recipe`) marks the recipe obsolete at your Mod's load position, hiding it from crafting menus, book recipe listings, and autolearn checks while keeping native recipe lookups valid:

```lua
local ccb = require("ccb")

-- Retire vanilla "water_clean" in Mod load order while keeping its ID and result valid for old saves
ccb.content.retire_recipe("water_clean", "water_clean")

-- Register a balanced replacement recipe under a distinct ID requiring boiling quality level 2
local new_purify = ccb.content.Recipe {
    id = "water_clean_pressurized",
    result = "water_clean",
    category = "CC_FOOD",
    subcategory = "CSC_FOOD_DRINKS",
    skill = "cooking",
    difficulty = 2,
    -- Base crafting time: 1500 moves (~15 seconds at normal speed 100)
    duration_moves = 1500,
    autolearn = true,
}
new_purify:component("water", 1)
new_purify:quality("BOIL", 2, 1)
ccb.content.add(new_purify)
```

## Static and Runtime Localization

CCB's localization pipeline uses standard GNU `gettext` (`.pot` template → `.po` translations → `.mo` compiled binary catalog), sharing the engine's native catalog registry and plural-rule evaluator. Separating static deferred `LocalizedText` markers from runtime catalog lookups ensures every item name and message updates cleanly even when players switch languages mid-campaign.

### Marking Static Text and Plurals

On `mod.lua` and `ccb.content.*` builders, **plain Lua strings remain literal and untranslated** (while `extract_translations.py` has convenience rules for certain `.data.lua` `define_*` fields, explicit markers are always unambiguous). Wrap player-facing static strings in one of CCB's three `LocalizedText` constructors:

```lua
local ccb = require("ccb")

-- Counted item names accept plural_text with explicit singular, plural, and disambiguation context
local cartridge = ccb.content.Item {
    id = "cleanwater_filter_cartridge",
    name = ccb.content.plural_text(
        "cleanwater filter cartridge",
        "cleanwater filter cartridges",
        "cleanwater_item"
    ),
    -- Descriptions accept singular text ONLY; passing plural_text here fails validation at load time
    description = ccb.content.text(
        "Filled with activated carbon and silver-ion resin to purify tainted water.",
        "cleanwater_desc"
    ),
    symbol = "=",
    color = "light_blue",
}
-- Units: mass in grams (220 g), volume in milliliters (250 ml)
cartridge:mass_grams(220):volume_ml(250)
ccb.content.add(cartridge)
```

Rules and validation boundaries for all three static text helpers:

| Function signature | Return value and valid targets | Parameter constraints and pitfalls |
| --- | --- | --- |
| `ccb.content.text(text, context?)` | Singular `LocalizedText`; valid on all `description` fields, `Skill` names and level descriptions, `Widget.label`, `ZoneType`, and invariant item names | `text` must be nonempty, and neither `text` nor `context` may contain `NUL` (`\0`) bytes; author source strings in English for multi-locale translation |
| `ccb.content.plural_text(singular, plural, context?)` | Plural-capable `LocalizedText`; valid on counted `Item.name` and plural body-part fields | Both `singular` and `plural` must be nonempty without `NUL`; **rejected at load time on singular-only fields** (`Item.description`, `ModDefinition.description`, `Skill`, `Widget.label`, `ZoneType`) |
| `ccb.content.text_without_extraction(singular, plural?, context?)` | Deferred `LocalizedText` translated at display time **without** being emitted into `.pot` templates | Ideal when reusing a string already translated in the base game catalog or hiding debug text from translators |

### Runtime Translation, Context, and Formatting

Once `world_ready` fires, dynamic log lines and UI labels use `ccb.services.translate`, `ccb.services.translate_plural`, `ccb.services.format`, and `ccb.services.text.expand_for`:

- **Context disambiguation (`pgettext` semantics)**: Short English words like `"Charge"` (battery charge vs melee charge) or `"Light"` (low weight vs lamp) often translate to completely different words in Chinese or German. Passing the optional `context` string to `ccb.services.translate(text, context)` performs a native `pgettext` contextual lookup so homographs never collide.
- **Language-aware plurals and positional formatting**: Target languages vary widely in plural forms and word order. Fetch the count-matched template via `ccb.services.translate_plural`, then format it with `ccb.services.format(template, args)` using **positional printf placeholders** (`%1$s`, `%2$d`) so translators can reorder nouns and numbers freely.
- **Expanding dialogue and snippet tags**: When a localized string contains native tags like `<u_name>`, `<npc_name>`, or `<snippet_category>`, pass live `GameHandle` participants to `ccb.services.text.expand_for` to expand them safely in one pass.

```lua
local ccb = require("ccb")

-- Combine contextual pgettext lookup, plural selection, positional formatting, and tag expansion
ccb.runtime.handler("cleanwater_report_charge", function()
    local avatar = ccb.services.handles.avatar()
    if not avatar:is_valid() then
        return
    end
    -- Passing context ("cleanwater_ui") disambiguates battery "Charge" via native pgettext
    local badge = ccb.services.translate("Charge", "cleanwater_ui")
    local cells = 3
    -- Select plural form for cells; positional %1$s and %2$d let translators reorder arguments freely
    local tmpl = ccb.services.translate_plural(
        "[%1$s] %2$d filter cell remains.", "[%1$s] %2$d filter cells remain.", cells, "cleanwater_status"
    )
    local line = ccb.services.format(tmpl, { badge, cells })
    -- expand_for returns a CcbResult envelope; check expanded.ok before reading expanded.value
    local expanded = ccb.services.text.expand_for("<u_name>: " .. line, avatar, nil, nil, nil, false)
    if expanded.ok then
        ccb.services.message(expanded.value)
    end
end, 1)
```

Exact contracts for the four runtime text functions:

- `ccb.services.translate(text, context?)`: looks up `text` (with optional `context`) in the active game catalog after `world_ready`, returning `text` unchanged if untranslated; empty `""` returns `""` without a catalog lookup.
- `ccb.services.translate_plural(singular, plural, count, context?)`: evaluates the active locale's plural formula for non-negative integer `count` (within native `size_t`; negative counts or embedded `NUL` bytes throw an error). When untranslated, `count == 1` returns `singular` and all other counts (`0`, `2+`) return `plural`.
- `ccb.services.format(text, arguments)`: formats `text` with native `printf` syntax using a dense `1..N` array of `string | number | boolean` values (`{}` when no placeholders exist); type mismatches or `NUL` bytes raise immediate errors. If you use Lua's `string.format` instead, nest the call directly — `string.format(ccb.services.translate("%d cells", "ctx"), n)` — so `xgettext` attaches `lua-format` verification flags automatically.
- `ccb.services.text.expand_for(text, speaker_handle?, interlocutor_handle?, item_id?, context?, fallback_to_avatar?)`:
    - Omitting `speaker_handle` (`nil`) **requires** `fallback_to_avatar = true` (default `false`); supplying an **expired** handle always fails closed with `ok = false` rather than silently substituting the avatar.
    - `interlocutor_handle` and `item_id` may be `nil`; `context` is an optional variable table supporting strings, numbers, booleans, `services.types.null`, `abs_ms` `TripointCoord` values, and acyclic arrays.
    - Returns a `CcbResult` whose `.value` holds the expanded string.

## Extracting POT Templates and Compiling PO Files

`tools/lua_api/extract_translations.py` tokenizes your Lua files and drives GNU `xgettext` to produce a deterministic `.pot` template **without executing any Lua code**.

### Avoiding Plural Collision Warnings in xgettext

In GNU `gettext`, every catalog entry is uniquely keyed by **`(msgctxt, msgid)`** (where omitted context means empty `msgctxt`). If the exact same `(msgctxt, msgid)` appears once as a singular-only call (`ccb.content.text("Purifier")` or `ccb.services.translate("Purifier")`) and once as a plural call (`ccb.content.plural_text("Purifier", "Purifiers")`) — or with two different `msgid_plural` strings — `xgettext` emits a plural-collision warning (`'msgid' ... is used without 'msgid_plural' and with 'msgid_plural'`) and merges the two usages into one entry.

Collisions most often happen when an item's counted noun matches a singular UI header or button label. Four habits keep extraction 100% warning-free:

1. **Separate namespaces with `context`**: Tag item names with `"my_mod_item"` and UI titles or status messages with `"my_mod_ui"`. Distinct `msgctxt` keys let `"Purifier"` carry plural forms as an item while staying singular as a window header.
2. **Keep plural forms consistent within the same context**: Whenever two items or messages share a `context` and singular `msgid`, use `plural_text` with identical plural spelling on both (and remember that literal `name` fields inside `.data.lua` `define_item` tables extract as plural entries automatically).
3. **Write full literal calls**: Because the extractor never executes Lua, always write `ccb.content.text(...)`, `ccb.content.plural_text(...)`, `ccb.services.translate(...)`, or `ccb.services.translate_plural(...)` (or direct `content.*` / `services.*` calls) with single-line string literals — never hide calls behind custom wrapper functions (`local T = ...`) or concatenated expressions.
4. **Add `-- TRANSLATORS:` comments directly above calls**: A `-- TRANSLATORS: ...` comment on the line immediately preceding a call is copied into the `.pot` entry for translators, while regular implementation `--` comments stay private.

```lua
local ccb = require("ccb")

-- Clean separation: item name uses context "cleanwater_item" with plural_text
local unit = ccb.content.Item {
    id = "cleanwater_filter_unit",
    name = ccb.content.plural_text("Purifier", "Purifiers", "cleanwater_item"),
    description = ccb.content.text("A compact membrane water purifier.", "cleanwater_desc"),
    symbol = "&",
}
unit:mass_grams(1200):volume_ml(1500)
ccb.content.add(unit)

ccb.runtime.handler("cleanwater_open_panel", function()
    -- TRANSLATORS: Window header title for the purifier maintenance menu (singular noun).
    local title = ccb.services.translate("Purifier", "cleanwater_ui")
    ccb.services.message(title)
end, 1)
```

### Generating Catalogs and Packaging MO Files

With GNU `gettext` (`xgettext`, `msginit`, `msgmerge`, and `msgfmt`) installed, run these steps from your Mod root folder to extract, translate, and compile your catalog:

```sh
# 1. Extract explicitly listed Lua files from the Mod root into a .pot template
mkdir -p lang/po lang/mo/zh_CN/LC_MESSAGES
python3 /path/to/CCB/tools/lua_api/extract_translations.py \
  mod.lua main.lua data/02_items.data.lua runtime/radar.lua \
  --output lang/po/my_cleanwater_mod.pot

# 2. Initialize a Simplified Chinese .po file (on later updates, use msgmerge -U instead)
msginit --no-translator --locale=zh_CN \
  --input=lang/po/my_cleanwater_mod.pot \
  --output-file=lang/po/zh_CN.po

# 3. After translating zh_CN.po, verify format flags with -c and compile the binary .mo catalog
msgfmt -c -o lang/mo/zh_CN/LC_MESSAGES/my_cleanwater_mod.mo lang/po/zh_CN.po
```

Operational notes for CI checks and distribution:

- **Stale-POT CI gate**: Pass `--check` (`extract_translations.py ... --output lang/po/my_cleanwater_mod.pot --check`) in CI to verify your `.pot` matches current Lua sources without writing to disk (`0` = up to date, `1` = missing or stale, `2` = extraction error).
- **Expected `.mo` path for external user Mods**: For Mods installed under the user directory's `mods/<ModFolder>/`, CCB's catalog scanner automatically loads `<ModRoot>/lang/mo/<locale>/LC_MESSAGES/<ModId>.mo` (taking `<locale>` from the parent directory of `LC_MESSAGES`, such as `zh_CN`, `ja`, or `ru`). Bundled in-repo Mods under `data/mods/` are extracted directly into the main game catalog by `lang/update_pot.sh`.
- **Restart after updating `.mo` files**: Compiled catalogs load at startup and locale switches; restart CCB after installing newly compiled `.mo` files.

## Related Tutorials and API Reference

Continue exploring content authoring, dialogue localization, and automated Mod verification:

- **Folder structure and load-order rules**: review [Mod Layout & Load Rules](layout-and-loading.md) for `mod.lua` manifest fields and `.data.lua` slot sorting.
- **Domain builders and localized dialogue**: continue to [Items, Tools & Data Files](content-data-lua.md), [Recipes, Disassembly & Construction](recipes-and-construction.md), and [Dialogue, Missions & Mapgen](dialogue-and-mapgen.md) (covering `text_translation` markers and `gendered_line` dialogue nodes).
- **Automated validation**: read [Debugging, Console & Testing](debugging-and-testing.md) to validate every `copy_from`, `replace`, and `upsert` transaction headlessly with `ccb_headless --check-mods`.
- **API Dictionary Volumes**:
    - [Content Builders](../api/lua/v1/reference/content.md) (`ccb.content` builders, `define_*`, `edit_*`, `upsert_*`, `replace`, `retire_recipe`, and `LocalizedText`)
    - [Services Overview](../api/lua/v1/reference/services.md) (`ccb.services.translate`, `translate_plural`, and `format`)
    - [NPCs, Factions & Missions](../api/lua/v1/reference/services-npcs.md) (`ccb.services.text.expand_for` and `ccb.services.snippets`)
    - [Dialogue & Predicates](../api/lua/v1/reference/dialogue.md) (deferred dialogue translation markers and gendered speaker lines)
    - [Cheat Sheet](../api/lua/v1/cheatsheet.md) (one-page reference for common patterns)

