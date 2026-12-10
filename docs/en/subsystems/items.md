---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.items
title: Items and Pockets Manual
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
source_fingerprint: 66a78c05ea6831f65403593f583b166270af2a608d96ebae906a355e160a868f
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3c5920489ae15be7c24d00860c6ccd910a99a44b4200398ccaf7f958382a9198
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/item.h
- path: src/domains/items/item_contents.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_contents.h
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_pocket.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.items%29%3A+&body=Document+ID%3A+subsystems.items%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Items and Pockets Manual

This manual covers the post-refactor **Cataclysm: Cleanwater Bomb (CCB)** `item` instance model, **recursive multi-pocket containers** (`item_contents` / `item_pocket`), physical unit conventions, and the **Lua Platform v1 (`ccb.content.Item` / `ccb.services.items`)** authoring and runtime contracts.

---

## 1. Physical Units and Measurement Standards

CCB uses integer metric units internally to avoid floating-point drift:

* **Mass**: Grams in `mass_grams` on item builders, milligrams in `max_weight_milligrams` on container pockets.
* **Volume**: Milliliters (`ml`) via `volume_ml` and `max_volume_ml`.
* **Length**: Millimeters (`mm`) governing sheath, holster, and long-arm fit.
* **Value**: Cents via `price_cents`.

---

## 2. Recursive Pocket Architecture (L1 `src/item.h` & `src/domains/items/`)

Every container (backpack, magazine, canteen, holster, sheath) composes one or more `item_pocket` compartments inside `item_contents`:

```mermaid
graph TD
    Rig["Tactical Rig ccb_tactical_rig"] --> P1["Main Pocket 1"]
    Rig --> P2["Mag Pouch Pocket 2"]
    Rig --> P3["Hydration Pocket 3 (watertight = true)"]
    P1 --> Box["First Aid Kit"]
    Box --> P4["Medical Pocket"]
    P4 --> Syringe["Purification Injector"]
```

### Core Pocket Controls

* `max_volume_ml` / `max_weight_milligrams`: Compartment volume (ml) and mass limit (mg).
* `watertight` / `airtight`: Liquid-tight and gas-tight containment flags.
* `open_container` / `holster` / `forbidden`: Spill-on-tip, single-slot holster, and internal-only pocket flags.
* `rigid` & `moves`: Non-rigid pockets propagate outer volume expansion; `moves` sets draw/insertion AP cost.

---

## 3. Lua Platform v1 Definition & Runtime Queries

During content registration, construct items and pockets via `ccb.content.Item`:

```lua
local ccb = require("ccb")

local canteen = ccb.content.Item {
    id = "ccb_canteen_sealed",
    name = ccb.content.text("sealed field canteen", "manual item"),
    description = ccb.content.text("A watertight military canteen.", "manual item"),
    symbol = ")",
}
canteen:mass_grams(250)
canteen:volume_ml(1200)
canteen:container_pocket({
    max_volume_ml = 1000,
    max_weight_milligrams = 1200000,
    watertight = true,
    open_container = false,
})
ccb.content.add(canteen)
```

At runtime, query items using generation-checked `GameHandle` values through `ccb.services.items`:

```lua
local ccb = require("ccb")

local function inspect_item_state(item_handle)
    local fire_flag = ccb.services.types.id("json_flag", "FIRE")
    local flag_res = ccb.services.items.has_flag(item_handle, fire_flag)
    local snap_res = ccb.services.items.snapshot(item_handle, 16)
    local has_fire = flag_res.ok and flag_res.value or false
    local snap = snap_res.ok and snap_res.value or nil
    return has_fire, snap
end
```

See [C++ Items Subsystem](../cpp/items.md), [C++ Item Pockets Subsystem](../cpp/pockets.md), and [Items & Recipes Cookbook](../api/lua/v1/cookbook/items-and-recipes.md).

---

## 4. Pet Equipment, Storage Cargo & Visual Grading

* **Animal armor & carried load**: Pet armor uses the animal's armor slot, contributes to `mountable_weight_ratio` carried load, and exposes resistance stats in the mount equipment UI (`padded_armor_horse` provides a lightweight starter option).
* **Intact container storage & `ACT_PET_TRANSFER`**: Pet storage equipment can be equipped/removed with its contained items intact. Confirmed cargo moves run as an interruptible `ACT_PET_TRANSFER` activity that re-validates each item before transfer.
* **Color grading**: Items accept `color_grading_mask` (applied per sprite layer before lighting; worn equipment without its own mask inherits its wearer's unless `{}` is specified). See [Tilesets](../resources/tiles.md).
