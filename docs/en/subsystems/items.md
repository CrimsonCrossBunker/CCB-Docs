---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.items
title: Items & Pockets
language: en
status: active
doc_type: explanation
audiences:
- mod-author
- api-user
- experienced-contributor
- maintainer
owners:
- CCB maintainers
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/item.h
- src/domains/items/item_contents.h
- src/domains/items/item_pocket.h
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- 'class item : public visitable'
- class item_pocket
- ItemDefinition:container_pocket
- CcbItemsApi.snapshot
source_queries: []
source_fingerprint: e574a96a5ec992dd368cfdd2610ea7011f06348997ba3a25cae349d5327dd201
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 0618d19ddfa7b758a8f39e920525f4a1e90575482c03235e99124a7811f71854
prerequisites:
- architecture.overview
depends_on:
- cpp.items
- cpp.pockets
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/item.h
- path: src/domains/items/item_contents.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_contents.h
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_pocket.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.items%29%3A+&body=Document+ID%3A+subsystems.items%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Items and Pockets Manual

Think of CCB's item system in three layers: **blueprints (`itype`), physical instances (`item`), and nested compartments (`item_pocket`).** The blueprint says how heavy a canteen normally is, the instance tracks how much water this particular canteen holds, and each pocket checks whether an object fits inside.

## 1. Units and C++ Locations

CCB uses integer metric units internally to prevent floating-point drift:
- **Mass**: Grams in `mass_grams` on item builders; milligrams in `max_weight_milligrams` on pockets (`1 g = 1000 mg`).
- **Volume, length & price**: Milliliters (`ml`), millimeters (`mm`), and pre-Cataclysm cents (`price_cents`).

| Concept | Plain meaning | C++ location |
| --- | --- | --- |
| Item instance | Durability, charges, flags, and current contents | `class item` (`src/item.h`) |
| Container contents | Holds one or more compartments attached to an item | `item_contents` (`src/domains/items/item_contents.h`) |
| Single pocket | Enforces volume, weight, length, watertight, and holster limits | `class item_pocket` (`src/domains/items/item_pocket.h`) |

## 2. Nested Pockets at a Glance

A tactical rig can hold a main compartment, a magazine pouch, and a watertight hydration pouch—and the main compartment can hold a first-aid kit with its own pocket:

```mermaid
graph TD
    Rig["Tactical Rig"] --> P1["Main Pocket"]
    Rig --> P2["Mag Pocket"]
    Rig --> P3["Hydration Pocket (watertight)"]
    P1 --> Box["First Aid Kit -> Med Pocket -> Syringe"]
```

## 3. Lua Example: Define a Watertight Canteen

Define the item prototype in `*.data.lua`, add a pocket before calling `ccb.content.add`, and finish registration:

```lua
local ccb = require("ccb")
-- Stage an item prototype; wrap strings with translation context (symbol defaults to "?")
local canteen = ccb.content.Item {
    id = "ccb_canteen_sealed",
    name = ccb.content.text("sealed canteen", "manual item"),
    description = ccb.content.text("Holds water safely.", "manual item"),
    symbol = ")",
}
-- Empty mass is 250 g and outer volume is 1200 ml
canteen:mass_grams(250):volume_ml(1200)
-- Add pocket before add(): 1000 ml capacity, 1,200,000 mg (1.2 kg) max weight, watertight enabled (moves defaults to 100)
canteen:container_pocket({ max_volume_ml = 1000,
    max_weight_milligrams = 1200000, watertight = true })
ccb.content.add(canteen)
```

**Fields and defaults:**
- `id` (required): Unique item prototype ID.
- `name` (optional): Falls back to `id`; wrap with `ccb.content.text(text, context)` for translation.
- `description` (optional): Player-facing description (plural text is rejected).
- `symbol` (optional): Map character; defaults to `"?"`.
- `container_pocket(options)`: Call before `add`. `max_volume_ml` and `max_weight_milligrams` are **required**; `watertight`, `airtight`, `rigid`, and `holster` default to `false`; `moves` (retrieval cost) defaults to `100`.

## 4. Lua Example: Inspect an Item at Runtime

```lua
local ccb = require("ccb")
local function inspect_item(item_handle)
    -- Build a typed json_flag GameId to test for the FIRE flag
    local fire = ccb.services.types.id("json_flag", "FIRE")
    local flag_res = ccb.services.items.has_flag(item_handle, fire)
    -- Capture a detached snapshot capped at 16 nested relations to keep large containers fast
    local snap_res = ccb.services.items.snapshot(item_handle, 16)
    -- Check .ok first so destroyed or transformed item handles safely return false and nil
    return flag_res.ok and flag_res.value or false,
        snap_res.ok and snap_res.value or nil
end
```

- `item_handle` (`GameHandle`, required): Generation-safe handle; stale references after destruction or in-place transform fail cleanly.
- `snapshot(handle, relation_limit)`: Returns a result wrapping a detached snapshot; `16` bounds how many nested relations are read.

## 5. Pet Gear, Storage Transfers, and Color Grading

- **Pet armor & carried load**: Animal armor occupies the mount armor slot, counts toward `mountable_weight_ratio`, and exposes resistance stats (`padded_armor_horse` is a lightweight option).
- **Intact cargo & `ACT_PET_TRANSFER`**: Removing pet storage preserves items inside. Transfers run as an interruptible `ACT_PET_TRANSFER` activity (`src/activities/p2_pet_transfer.cpp`) that re-validates every item.
- **Color grading**: Items support `color_grading_mask` (applied before lighting; worn gear inherits the wearer's mask unless `{}` is set). See [Tilesets](../resources/tiles.md).

Further reading: [C++ Items Subsystem](../cpp/items.md), [C++ Pockets Subsystem](../cpp/pockets.md), and [Items & Recipes Cookbook](../api/lua/v1/cookbook/items-and-recipes.md).
