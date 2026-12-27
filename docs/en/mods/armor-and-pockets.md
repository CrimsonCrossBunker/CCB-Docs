---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.armor-and-pockets
title: Armor & Multi-Pocket Gear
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
- data/mods/Lua_First_Example/content/items_and_tools.lua
source_symbols:
- armor_portion
- container_pocket
- CcbInventoryApi
- CcbEquipmentApi
- CcbItemsApi
source_queries: []
source_fingerprint: 86575adc32842c3b5ecd05bc0a322dd6ec99c0c11a446f65a80afe525cde39f6
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 305e8e04a4a4017820221d39d890b2dc58dee2ec7b4094fb1987677aaf3b6f3c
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/armor-and-pockets/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/armor-and-pockets/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/armor-and-pockets/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/armor-and-pockets/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.armor-and-pockets%29%3A+&body=Document+ID%3A+mods.armor-and-pockets%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Armor & Multi-Pocket Gear

In Cataclysm: Cleanwater Bomb, wearable gear serves two vital survival roles at once: layered physical and environmental protection across specific body regions, and load-bearing storage that governs how fast you can draw a sidearm, swap a rifle magazine, or haul clean water. Rather than treating inventory as a single abstract bag, CCB models clothing down to **sub-body-parts, clothing layers, and multi-material millimeter thickness stacks**, and models every canteen, sheath, chest rig, backpack, and tablet as an ordered **pocket array**.

The first half of this chapter covers static clothing, composite body armor, power armor, and specialized pocket definitions. The second half moves into live runtime scripting, teaching and demonstrating **`ccb.services.items`**, **`ccb.services.inventory`**, and **`ccb.services.equipment`** side by side. Keep the **[Content Dictionary](../api/lua/v1/reference/content.md)**, **[Items, Inventory & Trade](../api/lua/v1/reference/services-items.md)**, and **[Service Return Contracts](../api/lua/v1/reference/services-contracts.md)** handy for full type listings.

## How Armor Layers and Pockets Work

Four foundational engine guarantees govern every wearable item, container pocket, and runtime inventory script in CCB:

1. **Static schemas vs live runtime services**: armor coverage, material thickness, and pocket layouts are static prototype data registered during Mod load — either in `*.data.lua` via `ccb.content.define_item` (using readable unit strings like `"8 L"` and `"7 kg"`) or in `main.lua` via `ccb.content.Item` (using integer `ml`, `mg`, and `mm`). Once `world_ready` fires, all live item inspection, pocket traversal, item granting/consumption, and equipping run through three runtime modules under `ccb.services`.
2. **Clear division of labor across the three runtime item modules**:
    - `ccb.services.items`: operates on an **exact live item instance** (`GameHandle` with `kind == "item"`) — reading snapshots, repairing damage, charging batteries, reading/writing saved per-item variables, toggling flags and faults, paginating nested pocket contents (`items.page`), and transferring items atomically between holders (`items.transfer`).
    - `ccb.services.inventory`: operates on a **character's overall inventory** — checking wielded and worn gear (`wielded`, `is_wearing`), finding carried handles by item ID or flag, granting or consuming supplies (`give`, `receive_item`, `consume`), and opening native item pickers (`choose`).
    - `ccb.services.equipment`: runs **atomic equip and unequip transactions** (`wear`, `wield`, `unequip`) with preflight capacity checks and displaced-gear tracking, plus native weapon stowing (`stow_current_weapon`).
3. **Relocating or transforming an item immediately retires its old `GameHandle`**: every live item resides inside a concrete typed holder (`CcbItemHolder`: a character's inventory/worn/wielded slot, a map tile, a container's `N`-th pocket, or a vehicle cargo part). Whenever `items.transfer`, `items.transform`, `equipment.wear`, `equipment.wield`, or `equipment.unequip` commits a full move or conversion, the input `GameHandle` **always becomes stale immediately** (`source_handle_stale` / `old_handle_stale == true`). Subsequent code must switch to the fresh `res.value.handle` returned by the transaction!
4. **Atomic preflight and rollback safety**: `items.transfer` and `equipment.wear` / `wield` / `unequip` preflight volume, mass, item-length limits, and stack-merge constraints before committing. If destination pockets reject a displaced item, the entire transaction aborts cleanly without losing or half-removing gear.

## Wearable Clothing and Layered Armor

An item becomes wearable as soon as it declares an `armor` slot and one or more armor portions. When an attack strikes a limb, CCB checks each worn layer covering that sub-location and computes mitigation from each material's resistance multiplied by its thickness in millimeters (`mm`).

### Body Parts and Multi-Material Portions

Real-world plate carriers combine a full-coverage fabric shell with a thick ballistic insert protecting vital organs. In `*.data.lua`, `ccb.content.define_item`'s `armor.portions` array lets each portion specify major body parts (`covers`), fine-grained sub-locations (`subparts`), and per-material coverage percentages and thicknesses:

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_ballistic_vest", category = "armor",
    name = ccb.content.plural_text("purifier plate carrier", "purifier plate carriers"),
    description = ccb.content.text("A rugged nylon tactical vest fitted with sintered ceramic torso plates."),
    mass = "4800 g", volume = "6500 ml", price = "850 USD",
    materials = { "nylon", "ceramic" }, symbol = "[", color = "dark_gray",
    flags = { "STURDY", "OUTER", "WATER_FRIENDLY" },
    armor = {
        warmth = 10,
        portions = {
            -- Torso protection: 1.2 mm nylon + 4.5 mm hard ceramic plate; encumbrance 6..14 as pockets fill
            { covers = { "torso" }, coverage = 90, vitals_coverage = 95, encumbrance = { 6, 14 },
              breathability = "SECOND_SKIN",
              materials = { { id = "nylon", coverage = 100, thickness = 1.2 }, { id = "ceramic", coverage = 85, thickness = 4.5 } } },
            -- Shoulder pads: cover only shoulder subparts without encumbering forearms or elbows
            { covers = { "arm_l", "arm_r" }, subparts = { "arm_shoulder_l", "arm_shoulder_r" },
              coverage = 80, melee_coverage = 75, ranged_coverage = 90, encumbrance = 2,
              materials = { { id = "nylon", coverage = 100, thickness = 1.5 } } },
        },
    },
}
```

Body-part IDs and portion fields on `StaticItemArmor` / `StaticItemArmorPortion`:

| Field | Type and Default | Coverage and Mechanics |
| --- | --- | --- |
| `covers` | `string[]` | Standard 12 body parts: `"torso"`, `"head"`, `"eyes"`, `"mouth"`, `"arm_l"`, `"arm_r"`, `"hand_l"`, `"hand_r"`, `"leg_l"`, `"leg_r"`, `"foot_l"`, `"foot_r"` (or set `covers_all = true` with `covers_except`) |
| `subparts` | `string[]` (auto-expands if omitted) | Fine-grained sub-body-parts (`"head_throat"`, `"head_nape"`, `"arm_upper_l"`, `"leg_upper_r"`); spelled `sub_parts` on `Item:armor_portion` |
| `sided` | `boolean` (on outer `armor` table) | When `true`, models single-side gear (like an ankle holster or asymmetric pauldron) that players can swap left/right |
| `coverage` | `integer` (default `0`) | `0..100` hit-interception percentage; `.data.lua` portions can also split `melee_coverage`, `ranged_coverage`, and `vitals_coverage` |
| `materials` | Strings or `{ id, coverage, thickness }[]` | Composite material stack: each entry contributes mitigation proportional to material resistance × `thickness` (`mm`) at its sub-hit `coverage` chance |
| `rigid_only` | `boolean` | Marks hard rigid shell plates; wearing two rigid pieces over the same sub-body-part triggers a rigid-layer conflict |

### Clothing Layers, Encumbrance, and Climate

Stacking two garments on the same **clothing layer** over the same body part inflicts a layering encumbrance penalty. CCB orders garments from skin outward across seven layers, assigned either in `.data.lua` portion `layers` or via item flags (`:flag(...)` / `flags`):

- **The four primary apparel layers**:
    - `"SKINTIGHT"`: base compression shirts, socks, wetsuits, and under-armor liners.
    - `"NORMAL"` (**default layer when no layer flag is set**): everyday shirts, trousers, utility boots, and light jackets.
    - `"OUTER"`: trench coats, plate carriers, tactical helmets, and hazmat suits.
    - `"BELTED"`: backpacks, web belts, drop-leg holsters, and bandoliers strapped over outer armor.
- **Specialized layers**: `"PERSONAL"` (skin-level bionic/mutation overlays), `"WAIST"` (dedicated belt slot), and `"AURA"` (outermost energy shields or magical wards).

When authoring wearable gear in `main.lua` that attaches `:on_use` or `:on_tick` Lua callbacks, chain `:armor(...)` and `:armor_portion(...)` on `ccb.content.Item`:

```lua
local ccb = require("ccb")
local hood = ccb.content.Item {
    id = "sample_purifier_hood", category = "armor",
    name = ccb.content.plural_text("sealed purifier hood", "sealed purifier hoods"),
    description = ccb.content.text("A rubberized chemical hood with polycarbonate visor and neck seal."),
    symbol = "[", color = "light_cyan", max_worn = 1, -- At most 1 hood of this type worn at once
}
hood:mass_grams(640)
hood:volume_ml(1200)
hood:price_cents(22000)
hood:material("neoprene", 2)
hood:material("plastic", 1)
hood:armor { warmth = 15, max_worn = 1 } -- Ensure armor slot exists and set warmth to 15
hood:armor_portion {
    covers = { "head", "eyes", "mouth" }, coverage = 100, encumbrance = 12,
    materials = { "neoprene", "plastic" },
    material_thickness = 2.0,      -- Average thickness 2.0 mm (defaults to 0)
    environmental_protection = 12, -- Gas, acid, and airborne hazard resistance (defaults to 0)
}
hood:flag("OUTER")
hood:flag("VARSIZE") -- Can be tailored to FIT for reduced encumbrance
ccb.content.add(hood)
```

Key encumbrance, climate, and special-armor rules:

- **Fixed vs volume-scaled encumbrance**:
    - On `Item:armor_portion`, `encumbrance` is a base integer (default `0`), while container expansion encumbrance scales via each pocket's `volume_encumber_modifier` (default `1.0`; set `0` for rigid frame packs whose contents add zero extra torso encumbrance).
    - In `.data.lua` `StaticItemArmorPortion`, `encumbrance` accepts either a fixed integer `8` or a `[base, max]` pair `{ 4, 16 }` (4 empty, 16 when all pockets are full), or pairs fixed `encumbrance` with `volume_encumbrance` (encumbrance added per liter of contents) and `encumbrance_modifiers`.
- **Warmth, breathability, and gas filtering**:
    - `warmth` (integer, default `0` on new armor): cold-weather insulation; excessive warmth in summer causes sweating and heat slowdown.
    - `breathability` (`.data.lua` portion field): moisture wicking tier — `"IMPERMEABLE"` (rubber suits), `"POOR"`, `"AVERAGE"`, `"GOOD"`, or `"SECOND_SKIN"`.
    - `environmental_protection` vs `.data.lua` `filtered_protection`: passive seal rating vs active gas-mask filter rating when loaded with filter charges.
- **Power armor, integrated armor, and tailoring mods**:
    - Power armor and integrated bionics/mutations: setting `power_armor = true` on `.data.lua` `armor` enforces native power-armor exclusivity (rejecting non-`"OVERSIZE"` clothing); bionic or mutated natural armor uses `"INTEGRATED"` and `"NO_TAKEOFF"` flags.
    - Essential clothing flags: `"VARSIZE"` (tailorable), `"FIT"` (pre-fitted), `"OVERSIZE"` (fits over mutated anatomy or power armor), `"STURDY"` (resists combat tearing), `"RAINPROOF"` / `"WATERPROOF"` / `"WATER_FRIENDLY"`, `"HOOD"` / `"COLLAR"` / `"POCKETS"` (conditional warmth when head/mouth/hands are uncovered), and `"RESTRICT_HANDS"` (blocks two-handed weapon wielding, automatically displacing held two-handed weapons when worn).
    - Tailoring upgrades: register custom linings or armor padding via `ccb.content.ClothingMod` (paired with `armor.valid_mods` in `.data.lua`).

## Multi-Pocket Containers and Tactical Rigs

Plastic bottles, hiking rucksacks, tactical scabbards, shotgun bandoliers, and rugged tablets all use the exact same underlying **pocket array** model.

### Pocket Priority and Storage Containers

The golden rule of multi-pocket design in CCB is simple: **pocket declaration order (array order in `.data.lua` or call order on `ccb.content.Item`) governs auto-insertion priority!**

Whenever a character picks up an item, CCB evaluates pockets in order while favoring whitelist-restricted pockets over unrestricted ones. **Always declare fast-draw holsters, magazine pouches, and dedicated tool sheaths first, and declare large catch-all cargo compartments last.** Otherwise, if an unrestricted pouch sits ahead of a specialized pouch, looted gear can slip into the slow main sack instead of the fast-access loop. When overriding inherited pockets via `copy_from` on `ccb.content.Item`, pass `replace_pockets = true` in the constructor options to clear inherited pockets first.

Here is a three-pocket field medic pack built with `ccb.content.Item:container_pocket` — combining a fast trauma-knife sheath, a rigid watertight hydration bladder, and a soft expanding cargo compartment:

```lua
local ccb = require("ccb")
-- Define the outer BELTED medic pack frame (mass in g, empty volume in ml, price in cents)
local medpack = ccb.content.Item {
    id = "sample_field_medpack", category = "clothing",
    name = ccb.content.plural_text("purifier field medpack", "purifier field medpacks"),
    description = ccb.content.text("A rugged medic pack with an outer tool sheath, hydration bladder, and main cargo bay."),
    symbol = "[", color = "light_red",
}
medpack:mass_grams(950)
medpack:volume_ml(2500)   -- 2,500 ml (2.5 L) empty pack displacement
medpack:price_cents(18000)
medpack:material("nylon", 3)
medpack:armor { warmth = 5 }
medpack:armor_portion { covers = { "torso" }, coverage = 40, encumbrance = 4, material_thickness = 1.0 }
medpack:flag("BELTED")
```

Right before calling `ccb.content.add(medpack)`, append its three pockets in priority order (fast sheath → rigid water bladder → expanding main bay):

```lua
-- Pocket 1 (highest priority): single-item knife sheath costing only 30 moves to draw
medpack:container_pocket {
    max_volume_ml = 400, max_weight_milligrams = 800000, -- 800 g limit (REQUIRED in milligrams!)
    max_item_length_mm = 260, holster = true, moves = 30, allowed_flags = { "SHEATH_KNIFE" },
}
-- Pocket 2: internal 1.5 L rigid watertight bladder for clean water or liquid antiseptic
medpack:container_pocket {
    max_volume_ml = 1500, max_weight_milligrams = 2000000, watertight = true, rigid = true, moves = 80,
}
-- Pocket 3: 12 L expanding main cargo bay; first 1000 ml of contents do not add outer bulk
medpack:container_pocket {
    max_volume_ml = 12000, max_weight_milligrams = 18000000, max_item_length_mm = 450,
    magazine_well_ml = 1000, volume_encumber_modifier = 0.8, moves = 220,
}
ccb.content.add(medpack)
```

Complete reference for `:container_pocket` (`ItemContainerPocketOptions`) and `.data.lua` `pockets` (`StaticItemPocket`):

| `Item:container_pocket` Option | `.data.lua` `pockets` Key | Default and Units | Behavior and Common Pitfalls |
| --- | --- | --- | --- |
| `max_volume_ml` | `capacity` (`"12 L"`) | **Required** on `:container_pocket` (`ml`) | Total pocket volume; cap individual items via `max_item_volume_ml` / `min_item_volume_ml` |
| `max_weight_milligrams` | `mass_limit` (`"18 kg"`) | **Required** on `:container_pocket` (**`mg`**) | Measured in **milligrams** (`1 kg = 1,000,000 mg`)! Passing grams by mistake makes the pocket reject almost everything |
| `max_item_length_mm` / `min_item_length_mm` | `max_item_length` / `min_item_length` | Cube-root volume estimate (`mm`) | **Always set `max_item_length_mm` explicitly** on rifle scabbards, quivers, and crowbar loops so long slender items fit! |
| `moves` | `moves` | `100` (moves) | Base retrieval cost: fast holsters `20`–`40`, chest pouches `60`–`80`, deep rucksacks `200`–`400` |
| `rigid` | `rigid` | `false` | `true` keeps outer item volume fixed (hard box/canteen); `false` expands outer volume by contents × `volume_multiplier` |
| `watertight` / `airtight` | `watertight` / `airtight` | `false` / `false` | `watertight = true` holds liquids; `airtight = true` holds gases. `open_container = true` models open buckets that spill if stashed! |
| `holster` | `holster` | `false` | Restricts the pocket to **at most one item** (or one stack), ideal for pistol holsters, sheaths, and single-mag pouches |
| `allowed_items` / `allowed_flags` / `allowed_materials` | Same names | Unrestricted | **Whitelist restrictions**: when any are set, only items matching a listed item ID, flag (`"MAG_COMPACT"`, `"SHEATH_SWORD"`), or base material are accepted |
| `forbidden` | `forbidden` | `false` | **Blocks ordinary insertion**: reserves an internal pocket so players cannot manually stuff items into it |
| `spoil_multiplier` / `sealed_spoil_multiplier` | `spoil_multiplier` / `sealed_data` | `1.0` / unset | Values `< 1.0` slow food spoilage (coolers); `sealed_spoil_multiplier` makes the pocket factory-sealable |
| `weight_multiplier` / `volume_multiplier` | Same names | `1.0` / `1.0` | Load-reducing frames or dimensional bags use values `< 1.0` to discount carried contents |
| `fire_protection` / `transparent` | Same names | `false` / `false` | Prevents stowed ammo from cooking off in fire, or lets players see contents through clear plastic/glass |

### Ammo Pouches, File Storage, and Belt Links

Alongside `:container_pocket`, `ccb.content.Item` exposes four specialized pocket and linkage builders for loose cartridges, electronic files, and machine-gun belts:

```lua
local ccb = require("ccb")
-- Shotgun shell bandolier: accumulate multiple calibers into one rigid ammo pocket
local bandolier = ccb.content.Item {
    id = "sample_shotgun_bandolier",
    name = ccb.content.plural_text("tactical shell bandolier", "tactical shell bandoliers"),
    symbol = "[", color = "green",
}
bandolier:mass_grams(220)
bandolier:volume_ml(450)
bandolier:material("nylon", 2)
bandolier:armor { warmth = 0 }
bandolier:armor_portion { covers = { "torso" }, coverage = 15, encumbrance = 1 }
bandolier:flag("BELTED")
bandolier:ammo_pocket("shot", 24)         -- Holds 24 12-gauge shells
bandolier:ammo_pocket("signal_flare", 24) -- Or 24 flares, without turning the vest into a gun magazine
ccb.content.add(bandolier)
```

For tablets, USB drives, and data slates that store software items, attach `:file_storage_pocket`:

```lua
local ccb = require("ccb")
-- Rugged field tablet: 128 MB (131,072 KB) electronic file storage pocket for software items
local slate = ccb.content.Item {
    id = "sample_rugged_slate",
    name = ccb.content.plural_text("rugged field data-slate", "rugged field data-slates"),
    symbol = ";", color = "light_cyan",
}
slate:mass_grams(380)
slate:volume_ml(300)
slate:material("plastic", 2)
slate:file_storage_pocket {
    memory_kb = 131072, -- Electronic capacity in KB, matched against software electronic_size_kb
    max_volume_ml = 10, max_weight_milligrams = 10000, rigid = true,
}
ccb.content.add(slate)
```

When to pick each specialized builder:

- `item:ammo_pocket(ammo_type, capacity)`: accumulates positive per-caliber capacities into a single appended rigid ammunition pocket while leaving the item's native wearable or weapon subtype untouched. Ideal for **bandoliers, wrist shell loops, and integral chambers**. If you need custom draw speed (`moves = 20`), use `{ ammunition = { shot = 24 }, moves = 20 }` in `.data.lua` `pockets` or `:magazine_pocket` below.
- `item:magazine_pocket(options)`: appends a full native `MAGAZINE` pocket in call order (requires `ammo_capacities = { [ammo_type] = capacity }` and accepts all `ItemPocketOptions` including `moves` and `rigid`). Pair with `:magazine_ammo` and `:magazine_capacity` on detachable magazines (see [Weapons, Guns & Ammo](weapons-guns-and-ammo.md)).
- `item:file_storage_pocket(options)`: appends an `E_FILE_STORAGE` pocket with required non-negative `memory_kb` (kilobytes), storing software items that declare `electronic_size_kb`. Query installed software at runtime with `ccb.services.inventory.has_software(character, software_id, min_charges?, device_id?)`!
- `item:assemble_ammo_belt(belt_item_id)`: attaches the native belt-linkage use action onto loose metallic link items so activating them links loose rounds into `belt_item_id`.

## Runtime Item, Inventory, and Equipment Scripting

Once your armor and multi-pocket gear exist in the live game world, runtime callbacks use `ccb.services.items`, `ccb.services.inventory`, and `ccb.services.equipment` to inspect pockets, repair damaged plates, grant or deduct supplies, and equip gear atomically.

### Inspecting and Mutating Live Items

`ccb.services.items` works directly on an exact `GameHandle` (`kind == "item"`). Use it to read detached snapshots, repair damage and degradation, top up battery charges, persist custom variables on a specific item across save/load, toggle instance flags or faults, and traverse nested container pockets:

```lua
local ccb = require("ccb")
local items = ccb.services.items
local types = ccb.services.types

ccb.runtime.handler("sample_maintain_gear", function(context)
    -- Verify both the acting character and the exact used item handle are still live
    if not context.character or not context.character:is_valid() or not context.item:is_valid() then return 0 end
    -- Repair damage and degradation, add 50 battery charges, and persist a save-safe variable
    local upd = items.update(context.item, { damage = 0, degradation = 0, favorite = true })
    items.modify_battery_charges(context.item, 50)
    items.set_var(context.item, "calibration_mark", "MK-II")
    items.set_flag(context.item, types.id("json_flag", "WATERPROOF"), true)
    -- Paginate nested contents inside pocket index 0 (zero-based pocket array index)
    local holder = { kind = "container_pocket", container = context.item, pocket_index = 0 }
    local page = items.page(holder, { page_size = 16 })
    if upd.ok and page.ok then
        context:message(string.format("Gear serviced; pocket #0 holds %d item(s).", page.value.returned), "good")
    end
    return 0
end)
```

Core `ccb.services.items` functions, `CcbItemHolder` descriptors, and handle invalidation rules:

| Function | Arguments and Defaults | Return Value and Key Guarantees |
| --- | --- | --- |
| `items.snapshot(handle, relation_limit?)` | `relation_limit` defaults to `64` (max `256`) | Detached deep-copied `CcbResult` snapshot (`id`, `name`, `weight`, `volume`, `condition`, `resources`, `classification`, materials, flags, faults, techniques) |
| `items.update(handle, updates)` | `charges`, `damage`, `degradation`, `burnt`, `favorite`, `active`, `browsed`, `rot`, or `relative_rot` | Mutates live state in place (`rot` and `relative_rot` are mutually exclusive); returns `before` and `after` snapshots |
| `items.modify_battery_charges(handle, delta)` | Signed integer `delta` (`+` charge, `-` drain) | Clamps cleanly to `0..battery_capacity`; returns `{ before, after }` |
| `items.set_var` / `get_var` / `erase_var` | `key` (`1..128` bytes); `value`: string, finite number, or `abs_ms` `TripointCoord` | Per-instance saved variables. **Note**: `get_var` on a missing key returns `ok = false` with `error.code == "not_found"` rather than `nil`! |
| `items.has_flag` / `set_flag` | `flag` via `types.id("json_flag", ...)` | Reads effective flags or toggles instance-owned flags (prototype flags remain effective even if instance flag is cleared) |
| `items.set_fault` / `set_random_fault` | `fault` (`GameId<fault>`) or `fault_type` (`string`), optional `{ force, message, holder }` | Applies a specific or random compatible fault to damaged armor, guns, or tools |
| `items.quality(handle, quality_id, strict?)` | `quality_id` via `types.id("quality", "CUT")` | Returns the integer tool-quality level provided by this item instance |
| `items.on_map(center, min_dist, max_radius)` | `center` (`abs_ms` `TripointCoord`), square radius on same Z-level | Captures all top-level map item `GameHandle[]` in radius before subsequent mutations |
| `items.page(holder, options?, cursor?)` | `options` defaults to `{ page_size = 64, max_depth = 8, recursive = true }` | Bounded depth-first traversal of a holder; for a quick flat contents snapshot on a character's item, see `ccb.services.item_contents_snapshot(character, item_handle, offset?, limit?)` |
| `items.transfer(item, src_holder, dst_holder, qty?)` | Explicit `src_holder` and `dst_holder` (`CcbItemHolder`) | Atomic transfer across pockets/map/cargo; **full transfers retire the input `item` handle**, returning the new handle in `res.value.handle` |
| `items.transform(handle, target_id, opts?)` | `target_id` (`GameId<item>`), optional `{ carrier, active, browsed }` | Converts the item into `target_id` in place; **always retires the input handle** (`old_handle_stale == true`) — use `res.value.handle` |

Every `CcbItemHolder` passed to `items.page`, `items.transfer`, or `equipment.*` uses one of four explicit shapes:

- Character slot: `{ kind = "character", character = char_handle, slot = "inventory" | "worn" | "wielded" }`
- Specific container pocket: `{ kind = "container_pocket", container = item_handle, pocket_index = 0 }` (zero-based native pocket index)
- Loaded map square: `{ kind = "map_tile", tile = map_tile_token }` (token issued by `ccb.services.map`; raw coordinates are rejected)
- Vehicle cargo part: `{ kind = "vehicle_cargo", vehicle = veh_handle, part = part_handle }`

### Querying Inventory, Granting, and Consuming

When your script asks character-wide questions — "is the player wearing a gas mask?", "do they carry two power cells?", "deliver purified water inside a plastic bottle", or "find any carried tool with Prying level 2" — reach for `ccb.services.inventory`:

```lua
local ccb = require("ccb")
local inv = ccb.services.inventory
local types = ccb.services.types

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local cell_id = types.id("item", "lua_first_cleanwater_cell")
    local water_id = types.id("item", "water_clean")
    local bottle_id = types.id("item", "bottle_plastic")
    -- Atomically preflight and consume 2 power cells (fails cleanly with zero partial drain if short)
    local cost = inv.consume(avatar, cell_id, 2)
    if cost.ok then
        -- Deliver 2 clean water charges inside a plastic bottle; spills onto tile if pockets are full
        local grant = inv.receive_item(avatar, water_id, 2, { container = bottle_id })
        if grant.ok then
            ccb.services.messages.add("Delivered bottled supply: " .. grant.value.name, "good")
        end
    end
end
```

To search carried gear by tool quality (such as Prying level 2 or higher), combine `inv.carried_items` with `items.quality`:

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local carried = ccb.services.inventory.carried_items(avatar)
    local pry_id = ccb.services.types.id("quality", "PRY")
    -- Scan carried item handles to locate any tool providing Prying quality >= 2
    for _, h in ipairs(carried.ok and carried.value or {}) do
        local q = ccb.services.items.quality(h, pry_id)
        if q.ok and q.value >= 2 then
            ccb.services.message("Heavy prying tool ready in inventory!")
            break
        end
    end
end
```

How `ccb.services.inventory`'s four method families complement one another:

- **Fast worn and wielded checks**:
    - `inv.wielded(character)`: returns the physical wielded item's `GameHandle` directly (`nil` when unarmed). Pair with `inv.weapon_state(character)` for a read-only `{ armed, can_stow, can_drop, id?, uid? }` check, or `inv.wielded_matches(character, criterion)` to test the wielded weapon against a `json_flag`, `weapon_category`, `skill`, `ammunition`, or `material` `GameId`.
    - `inv.is_wearing(character, item_id)`: returns `true` only when an item in `outfit::worn` matches `item_id` (wielded or pocketed copies do not count).
    - `inv.has_worn_flag(character, flag_id, body_part_id?)`: tests whether any worn garment carries `flag_id` (optionally restricted to gear covering `body_part_id`, such as `types.id("body_part", "mouth")`).
    - `inv.worn_items(character)` and `ccb.services.equipment_snapshot(character, limit?)`: return live `GameHandle[]` of all directly worn garments, or a detached data snapshot.
- **Searching handles and counting stock**:
    - Handle lists: `inv.carried_items(character)` (wielded + worn + all nested pocket contents), `inv.items_of_type(character, item_id, shuffle?)`, and `inv.items_with_flag(character, flag_id)`.
    - Stock predicates: `inv.contains(character, item_handle)`, `inv.has_type(character, item_id)`, `inv.has_items(character, item_id, count, charges)`, `inv.has_items_sum(character, entries)` (includes nearby faction vehicle cargo), `inv.resources(character, item_id, qty)`, `inv.category_count(character, category_id)`, and `inv.has_software(character, software_id, min_charges?, device_id?)`.
- **Granting items (`give` vs `receive_item` — choose deliberately!)**:
    - `inv.give(character, item_id, qty, opts?)` and `inv.give_group(character, group_id, opts?)`: **insert strictly into pockets** (`opts` accepts `container` and `flags`). As soon as pockets cannot hold another unit, generation stops without dropping overflow on the floor, returning exact `added` / `rejected` counts and fresh `value.items` handles.
    - `inv.receive_item(character, item_id, qty, opts?)` and `inv.receive_group(character, group_id, opts?)`: run native `i_add_or_drop` (`opts` accepts `force_equip = true` and `container`), **dropping overflow onto the character's tile** so quest rewards are never lost to full backpacks.
- **Consuming, transferring, and interactive selection**:
    - `inv.consume(character, item_id, count?, charges?)`: silent preflighted deduction; returns `ok = false` (`insufficient_items` / `insufficient_charges`) with zero mutation when short.
    - Also available: `inv.remove_type(character, item_id)` (wipes all matching items across worn/wielded/nested pockets), `inv.consume_sum(character, entries)`, `inv.hand_in`, `inv.transfer_by_type(src_char, dst_char, item_id, count)` (moves stock to `dst_char` and updates faction ownership), and interactive pickers `inv.choose` / `choose_many` / `choose_map` / `choose_many_map`.

### Equipping, Unequipping, and Stowing Gear

To make the player or an NPC companion put on armor, draw a weapon from a pocket, or take off worn equipment cleanly, call `ccb.services.equipment`.

`equipment.wear`, `equipment.wield`, and `equipment.unequip` all execute **atomic preflight-and-rollback transactions** with explicit `CcbItemHolder` descriptors. If putting on new gear displaces existing equipment (such as a power-armor conflict, rigid plate overlap, or `"RESTRICT_HANDS"` unequipping a two-handed rifle), every displaced item moves into `displaced_destination` and surfaces in `res.value.displaced` with a brand-new `GameHandle`. If `displaced_destination` lacks capacity for the displaced items, the entire transaction rolls back untouched!

```lua
local ccb = require("ccb")
local inv, equip, types = ccb.services.inventory, ccb.services.equipment, ccb.services.types

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Character inventory holder serves as both the source pocket and displaced-gear destination
    local inv_holder = { kind = "character", character = avatar, slot = "inventory" }
    local given = inv.give(avatar, types.id("item", "sample_purifier_hood"), 1)
    if given.ok and given.value.added == 1 then
        local raw_handle = given.value.items[1].handle
        -- Atomically wear the hood; raw_handle retires on commit, replaced by worn.value.handle!
        local worn = equip.wear(avatar, raw_handle, inv_holder, inv_holder)
        if worn.ok then
            local live_hood = worn.value.handle
            ccb.services.messages.add(string.format("Equipped %s (displaced %d).", worn.value.item.name, worn.value.displaced_count), "good")
            local _ = live_hood
        end
    end
end
```

When taking gear off or putting a held weapon away, pick the right unequip path for your safety requirements:

```lua
local ccb = require("ccb")
local inv = ccb.services.inventory
local equip = ccb.services.equipment

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Check read-only weapon_state.can_stow first so physical weapon stowing never overflows pockets!
    local st = inv.weapon_state(avatar)
    if st.ok and st.value.armed and st.value.can_stow then
        local stowed = equip.stow_current_weapon(avatar)
        if stowed.ok then
            ccb.services.message("Weapon stowed via path: " .. stowed.value.path)
        end
    end
end
```

- `equip.wear(actor, item, source_holder, displaced_destination)`: atomically wears `item` (`source_holder.slot` may be `"inventory"`, `"worn"`, or `"wielded"`; `displaced_destination` must be `{ kind = "character", character = actor, slot = "inventory" }`). Retires `item` and returns the worn handle in `value.handle` plus `value.displaced`. Common rejection codes: `"already_equipped"`, `"cannot_wear"`, `"destination_rejected"`.
- `equip.wield(actor, item, source_holder, displaced_destination)`: atomically wields `item`, relocating any previously held weapon into `displaced_destination` (rejecting cleanly with `"cannot_unwield"` or `"destination_rejected"` if the old weapon cannot be stowed).
- `equip.unequip(actor, item, destination_holder)`: atomically takes off a worn garment or unwields a held weapon into `destination_holder` (`"inventory"`). **Prefer `unequip` for physical items** — if no pocket fits the removed item or `"NO_TAKEOFF"` blocks removal, the item stays safely equipped instead of vanishing!
- `equip.stow_current_weapon(actor)`: mirrors the native "put weapon away" keybind: active weapon bionics deactivate via `"weapon_bionic"`, while physical weapons run `"remove_weapon_i_add"`. **Important**: `stow_current_weapon` does *not* preflight pocket capacity on its own, and native `i_add` can discard an oversized physical weapon when no pocket accepts it — always check `inventory.weapon_state(actor).value.can_stow` first, or use `equip.unequip`!

## Related Tutorials and API Dictionaries

- **Companion Tutorials**: [Items, Tools & Static Data](content-data-lua.md) · [Weapons, Guns & Ammo](weapons-guns-and-ammo.md) · [Recipes, Disassembly & Construction](recipes-and-construction.md) · [Character Stats, Skills & Activities](scripting-and-services.md)
- **API Reference Volumes**: [Content Dictionary](../api/lua/v1/reference/content.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) · [Service Return Contracts](../api/lua/v1/reference/services-contracts.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md)
