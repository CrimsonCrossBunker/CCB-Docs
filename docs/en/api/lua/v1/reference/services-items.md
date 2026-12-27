---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-items
title: Items, Inventory & Trade
language: en
status: active
doc_type: generated-api
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d80df7ec9e988b1752583ac75498869ebd954e2835a1cebc8605eeb8a3a8c47c
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-items%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-items%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Items, Inventory & Trade

Inventory paging, moving items, equipping gear, recipes, crafting, requirements, and trade.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Armor & Multi-Pocket Gear](../../../../mods/armor-and-pockets.md) · [Recipes, Disassembly & Building](../../../../mods/recipes-and-construction.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=63 volume_functions=95 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Check what item the player is currently wielding**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Query the wielded item handle; res.value is nil when empty-handed
    local res = ccb.services.inventory.wielded(avatar)
    if res.ok and res.value then ccb.services.message("Wielding an item.") end
end
```

## Modules in this Page

| Sub-module | What it does | Functions |
| --- | --- | --- |
| [<code>ccb.services.items</code>](#ccbitemsapi) | List, transfer, inspect, update, and activate items | 29 |
| [<code>ccb.services.inventory</code>](#ccbplatforminventoryapi) | Check what a character is wielding or wearing | 2 |
| [<code>ccb.services.equipment</code>](#ccbequipmentapi) | Wield, wear, unequip, or stow gear on a character | 4 |
| [<code>ccb.services.crafting</code>](#ccbcraftingapi) | Start crafting a given recipe for a character | 1 |
| [<code>ccb.services.recipes</code>](#ccbplatformrecipesapi) | Browse recipes and teach or forget them for a character | 11 |
| [<code>ccb.services.requirements</code>](#ccbrequirementsapi) | Inspect crafting and construction requirement lists | 4 |
| [<code>ccb.services.trade</code>](#ccbtradeapi) | Open trades, quote prices, and commit exchanges | 7 |
| [<code>ccb.services.item_categories</code>](#ccbitemcategoriesapi) | Read or adjust spawn rates for item categories | 3 |

## Modules & Functions

### `ccb.services.items` {#ccbitemsapi}

<!-- ccb-lua-class:CcbItemsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17407</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17407)

Data structure for ccb items api.

**Functions & Methods (29):**

<!-- ccb-lua-function:CcbItemsApi.activate -->
#### `ccb.services.items.activate(item_handle, character_handle, method, options)` {#ccbitemsapi-activate}

Perform the activate operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `character_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character holder.
    - `method` (<code>string</code>) — Value for method.
    - `options` ([<code>CcbItemActivationOptions</code>](#ccbitemactivationoptions)) — Required explicit target; no current-tile fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemActivationResult.

<!-- ccb-lua-function:CcbItemsApi.ammo_sufficient -->
#### `ccb.services.items.ammo_sufficient(item_handle, character, method, quantity)` {#ccbitemsapi-ammo_sufficient}

Perform the ammo sufficient operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character holder; no avatar fallback.
    - `method` (<code>string</code>, optional) — Value for method.
    - `quantity` (<code>integer</code>, optional) — Value for quantity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.clear_old_owner -->
#### `ccb.services.items.clear_old_owner(item_handle)` {#ccbitemsapi-clear_old_owner}

Perform the clear old owner operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.clear_owner -->
#### `ccb.services.items.clear_owner(item_handle, remember_previous)` {#ccbitemsapi-clear_owner}

Perform the clear owner operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `remember_previous` (<code>boolean</code>, optional) — Value for remember previous.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.erase_var -->
#### `ccb.services.items.erase_var(handle, key)` {#ccbitemsapi-erase_var}

Perform the erase var operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.food_fun -->
#### `ccb.services.items.food_fun(id)` {#ccbitemsapi-food_fun}

Perform the food fun operation on `CcbItemsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbItemsApi.get_color_grading_mask -->
#### `ccb.services.items.get_color_grading_mask(handle)` {#ccbitemsapi-get_color_grading_mask}

Perform the get color grading mask operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the effective CcbColorGradingMask or nil.

<!-- ccb-lua-function:CcbItemsApi.get_var -->
#### `ccb.services.items.get_var(handle, key)` {#ccbitemsapi-get_var}

Perform the get var operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.gun_damage -->
#### `ccb.services.items.gun_damage(handle, damage_type, with_ammo)` {#ccbitemsapi-gun_damage}

Perform the gun damage operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `damage_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;damage_type&gt;
    - `with_ammo` (<code>boolean</code>, optional) — Value for with ammo.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.has_ammo -->
#### `ccb.services.items.has_ammo(item_handle, character)` {#ccbitemsapi-has_ammo}

Perform the has ammo operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item talker handle; may be outside the Character's inventory.
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live alpha Character; queried as the carrier for native has_ammo semantics.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — boolean matching the native has_ammo condition.

<!-- ccb-lua-function:CcbItemsApi.has_flag -->
#### `ccb.services.items.has_flag(handle, flag)` {#ccbitemsapi-has_flag}

Perform the has flag operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.has_technique -->
#### `ccb.services.items.has_technique(handle, technique)` {#ccbitemsapi-has_technique}

Perform the has technique operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `technique` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art_technique&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.melee_damage -->
#### `ccb.services.items.melee_damage(handle, damage_type)` {#ccbitemsapi-melee_damage}

Perform the melee damage operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `damage_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;damage_type&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.modify_battery_charges -->
#### `ccb.services.items.modify_battery_charges(handle, delta)` {#ccbitemsapi-modify_battery_charges}

Change battery ammunition on an exact item, clamped between zero and its native battery capacity.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item.
    - `delta` (<code>integer</code>) — Signed native integer change.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains before and after charge counts.

<!-- ccb-lua-function:CcbItemsApi.on_map -->
#### `ccb.services.items.on_map(center, minimum, maximum)` {#ccbitemsapi-on_map}

Capture all top-level loaded map items in native map::points_in_radius and map-stack order. Search is a same-z square clipped to the active map; the minimum exclusion uses native game distance. Nested contents are part of their container item, not separate returned handles. No snapshot or page limit applies.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square search center.
    - `minimum` (<code>integer</code>) — Non-negative native signed-int minimum game distance.
    - `maximum` (<code>integer</code>) — Non-negative native signed-int square radius.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is a dense GameHandle array captured before caller mutations.

<!-- ccb-lua-function:CcbItemsApi.page -->
#### `ccb.services.items.page(holder, options, continuation)` {#ccbitemsapi-page}

Perform the page operation on `CcbItemsApi`.

- **Parameters**
    - `holder` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Explicit Character, map-tile, container-pocket, or vehicle-cargo root.
    - `options` (<code>table&lt;string, integer|boolean&gt;</code>, optional) — `page_size` defaults to 64 (max 256); `max_depth` defaults to 8 (max 64); `recursive` defaults to true.
    - `continuation` ([<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation), optional) — Single-use cursor returned by the prior page; holder/options must match exactly.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemPageResult; no total is claimed unless `complete` is true.

<!-- ccb-lua-function:CcbItemsApi.possible_from_group -->
#### `ccb.services.items.possible_from_group(group, options)` {#ccbitemsapi-possible_from_group}

Perform the possible from group operation on `CcbItemsApi`.

- **Parameters**
    - `group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_group&gt;
    - `options` (<code>{order?: &quot;id&quot;|&quot;native&quot;}</code>, optional) — Default ID sorting; native preserves current item-group enumeration order.
- **Returns**
    - <code>table</code>

<!-- ccb-lua-function:CcbItemsApi.quality -->
#### `ccb.services.items.quality(handle, quality, strict)` {#ccbitemsapi-quality}

Perform the quality operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `quality` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;quality&gt;
    - `strict` (<code>boolean</code>, optional) — Value for strict.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.set_color_grading_mask -->
#### `ccb.services.items.set_color_grading_mask(handle, mask)` {#ccbitemsapi-set_color_grading_mask}

Perform the set color grading mask operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `mask` ([<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask), optional) — Nil restores the type default; an empty table installs an identity override.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the effective CcbColorGradingMask or nil after the saved instance update.

<!-- ccb-lua-function:CcbItemsApi.set_fault -->
#### `ccb.services.items.set_fault(handle, fault, options)` {#ccbitemsapi-set_fault}

Perform the set fault operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `fault` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;fault&gt;
    - `options` ([<code>CcbItemFaultOptions</code>](#ccbitemfaultoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.set_flag -->
#### `ccb.services.items.set_flag(handle, flag, enabled)` {#ccbitemsapi-set_flag}

Perform the set flag operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.set_owner -->
#### `ccb.services.items.set_owner(item_handle, owner, remember_previous)` {#ccbitemsapi-set_owner}

Perform the set owner operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact Character owner.
    - `remember_previous` (<code>boolean</code>, optional) — Value for remember previous.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.set_random_fault -->
#### `ccb.services.items.set_random_fault(handle, fault_type, options)` {#ccbitemsapi-set_random_fault}

Perform the set random fault operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `fault_type` (<code>string</code>) — Value for fault type.
    - `options` ([<code>CcbItemFaultOptions</code>](#ccbitemfaultoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.set_technique -->
#### `ccb.services.items.set_technique(handle, technique, enabled)` {#ccbitemsapi-set_technique}

Perform the set technique operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `technique` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;martial_art_technique&gt;
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.set_var -->
#### `ccb.services.items.set_var(handle, key, value)` {#ccbitemsapi-set_var}

Perform the set var operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `key` (<code>string</code>) — Value for key.
    - `value` (<code>string|number|TripointCoord</code>) — Value for value.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbItemsApi.snapshot -->
#### `ccb.services.items.snapshot(handle, relation_limit)` {#ccbitemsapi-snapshot}

Perform the snapshot operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `relation_limit` (<code>integer</code>, optional) — Value for relation limit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached bounded item snapshot, including optional effective `color_grading_mask` (CcbColorGradingMask).

<!-- ccb-lua-function:CcbItemsApi.transfer -->
#### `ccb.services.items.transfer(item_handle, source_holder, destination_holder, quantity)` {#ccbitemsapi-transfer}

Perform the transfer operation on `CcbItemsApi`.

- **Parameters**
    - `item_handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live source Item handle; no same-id lookup.
    - `source_holder` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Exact current holder descriptor for the source.
    - `destination_holder` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Explicit destination holder descriptor.
    - `quantity` (<code>integer</code>, optional) — Whole item count or bounded charge count; defaults to the complete source item. Partial transfer of a container stack with contents returns unsupported_transfer.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemTransferResult; destination rejection leaves the source unchanged.

<!-- ccb-lua-function:CcbItemsApi.transform -->
#### `ccb.services.items.transform(handle, target, options)` {#ccbitemsapi-transform}

Perform the transform operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `target` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `options` ([<code>CcbItemTransformOptions</code>](#ccbitemtransformoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemTransformResult; the old handle is always retired.

<!-- ccb-lua-function:CcbItemsApi.update -->
#### `ccb.services.items.update(handle, updates)` {#ccbitemsapi-update}

Perform the update operation on `CcbItemsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live item handle.
    - `updates` ([<code>CcbItemUpdateOptions</code>](#ccbitemupdateoptions)) — Value for updates.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.inventory` {#ccbplatforminventoryapi}

<!-- ccb-lua-class:CcbPlatformInventoryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18689</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18689) · **Inherits:** [<code>CcbInventoryApi</code>](#ccbinventoryapi)

Data structure for ccb platform inventory api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformInventoryApi.is_wearing -->
#### `ccb.services.inventory.is_wearing(character, item)` {#ccbplatforminventoryapi-is_wearing}

Test whether the Character wears an item whose exact `itype_id` equals the requested item id. Only `outfit::worn` membership is matched: the wielded item, json flags, categories, charges, and contained items are never considered, and an unknown or empty item id yields false instead of an error.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `item` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true only when a worn item has the exact requested type id.

<!-- ccb-lua-function:CcbPlatformInventoryApi.wielded -->
#### `ccb.services.inventory.wielded(character)` {#ccbplatforminventoryapi-wielded}

Return the Character's singular physical wielded item without scanning a page. A force-unarmed martial-art style does not hide a physically wielded item; compose that policy separately through `martial_arts.current`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a live item GameHandle or nil when no item is wielded.

### `ccb.services.equipment` {#ccbequipmentapi}

<!-- ccb-lua-class:CcbEquipmentApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17855)

Data structure for ccb equipment api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbEquipmentApi.stow_current_weapon -->
#### `ccb.services.equipment.stow_current_weapon(actor)` {#ccbequipmentapi-stow_current_weapon}

Perform the stow current weapon operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, Character, or NPC actor handle; never inferred.
- **Returns**
    - [<code>CcbEquipmentStowResult</code>](#ccbequipmentstowresult) — result Mirrors native branch order and does not preflight with inventory.weapon_state.can_stow. Native i_add does not report whether the physical Item was stored; invoked only means that native code ran.

<!-- ccb-lua-function:CcbEquipmentApi.unequip -->
#### `ccb.services.equipment.unequip(actor, item, destination_holder)` {#ccbequipmentapi-unequip}

Perform the unequip operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, Character, or NPC actor handle; never inferred.
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact currently wielded or worn Item handle owned by `actor`.
    - `destination_holder` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Explicit Character inventory holder for the unequipped Item; capacity is preflighted atomically.
- **Returns**
    - [<code>CcbEquipmentResult</code>](#ccbequipmentresult) — result `value` is published only after the complete unequip transaction commits; `error` preserves equipment/destination on rejection.

<!-- ccb-lua-function:CcbEquipmentApi.wear -->
#### `ccb.services.equipment.wear(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wear}

Perform the wear operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, Character, or NPC actor handle; never inferred.
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Item handle; never selected by type or current-item state.
    - `source_holder` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Exact holder containing `item`; Character slot must be inventory, worn, or wielded.
    - `displaced_destination` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Explicit Character inventory holder for displaced Items; capacity is preflighted atomically.
- **Returns**
    - [<code>CcbEquipmentResult</code>](#ccbequipmentresult) — result `value` is published only after the complete wear transaction commits; `error` preserves source/equipment/destination on rejection.

<!-- ccb-lua-function:CcbEquipmentApi.wield -->
#### `ccb.services.equipment.wield(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wield}

Perform the wield operation on `CcbEquipmentApi`.

- **Parameters**
    - `actor` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar, Character, or NPC actor handle; never inferred.
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Item handle; never selected by type or current-item state.
    - `source_holder` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Exact holder containing `item`; Character slot must be inventory, worn, or wielded.
    - `displaced_destination` ([<code>CcbItemHolder</code>](#ccbitemholder)) — Explicit Character inventory holder for displaced Items; capacity is preflighted atomically.
- **Returns**
    - [<code>CcbEquipmentResult</code>](#ccbequipmentresult) — result `value` is published only after the complete wield transaction commits; `error` preserves source/equipment/destination on rejection.

### `ccb.services.crafting` {#ccbcraftingapi}

<!-- ccb-lua-class:CcbCraftingApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19796)

Data structure for ccb crafting api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbCraftingApi.start -->
#### `ccb.services.crafting.start(character, recipe, batch, continue_while_possible)` {#ccbcraftingapi-start}

Perform the start operation on `CcbCraftingApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact avatar; NPC crafting uses activities.assign_npc_job.
    - `recipe` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt; currently available to the avatar.
    - `batch` (<code>integer</code>, optional) — 1..1000; defaults to 1.
    - `continue_while_possible` (<code>boolean</code>, optional) — Defaults to false.
- **Returns**
    - [<code>CcbCraftingStartResult</code>](#ccbcraftingstartresult) — result Native component selection may open prompts or be cancelled; the value reports the resulting activity.

### `ccb.services.recipes` {#ccbplatformrecipesapi}

<!-- ccb-lua-class:CcbPlatformRecipesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19812) · **Inherits:** [<code>CcbRecipesApi</code>](#ccbrecipesapi)

Data structure for ccb platform recipes api.

**Functions & Methods (11):**

<!-- ccb-lua-function:CcbPlatformRecipesApi.all -->
#### `ccb.services.recipes.all(character, options)` {#ccbplatformrecipesapi-all}

Perform the all operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for inventory/skill availability.
    - `options` ([<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbRecipePage.

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_flag -->
#### `ccb.services.recipes.by_flag(flag, character, options)` {#ccbplatformrecipesapi-by_flag}

Perform the by flag operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `flag` (<code>string</code>) — Bounded native recipe flag.
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for availability.
    - `options` ([<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbRecipePage.

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_skill -->
#### `ccb.services.recipes.by_skill(skill, character, options)` {#ccbplatformrecipesapi-by_skill}

Perform the by skill operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `skill` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;skill&gt;
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for availability.
    - `options` ([<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbRecipePage.

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget -->
#### `ccb.services.recipes.forget(character, id)` {#ccbplatformrecipesapi-forget}

Forget one learned recipe through native character rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.changed` reports whether learned state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget_category -->
#### `ccb.services.recipes.forget_category(character, category, subcategory)` {#ccbplatformrecipesapi-forget_category}

Forget every learned recipe in one category, optionally narrowed to a subcategory. This does not enumerate or mutate recipes available only from books, helpers, or other temporary sources. Native CSC_ALL/FAVORITE/RECENT/HIDDEN selectors retain their engine selection rules.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `category` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;crafting_category&gt;
    - `subcategory` (<code>string</code>, optional) — Native subcategory id; omitted or empty selects the whole category.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbPlatformRecipeCategoryForget.

<!-- ccb-lua-function:CcbPlatformRecipesApi.get -->
#### `ccb.services.recipes.get(character, id, batch)` {#ccbplatformrecipesapi-get}

Perform the get operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for availability.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt;
    - `batch` (<code>integer</code>, optional) — Value for batch.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached recipe snapshot.

<!-- ccb-lua-function:CcbPlatformRecipesApi.has_flag -->
#### `ccb.services.recipes.has_flag(id, flag)` {#ccbplatformrecipesapi-has_flag}

Perform the has flag operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt;
    - `flag` (<code>string</code>) — Value for flag.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformRecipesApi.knows -->
#### `ccb.services.recipes.knows(character, id)` {#ccbplatformrecipesapi-knows}

Query learned knowledge rather than temporary book/helper availability.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true only when the Character knows this recipe.

<!-- ccb-lua-function:CcbPlatformRecipesApi.learn -->
#### `ccb.services.recipes.learn(character, id)` {#ccbplatformrecipesapi-learn}

Teach a recipe through native character rules, including `never_learn` policy.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Character handle.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.changed` reports whether learned state changed; `value.known` is the resulting state.

<!-- ccb-lua-function:CcbPlatformRecipesApi.limits -->
#### `ccb.services.recipes.limits()` {#ccbplatformrecipesapi-limits}

Perform the limits operation on `CcbPlatformRecipesApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Bounded recipe query limits.

<!-- ccb-lua-function:CcbPlatformRecipesApi.list -->
#### `ccb.services.recipes.list(character, options)` {#ccbplatformrecipesapi-list}

All recipe availability queries require an exact Character handle; no avatar fallback.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for inventory/skill availability.
    - `options` ([<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbRecipePage.

### `ccb.services.requirements` {#ccbrequirementsapi}

<!-- ccb-lua-class:CcbRequirementsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19806)

Data structure for ccb requirements api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbRequirementsApi.for_recipe -->
#### `ccb.services.requirements.for_recipe(character, id, batch)` {#ccbrequirementsapi-for_recipe}

Perform the for recipe operation on `CcbRequirementsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for inventory/skill availability.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;recipe&gt;
    - `batch` (<code>integer</code>, optional) — Value for batch.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached requirement snapshot.

<!-- ccb-lua-function:CcbRequirementsApi.get -->
#### `ccb.services.requirements.get(character, id, batch)` {#ccbrequirementsapi-get}

Perform the get operation on `CcbRequirementsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for inventory/skill availability.
    - `id` (<code>string</code>) — Value for id.
    - `batch` (<code>integer</code>, optional) — Value for batch.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached requirement snapshot or nil.

<!-- ccb-lua-function:CcbRequirementsApi.limits -->
#### `ccb.services.requirements.limits()` {#ccbrequirementsapi-limits}

Perform the limits operation on `CcbRequirementsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Bounded requirement query limits.

<!-- ccb-lua-function:CcbRequirementsApi.list -->
#### `ccb.services.requirements.list(character, options)` {#ccbrequirementsapi-list}

Perform the list operation on `CcbRequirementsApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character used for inventory/skill availability.
    - `options` ([<code>CcbRequirementQueryOptions</code>](#ccbrequirementqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded requirement page.

### `ccb.services.trade` {#ccbtradeapi}

<!-- ccb-lua-class:CcbTradeApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18632</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18632)

Data structure for ccb trade api.

**Functions & Methods (7):**

<!-- ccb-lua-function:CcbTradeApi.commit -->
#### `ccb.services.trade.commit(token, settlement)` {#ccbtradeapi-commit}

Perform the commit operation on `CcbTradeApi`.

- **Parameters**
    - `token` ([<code>TradeQuoteToken</code>](#tradequotetoken)) — Runtime-owned nonpersistent quote token.
    - `settlement` (<code>CcbTradeSettlement</code>) — Explicit `npc_debt` or `npc_allowance` settlement matching the quote; no implicit avatar/current trader is used.
- **Returns**
    - [<code>CcbTradeCommitResult</code>](#ccbtradecommitresult) — result `value` is published only after atomic two-way Item transfer and NPC debt settlement; `error.code` reports consumed/stale/rejection/rollback failures.

<!-- ccb-lua-function:CcbTradeApi.get -->
#### `ccb.services.trade.get(token)` {#ccbtradeapi-get}

Perform the get operation on `CcbTradeApi`.

- **Parameters**
    - `token` ([<code>TradeQuoteToken</code>](#tradequotetoken)) — Runtime-owned nonpersistent quote token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the still-valid detached CcbTradeQuoteSnapshot; stale tokens fail closed.

<!-- ccb-lua-function:CcbTradeApi.open -->
#### `ccb.services.trade.open(seller, buyer, cost, title, use_delegate)` {#ccbtradeapi-open}

Open the native barter window. Both handles are explicit; only the active avatar is supported as buyer. Runtime write phase only. Does not replace exact-Item quote/commit.

- **Parameters**
    - `seller` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `buyer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar handle.
    - `cost` (<code>integer</code>) — Nonnegative service cost added to the barter balance.
    - `title` (<code>string</code>) — Deal title, at most 4096 bytes and no NUL.
    - `use_delegate` (<code>boolean</code>, optional) — Resolve the seller's native intercom trade delegate; defaults to false.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true when accepted, false when cancelled.

<!-- ccb-lua-function:CcbTradeApi.order_price -->
#### `ccb.services.trade.order_price(seller, buyer, item_type, count)` {#ccbtradeapi-order_price}

Read-only native price for a made-to-order item prototype, not an inventory reservation. Includes the native NPC pricing rules. Call again immediately before payment; delivery remains explicit Lua inventory logic.

- **Parameters**
    - `seller` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `buyer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact different Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Valid GameId&lt;item&gt;.
    - `count` (<code>integer</code>) — Quantity, 1..1000000 (charges for charge-counted items).
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is { item: GameId, item_name: string, count: integer, cost_cents: integer, count_by_charges: boolean }. Invalid/nonpositive/overflow prices fail closed.

<!-- ccb-lua-function:CcbTradeApi.pay -->
#### `ccb.services.trade.pay(seller, buyer, cost)` {#ccbtradeapi-pay}

Pay the NPC using their existing credit ledger or the native barter window. No implicit buyer. Runtime write phase only.

- **Parameters**
    - `seller` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
    - `buyer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact active avatar handle.
    - `cost` (<code>integer</code>) — Nonnegative service cost in cents.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true when paid, false when cancelled.

<!-- ccb-lua-function:CcbTradeApi.quote -->
#### `ccb.services.trade.quote(seller, buyer, lines, options)` {#ccbtradeapi-quote}

Perform the quote operation on `CcbTradeApi`.

- **Parameters**
    - `seller` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact seller Character/NPC handle; never inferred from avatar/current trader.
    - `buyer` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact buyer Character/NPC handle; never inferred from avatar/current trader.
    - `lines` (<code>CcbTradeQuoteLineInput[]</code>) — Dense explicit direction, Item, quantity, source-holder, and destination-holder lines.
    - `options` ([<code>CcbTradeQuoteOptions</code>](#ccbtradequoteoptions)) — Required explicit settlement strategy and currency.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbTradeQuoteSnapshot; quote performs no Item, currency, debt, or opinion mutation.

<!-- ccb-lua-function:CcbTradeApi.selling_offers -->
#### `ccb.services.trade.selling_offers(seller)` {#ccbtradeapi-selling_offers}

Perform the selling offers operation on `CcbTradeApi`.

- **Parameters**
    - `seller` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result Value is a dense CcbSellingOffer[] in native order, without truncation. Query does not reserve or transfer items; revalidate through exact-item transactions.

### `ccb.services.item_categories` {#ccbitemcategoriesapi}

<!-- ccb-lua-class:CcbItemCategoriesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17386</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17386)

Data structure for ccb item categories api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rate -->
#### `ccb.services.item_categories.set_spawn_rate(id, rate)` {#ccbitemcategoriesapi-set_spawn_rate}

Perform the set spawn rate operation on `CcbItemCategoriesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_category&gt; Existing native item category.
    - `rate` (<code>number</code>) — Finite multiplier in the inclusive range 0..1000000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemCategorySpawnRateResult.

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rates -->
#### `ccb.services.item_categories.set_spawn_rates(updates)` {#ccbitemcategoriesapi-set_spawn_rates}

Perform the set spawn rates operation on `CcbItemCategoriesApi`.

- **Parameters**
    - `updates` (<code>CcbItemCategorySpawnRateOptions[]</code>) — Dense one-based array of at most 256 unique category updates; all entries are validated before the commit.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbItemCategorySpawnRateBatchResult.

<!-- ccb-lua-function:CcbItemCategoriesApi.spawn_rate -->
#### `ccb.services.item_categories.spawn_rate(id)` {#ccbitemcategoriesapi-spawn_rate}

Perform the spawn rate operation on `CcbItemCategoriesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_category&gt; Existing native item category.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the current runtime spawn-rate number.

### `CcbInventoryApi` {#ccbinventoryapi}

<!-- ccb-lua-class:CcbInventoryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17547)

Data structure for ccb inventory api.

**Functions & Methods (34):**

<!-- ccb-lua-function:CcbInventoryApi.carried_items -->
#### `CcbInventoryApi.carried_items(character)` {#ccbinventoryapi-carried_items}

Return the Character's complete native inventory selection in traversal order. Includes the physical wielded item, worn items, and their nested contents.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a dense array of exact item handles.

<!-- ccb-lua-function:CcbInventoryApi.category_count -->
#### `CcbInventoryApi.category_count(character, category)` {#ccbinventoryapi-category_count}

Perform the category count operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `category` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_category&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.choose -->
#### `CcbInventoryApi.choose(character, candidates, title)` {#ccbinventoryapi-choose}

Perform the choose operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `candidates` (<code>GameHandle[]</code>) — Exact item handles belonging to character.
    - `title` (<code>string</code>, optional) — Value for title.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.choose_many -->
#### `CcbInventoryApi.choose_many(character, candidates, title)` {#ccbinventoryapi-choose_many}

Perform the choose many operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `candidates` (<code>GameHandle[]</code>) — Exact item handles belonging to character.
    - `title` (<code>string</code>, optional) — Value for title.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.choose_many_map -->
#### `CcbInventoryApi.choose_many_map(character, candidates, options)` {#ccbinventoryapi-choose_many_map}

Perform the choose many map operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `candidates` (<code>GameHandle[]</code>) — Exact map item handles.
    - `options` ([<code>CcbInventoryChoiceOptions</code>](#ccbinventorychoiceoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.choose_map -->
#### `CcbInventoryApi.choose_map(character, candidates, options)` {#ccbinventoryapi-choose_map}

Perform the choose map operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `candidates` (<code>GameHandle[]</code>) — Exact map item handles.
    - `options` ([<code>CcbInventoryChoiceOptions</code>](#ccbinventorychoiceoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.consume -->
#### `CcbInventoryApi.consume(character, item_type, count, charges)` {#ccbinventoryapi-consume}

Perform the consume operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `count` (<code>integer</code>, optional) — Value for count.
    - `charges` (<code>integer</code>, optional) — Value for charges.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.consume_by_type -->
#### `CcbInventoryApi.consume_by_type(character, item_type, count, charges)` {#ccbinventoryapi-consume_by_type}

Uses the native Character search, including tool charges. Unknown IDs follow the native undefined-item and missing-popup path. Insufficient charges can still fall through to the amount branch; an unmatched request opens the native missing-item popup.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt; whose type is consumed.
    - `count` (<code>integer</code>) — Native signed-int item count; negative and zero values retain native behavior.
    - `charges` (<code>integer</code>) — Native signed-int charge count; matching charges may come from tools.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbInventoryConsumeByTypeResult.

<!-- ccb-lua-function:CcbInventoryApi.consume_dialogue_sum -->
#### `CcbInventoryApi.consume_dialogue_sum(alpha, beta, participant, entries)` {#ccbinventoryapi-consume_dialogue_sum}

Apply native u_consume_item_sum/npc_consume_item_sum inventory mutations to the selected Character. Scans owned recursive inventory, nearby map items, and loaded vehicle cargo as one unordered candidate set. Rows are processed in order with shared fractional coverage. Whole-item removal spills contents; charge stacks may be decremented in place. Mutation is incremental and has no rollback. Accepts an empty array or up to 128 dense rows with finite positive amounts <= 1000000000. Unknown item IDs are native no-match values. When the requested alpha/beta participant is absent, use the other provided participant, matching mutable dialogue::actor fallback. Native debug logging for the missing-beta fallback is not reproduced.

- **Parameters**
    - `alpha` (<code>GameHandle|nil</code>) — Exact live dialogue alpha Character, when proven by the caller.
    - `beta` (<code>GameHandle|nil</code>) — Exact live dialogue beta Character, when proven by the caller.
    - `participant` (<code>CcbInventoryDialogueParticipant</code>) — Native role requested by the effect.
    - `entries` (<code>CcbInventoryConsumeSumEntry[]</code>) — Ordered dense weighted item rows.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.consume_sum -->
#### `CcbInventoryApi.consume_sum(character, entries)` {#ccbinventoryapi-consume_sum}

Perform the consume sum operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `entries` (<code>table</code>) — Value for entries.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.contains -->
#### `CcbInventoryApi.contains(character, item)` {#ccbinventoryapi-contains}

Query ownership of this exact item instance, including nested, worn and wielded items.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Item; stale identities return the normal handle error.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is the native Character::has_item result.

<!-- ccb-lua-function:CcbInventoryApi.give -->
#### `CcbInventoryApi.give(character, item_type, quantity, options)` {#ccbinventoryapi-give}

Perform the give operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `quantity` (<code>integer</code>) — Value for quantity.
    - `options` ([<code>CcbInventoryGiveOptions</code>](#ccbinventorygiveoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.give_group -->
#### `CcbInventoryApi.give_group(character, group, options)` {#ccbinventoryapi-give_group}

Perform the give group operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_group&gt;
    - `options` ([<code>CcbInventoryGiveOptions</code>](#ccbinventorygiveoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.hand_in -->
#### `CcbInventoryApi.hand_in(character, recipient, item_type, count, charges)` {#ccbinventoryapi-hand_in}

Perform the hand in operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `recipient` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `count` (<code>integer</code>, optional) — Value for count.
    - `charges` (<code>integer</code>, optional) — Value for charges.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.has_item_flag -->
#### `CcbInventoryApi.has_item_flag(character, flag)` {#ccbinventoryapi-has_item_flag}

Perform the has item flag operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.has_item_type_flag -->
#### `CcbInventoryApi.has_item_type_flag(character, flag)` {#ccbinventoryapi-has_item_type_flag}

Test item type flags as native u_has_item_with_flag/npc_has_item_with_flag conditions do. This checks flags declared on item types, not per-instance flags. An unknown but well-formed flag ID keeps the native cache behavior.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.has_items -->
#### `CcbInventoryApi.has_items(character, item_type, count, charges)` {#ccbinventoryapi-has_items}

Perform the has items operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Valid GameId&lt;item&gt; queried with native u_has_items/npc_has_items count and charge rules.
    - `count` (<code>integer</code>) — Non-negative requested item count, at most 1000000000.
    - `charges` (<code>integer</code>) — Non-negative requested charge count, at most 1000000000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — boolean native-style item requirement result.

<!-- ccb-lua-function:CcbInventoryApi.has_items_sum -->
#### `CcbInventoryApi.has_items_sum(character, entries)` {#ccbinventoryapi-has_items_sum}

Perform the has items sum operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle; counts its crafting inventory and all cargo of loaded vehicles owned by its faction.
    - `entries` (<code>CcbInventorySumEntry[]</code>) — Dense array of 1..128 weighted item entries.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.has_software -->
#### `CcbInventoryApi.has_software(character, software, minimum_charges, device)` {#ccbinventoryapi-has_software}

Perform the has software operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `software` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `minimum_charges` (<code>integer</code>, optional) — Value for minimum charges.
    - `device` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;item&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.has_stolen_from -->
#### `CcbInventoryApi.has_stolen_from(holder, owner)` {#ccbinventoryapi-has_stolen_from}

Search the holder's native inventory dump and test each item with `item:is_old_owner(owner, true)`, matching the legacy stolen-item condition. An item with no old-owner faction therefore matches, as it does natively.

- **Parameters**
    - `holder` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character whose inventory is searched.
    - `owner` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character compared with each item's old owner.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a boolean.

<!-- ccb-lua-function:CcbInventoryApi.has_type -->
#### `CcbInventoryApi.has_type(character, item_type)` {#ccbinventoryapi-has_type}

Check for a carried instance or a positive native charge count of this item type.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is true when the Character has the item type.

<!-- ccb-lua-function:CcbInventoryApi.has_worn_flag -->
#### `CcbInventoryApi.has_worn_flag(character, flag, body_part)` {#ccbinventoryapi-has_worn_flag}

Perform the has worn flag operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;
    - `body_part` ([<code>GameId</code>](entrypoint-and-core.md#gameid), optional) — GameId&lt;body_part&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.is_wearing -->
#### `CcbInventoryApi.is_wearing(character, item_type)` {#ccbinventoryapi-is_wearing}

Perform the is wearing operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.item_radiation -->
#### `CcbInventoryApi.item_radiation(character, flag, aggregate)` {#ccbinventoryapi-item_radiation}

Perform the item radiation operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;
    - `aggregate` (<code>&#x27;first&#x27;|&#x27;last&#x27;|&#x27;min&#x27;|&#x27;max&#x27;|&#x27;sum&#x27;|&#x27;average&#x27;</code>, optional) — Value for aggregate.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.items_of_type -->
#### `CcbInventoryApi.items_of_type(character, item_type, shuffle)` {#ccbinventoryapi-items_of_type}

Capture all exact matches in native carried-item order, including wielded, worn and nested items.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;.
    - `shuffle` (<code>boolean</code>, optional) — Shuffle the matches with the native shared game RNG inside a writable callback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is a dense array of live item handles.

<!-- ccb-lua-function:CcbInventoryApi.items_with_flag -->
#### `CcbInventoryApi.items_with_flag(character, flag)` {#ccbinventoryapi-items_with_flag}

Capture all carried items with the effective native flag, in native traversal order.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `flag` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;json_flag&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is a dense array of live item handles.

<!-- ccb-lua-function:CcbInventoryApi.receive_group -->
#### `CcbInventoryApi.receive_group(character, group, options)` {#ccbinventoryapi-receive_group}

Perform the receive group operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_group&gt;.
    - `options` ([<code>CcbInventoryReceiptOptions</code>](#ccbinventoryreceiptoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains id, attempted_instances and accepted_instances. Uses native group generation and drop fallback.

<!-- ccb-lua-function:CcbInventoryApi.receive_item -->
#### `CcbInventoryApi.receive_item(character, item_type, quantity, options)` {#ccbinventoryapi-receive_item}

Deliver native-default items through native i_add_or_drop, including drop fallback. Preserves default ammunition and PRESERVE_SPAWN_LOC; charge-counted items use quantity as their charges.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;.
    - `quantity` (<code>integer</code>) — Native signed-int quantity, including zero and negative values.
    - `options` ([<code>CcbInventoryReceiptOptions</code>](#ccbinventoryreceiptoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value contains id, name, attempted_instances and accepted_instances. Name is the native display text of the prepared item or container.

<!-- ccb-lua-function:CcbInventoryApi.remove_type -->
#### `CcbInventoryApi.remove_type(character, item_type)` {#ccbinventoryapi-remove_type}

Removes matching items from inventory, worn equipment, wielded item, and nested contents.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains the item id and matching-item removal count.

<!-- ccb-lua-function:CcbInventoryApi.resources -->
#### `CcbInventoryApi.resources(character, item_type, quantity)` {#ccbinventoryapi-resources}

Perform the resources operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `quantity` (<code>integer</code>) — Value for quantity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.transfer_by_type -->
#### `CcbInventoryApi.transfer_by_type(character, recipient, item_type, count)` {#ccbinventoryapi-transfer_by_type}

Perform the transfer by type operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character inventory source.
    - `recipient` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character recipient; transferred fragments receive this Character's faction as owner.
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `count` (<code>integer</code>) — Positive quantity within 1..1000000000; charge-counted items transfer matching charges first, then native item-count fallback.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbInventoryTransferByTypeResult. An insufficient-stock request is a successful service call with `matched = false` and no inventory mutation.

<!-- ccb-lua-function:CcbInventoryApi.weapon_state -->
#### `CcbInventoryApi.weapon_state(character)` {#ccbinventoryapi-weapon_state}

Read native weapon state without changing equipment. `can_stow` is false when the Character has no selected wielded weapon.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbInventoryWeaponState.

<!-- ccb-lua-function:CcbInventoryApi.wielded_matches -->
#### `CcbInventoryApi.wielded_matches(character, criterion)` {#ccbinventoryapi-wielded_matches}

Perform the wielded matches operation on `CcbInventoryApi`.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character handle.
    - `criterion` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — A json_flag, weapon_category, skill, ammunition, or material. Material matches a positive native material portion.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbInventoryApi.worn_items -->
#### `CcbInventoryApi.worn_items(character)` {#ccbinventoryapi-worn_items}

Capture all directly worn items in native carried-item order.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is a dense array of live item handles.

## Option & Snapshot Tables (54)

#### `CcbRecipesApi` {#ccbrecipesapi}

<!-- ccb-lua-class:CcbRecipesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19783</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19783)

Data structure for ccb recipes api.

#### `CcbBoundedItemList` {#ccbboundeditemlist}

<!-- ccb-lua-class:CcbBoundedItemList -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20480)

Data structure for ccb bounded item list.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | Mapping table for items. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

#### `CcbCraftingStartResult` {#ccbcraftingstartresult}

<!-- ccb-lua-class:CcbCraftingStartResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19793) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb crafting start result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCraftingStartValue</code>](#ccbcraftingstartvalue) | Configuration field for value. |

#### `CcbCraftingStartValue` {#ccbcraftingstartvalue}

<!-- ccb-lua-class:CcbCraftingStartValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19786</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19786)

Data structure for ccb crafting start value.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>recipe</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;recipe&gt; |
| <code>batch</code> | <code>integer</code> | Integer value for batch. |
| <code>continue_while_possible</code> | <code>boolean</code> | Boolean flag for continue while possible. |
| <code>craft_activity_active</code> | <code>boolean</code> | Boolean flag for craft activity active. |
| <code>activity?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;activity&gt; |

#### `CcbEquipmentDisplacedItem` {#ccbequipmentdisplaceditem}

<!-- ccb-lua-class:CcbEquipmentDisplacedItem -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17822)

Data structure for ccb equipment displaced item.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_uid</code> | <code>integer</code> | Display-only UID of the displaced source Item. |
| <code>source_handle_stale</code> | <code>boolean</code> | Always true after a committed displacement. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | New exact handle after displacement into the destination holder. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the displaced Item. |

#### `CcbEquipmentError` {#ccbequipmenterror}

<!-- ccb-lua-class:CcbEquipmentError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17819</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17819) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

Data structure for ccb equipment error.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>CcbEquipmentErrorCode</code> | Stable preflight, operation, or rollback rejection. |

#### `CcbEquipmentResult` {#ccbequipmentresult}

<!-- ccb-lua-class:CcbEquipmentResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17842</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17842) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb equipment result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEquipmentValue</code>](#ccbequipmentvalue) | Present only after the atomic equipment transaction commits. |
| <code>error?</code> | [<code>CcbEquipmentError</code>](#ccbequipmenterror) | Present when preflight, operation, or rollback rejects the request. |

#### `CcbEquipmentStowResult` {#ccbequipmentstowresult}

<!-- ccb-lua-class:CcbEquipmentStowResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17851) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb equipment stow result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEquipmentStowValue</code>](#ccbequipmentstowvalue) | Present when the native operation was invoked. |
| <code>error?</code> | [<code>CcbEquipmentError</code>](#ccbequipmenterror) | Present when the exact actor handle is rejected. |

#### `CcbEquipmentStowValue` {#ccbequipmentstowvalue}

<!-- ccb-lua-class:CcbEquipmentStowValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17846</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17846)

Data structure for ccb equipment stow value.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>invoked</code> | <code>true</code> | True when the native stow branch was invoked; i_add may discard the physical Item when no pocket accepts it. |
| <code>path</code> | <code>CcbEquipmentStowPath</code> | 'weapon_bionic' deactivates the selected weapon bionic; 'remove_weapon_i_add' force-runs the native physical-item path. |
| <code>bionic_deactivated?</code> | <code>boolean</code> | Native deactivate_bionic result; false does not fall through to inventory stowing. |

#### `CcbEquipmentValue` {#ccbequipmentvalue}

<!-- ccb-lua-class:CcbEquipmentValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17828)

Data structure for ccb equipment value.

**Fields (12):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>true</code> | True only after the complete equipment transaction commits. |
| <code>changed</code> | <code>boolean</code> | Always true for a committed equipment operation. |
| <code>operation</code> | <code>CcbEquipmentOperation</code> | Configuration field for operation. |
| <code>source_uid</code> | <code>integer</code> | Display-only UID of the requested source Item. |
| <code>source_handle_stale</code> | <code>boolean</code> | Always true after a committed operation. |
| <code>old_handle_stale</code> | <code>boolean</code> | Alias for source_handle_stale. |
| <code>source_holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Exact source holder proven during preflight. |
| <code>destination_holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Explicit Character inventory destination. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | New exact handle for the equipped or unequipped Item. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the resulting Item. |
| <code>displaced</code> | <code>CcbEquipmentDisplacedItem[]</code> | Dense displaced-item results; empty when no Item was displaced. |
| <code>displaced_count</code> | <code>integer</code> | Number of displaced Items returned. |

#### `CcbInventoryChoiceOptions` {#ccbinventorychoiceoptions}

<!-- ccb-lua-class:CcbInventoryChoiceOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L476)

Data structure for ccb inventory choice options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | String or ID for title. |
| <code>allow_cancel?</code> | <code>boolean</code> | Boolean flag for allow cancel. |

#### `CcbInventoryConsumeByTypeResult` {#ccbinventoryconsumebytyperesult}

<!-- ccb-lua-class:CcbInventoryConsumeByTypeResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17734</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17734)

Data structure for ccb inventory consume by type result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; that was requested. |
| <code>count</code> | <code>integer</code> | Effective native item count after count-by-charges conversion. |
| <code>charges</code> | <code>integer</code> | Effective native charge count after count-by-charges conversion. |
| <code>matched</code> | <code>boolean</code> | Whether the native amount-or-charge branch matched; zero-count requests can match without changing items. |

#### `CcbInventoryConsumeSumEntry` {#ccbinventoryconsumesumentry}

<!-- ccb-lua-class:CcbInventoryConsumeSumEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17550</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17550)

Data structure for ccb inventory consume sum entry.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; Static item type ID. Unknown IDs are accepted and match no items, as in native itype_id lookup. |
| <code>amount</code> | <code>number</code> | Finite positive value no greater than 1000000000. |

#### `CcbInventoryGiveOptions` {#ccbinventorygiveoptions}

<!-- ccb-lua-class:CcbInventoryGiveOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L480)

Data structure for ccb inventory give options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>birthday?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Configuration field for birthday. |
| <code>charges?</code> | <code>integer</code> | Integer value for charges. |

#### `CcbInventoryReceiptOptions` {#ccbinventoryreceiptoptions}

<!-- ccb-lua-class:CcbInventoryReceiptOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17710)

Data structure for ccb inventory receipt options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force_equip?</code> | <code>boolean</code> | Use native wear/wield/inventory fallback; defaults to false. This native dispatch has no success return and counts as an accepted attempt after dispatch. |
| <code>container?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | For receive_item, create one container of this item type and attempt to fill it with the requested charges before delivery. |

#### `CcbInventorySumEntry` {#ccbinventorysumentry}

<!-- ccb-lua-class:CcbInventorySumEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17639</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17639)

Data structure for ccb inventory sum entry.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; queried by native item type id. |
| <code>amount</code> | <code>number</code> | Finite desired quantity in (0, 1000000000]. |

#### `CcbInventoryTransferByTypeResult` {#ccbinventorytransferbytyperesult}

<!-- ccb-lua-class:CcbInventoryTransferByTypeResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17758)

Data structure for ccb inventory transfer by type result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; whose type was transferred. |
| <code>count</code> | <code>integer</code> | Native positive item count, interpreted as charges for charge-counted types when enough charges are available. |
| <code>matched</code> | <code>boolean</code> | Whether the native charge-first/amount-fallback inventory search found enough stock. |
| <code>kind</code> | <code>&quot;charges&quot;&#124;&quot;items&quot;&#124;&quot;none&quot;</code> | Which native inventory branch supplied the transferred fragments. |
| <code>fragments</code> | <code>integer</code> | Number of item fragments returned by the native inventory operation. |
| <code>notice</code> | <code>string</code> | Native success or missing-item popup text. |

#### `CcbInventoryWeaponState` {#ccbinventoryweaponstate}

<!-- ccb-lua-class:CcbInventoryWeaponState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17563</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17563)

Data structure for ccb inventory weapon state.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>armed</code> | <code>boolean</code> | True when the Character has a wielded item selected for attacks. |
| <code>can_stow</code> | <code>boolean</code> | Native stow result, including weapon-bionic deactivation and current storage capacity. |
| <code>can_drop</code> | <code>boolean</code> | Whether the armed Character's wielded item can be dropped. |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | The native NO_UNWIELD flag prevents dropping; an unarmed Character returns false. Wielded item type id, when an item is wielded. |
| <code>uid?</code> | <code>integer</code> | Wielded item UID, when an item is wielded. |

#### `CcbItemActivationOptions` {#ccbitemactivationoptions}

<!-- ccb-lua-class:CcbItemActivationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17327)

Data structure for ccb item activation options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Required explicit absolute map-square target; no current-tile fallback. |

#### `CcbItemActivationResult` {#ccbitemactivationresult}

<!-- ccb-lua-class:CcbItemActivationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17330</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17330)

Data structure for ccb item activation result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Boolean flag for accepted. |
| <code>destroyed</code> | <code>boolean</code> | Boolean flag for destroyed. |
| <code>stale</code> | <code>boolean</code> | True when the input handle no longer resolves. |
| <code>method</code> | <code>string</code> | String or ID for method. |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | Detached item snapshot when still live. |
| <code>handle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Replacement/current handle when still live. |

#### `CcbItemActivityResult` {#ccbitemactivityresult}

<!-- ccb-lua-class:CcbItemActivityResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17338)

Data structure for ccb item activity result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>quantity</code> | <code>integer</code> | Integer value for quantity. |
| <code>item_uid</code> | <code>integer</code> | Display-only UID; never used to resolve a handle. |
| <code>input_handle_retired</code> | <code>boolean</code> | The scheduled operation retires the input handle before it runs. |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | Detached activity snapshot. |

#### `CcbItemCategorySpawnRateBatchResult` {#ccbitemcategoryspawnratebatchresult}

<!-- ccb-lua-class:CcbItemCategorySpawnRateBatchResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17382)

Data structure for ccb item category spawn rate batch result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemCategorySpawnRateResult[]</code> | Results in submitted order. |
| <code>count</code> | <code>integer</code> | Number of committed unique category updates. |

#### `CcbItemCategorySpawnRateOptions` {#ccbitemcategoryspawnrateoptions}

<!-- ccb-lua-class:CcbItemCategorySpawnRateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17372)

Data structure for ccb item category spawn rate options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item_category&gt; Existing native item category. |
| <code>spawn_rate</code> | <code>number</code> | Finite multiplier in the inclusive range 0..1000000. |

#### `CcbItemCategorySpawnRateResult` {#ccbitemcategoryspawnrateresult}

<!-- ccb-lua-class:CcbItemCategorySpawnRateResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17376</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17376)

Data structure for ccb item category spawn rate result.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item_category&gt; Category whose runtime rate was changed. |
| <code>before</code> | <code>number</code> | Runtime spawn rate before the commit. |
| <code>after</code> | <code>number</code> | Runtime spawn rate after the commit. |
| <code>changed</code> | <code>boolean</code> | Whether the runtime spawn rate changed. |

#### `CcbItemFaultOptions` {#ccbitemfaultoptions}

<!-- ccb-lua-class:CcbItemFaultOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17365</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17365)

Data structure for ccb item fault options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Boolean flag for force. |
| <code>message?</code> | <code>boolean</code> | Boolean flag for message. |
| <code>holder?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character handle owning the item; never inferred. |

#### `CcbItemHolder` {#ccbitemholder}

<!-- ccb-lua-class:CcbItemHolder -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17273)

Data structure for ccb item holder.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;map_tile&#x27;&#124;&#x27;container_pocket&#x27;&#124;&#x27;vehicle_cargo&#x27;</code> | Typed native holder kind; no item_location or string path is accepted. |
| <code>character?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character owner when kind is character. |
| <code>slot?</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | Explicit Character position when kind is character. |
| <code>tile?</code> | [<code>MapTileToken</code>](content.md#maptiletoken) | Exact token when kind is map_tile; bare/local/OMT coordinates are rejected. |
| <code>container?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact container Item handle when kind is container_pocket. |
| <code>pocket_index?</code> | <code>integer</code> | Zero-based native pocket index when kind is container_pocket. |
| <code>vehicle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Vehicle handle when kind is vehicle_cargo. |
| <code>part?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact stable VehiclePart handle owned by `vehicle`; no part-index lookup is accepted. |

#### `CcbItemPageContinuation` {#ccbitempagecontinuation}

<!-- ccb-lua-class:CcbItemPageContinuation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17264)

Data structure for ccb item page continuation.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>continuation_id</code> | <code>integer</code> | Opaque single-use cursor id; do not construct or reuse after consumption. |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Root holder bound to this cursor. |
| <code>page_size</code> | <code>integer</code> | Bound page size. |
| <code>max_depth</code> | <code>integer</code> | Bound nested-container depth. |
| <code>recursive</code> | <code>boolean</code> | Whether nested contents are traversed. |
| <code>same_runtime_world_holder</code> | <code>boolean</code> | True; runtime, world, holder, options, and holder mutation must remain unchanged. |
| <code>reason</code> | <code>&#x27;page&#x27;&#124;&#x27;node_budget&#x27;</code> | Configuration field for reason. |

#### `CcbItemPageEntry` {#ccbitempageentry}

<!-- ccb-lua-class:CcbItemPageEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17283)

Data structure for ccb item page entry.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact generation-safe Item handle. |
| <code>snapshot</code> | <code>table&lt;string, any&gt;</code> | Detached bounded Item snapshot; no borrowed pointer. |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Exact holder of this Item at query time. |
| <code>depth</code> | <code>integer</code> | Zero for a direct holder item. |
| <code>uid</code> | <code>integer</code> | Display-only UID; never used to resume a cursor. |
| <code>parent_uid?</code> | <code>integer</code> | Display-only immediate parent UID. |

#### `CcbItemPageResult` {#ccbitempageresult}

<!-- ccb-lua-class:CcbItemPageResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17291)

Data structure for ccb item page result.

**Fields (11):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemPageEntry[]</code> | Dense bounded page. |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Explicit query root holder. |
| <code>page_size</code> | <code>integer</code> | Requested bounded page size. |
| <code>returned</code> | <code>integer</code> | Number of entries in this page. |
| <code>complete</code> | <code>boolean</code> | True only when traversal reached its natural end under the query bounds. |
| <code>truncated</code> | <code>boolean</code> | True when a page, node budget, max depth, cycle, repetition, or invalid pocket stopped traversal. |
| <code>stop_reason</code> | <code>&#x27;empty&#x27;&#124;&#x27;complete&#x27;&#124;&#x27;page&#x27;&#124;&#x27;node_budget&#x27;&#124;&#x27;max_depth&#x27;&#124;&#x27;cycle&#x27;&#124;&#x27;repeated_item&#x27;&#124;&#x27;invalid_pocket&#x27;&#124;&#x27;stale_cursor&#x27;</code> | Configuration field for stop reason. |
| <code>max_depth</code> | <code>integer</code> | Explicit maximum nested depth. |
| <code>recursive</code> | <code>boolean</code> | Whether nested contents were traversed. |
| <code>continuation?</code> | [<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation) | Single-use continuation when traversal can safely resume. |
| <code>next?</code> | [<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation) | Alias of continuation for callers that use next cursors. |

#### `CcbItemRelocationValue` {#ccbitemrelocationvalue}

<!-- ccb-lua-class:CcbItemRelocationValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15434</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15434)

Data structure for ccb item relocation value.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Whether the destination accepted the copied item. |
| <code>changed</code> | <code>boolean</code> | Whether the source was moved or removed. |
| <code>source_removed</code> | <code>boolean</code> | Whether the original item was removed. |
| <code>before</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Original absolute map-square position. |
| <code>requested</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Requested absolute map-square destination. |
| <code>after?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Destination on acceptance; original position for a rejected item_at move, absent for a consumed rejected teleport. |
| <code>handle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Fresh destination identity when still in the active map; absent for remote placement or a consumed identity. |
| <code>remote?</code> | <code>boolean</code> | Whether acceptance used a detached destination map. |
| <code>reason?</code> | <code>string</code> | Native rejection reason. |

#### `CcbItemTransferResult` {#ccbitemtransferresult}

<!-- ccb-lua-class:CcbItemTransferResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17354)

Data structure for ccb item transfer result.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | True only after destination insertion and exact source removal/charge mutation commit. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>quantity</code> | <code>integer</code> | Exact transferred quantity or charge count. |
| <code>source_handle_stale</code> | <code>boolean</code> | True for a full transfer; partial charge transfers retain the source handle. |
| <code>old_handle_stale</code> | <code>boolean</code> | Alias for source_handle_stale; the source handle is never silently re-resolved. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact generation-safe handle for the destination identity. |
| <code>source_holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Holder proven before the transfer. |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | Current typed destination holder. |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | Detached bounded snapshot of the destination item. |

#### `CcbItemTransformOptions` {#ccbitemtransformoptions}

<!-- ccb-lua-class:CcbItemTransformOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17315</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17315)

Data structure for ccb item transform options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>carrier?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character handle; if present the item must be owned by it. |
| <code>active?</code> | <code>boolean</code> | Boolean flag for active. |
| <code>browsed?</code> | <code>boolean</code> | Boolean flag for browsed. |

#### `CcbItemTransformResult` {#ccbitemtransformresult}

<!-- ccb-lua-class:CcbItemTransformResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17320</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17320)

Data structure for ccb item transform result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>before</code> | <code>table&lt;string, any&gt;</code> | Detached state before conversion. |
| <code>after</code> | <code>table&lt;string, any&gt;</code> | Detached state after conversion. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>old_handle_stale</code> | <code>boolean</code> | Always true; the input handle is retired. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | New generation-safe handle for the replacement identity. |

#### `CcbItemUpdateOptions` {#ccbitemupdateoptions}

<!-- ccb-lua-class:CcbItemUpdateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17304)

Data structure for ccb item update options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>charges?</code> | <code>integer</code> | Integer value for charges. |
| <code>damage?</code> | <code>integer</code> | Integer value for damage. |
| <code>degradation?</code> | <code>integer</code> | Integer value for degradation. |
| <code>burnt?</code> | <code>integer</code> | Integer value for burnt. |
| <code>favorite?</code> | <code>boolean</code> | Boolean flag for favorite. |
| <code>active?</code> | <code>boolean</code> | Boolean flag for active. |
| <code>browsed?</code> | <code>boolean</code> | Boolean flag for browsed. |
| <code>relative_rot?</code> | <code>number</code> | Numeric value for relative rot. |
| <code>rot?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Configuration field for rot. |

#### `CcbPickupAtOptions` {#ccbpickupatoptions}

<!-- ccb-lua-class:CcbPickupAtOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17344)

Data structure for ccb pickup at options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>extra_moves_per_item?</code> | <code>integer</code> | Native pickup extra-moves integer; negative values are passed through. |
| <code>max_volume_ml?</code> | <code>number</code> | Truncated toward zero to the native integer milliliter volume; values outside the native int range are rejected, and negative values are passed through. |
| <code>max_mass_g?</code> | <code>number</code> | Converted to integer milligrams by truncation toward zero; values outside native mass range are rejected, and negative values are passed through. This is the manual API's numeric limit, not a claim that legacy EOC max_mass migrates equivalently. |

#### `CcbPickupAtResult` {#ccbpickupatresult}

<!-- ccb-lua-class:CcbPickupAtResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17349)

Data structure for ccb pickup at result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scheduled</code> | <code>boolean</code> | True when the native picker returned at least one selection and the character received one pickup activity. |
| <code>selected_count</code> | <code>integer</code> | Number of selected drop locations returned by the native picker. |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | Detached activity snapshot after selection; unchanged when scheduled is false. |

#### `CcbPlatformRecipeCategoryForget` {#ccbplatformrecipecategoryforget}

<!-- ccb-lua-class:CcbPlatformRecipeCategoryForget -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19880)

Data structure for ccb platform recipe category forget.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether at least one learned recipe was forgotten. |
| <code>forgotten_count</code> | <code>integer</code> | Number of learned recipes removed. |
| <code>known_before</code> | <code>integer</code> | Learned-recipe count before removal. |
| <code>known_after</code> | <code>integer</code> | Learned-recipe count after removal. |
| <code>category</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;crafting_category&gt; used for selection. |
| <code>subcategory?</code> | <code>string</code> | Optional native subcategory selector. |

#### `CcbRecipePage` {#ccbrecipepage}

<!-- ccb-lua-class:CcbRecipePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19769)

Data structure for ccb recipe page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | Mapping table for items. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |
| <code>batch</code> | <code>integer</code> | Integer value for batch. |

#### `CcbRecipeQueryOptions` {#ccbrecipequeryoptions}

<!-- ccb-lua-class:CcbRecipeQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19758)

Data structure for ccb recipe query options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Positive bounded page size. |
| <code>batch?</code> | <code>integer</code> | Positive native crafting batch. |
| <code>include_obsolete?</code> | <code>boolean</code> | Boolean flag for include obsolete. |
| <code>known?</code> | <code>boolean</code> | Boolean flag for known. |
| <code>craftable?</code> | <code>boolean</code> | Boolean flag for craftable. |
| <code>skill?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;skill&gt; |
| <code>result?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; |
| <code>flag?</code> | <code>string</code> | String or ID for flag. |

#### `CcbRequirementQueryOptions` {#ccbrequirementqueryoptions}

<!-- ccb-lua-class:CcbRequirementQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19778)

Data structure for ccb requirement query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative bounded page offset. |
| <code>limit?</code> | <code>integer</code> | Positive bounded page size. |
| <code>batch?</code> | <code>integer</code> | Positive native crafting batch. |

#### `CcbTradeAllowanceSettlement` {#ccbtradeallowancesettlement}

<!-- ccb-lua-class:CcbTradeAllowanceSettlement -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18469)

Data structure for ccb trade allowance settlement.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_allowance&#x27;</code> | Commit the allowance and native offer price already bound into the quote. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Cash-denominated NPC allowance; no cash balance is transferred. |

#### `CcbTradeCommitError` {#ccbtradecommiterror}

<!-- ccb-lua-class:CcbTradeCommitError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18598) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

Data structure for ccb trade commit error.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>code</code> | <code>CcbTradeCommitErrorCode</code> | Stable commit rejection, stale, or rollback code. |

#### `CcbTradeCommitLineResult` {#ccbtradecommitlineresult}

<!-- ccb-lua-class:CcbTradeCommitLineResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18601</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18601)

Data structure for ccb trade commit line result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | Configuration field for direction. |
| <code>item_uid</code> | <code>integer</code> | Source Item UID captured by the quote. |
| <code>transferred_item_uid</code> | <code>integer</code> | Destination Item UID after full or partial extraction. |
| <code>quantity</code> | <code>integer</code> | Exact quantity transferred. |
| <code>total</code> | <code>integer</code> | Detached authoritative quoted line total. |

#### `CcbTradeCommitResult` {#ccbtradecommitresult}

<!-- ccb-lua-class:CcbTradeCommitResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18628) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb trade commit result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbTradeCommitValue</code>](#ccbtradecommitvalue) | Present only after atomic Item transfer and publication of the selected NPC debt or allowance settlement. |
| <code>error?</code> | [<code>CcbTradeCommitError</code>](#ccbtradecommiterror) | Present for invalid, consumed, stale, rejected, or rollback-failed commits. |

#### `CcbTradeCommitValue` {#ccbtradecommitvalue}

<!-- ccb-lua-class:CcbTradeCommitValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18608</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18608)

Data structure for ccb trade commit value.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>committed</code> | <code>true</code> | True only after every Item and settlement publication succeeds. |
| <code>allowance?</code> | <code>integer</code> | Native allowance bound at quote time; present only for npc_allowance. |
| <code>allowance_offer_price?</code> | <code>number</code> | Native selling offer price bound at quote time; may be fractional. |
| <code>consumed</code> | <code>true</code> | The QuoteToken is permanently single-use after success. |
| <code>quote_id</code> | <code>integer</code> | Committed quote identity. |
| <code>commit_generation</code> | <code>integer</code> | Monotonic generation after consuming the token. |
| <code>settlement_strategy</code> | <code>CcbTradeCommitSettlementStrategy</code> | Configuration field for settlement strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Configuration field for currency. |
| <code>settlement_amount</code> | <code>integer</code> | Authoritative net amount applied to the NPC debt account. |
| <code>debt_before</code> | <code>integer</code> | NPC debt before publication. |
| <code>debt_after</code> | <code>integer</code> | NPC debt after publication. |
| <code>sold_before</code> | <code>integer</code> | NPC sold/opinion value before publication. |
| <code>sold_after</code> | <code>integer</code> | NPC sold/opinion value after publication. |
| <code>buyer_cash_before</code> | <code>integer</code> | Detached buyer cash snapshot. |
| <code>seller_cash_before</code> | <code>integer</code> | Detached seller cash snapshot. |
| <code>buyer_cash_after</code> | <code>integer</code> | Detached buyer cash after the selected settlement plan. |
| <code>seller_cash_after</code> | <code>integer</code> | Detached seller cash after the selected settlement plan. |
| <code>lines</code> | <code>CcbTradeCommitLineResult[]</code> | Detached per-line transfer results. |

#### `CcbTradeNpcDebtSettlement` {#ccbtradenpcdebtsettlement}

<!-- ccb-lua-class:CcbTradeNpcDebtSettlement -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18465)

Data structure for ccb trade npc debt settlement.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_debt&#x27;</code> | Ordinary NPC debt settlement. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit cash-denominated NPC debt account. |

#### `CcbTradeQuoteHolder` {#ccbtradequoteholder}

<!-- ccb-lua-class:CcbTradeQuoteHolder -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18476)

Data structure for ccb trade quote holder.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | Exact Character owner; contained sources additionally name the exact container and pocket. No map/vehicle or implicit selection. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character/NPC holder handle. |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;&#124;&#x27;contained&#x27;</code> | Explicit source slot; destinations must use inventory. |
| <code>container?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Required only for contained sources: exact Item container held by character. |
| <code>pocket_index?</code> | <code>integer</code> | Required only for contained sources: zero-based index across all native pockets; the Item must be a direct member. |

#### `CcbTradeQuoteHolderSnapshot` {#ccbtradequoteholdersnapshot}

<!-- ccb-lua-class:CcbTradeQuoteHolderSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18483) · **Inherits:** [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder)

Data structure for ccb trade quote holder snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>locator</code> | <code>table&lt;string, any&gt;</code> | Detached canonical holder locator captured at quote time. |
| <code>mutation_generation</code> | <code>integer</code> | Global holder epoch captured at quote time. |

#### `CcbTradeQuoteLineInput` {#ccbtradequotelineinput}

<!-- ccb-lua-class:CcbTradeQuoteLineInput -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18487)

Data structure for ccb trade quote line input.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | Explicit transfer direction. |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact generation-safe Item handle. |
| <code>quantity</code> | <code>integer</code> | Exact whole-item quantity or charge quantity; charge Items must use 1..current charges and non-charge Items must use 1. |
| <code>source_holder</code> | [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder) | Exact source holder matching direction. |
| <code>destination_holder</code> | [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder) | Exact destination holder matching direction. |

#### `CcbTradeQuoteLineSnapshot` {#ccbtradequotelinesnapshot}

<!-- ccb-lua-class:CcbTradeQuoteLineSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18498)

Data structure for ccb trade quote line snapshot.

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | Configuration field for direction. |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact quoted Item handle. |
| <code>item_uid</code> | <code>integer</code> | Exact Item UID captured at quote time. |
| <code>item_identity_generation</code> | <code>integer</code> | Exact Item identity generation captured at quote time. |
| <code>quantity</code> | <code>integer</code> | Exact requested quantity captured at quote time. |
| <code>charges_at_quote</code> | <code>integer</code> | Exact complete charge count captured at quote time. |
| <code>source_holder</code> | [<code>CcbTradeQuoteHolderSnapshot</code>](#ccbtradequoteholdersnapshot) | Canonical source holder locator and generation snapshot. |
| <code>destination_holder</code> | [<code>CcbTradeQuoteHolderSnapshot</code>](#ccbtradequoteholdersnapshot) | Canonical destination holder locator and generation snapshot. |
| <code>source_holder_mutation_generation</code> | <code>integer</code> | Global holder mutation epoch at quote time. |
| <code>destination_holder_mutation_generation</code> | <code>integer</code> | Global holder mutation epoch at quote time. |
| <code>unit_price</code> | <code>integer</code> | Authoritative detached barter per-unit price; zero for npc_allowance, whose price is allowance_offer_price. |
| <code>total</code> | <code>integer</code> | Authoritative detached barter line total; zero for npc_allowance. |
| <code>tax</code> | <code>integer</code> | Detached line tax; currently zero when the native rule has no tax. |
| <code>accepted</code> | <code>boolean</code> | True for a line in a successful detached quote. |
| <code>rejection_reason?</code> | <code>string</code> | Present only when a line is rejected. |

#### `CcbTradeQuoteOptions` {#ccbtradequoteoptions}

<!-- ccb-lua-class:CcbTradeQuoteOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18494</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18494)

Data structure for ccb trade quote options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>settlement</code> | [<code>CcbTradeQuoteSettlement</code>](#ccbtradequotesettlement) | Explicit settlement options with `strategy` and `currency`; no implicit participant or player-cash default. |
| <code>expiry_turns?</code> | <code>integer</code> | Positive bounded quote lifetime in turns. |

#### `CcbTradeQuoteSettlement` {#ccbtradequotesettlement}

<!-- ccb-lua-class:CcbTradeQuoteSettlement -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18458)

Data structure for ccb trade quote settlement.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | Explicit quote settlement preflight strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit supported currency; quote rejects other currencies. |
| <code>allowance?</code> | <code>integer</code> | Required only for npc_allowance; native signed int. One whole native offered Item, NPC seller and active avatar buyer required; strict price < owed + allowance. The native offer price is recomputed, never supplied by Lua. |

#### `CcbTradeQuoteSnapshot` {#ccbtradequotesnapshot}

<!-- ccb-lua-class:CcbTradeQuoteSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18515)

Data structure for ccb trade quote snapshot.

**Fields (33):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>TradeQuoteToken</code>](#tradequotetoken) | Runtime-owned nonpersistent QuoteToken. |
| <code>allowance?</code> | <code>integer</code> | Native allowance bound at quote time; present only for npc_allowance. |
| <code>allowance_offer_price?</code> | <code>number</code> | Native selling offer price bound at quote time; may be fractional. |
| <code>seller</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact seller Character/NPC handle. |
| <code>buyer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact buyer Character/NPC handle. |
| <code>seller_stable_id</code> | <code>integer</code> | Integer value for seller stable id. |
| <code>buyer_stable_id</code> | <code>integer</code> | Integer value for buyer stable id. |
| <code>seller_identity_generation</code> | <code>integer</code> | Integer value for seller identity generation. |
| <code>buyer_identity_generation</code> | <code>integer</code> | Integer value for buyer identity generation. |
| <code>holder_mutation_generation</code> | <code>integer</code> | Any Item mutation invalidates this quote and all other quotes. |
| <code>pricing_generation</code> | <code>integer</code> | Integer value for pricing generation. |
| <code>faction_generation</code> | <code>integer</code> | Integer value for faction generation. |
| <code>debt_generation</code> | <code>integer</code> | Integer value for debt generation. |
| <code>opinion_generation</code> | <code>integer</code> | Integer value for opinion generation. |
| <code>settlement_strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | Explicit selected settlement strategy. |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | Explicit supported currency; unsupported currencies are rejected. |
| <code>seller_to_buyer_total</code> | <code>integer</code> | Total authoritative value moving from seller to buyer. |
| <code>buyer_to_seller_total</code> | <code>integer</code> | Total authoritative value moving from buyer to seller. |
| <code>net</code> | <code>integer</code> | Net settlement amount before the selected strategy is applied. |
| <code>tax</code> | <code>integer</code> | Detached aggregate tax. |
| <code>settlement_amount</code> | <code>integer</code> | Detached selected-strategy settlement amount. |
| <code>debt_before</code> | <code>integer&#124;nil</code> | Detached NPC debt before settlement. |
| <code>debt_after</code> | <code>integer&#124;nil</code> | Detached NPC debt after settlement. |
| <code>sold_before</code> | <code>integer&#124;nil</code> | Detached NPC sold/opinion value before settlement. |
| <code>sold_after</code> | <code>integer&#124;nil</code> | Detached NPC sold/opinion value after settlement. |
| <code>buyer_cash_before</code> | <code>integer</code> | Integer value for buyer cash before. |
| <code>seller_cash_before</code> | <code>integer</code> | Integer value for seller cash before. |
| <code>free_exchange</code> | <code>boolean</code> | Whether the authoritative NPC rules permit free exchange. |
| <code>issued_turn</code> | <code>integer</code> | Integer value for issued turn. |
| <code>expires_turn</code> | <code>integer</code> | Integer value for expires turn. |
| <code>available_settlement_modes</code> | <code>string[]</code> | Modes explicitly accepted by the authoritative rules. |
| <code>lines</code> | <code>CcbTradeQuoteLineSnapshot[]</code> | Detached line snapshots. |
| <code>rejection_reasons</code> | <code>string[]</code> | Empty for a successful quote; rejected requests return CcbResult.error instead. |

#### `TradeQuoteToken` {#tradequotetoken}

<!-- ccb-lua-class:TradeQuoteToken -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18438</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18438)

Data structure for trade quote token.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>quote_id</code> | <code>integer</code> | Opaque runtime-owned quote identity; never serialized or constructed by Lua. |
| <code>runtime_generation</code> | <code>integer</code> | Runtime owner generation captured at issuance. |
| <code>world_generation</code> | <code>integer</code> | World generation captured at issuance. |
| <code>seller_stable_id</code> | <code>integer</code> | Exact seller Character/NPC stable identity. |
| <code>buyer_stable_id</code> | <code>integer</code> | Exact buyer Character/NPC stable identity. |
| <code>seller_identity_generation</code> | <code>integer</code> | Exact seller identity generation. |
| <code>buyer_identity_generation</code> | <code>integer</code> | Exact buyer identity generation. |
| <code>holder_mutation_generation</code> | <code>integer</code> | Global authoritative Item-holder mutation epoch; any Item mutation invalidates all quotes. |
| <code>pricing_generation</code> | <code>integer</code> | Detached authoritative pricing-input generation. |
| <code>faction_generation</code> | <code>integer</code> | Detached faction pricing-input generation. |
| <code>debt_generation</code> | <code>integer</code> | Detached NPC debt-input generation. |
| <code>opinion_generation</code> | <code>integer</code> | Detached NPC opinion-input generation. |
| <code>issued_turn</code> | <code>integer</code> | Turn at which the quote was issued. |
| <code>expires_turn</code> | <code>integer</code> | Exclusive expiry turn; the quote is stale at or after this turn. |
| <code>registered</code> | <code>boolean</code> | True only while the token is in the active runtime registry. |
| <code>is_valid</code> | <code>fun(self: TradeQuoteToken): boolean</code> | False after any runtime, world, participant, Item, holder, pricing, settlement, expiry, save, or shutdown invalidation. |
