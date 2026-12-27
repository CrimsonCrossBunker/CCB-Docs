---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-world
title: World, Maps & Vehicles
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
translation_source_fingerprint: d4d4d7e61fceb12cc8eddcdb29014b9c734ca3eeb4ef89f2ed1b0f37789cd533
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-world/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-world/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-world/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-world/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-world%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-world%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# World, Maps & Vehicles

Local maps, mapgen, overmap search, teleportation, vehicles, weather, zones, orbits, and coordinates.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Local Map, Coords & Mapgen](../../../../mods/local-map-and-mapgen.md) · [Overmap, Zones & Weather](../../../../mods/overmap-zones-and-weather.md) · [Vehicles & Orbital Space](../../../../mods/vehicles-and-space.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=120 volume_functions=183 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Spawn a bottle of clean water at the player's tile**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Read the avatar's local tripoint, then spawn 1 clean water on that tile
    local pos = ccb.services.characters.position(avatar)
    if pos.ok then ccb.services.world.spawn_item(pos.value, "water_clean", 1) end
end
```

## Modules in this Page

| Sub-module | What it does | Functions |
| --- | --- | --- |
| [<code>ccb.services.world</code>](#ccbworldapi) | Spawn items, check line of sight, light, fields, and objects | 25 |
| [<code>ccb.services.map</code>](#ccbmapapi) | Inspect and edit local map tiles and traps | 4 |
| [<code>ccb.services.mapgen</code>](#ccbmapgenapi) | Define, apply, or schedule map generation patches | 10 |
| [<code>ccb.services.overmap</code>](#ccbovermapapi) | Search overmap tiles, nearest cities, and edit overmap data | 20 |
| [<code>ccb.services.relocation</code>](#ccbrelocationapi) | Teleport characters or items and travel across maps | 12 |
| [<code>ccb.services.vehicles</code>](#ccbvehiclesapi) | Inspect vehicle parts and fuel, change speed, or toggle parts | 22 |
| [<code>ccb.services.weather</code>](#ccbweatherapi) | Check weather and forecasts, or override temp and wind | 21 |
| [<code>ccb.services.zones</code>](#ccbzonesapi) | Create, move, toggle, or delete map zones | 12 |
| [<code>ccb.services.space</code>](#ccbspaceapi) | Compute orbits, Moon position, transfers, radiation, and sight | 9 |
| [<code>ccb.services.environment_models</code>](#ccbenvironmentmodelsapi) | Query ionosphere, troposphere, and low-Earth-orbit models | 3 |
| [<code>ccb.services.coords</code>](#ccbcoordsapi) | Create and convert map points, lines, boxes, and areas | 45 |

## Modules & Functions

### `ccb.services.world` {#ccbworldapi}

<!-- ccb-lua-class:CcbWorldApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L644)

Data structure for ccb world api.

**Functions & Methods (25):**

<!-- ccb-lua-function:CcbWorldApi.bounds -->
#### `ccb.services.world.bounds()` {#ccbworldapi-bounds}

Perform the bounds operation on `CcbWorldApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Loaded reality-bubble map coordinate bounds snapshot.

<!-- ccb-lua-function:CcbWorldApi.dimension -->
#### `ccb.services.world.dimension()` {#ccbworldapi-dimension}

Perform the dimension operation on `CcbWorldApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string</code> — Current dimension prefix string (empty for the primary overworld dimension).

<!-- ccb-lua-function:CcbWorldApi.emit -->
#### `ccb.services.world.emit(position, emission, chance)` {#ccbworldapi-emit}

Perform the emit operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
    - `emission` (<code>string</code>) — Registered native emit id.
    - `chance` (<code>number</code>, optional) — Optional chance multiplier.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbWorldApi.field_strength -->
#### `ccb.services.world.field_strength(position, field)` {#ccbworldapi-field_strength}

Perform the field strength operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
    - `field` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;field_type&gt;.
- **Returns**
    - <code>integer</code> — Current field intensity at the position (0 when absent).

<!-- ccb-lua-function:CcbWorldApi.find_location -->
#### `ccb.services.world.find_location(origin, selector, options)` {#ccbworldapi-find_location}

Perform the find location operation on `CcbWorldApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square origin.
    - `selector` ([<code>CcbWorldLocationSelector</code>](#ccbworldlocationselector), optional) — Typed selector and optional matching GameId. Nil skips selector lookup while preserving native detached map loading.
    - `options` ([<code>CcbWorldFindLocationOptions</code>](#ccbworldfindlocationoptions), optional) — Bounded search and random-placement options.
- **Returns**
    - [<code>CcbWorldFindLocationResult</code>](#ccbworldfindlocationresult)

<!-- ccb-lua-function:CcbWorldApi.has_line_of_sight -->
#### `ccb.services.world.has_line_of_sight(first, second, range, with_fields)` {#ccbworldapi-has_line_of_sight}

Perform the has line of sight operation on `CcbWorldApi`.

- **Parameters**
    - `first` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — First absolute map-square position.
    - `second` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Second absolute map-square position.
    - `range` (<code>integer</code>, optional) — Optional explicit sight range.
    - `with_fields` (<code>boolean</code>, optional) — Whether to consider fields blocking sight.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbWorldApi.items_nearby -->
#### `ccb.services.world.items_nearby(origin, options)` {#ccbworldapi-items_nearby}

Perform the items nearby operation on `CcbWorldApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square search origin.
    - `options` ([<code>CcbWorldNearbyOptions</code>](#ccbworldnearbyoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of nearby ground item handles and snapshots.

<!-- ccb-lua-function:CcbWorldApi.light_level -->
#### `ccb.services.world.light_level(position)` {#ccbworldapi-light_level}

Perform the light level operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
- **Returns**
    - <code>integer</code> — Native light level at the position.

<!-- ccb-lua-function:CcbWorldApi.override_place_name -->
#### `ccb.services.world.override_place_name(name, duration, key)` {#ccbworldapi-override_place_name}

Queue a native place-name override. Translate authored text before calling if needed. Due time includes the native one-second offset and saturates only beyond the time_point range.

- **Parameters**
    - `name` (<code>string</code>) — Display text; empty, NUL and arbitrary-length strings are valid.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Any native signed-int duration, including zero and negative values.
    - `key` (<code>string</code>, optional) — Native event key; empty, NUL and arbitrary-length strings are valid.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWorldPlaceNameOverrideResult.

<!-- ccb-lua-function:CcbWorldApi.points_nearby -->
#### `ccb.services.world.points_nearby(origin, options)` {#ccbworldapi-points_nearby}

Perform the points nearby operation on `CcbWorldApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square coordinate.
    - `options` ([<code>CcbWorldPointsNearbyOptions</code>](#ccbworldpointsnearbyoptions), optional) — Bounded result page options.
- **Returns**
    - [<code>CcbWorldNearbyPointsPage</code>](#ccbworldnearbypointspage)

<!-- ccb-lua-function:CcbWorldApi.region -->
#### `ccb.services.world.region(center, options)` {#ccbworldapi-region}

Perform the region operation on `CcbWorldApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square region center.
    - `options` ([<code>CcbWorldRegionOptions</code>](#ccbworldregionoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of loaded region tile snapshots.

<!-- ccb-lua-function:CcbWorldApi.remove_item -->
#### `ccb.services.world.remove_item(position, handle)` {#ccbworldapi-remove_item}

Perform the remove item operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position holding the item.
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live map-tile Item handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbWorldApi.remove_trap -->
#### `ccb.services.world.remove_trap(position)` {#ccbworldapi-remove_trap}

Remove the placed trap from the loaded map square through native trap removal.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbWorldApi.reschedule_events -->
#### `ccb.services.world.reschedule_events(key, delay)` {#ccbworldapi-reschedule_events}

Due time uses the native unoffset retime formula and saturates only beyond the `time_point` range.

- **Parameters**
    - `key` (<code>string</code>) — Exact native timed-event key; empty and arbitrary-length keys are valid.
    - `delay` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Any native signed-int turn delay, including zero, negative, and `INDEFINITELY_LONG_DURATION`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWorldRescheduleEventsResult.

<!-- ccb-lua-function:CcbWorldApi.schedule_location_copy -->
#### `ccb.services.world.schedule_location_copy(source, destination, delay, key)` {#ccbworldapi-schedule_location_copy}

Its four submaps must already exist or be loadable; missing source submaps are not generated. Fixes due time before destination generation, including the native one-second offset and saturation at `time_point` limits. Generates the destination first; owns and relocates each source snapshot before calling its provider in x-then-y order. Providers are never retained. Their errors or non-string results can leave earlier events queued; the operation is not transactional. On success copies the translocator and invalidates the destination map cache after all four events are queued.

- **Parameters**
    - `source` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain snapshot source.
    - `destination` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain copy destination.
    - `delay` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Any native signed-int turn delay, including zero, negative, and `INDEFINITELY_LONG_DURATION`.
    - `key` (<code>string|fun():string</code>, optional) — Raw key (nil means empty), or synchronous provider evaluated separately for each submap.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWorldLocationCopyResult.

<!-- ccb-lua-function:CcbWorldApi.schedule_location_revert -->
#### `ccb.services.world.schedule_location_revert(position, delay, key)` {#ccbworldapi-schedule_location_revert}

Fixes the due time before loading/generating the OMT: current time plus delay plus one second, saturated at native time-point limits. Takes each submap snapshot before calling its provider in x-then-y order; providers are never retained. Native recovery restores terrain, furniture, traps, ground items, growth timestamps, finite liquid charges and cosmetics; pending snapshots persist in world data. A failing or non-string provider can leave events already queued by earlier calls; this operation is not transactional.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain coordinate.
    - `delay` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Full native signed-int turn range, including zero and negative delays.
    - `key` (<code>string|fun():string</code>, optional) — Raw event key (nil means empty), or synchronous provider called once for each of four submaps.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWorldLocationRevertResult.

<!-- ccb-lua-function:CcbWorldApi.spawn_item -->
#### `ccb.services.world.spawn_item(position, id, quantity, allow_overflow, flags)` {#ccbworldapi-spawn_item}

Non-charge items receive native default ammo, and items with PRESERVE_SPAWN_LOC retain this position.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square coordinate in the loaded map.
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt; identifying the item to create.
    - `quantity` (<code>integer</code>) — Positive quantity up to 1,000,000; non-charge items are limited to 100 instances per call.
    - `allow_overflow` (<code>boolean</code>, optional) — Allow native placement on nearby tiles when the requested tile cannot receive the item. Defaults to false.
    - `flags` (<code>GameId[]</code>, optional) — Dense GameId&lt;json_flag&gt; array applied to the item before placement and stacking.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWorldSpawnItemResult.
- **Example** (Spawn an item on the player's tile)

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  -- Read the player's tile coordinate and spawn 1 item (allowing overflow)
  local snap = ccb.services.creatures.snapshot(avatar)
  if snap.ok then
      local id = ccb.services.types.id("itype", "my_mod_charm")
      ccb.services.world.spawn_item(snap.value.position, id, 1, true)
  end
  ```

<!-- ccb-lua-function:CcbWorldApi.spawn_item_group -->
#### `ccb.services.world.spawn_item_group(position, group, flags)` {#ccbworldapi-spawn_item_group}

Perform the spawn item group operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square spawn position.
    - `group` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item_group&gt;.
    - `flags` (<code>string[]</code>, optional) — Optional item flag ids applied to spawned items.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.items` contains the spawned CcbWorldSpawnedItem entries.

<!-- ccb-lua-function:CcbWorldApi.spawn_item_in_container -->
#### `ccb.services.world.spawn_item_in_container(position, contents, quantity, container, flags)` {#ccbworldapi-spawn_item_in_container}

Perform the spawn item in container operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square spawn position.
    - `contents` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt; spawned inside the container.
    - `quantity` (<code>integer</code>) — Positive quantity or charges.
    - `container` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt; container type.
    - `flags` (<code>string[]</code>, optional) — Optional item flag ids applied to spawned items.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbWorldApi.tile_has_flag -->
#### `ccb.services.world.tile_has_flag(position, layer, flag)` {#ccbworldapi-tile_has_flag}

Perform the tile has flag operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position.
    - `layer` (<code>string</code>) — Tile layer selector ('terrain', 'furniture', 'any').
    - `flag` (<code>string</code>) — Native terrain or furniture flag name.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbWorldApi.to_absolute -->
#### `ccb.services.world.to_absolute(position)` {#ccbworldapi-to_absolute}

Perform the to absolute operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Reality-bubble map-square or submap position.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) — position Absolute position with the same scale.

<!-- ccb-lua-function:CcbWorldApi.to_bubble -->
#### `ccb.services.world.to_bubble(position)` {#ccbworldapi-to_bubble}

Perform the to bubble operation on `CcbWorldApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square or submap position.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) — position Reality-bubble position with the same scale.

<!-- ccb-lua-function:CcbWorldApi.transform_line -->
#### `ccb.services.world.transform_line(first, second, transform_id)` {#ccbworldapi-transform_line}

Perform the transform line operation on `CcbWorldApi`.

- **Parameters**
    - `first` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square start position.
    - `second` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square end position.
    - `transform_id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;ter_furn_transform&gt;.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbWorldApi.transform_radius -->
#### `ccb.services.world.transform_radius(position, radius, transform, options)` {#ccbworldapi-transform_radius}

Applies the registered native terrain/furniture transform across the radius. Weighted transform outcomes use the native RNG; the Platform call preserves that behavior.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square center; actor selection is the caller's responsibility.
    - `radius` (<code>integer</code>) — Integer native radius from 0 through 60.
    - `transform` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Valid GameId&lt;terrain_furniture_transform&gt;.
    - `options` ([<code>CcbWorldTransformRadiusOptions</code>](#ccbworldtransformradiusoptions), optional) — Optional native delay and timed-event key.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWorldTransformRadiusResult.

<!-- ccb-lua-function:CcbWorldApi.vehicles -->
#### `ccb.services.world.vehicles(options)` {#ccbworldapi-vehicles}

Perform the vehicles operation on `CcbWorldApi`.

- **Parameters**
    - `options` ([<code>CcbWorldVehicleQueryOptions</code>](#ccbworldvehiclequeryoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of loaded vehicle handles and summaries.

### `ccb.services.map` {#ccbmapapi}

<!-- ccb-lua-class:CcbMapApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:561</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L561)

Data structure for ccb map api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbMapApi.edit -->
#### `ccb.services.map.edit(tile, expected_revision, changes)` {#ccbmapapi-edit}

Perform the edit operation on `CcbMapApi`.

- **Parameters**
    - `tile` ([<code>MapTileToken</code>](content.md#maptiletoken)) — Exact token for a currently loaded map tile.
    - `expected_revision` (<code>integer</code>) — Platform map revision captured by a prior snapshot.
    - `changes` ([<code>CcbMapTileChanges</code>](#ccbmaptilechanges)) — Bounded tile-state changes; emit/event state is not accepted.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the committed CcbMapTileSnapshot.

<!-- ccb-lua-function:CcbMapApi.snapshot -->
#### `ccb.services.map.snapshot(tile, options)` {#ccbmapapi-snapshot}

Perform the snapshot operation on `CcbMapApi`.

- **Parameters**
    - `tile` ([<code>MapTileToken</code>](content.md#maptiletoken)) — Exact token for a currently loaded map tile.
    - `options` ([<code>CcbMapSnapshotOptions</code>](#ccbmapsnapshotoptions), optional) — Bounded detached snapshot limits.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbMapTileSnapshot.

<!-- ccb-lua-function:CcbMapApi.tile -->
#### `ccb.services.map.tile(position)` {#ccbmapapi-tile}

Perform the tile operation on `CcbMapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square coordinate; local/OMT/raw tables are rejected.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a generation-bound MapTileToken.

<!-- ccb-lua-function:CcbMapApi.trap_set -->
#### `ccb.services.map.trap_set(tile, expected_revision, trap)` {#ccbmapapi-trap_set}

Calls the native setter even when the same trap id is already present; built-in terrain traps keep native no-op behavior.

- **Parameters**
    - `tile` ([<code>MapTileToken</code>](content.md#maptiletoken)) — Exact token for a currently loaded map tile.
    - `expected_revision` (<code>integer</code>) — Map revision captured by a prior snapshot.
    - `trap` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;trap&gt; Native trap id to apply through `map::trap_set`.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the resulting CcbMapTileSnapshot.

### `ccb.services.mapgen` {#ccbmapgenapi}

<!-- ccb-lua-class:CcbMapgenApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14010</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14010)

Data structure for ccb mapgen api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbMapgenApi.apply -->
#### `ccb.services.mapgen.apply(target, update, options)` {#ccbmapgenapi-apply}

Perform the apply operation on `CcbMapgenApi`.

- **Parameters**
    - `target` ([<code>OvermapTileToken</code>](content.md#overmaptiletoken)) — Exact target absolute OMT token.
    - `update` ([<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken)) — Exact value-only update-mapgen token.
    - `options` ([<code>CcbMapgenApplyOptions</code>](#ccbmapgenapplyoptions), optional) — Optional strict transactional mapgen options.
- **Returns**
    - [<code>CcbMapgenTransactionResult</code>](#ccbmapgentransactionresult) — result `ok=true` only when `value.state` is `'committed'`; `rejected`, `rolled_back`, and `rollback_failed` are reported in `error`.

<!-- ccb-lua-function:CcbMapgenApi.define -->
#### `ccb.services.mapgen.define(descriptor)` {#ccbmapgenapi-define}

Perform the define operation on `CcbMapgenApi`.

- **Parameters**
    - `descriptor` (<code>table</code>) — Value for descriptor.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbMapgenApi.limits -->
#### `ccb.services.mapgen.limits()` {#ccbmapgenapi-limits}

Perform the limits operation on `CcbMapgenApi`.

- **Parameters**
    - None
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbMapgenApi.on_generate -->
#### `ccb.services.mapgen.on_generate(handler_id, options)` {#ccbmapgenapi-on_generate}

Register a primary OMT generator invoked before native missing-mapgen fallback.

- **Parameters**
    - `handler_id` (<code>string</code>) — Registered Platform handler receiving `{ context = ScriptMapgenContext }`.
    - `options` ([<code>CcbPlatformMapgenRegistrationOptions</code>](#ccbplatformmapgenregistrationoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbMapgenApi.on_postprocess -->
#### `ccb.services.mapgen.on_postprocess(handler_id, options)` {#ccbmapgenapi-on_postprocess}

Register a generator invoked after the primary native or Platform mapgen finishes.

- **Parameters**
    - `handler_id` (<code>string</code>) — Registered Platform handler receiving `{ context = ScriptMapgenContext }`.
    - `options` ([<code>CcbPlatformMapgenRegistrationOptions</code>](#ccbplatformmapgenregistrationoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbMapgenApi.patch -->
#### `ccb.services.mapgen.patch()` {#ccbmapgenapi-patch}

Create an OMT-local map patch for immediate application after world_ready.

- **Parameters**
    - None
- **Returns**
    - [<code>MapgenPatch</code>](content.md#mapgenpatch)

<!-- ccb-lua-function:CcbMapgenApi.register_palette -->
#### `ccb.services.mapgen.register_palette(descriptor)` {#ccbmapgenapi-register_palette}

Perform the register palette operation on `CcbMapgenApi`.

- **Parameters**
    - `descriptor` (<code>table</code>) — Value for descriptor.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbMapgenApi.run_update -->
#### `ccb.services.mapgen.run_update(target, update, options)` {#ccbmapgenapi-run_update}

Run one registered update or Lua patch through the native immediate mapgen path at an explicit OMT. Unlike `apply`, this operation does not use transactional preflight or rollback; external NPC, vehicle, and zone effects may be published even when the native runner reports failure. The native result is reported in `value`, while token/argument errors use the CcbResult error.

- **Parameters**
    - `target` ([<code>OvermapTileToken</code>](content.md#overmaptiletoken)) — Exact target absolute OMT token.
    - `update` (<code>MapgenUpdateToken|MapgenPatch</code>) — Registered update or Lua-authored map patch.
    - `options` ([<code>CcbMapgenRunOptions</code>](#ccbmapgenrunoptions), optional) — Native immediate-update options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the native runner's success boolean.

<!-- ccb-lua-function:CcbMapgenApi.schedule_update -->
#### `ccb.services.mapgen.schedule_update(target, update, delay, key)` {#ccbmapgenapi-schedule_update}

Queue one registered update through the native UPDATE_MAPGEN timed-event path. The delay must be positive. Native processing occurs one second after the requested delay, matching the EOC update_mapgen delayed branch. The selected mission is nil when the event runs. The optional key identifies the event.

- **Parameters**
    - `target` ([<code>OvermapTileToken</code>](content.md#overmaptiletoken)) — Exact target absolute OMT token.
    - `update` ([<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken)) — Exact value-only update-mapgen token.
    - `delay` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Positive delay from the current game turn.
    - `key` (<code>string</code>, optional) — Native timed-event key.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the scheduled TimePoint.

<!-- ccb-lua-function:CcbMapgenApi.update_token -->
#### `ccb.services.mapgen.update_token(id)` {#ccbmapgenapi-update_token}

Perform the update token operation on `CcbMapgenApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;update_mapgen&gt; Existing registered update-mapgen definition.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a value-only MapgenUpdateToken.

### `ccb.services.overmap` {#ccbovermapapi}

<!-- ccb-lua-class:CcbOvermapApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:924</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L924)

Data structure for ccb overmap api.

**Functions & Methods (20):**

<!-- ccb-lua-function:CcbOvermapApi.closest -->
#### `ccb.services.overmap.closest(origin, options)` {#ccbovermapapi-closest}

Perform the closest operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `options` ([<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the closest matching overmap tile snapshot or nil.

<!-- ccb-lua-function:CcbOvermapApi.closest_city -->
#### `ccb.services.overmap.closest_city(origin, known)` {#ccbovermapapi-closest_city}

Perform the closest city operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `known` (<code>boolean</code>, optional) — Restrict to seen/known cities; defaults to false.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the closest city snapshot or nil.

<!-- ccb-lua-function:CcbOvermapApi.edit -->
#### `ccb.services.overmap.edit(token, expected_revision, changes)` {#ccbovermapapi-edit}

Perform the edit operation on `CcbOvermapApi`.

- **Parameters**
    - `token` ([<code>OvermapTileToken</code>](content.md#overmaptiletoken)) — Exact token for the requested overmap tile.
    - `expected_revision` (<code>integer</code>) — Tile revision captured by a prior snapshot.
    - `changes` ([<code>CcbOvermapTileChanges</code>](#ccbovermaptilechanges)) — Bounded overmap-tile changes.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbOvermapEditResult.

<!-- ccb-lua-function:CcbOvermapApi.find_target -->
#### `ccb.services.overmap.find_target(origin, selector, options)` {#ccbovermapapi-find_target}

Perform the find target operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `selector` (<code>CcbOvermapTargetSelector|string|GameId</code>) — Static terrain selector; string and GameId forms default to native match type `type`.
    - `options` ([<code>CcbOvermapTargetOptions</code>](#ccbovermaptargetoptions), optional) — Value for options.
- **Returns**
    - <code>TripointCoord|nil</code> — Selected absolute OMT with `offset` applied. A miss uses the origin by default, or nil if fallback_to_origin is false. The retry may generate overmaps and needs an active runtime callback.

<!-- ccb-lua-function:CcbOvermapApi.is_camp -->
#### `ccb.services.overmap.is_camp(position, include_legacy_terrain)` {#ccbovermapapi-is_camp}

Perform the is camp operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) coordinate.
    - `include_legacy_terrain` (<code>boolean</code>, optional) — Also treat legacy camp terrain ids as camps.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbOvermapApi.is_camp_start -->
#### `ccb.services.overmap.is_camp_start(position)` {#ccbovermapapi-is_camp_start}

Perform the is camp start operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) coordinate.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbOvermapApi.is_in_city -->
#### `ccb.services.overmap.is_in_city(position)` {#ccbovermapapi-is_in_city}

Perform the is in city operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) coordinate.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbOvermapApi.is_safe -->
#### `ccb.services.overmap.is_safe(position)` {#ccbovermapapi-is_safe}

Perform the is safe operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) coordinate.
- **Returns**
    - <code>boolean</code> — True when every monster group at this overmap tile is safe.

<!-- ccb-lua-function:CcbOvermapApi.limits -->
#### `ccb.services.overmap.limits()` {#ccbovermapapi-limits}

Perform the limits operation on `CcbOvermapApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Overmap query and mutation radius/page limits.

<!-- ccb-lua-function:CcbOvermapApi.matches -->
#### `ccb.services.overmap.matches(position, selector, match)` {#ccbovermapapi-matches}

Perform the matches operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) coordinate.
    - `selector` (<code>CcbOvermapTargetSelector|string|GameId</code>) — Terrain id/text selector.
    - `match` ([<code>GameEnum</code>](entrypoint-and-core.md#gameenum), optional) — GameEnum&lt;OtMatchType&gt;.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbOvermapApi.matches_location -->
#### `ccb.services.overmap.matches_location(position, location_id)` {#ccbovermapapi-matches_location}

Perform the matches location operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain position.
    - `location_id` (<code>string</code>) — Native location text (1..256 UTF-8 bytes, without control characters), `FACTION_CAMP_ANY`, or `FACTION_CAMP_START`; this query may lazily load or create/populate its overmap.
- **Returns**
    - <code>boolean</code> — Exact-tile location match used by native at-location conditions.

<!-- ccb-lua-function:CcbOvermapApi.matches_location_near -->
#### `ccb.services.overmap.matches_location_near(origin, location_id, radius)` {#ccbovermapapi-matches_location_near}

Perform the matches location near operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain origin.
    - `location_id` (<code>string</code>) — Native location text (1..256 UTF-8 bytes, without control characters), `FACTION_CAMP_ANY`, or `FACTION_CAMP_START`.
    - `radius` (<code>integer</code>) — Nonnegative square radius from 0 through 30.
- **Returns**
    - <code>boolean</code> — Native `u_near_om_location` / `npc_near_om_location` result, preserving candidate order and origin mapgen-argument lookups.

<!-- ccb-lua-function:CcbOvermapApi.matches_terrain -->
#### `ccb.services.overmap.matches_terrain(position, terrain_id)` {#ccbovermapapi-matches_terrain}

Perform the matches terrain operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain position.
    - `terrain_id` (<code>string</code>) — Native terrain text (1..256 UTF-8 bytes, without control characters) compared with `oter_no_dir_or_connections`; this query may lazily load or create/populate its overmap.
- **Returns**
    - <code>boolean</code> — True when the normalized native terrain id equals `terrain_id`.

<!-- ccb-lua-function:CcbOvermapApi.random -->
#### `ccb.services.overmap.random(origin, options)` {#ccbovermapapi-random}

Perform the random operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `options` ([<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a randomly chosen matching overmap tile snapshot or nil.

<!-- ccb-lua-function:CcbOvermapApi.reveal -->
#### `ccb.services.overmap.reveal(center, radius)` {#ccbovermapapi-reveal}

Perform the reveal operation on `CcbOvermapApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain center.
    - `radius` (<code>integer</code>) — Nonnegative square reveal radius from 0 through 30.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbOvermapRevealResult.

<!-- ccb-lua-function:CcbOvermapApi.reveal_native -->
#### `ccb.services.overmap.reveal_native(center, radius)` {#ccbovermapapi-reveal_native}

Perform the reveal native operation on `CcbOvermapApi`.

- **Parameters**
    - `center` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain center.
    - `radius` (<code>integer</code>) — Nonnegative native reveal radius, bounded to 0..36. Uses native CIRCLEDIST-aware geometry and may lazily create missing overmaps.
- **Returns**
    - <code>boolean</code> — True when native overmap_buffer.reveal changes at least one tile's vision level.

<!-- ccb-lua-function:CcbOvermapApi.reveal_route -->
#### `ccb.services.overmap.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)` {#ccbovermapapi-reveal_route}

Perform the reveal route operation on `CcbOvermapApi`.

- **Parameters**
    - `start_abs_omt` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain route start; local, map-square, and raw coordinates are rejected.
    - `end_abs_omt` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain route destination; native routing uses its x/y and stays on the start z-level.
    - `radius` (<code>integer</code>) — Per-path-node radius passed to native reveal (CIRCLEDIST-aware), bounded to 0..30.
    - `road_only` (<code>boolean</code>) — When true, reject terrain outside the connection guessed at the start; when false, penalize off-connection terrain and reject rivers.
- **Returns**
    - <code>boolean</code> — True when native route search found a path, even if its tiles were already fully revealed; false when the source has no connection or no route was found. Search may lazily load or generate overmap terrain.

<!-- ccb-lua-function:CcbOvermapApi.search -->
#### `ccb.services.overmap.search(origin, options)` {#ccbovermapapi-search}

Perform the search operation on `CcbOvermapApi`.

- **Parameters**
    - `origin` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) search origin.
    - `options` ([<code>CcbOvermapSearchOptions</code>](#ccbovermapsearchoptions), optional) — Value for options.
- **Returns**
    - <code>table</code> — Detached bounded page of matching overmap tile snapshots.

<!-- ccb-lua-function:CcbOvermapApi.snapshot -->
#### `ccb.services.overmap.snapshot(token)` {#ccbovermapapi-snapshot}

Perform the snapshot operation on `CcbOvermapApi`.

- **Parameters**
    - `token` ([<code>OvermapTileToken</code>](content.md#overmaptiletoken)) — Exact token for the requested overmap tile.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbOvermapTileSnapshot.

<!-- ccb-lua-function:CcbOvermapApi.tile_token -->
#### `ccb.services.overmap.tile_token(position)` {#ccbovermapapi-tile_token}

Perform the tile token operation on `CcbOvermapApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute overmap-terrain (`abs_omt`) coordinate; local/map-square/raw tables are rejected.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a generation-bound OvermapTileToken.

### `ccb.services.relocation` {#ccbrelocationapi}

<!-- ccb-lua-class:CcbRelocationApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15364</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15364)

Data structure for ccb relocation api.

**Functions & Methods (12):**

<!-- ccb-lua-function:CcbRelocationApi.clear_dimension -->
#### `ccb.services.relocation.clear_dimension(dimension)` {#ccbrelocationapi-clear_dimension}

Perform the clear dimension operation on `CcbRelocationApi`.

- **Parameters**
    - `dimension` (<code>string</code>) — Dimension identifier whose saved data should be cleared.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbRelocationApi.item_at -->
#### `ccb.services.relocation.item_at(item, position)` {#ccbrelocationapi-item_at}

Move one top-level loaded map item, including contents and linked-item offsets. Preserves separate stacks and retains the source if placement is rejected.

- **Parameters**
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live top-level map Item handle.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square destination; distant destinations load a temporary map.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is CcbItemRelocationValue.

<!-- ccb-lua-function:CcbRelocationApi.local_at -->
#### `ccb.services.relocation.local_at(position)` {#ccbrelocationapi-local_at}

Perform the local at operation on `CcbRelocationApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square position to recenter local reality bubble at.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbRelocationApi.move -->
#### `ccb.services.relocation.move(entity, target, options)` {#ccbrelocationapi-move}

Perform the move operation on `CcbRelocationApi`.

- **Parameters**
    - `entity` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Monster, Avatar, NPC, or Vehicle GameHandle; generic Character and other unsupported subtypes return `unsupported`.
    - `target` ([<code>MapTileToken</code>](content.md#maptiletoken)) — Exact token for the target map square; raw coordinates and implicit/fallback target lookup are unsupported.
    - `options` ([<code>CcbRelocationMoveOptions</code>](#ccbrelocationmoveoptions), optional) — Optional strict-only policy; omitted means strict mode. No force or fallback policy is supported.
- **Returns**
    - [<code>CcbRelocationMoveResult</code>](#ccbrelocationmoveresult) — result `value` is a CcbRelocationMoveValue; failures return the typed error envelope.

<!-- ccb-lua-function:CcbRelocationApi.set_position -->
#### `ccb.services.relocation.set_position(creature, position)` {#ccbrelocationapi-set_position}

Set a live Creature's absolute map-square position directly via native `setpos`.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square destination.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is the updated TripointCoord position.

<!-- ccb-lua-function:CcbRelocationApi.teleport_avatar -->
#### `ccb.services.relocation.teleport_avatar(avatar, position, options)` {#ccbrelocationapi-teleport_avatar}

Perform the teleport avatar operation on `CcbRelocationApi`.

- **Parameters**
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Avatar handle; NPCs, Monsters, generic Characters, Vehicles, Items, and Zones are unsupported.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square target; local, relative, and overmap coordinates are rejected.
    - `options` ([<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions), optional) — Optional native `force`/`force_safe` policy; omitted means both false.
- **Returns**
    - [<code>CcbAvatarTeleportResult</code>](#ccbavatarteleportresult) — result Uses native `teleport_to_point` with safe=true, no teleglow, and no internal messages. It may load/recenter the active map; requires an active Platform write callback.

<!-- ccb-lua-function:CcbRelocationApi.teleport_character -->
#### `ccb.services.relocation.teleport_character(character, position, options)` {#ccbrelocationapi-teleport_character}

Use native safe teleport rules for the exact Avatar or NPC, including force policies and linked-item translation on acceptance. Native target loading/recentering rules are retained. No teleglow or internal success/failure messages are added.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Avatar or NPC; other subtypes return unsupported.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square destination within native map-load coordinate bounds.
    - `options` ([<code>CcbCharacterTeleportOptions</code>](services-characters.md#ccbcharacterteleportoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbCharacterTeleportResult</code>](services-characters.md#ccbcharacterteleportresult)

<!-- ccb-lua-function:CcbRelocationApi.teleport_creature -->
#### `ccb.services.relocation.teleport_creature(creature, position, options)` {#ccbrelocationapi-teleport_creature}

Use the native teleport policy for a live Creature, including monsters.

- **Parameters**
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Creature handle.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square destination.
    - `options` ([<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbCreatureTeleportResult</code>](services-combat.md#ccbcreatureteleportresult) — result

<!-- ccb-lua-function:CcbRelocationApi.teleport_deceased_avatar -->
#### `ccb.services.relocation.teleport_deceased_avatar(position, options)` {#ccbrelocationapi-teleport_deceased_avatar}

Move the deceased avatar during the final avatar_death callback before native death camera and corpse placement. Does not grant a live handle or change death state.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square destination.
    - `options` ([<code>CcbAvatarTeleportOptions</code>](#ccbavatarteleportoptions), optional) — Value for options.
- **Returns**
    - <code>boolean</code> — accepted Native teleport result.

<!-- ccb-lua-function:CcbRelocationApi.teleport_item -->
#### `ccb.services.relocation.teleport_item(item, position)` {#ccbrelocationapi-teleport_item}

Teleport one top-level loaded map item through native add_item_or_charges semantics. Merges charge stacks and always removes the source after the placement attempt, including native destination rejection. Contents and linked-item offsets move together. A remote result does not fabricate a live destination handle.

- **Parameters**
    - `item` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live top-level map Item handle.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square destination.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result value is CcbItemRelocationValue; inspect accepted and source_removed separately.

<!-- ccb-lua-function:CcbRelocationApi.travel_to_dimension -->
#### `ccb.services.relocation.travel_to_dimension(dimension, options)` {#ccbrelocationapi-travel_to_dimension}

Perform the travel to dimension operation on `CcbRelocationApi`.

- **Parameters**
    - `dimension` (<code>string</code>) — Registered dimension id.
    - `options` ([<code>CcbRelocationDimensionTravelOptions</code>](#ccbrelocationdimensiontraveloptions), optional) — Optional Avatar-centered NPC/item/vehicle selection options.
- **Returns**
    - [<code>CcbRelocationDimensionTravelResult</code>](#ccbrelocationdimensiontravelresult) — result Requires an active map and a write callback; malformed options raise a Lua error. This operation may load/save worlds and change the active dimension.

<!-- ccb-lua-function:CcbRelocationApi.travel_to_omt -->
#### `ccb.services.relocation.travel_to_omt(avatar, target, options)` {#ccbrelocationapi-travel_to_omt}

Perform the travel to omt operation on `CcbRelocationApi`.

- **Parameters**
    - `avatar` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Avatar handle; generic Character and other GameHandle subtypes are unsupported.
    - `target` ([<code>OvermapTileToken</code>](content.md#overmaptiletoken)) — Exact absolute OMT target token; the operation is expected to shift/load the active map as needed.
    - `options` ([<code>CcbRelocationMoveOptions</code>](#ccbrelocationmoveoptions), optional) — Optional strict-only policy; omitted means strict mode. No force or fallback policy is supported.
- **Returns**
    - [<code>CcbRelocationMoveResult</code>](#ccbrelocationmoveresult) — result `value` is a CcbRelocationMoveValue; failures return the typed error envelope.

### `ccb.services.vehicles` {#ccbvehiclesapi}

<!-- ccb-lua-class:CcbVehiclesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16708)

Data structure for ccb vehicles api.

**Functions & Methods (22):**

<!-- ccb-lua-function:CcbVehiclesApi.definition -->
#### `ccb.services.vehicles.definition(id)` {#ccbvehiclesapi-definition}

Perform the definition operation on `CcbVehiclesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vehicle_prototype&gt;
- **Returns**
    - [<code>CcbVehicleDefinitionSnapshot</code>](#ccbvehicledefinitionsnapshot) — snapshot Bare detached prototype snapshot.

<!-- ccb-lua-function:CcbVehiclesApi.definitions -->
#### `ccb.services.vehicles.definitions(options)` {#ccbvehiclesapi-definitions}

Perform the definitions operation on `CcbVehiclesApi`.

- **Parameters**
    - `options` ([<code>CcbVehicleDefinitionQueryOptions</code>](#ccbvehicledefinitionqueryoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbVehicleDefinitionPage</code>](#ccbvehicledefinitionpage) — page Bare bounded page of detached prototype snapshots.

<!-- ccb-lua-function:CcbVehiclesApi.destroy -->
#### `ccb.services.vehicles.destroy(vehicle)` {#ccbvehiclesapi-destroy}

Perform the destroy operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value.handle_stale` is always true after destruction.

<!-- ccb-lua-function:CcbVehiclesApi.fuels -->
#### `ccb.services.vehicles.fuels(vehicle)` {#ccbvehiclesapi-fuels}

Perform the fuels operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a bounded detached fuel page.

<!-- ccb-lua-function:CcbVehiclesApi.get -->
#### `ccb.services.vehicles.get(vehicle)` {#ccbvehiclesapi-get}

Perform the get operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a detached CcbVehicleSnapshot.

<!-- ccb-lua-function:CcbVehiclesApi.has_part_flag -->
#### `ccb.services.vehicles.has_part_flag(vehicle, flag, enabled)` {#ccbvehiclesapi-has_part_flag}

Perform the has part flag operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `flag` (<code>string</code>) — Value for flag.
    - `enabled` (<code>boolean</code>, optional) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.is_player_controlling -->
#### `ccb.services.vehicles.is_player_controlling(vehicle)` {#ccbvehiclesapi-is_player_controlling}

Perform the is player controlling operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.loaded -->
#### `ccb.services.vehicles.loaded(options)` {#ccbvehiclesapi-loaded}

List loaded vehicles matching optional spatial filters.

- **Parameters**
    - `options` ([<code>CcbVehiclesLoadedOptions</code>](#ccbvehiclesloadedoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.open_part_service -->
#### `ccb.services.vehicles.open_part_service(vehicle, mechanic, repair_multiplier, install_multiplier)` {#ccbvehiclesapi-open_part_service}

Open the native vehicle-service UI for any Mod's chosen vehicle and mechanic; requires a writable runtime phase. The vehicle must belong to the current player and must not be under the player's control. Offers single-part repair, removal, installation, and rectangular batch installation of one part type. The BATCH_INSTALL action selects an inclusive rectangle of at most 4096 mount positions. When some positions and parts remain available, incompatible positions and shortages each require a choice to cancel or install partially. Joint installation constraints can still reject the resulting order. Accepted partial orders charge and reserve parts only for actual installations, with time based on that count. Returns after cancellation or activity assignment. UI cancellation returns ok=true with status="cancelled"; payment cancellation uses "payment_cancelled". Handle failures return ok=false; invalid multipliers raise an error. Uses the supplied mechanic's stock, trading prices, and credit ledger. Removal requires a loaded f_counter near the mechanic in their faction's VEHICLE_SERVICE_OUTPUT zone. No Mod identity or NPC template is required.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `mechanic` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC/Character mechanic handle resolving to an NPC.
    - `repair_multiplier` (<code>number</code>, optional) — Finite value in (0, 1000]; defaults to 1.
    - `install_multiplier` (<code>number</code>, optional) — Finite value in (0, 1000]; defaults to 1.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbVehiclePartServiceResult.

<!-- ccb-lua-function:CcbVehiclesApi.parts -->
#### `ccb.services.vehicles.parts(vehicle, options)` {#ccbvehiclesapi-parts}

Perform the parts operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `options` ([<code>CcbVehiclePartPageOptions</code>](#ccbvehiclepartpageoptions), optional) — `offset`/`limit` page diagnostics; returned part handles are stable and exact.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbVehiclePartsPage.

<!-- ccb-lua-function:CcbVehiclesApi.prototype_value -->
#### `ccb.services.vehicles.prototype_value(id, post_cataclysm)` {#ccbvehiclesapi-prototype_value}

Perform the prototype value operation on `CcbVehiclesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vehicle_prototype&gt;
    - `post_cataclysm` (<code>boolean</code>, optional) — Value for post cataclysm.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbVehiclesApi.quote_full_repair -->
#### `ccb.services.vehicles.quote_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-quote_full_repair}

Perform the quote full repair operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `mechanic` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC/Character mechanic handle.
    - `repair_multiplier` (<code>number</code>, optional) — Value for repair multiplier.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.rename -->
#### `ccb.services.vehicles.rename(vehicle, name)` {#ccbvehiclesapi-rename}

Perform the rename operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `name` (<code>string</code>) — Bounded vehicle name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.set_cruise_velocity -->
#### `ccb.services.vehicles.set_cruise_velocity(vehicle, velocity)` {#ccbvehiclesapi-set_cruise_velocity}

Perform the set cruise velocity operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `velocity` (<code>integer</code>) — Value for velocity.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.set_owner -->
#### `ccb.services.vehicles.set_owner(vehicle, owner)` {#ccbvehiclesapi-set_owner}

Perform the set owner operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `owner` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;faction&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.set_part_enabled -->
#### `ccb.services.vehicles.set_part_enabled(vehicle, part, enabled)` {#ccbvehiclesapi-set_part_enabled}

Perform the set part enabled operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `part` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact stable VehiclePart handle returned by `vehicles.parts` and owned by `vehicle`.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbVehiclePartMutationResult; stale/replaced parts return no writable handle.

<!-- ccb-lua-function:CcbVehiclesApi.set_tracking -->
#### `ccb.services.vehicles.set_tracking(vehicle, enabled)` {#ccbvehiclesapi-set_tracking}

Perform the set tracking operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.spawn -->
#### `ccb.services.vehicles.spawn(prototype, position, options)` {#ccbvehiclesapi-spawn}

Perform the spawn operation on `CcbVehiclesApi`.

- **Parameters**
    - `prototype` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;vehicle_prototype&gt;
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Explicit absolute map-square spawn position.
    - `options` ([<code>CcbVehicleSpawnOptions</code>](#ccbvehiclespawnoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbVehicleSpawnResult.

<!-- ccb-lua-function:CcbVehiclesApi.start_full_repair -->
#### `ccb.services.vehicles.start_full_repair(vehicle, mechanic, repair_multiplier)` {#ccbvehiclesapi-start_full_repair}

Perform the start full repair operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `mechanic` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live NPC/Character mechanic handle.
    - `repair_multiplier` (<code>number</code>, optional) — Value for repair multiplier.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.stop -->
#### `ccb.services.vehicles.stop(vehicle, options)` {#ccbvehiclesapi-stop}

Perform the stop operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `options` ([<code>CcbVehicleStopOptions</code>](#ccbvehiclestopoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.teleport -->
#### `ccb.services.vehicles.teleport(vehicle, destination, options)` {#ccbvehiclesapi-teleport}

Teleport a loaded live vehicle to an absolute map-square destination.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `destination` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square destination.
    - `options` ([<code>CcbVehicleTeleportOptions</code>](#ccbvehicleteleportoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbVehiclesApi.value -->
#### `ccb.services.vehicles.value(vehicle, options)` {#ccbvehiclesapi-value}

Perform the value operation on `CcbVehiclesApi`.

- **Parameters**
    - `vehicle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Vehicle handle.
    - `options` ([<code>CcbVehicleValueOptions</code>](#ccbvehiclevalueoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

### `ccb.services.weather` {#ccbweatherapi}

<!-- ccb-lua-class:CcbWeatherApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15630</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15630)

Data structure for ccb weather api.

**Functions & Methods (21):**

<!-- ccb-lua-function:CcbWeatherApi.activate_lightning -->
#### `ccb.services.weather.activate_lightning()` {#ccbweatherapi-activate_lightning}

Perform the activate lightning operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.append_light_event -->
#### `ccb.services.weather.append_light_event(level, duration, key)` {#ccbweatherapi-append_light_event}

Perform the append light event operation on `CcbWeatherApi`.

- **Parameters**
    - `level` (<code>integer</code>) — Native signed timed-event strength.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Signed duration before the native one-second expiry offset.
    - `key` (<code>string</code>, optional) — Native timed-event key; every call appends, including duplicate keys.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherLightOverrideResult with `replaced` always false.

<!-- ccb-lua-function:CcbWeatherApi.clear_override -->
#### `ccb.services.weather.clear_override()` {#ccbweatherapi-clear_override}

Perform the clear override operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.clear_overrides -->
#### `ccb.services.weather.clear_overrides()` {#ccbweatherapi-clear_overrides}

Perform the clear overrides operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.clear_temperature_override -->
#### `ccb.services.weather.clear_temperature_override()` {#ccbweatherapi-clear_temperature_override}

Perform the clear temperature override operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.current -->
#### `ccb.services.weather.current()` {#ccbweatherapi-current}

Perform the current operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbWeatherCurrentSnapshot</code>](#ccbweathercurrentsnapshot) — result Detached current-weather snapshot.
- **Example** (Read the current weather)

  ```lua
  local ccb = require("ccb")
  local weather = ccb.services.weather.current()
  if weather.ok then
      -- weather.value exposes active weather ID, temperature, wind, and humidity
  end
  ```

<!-- ccb-lua-function:CcbWeatherApi.forecast -->
#### `ccb.services.weather.forecast(options)` {#ccbweatherapi-forecast}

Perform the forecast operation on `CcbWeatherApi`.

- **Parameters**
    - `options` ([<code>CcbWeatherForecastOptions</code>](#ccbweatherforecastoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbWeatherForecastPage</code>](#ccbweatherforecastpage) — result Detached bounded forecast page.

<!-- ccb-lua-function:CcbWeatherApi.generator -->
#### `ccb.services.weather.generator()` {#ccbweatherapi-generator}

Perform the generator operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbWeatherGeneratorSnapshot</code>](#ccbweathergeneratorsnapshot) — result Detached weather-generator snapshot.

<!-- ccb-lua-function:CcbWeatherApi.limits -->
#### `ccb.services.weather.limits()` {#ccbweatherapi-limits}

Perform the limits operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbWeatherLimits</code>](#ccbweatherlimits) — result Detached weather API limits.

<!-- ccb-lua-function:CcbWeatherApi.override_light -->
#### `ccb.services.weather.override_light(level, duration, key)` {#ccbweatherapi-override_light}

Perform the override light operation on `CcbWeatherApi`.

- **Parameters**
    - `level` (<code>integer</code>) — Value for level.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Value for duration.
    - `key` (<code>string</code>, optional) — Value for key.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherLightOverrideResult.

<!-- ccb-lua-function:CcbWeatherApi.refresh -->
#### `ccb.services.weather.refresh()` {#ccbweatherapi-refresh}

Perform the refresh operation on `CcbWeatherApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.request_update -->
#### `ccb.services.weather.request_update()` {#ccbweatherapi-request_update}

Make the normal weather update due this turn without immediately recomputing weather.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbWeatherApi.set_current_temperature -->
#### `ccb.services.weather.set_current_temperature(temperature)` {#ccbweatherapi-set_current_temperature}

Change the current weather sample and clear temperature caches. Normal weather refresh can replace the sample.

- **Parameters**
    - `temperature` ([<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)) — UnitValue&lt;temperature&gt;, within 0..1000 kelvin.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.set_humidity -->
#### `ccb.services.weather.set_humidity(humidity)` {#ccbweatherapi-set_humidity}

Change the current weather humidity sample and clear temperature caches.

- **Parameters**
    - `humidity` (<code>number</code>) — Finite humidity value within -1000..1000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.set_override -->
#### `ccb.services.weather.set_override(id)` {#ccbweatherapi-set_override}

Perform the set override operation on `CcbWeatherApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;weather_type&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.set_pressure -->
#### `ccb.services.weather.set_pressure(pressure)` {#ccbweatherapi-set_pressure}

Change the current weather pressure sample and clear temperature caches.

- **Parameters**
    - `pressure` (<code>number</code>) — Finite pressure value within -10000..100000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.set_temperature_override -->
#### `ccb.services.weather.set_temperature_override(temperature)` {#ccbweatherapi-set_temperature_override}

Perform the set temperature override operation on `CcbWeatherApi`.

- **Parameters**
    - `temperature` ([<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)) — UnitValue&lt;temperature&gt;
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.set_wind -->
#### `ccb.services.weather.set_wind(options)` {#ccbweatherapi-set_wind}

Perform the set wind operation on `CcbWeatherApi`.

- **Parameters**
    - `options` ([<code>CcbWeatherWindOptions</code>](#ccbweatherwindoptions)) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbWeatherCurrentSnapshot.

<!-- ccb-lua-function:CcbWeatherApi.set_windpower -->
#### `ccb.services.weather.set_windpower(windpower)` {#ccbweatherapi-set_windpower}

Change the current weather sample windpower and clear temperature caches.

- **Parameters**
    - `windpower` (<code>number</code>) — Finite windpower value within -1000..1000.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is true after changing the sample.

<!-- ccb-lua-function:CcbWeatherApi.type -->
#### `ccb.services.weather.type(id)` {#ccbweatherapi-type}

Perform the type operation on `CcbWeatherApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;weather_type&gt;
- **Returns**
    - [<code>CcbWeatherTypeSnapshot</code>](#ccbweathertypesnapshot) — result Detached weather-type snapshot.

<!-- ccb-lua-function:CcbWeatherApi.types -->
#### `ccb.services.weather.types(options)` {#ccbweatherapi-types}

Perform the types operation on `CcbWeatherApi`.

- **Parameters**
    - `options` ([<code>CcbWeatherListOptions</code>](#ccbweatherlistoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbWeatherListPage</code>](#ccbweatherlistpage) — result Detached bounded weather-type page.

### `ccb.services.zones` {#ccbzonesapi}

<!-- ccb-lua-class:CcbZonesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15830</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15830)

Data structure for ccb zones api.

**Functions & Methods (12):**

<!-- ccb-lua-function:CcbZonesApi.at -->
#### `ccb.services.zones.at(position, options)` {#ccbzonesapi-at}

Perform the at operation on `CcbZonesApi`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for position.
    - `options` ([<code>CcbZoneListOptions</code>](#ccbzonelistoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneListPage.

<!-- ccb-lua-function:CcbZonesApi.contains -->
#### `ccb.services.zones.contains(token, position)` {#ccbzonesapi-contains}

Perform the contains operation on `CcbZonesApi`.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for position.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is boolean.

<!-- ccb-lua-function:CcbZonesApi.create -->
#### `ccb.services.zones.create(options)` {#ccbzonesapi-create}

Vehicle zones are read-only loaded-map views and cannot be created.

- **Parameters**
    - `options` ([<code>CcbZoneCreateOptions</code>](#ccbzonecreateoptions)) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneSnapshot.

<!-- ccb-lua-function:CcbZonesApi.get -->
#### `ccb.services.zones.get(token)` {#ccbzonesapi-get}

Perform the get operation on `CcbZonesApi`.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneSnapshot.

<!-- ccb-lua-function:CcbZonesApi.list -->
#### `ccb.services.zones.list(options)` {#ccbzonesapi-list}

Perform the list operation on `CcbZonesApi`.

- **Parameters**
    - `options` ([<code>CcbZoneListOptions</code>](#ccbzonelistoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneListPage.

<!-- ccb-lua-function:CcbZonesApi.remove -->
#### `ccb.services.zones.remove(token)` {#ccbzonesapi-remove}

Perform the remove operation on `CcbZonesApi`.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneRemoveResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.rename -->
#### `ccb.services.zones.rename(token, name)` {#ccbzonesapi-rename}

Perform the rename operation on `CcbZonesApi`.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
    - `name` (<code>string</code>) — New bounded zone name.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.set_enabled -->
#### `ccb.services.zones.set_enabled(token, enabled)` {#ccbzonesapi-set_enabled}

Perform the set enabled operation on `CcbZonesApi`.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.set_position -->
#### `ccb.services.zones.set_position(token, start, finish)` {#ccbzonesapi-set_position}

Personal zones require relative map-square coordinates; all other kinds require absolute map-square coordinates.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
    - `start` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for start.
    - `finish` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Value for finish.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.set_temporary_disabled -->
#### `ccb.services.zones.set_temporary_disabled(token, disabled)` {#ccbzonesapi-set_temporary_disabled}

Perform the set temporary disabled operation on `CcbZonesApi`.

- **Parameters**
    - `token` ([<code>ZoneToken</code>](content.md#zonetoken)) — Value for token.
    - `disabled` (<code>boolean</code>) — Value for disabled.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` is a CcbZoneMutationResult; vehicle tokens return error.code `unsupported_vehicle_mutation`.

<!-- ccb-lua-function:CcbZonesApi.type -->
#### `ccb.services.zones.type(id)` {#ccbzonesapi-type}

Perform the type operation on `CcbZonesApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;zone&gt;
- **Returns**
    - [<code>CcbZoneTypeSnapshot</code>](#ccbzonetypesnapshot)

<!-- ccb-lua-function:CcbZonesApi.types -->
#### `ccb.services.zones.types(options)` {#ccbzonesapi-types}

Perform the types operation on `CcbZonesApi`.

- **Parameters**
    - `options` ([<code>CcbZoneTypeListOptions</code>](#ccbzonetypelistoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbZoneTypePage</code>](#ccbzonetypepage)

### `ccb.services.space` {#ccbspaceapi}

<!-- ccb-lua-class:CcbSpaceApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22312)

Data structure for ccb space api.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbSpaceApi.line_of_sight -->
#### `ccb.services.space.line_of_sight(from, to)` {#ccbspaceapi-line_of_sight}

Test a simultaneous line segment against Earth and Moon.

- **Parameters**
    - `from` ([<code>CcbSpaceState</code>](#ccbspacestate)) — Value for from.
    - `to` ([<code>CcbSpaceState</code>](#ccbspacestate)) — Value for to.
- **Returns**
    - [<code>CcbSpaceSightline</code>](#ccbspacesightline)

<!-- ccb-lua-function:CcbSpaceApi.moon_ephemeris -->
#### `ccb.services.space.moon_ephemeris(time_s)` {#ccbspaceapi-moon_ephemeris}

Return the geocentric Moon state from a fixed, offline gameplay ephemeris.

- **Parameters**
    - `time_s` (<code>number</code>) — Value for time s.
- **Returns**
    - [<code>CcbSpaceState</code>](#ccbspacestate)

<!-- ccb-lua-function:CcbSpaceApi.next_pass -->
#### `ccb.services.space.next_pass(elements, site, begin_s, end_s, minimum_elevation_deg)` {#ccbspaceapi-next_pass}

Find the first sampled above-mask window. Very short grazing passes can be missed; long searches may require smaller intervals.

- **Parameters**
    - `elements` ([<code>CcbSpaceOrbit</code>](#ccbspaceorbit)) — Value for elements.
    - `site` ([<code>CcbSpaceObserver</code>](#ccbspaceobserver)) — Value for site.
    - `begin_s` (<code>number</code>) — Value for begin s.
    - `end_s` (<code>number</code>) — Value for end s.
    - `minimum_elevation_deg` (<code>number</code>, optional) — 0 inclusive through 90 exclusive. Defaults to zero.
- **Returns**
    - <code>CcbSpacePass?</code>

<!-- ccb-lua-function:CcbSpaceApi.observe -->
#### `ccb.services.space.observe(target, site, minimum_elevation_deg)` {#ccbspaceapi-observe}

Compute topocentric geometry at a rotating spherical Earth station.

- **Parameters**
    - `target` ([<code>CcbSpaceState</code>](#ccbspacestate)) — Value for target.
    - `site` ([<code>CcbSpaceObserver</code>](#ccbspaceobserver)) — Value for site.
    - `minimum_elevation_deg` (<code>number</code>, optional) — 0 inclusive through 90 exclusive. Defaults to zero.
- **Returns**
    - [<code>CcbSpaceObservation</code>](#ccbspaceobservation)

<!-- ccb-lua-function:CcbSpaceApi.plan_lunar_transfer -->
#### `ccb.services.space.plan_lunar_transfer(departure_s, earth_parking_altitude_km, lunar_parking_altitude_km)` {#ccbspaceapi-plan_lunar_transfer}

Plan a coplanar, Hohmann-like coast to lunar influence and estimate capture cost.

- **Parameters**
    - `departure_s` (<code>number</code>) — Value for departure s.
    - `earth_parking_altitude_km` (<code>number</code>) — 160 through 100000.
    - `lunar_parking_altitude_km` (<code>number</code>) — 20 through 20000.
- **Returns**
    - [<code>CcbSpaceLunarTransfer</code>](#ccbspacelunartransfer)

<!-- ccb-lua-function:CcbSpaceApi.propagate -->
#### `ccb.services.space.propagate(elements, time_s)` {#ccbspaceapi-propagate}

Propagate a bound two-body orbit about Earth or Moon, without perturbations.

- **Parameters**
    - `elements` ([<code>CcbSpaceOrbit</code>](#ccbspaceorbit)) — Value for elements.
    - `time_s` (<code>number</code>) — Value for time s.
- **Returns**
    - [<code>CcbSpaceOrbitalState</code>](#ccbspaceorbitalstate)

<!-- ccb-lua-function:CcbSpaceApi.radiation -->
#### `ccb.services.space.radiation(target, options)` {#ccbspaceapi-radiation}

Estimate gameplay ionizing radiation. The tunable dose rates are not suitable for real exposure assessment.

- **Parameters**
    - `target` ([<code>CcbSpaceState</code>](#ccbspacestate)) — Value for target.
    - `options` ([<code>CcbSpaceRadiationOptions</code>](#ccbspaceradiationoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbSpaceRadiationSample</code>](#ccbspaceradiationsample)

<!-- ccb-lua-function:CcbSpaceApi.recenter -->
#### `ccb.services.space.recenter(target, center)` {#ccbspaceapi-recenter}

Translate the origin of both position and velocity without rotating the axes.

- **Parameters**
    - `target` ([<code>CcbSpaceState</code>](#ccbspacestate)) — Value for target.
    - `center` (<code>CcbSpaceBody</code>) — Value for center.
- **Returns**
    - [<code>CcbSpaceState</code>](#ccbspacestate)

<!-- ccb-lua-function:CcbSpaceApi.sunlit -->
#### `ccb.services.space.sunlit(target, direction_to_sun)` {#ccbspaceapi-sunlit}

Test simplified Earth and Moon shadows using a caller-supplied inertial direction toward the Sun. No penumbra.

- **Parameters**
    - `target` ([<code>CcbSpaceState</code>](#ccbspacestate)) — Value for target.
    - `direction_to_sun` ([<code>CcbSpaceVector</code>](#ccbspacevector)) — Value for direction to sun.
- **Returns**
    - <code>boolean</code>

### `ccb.services.environment_models` {#ccbenvironmentmodelsapi}

<!-- ccb-lua-class:CcbEnvironmentModelsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22212)

Data structure for ccb environment models api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbEnvironmentModelsApi.ionosphere -->
#### `ccb.services.environment_models.ionosphere(altitude_km, solar_elevation_deg)` {#ccbenvironmentmodelsapi-ionosphere}

Gameplay approximation using D/E/F Chapman profiles; no space-weather inputs.

- **Parameters**
    - `altitude_km` (<code>number</code>) — Altitude from 60 to 1000 km.
    - `solar_elevation_deg` (<code>number</code>) — Sun elevation above local horizon, from -90 to 90 degrees.
- **Returns**
    - [<code>CcbIonosphereSample</code>](#ccbionospheresample)

<!-- ccb-lua-function:CcbEnvironmentModelsApi.near_earth_orbit -->
#### `ccb.services.environment_models.near_earth_orbit(elements, elapsed_s)` {#ccbenvironmentmodelsapi-near_earth_orbit}

Two-body propagation in an Earth-centered inertial frame with +Z north and +X at zero ascending-node longitude. No drag, precession or Earth rotation.

- **Parameters**
    - `elements` ([<code>CcbNearEarthOrbitElements</code>](#ccbnearearthorbitelements)) — Orbital elements at elapsed_s = 0.
    - `elapsed_s` (<code>number</code>) — Finite time offset from the supplied epoch in seconds, positive or negative.
- **Returns**
    - [<code>CcbNearEarthOrbitState</code>](#ccbnearearthorbitstate)

<!-- ccb-lua-function:CcbEnvironmentModelsApi.troposphere -->
#### `ccb.services.environment_models.troposphere(altitude_m, reference)` {#ccbenvironmentmodelsapi-troposphere}

Dry hydrostatic column with a fixed lapse rate; no humidity or weather effects.

- **Parameters**
    - `altitude_m` (<code>number</code>) — Altitude above mean sea level, from -500 to 11000 m.
    - `reference` ([<code>CcbTroposphereReference</code>](#ccbtropospherereference), optional) — Defaults to 0 m, 288.15 K and 101325 Pa.
- **Returns**
    - [<code>CcbTroposphereSample</code>](#ccbtropospheresample)

### `ccb.services.coords` {#ccbcoordsapi}

<!-- ccb-lua-class:CcbCoordsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:71</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L71)

Data structure for ccb coords api.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>max_range_points</code> | <code>integer</code> | Maximum number of points returned by line, rectangle, or box ranges. |

**Functions & Methods (45):**

<!-- ccb-lua-function:CcbCoordsApi.box -->
#### `ccb.services.coords.box(from, to, max_points)` {#ccbcoordsapi-box}

Perform the box operation on `CcbCoordsApi`.

- **Parameters**
    - `from` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Inclusive box corner.
    - `to` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Inclusive opposite corner in the same frame.
    - `max_points` (<code>integer</code>) — Positive cap bounded by max_range_points.
- **Returns**
    - <code>TripointCoord[]</code>

<!-- ccb-lua-function:CcbCoordsApi.kinds -->
#### `ccb.services.coords.kinds()` {#ccbcoordsapi-kinds}

Perform the kinds operation on `CcbCoordsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported named coordinate frame tags.

<!-- ccb-lua-function:CcbCoordsApi.line -->
#### `ccb.services.coords.line(from, to, max_points)` {#ccbcoordsapi-line}

Perform the line operation on `CcbCoordsApi`.

- **Parameters**
    - `from` (<code>PointCoord|TripointCoord</code>) — Inclusive line start.
    - `to` (<code>PointCoord|TripointCoord</code>) — Inclusive line end in the same frame.
    - `max_points` (<code>integer</code>) — Positive cap bounded by max_range_points.
- **Returns**
    - <code>(PointCoord|TripointCoord)[]</code>

<!-- ccb-lua-function:CcbCoordsApi.point -->
#### `ccb.services.coords.point(origin, scale, x, y)` {#ccbcoordsapi-point}

Perform the point operation on `CcbCoordsApi`.

- **Parameters**
    - `origin` (<code>string</code>) — Coordinate origin tag (e.g. 'abs', 'rel', 'bub', 'om', 'omt', 'sm').
    - `scale` (<code>string</code>) — Coordinate scale tag (e.g. 'ms', 'sm', 'omt', 'om', 'seg').
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_abs_ms -->
#### `ccb.services.coords.point_abs_ms(x, y)` {#ccbcoordsapi-point_abs_ms}

Perform the point abs ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_abs_om -->
#### `ccb.services.coords.point_abs_om(x, y)` {#ccbcoordsapi-point_abs_om}

Perform the point abs om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_abs_omt -->
#### `ccb.services.coords.point_abs_omt(x, y)` {#ccbcoordsapi-point_abs_omt}

Perform the point abs omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_abs_seg -->
#### `ccb.services.coords.point_abs_seg(x, y)` {#ccbcoordsapi-point_abs_seg}

Perform the point abs seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_abs_sm -->
#### `ccb.services.coords.point_abs_sm(x, y)` {#ccbcoordsapi-point_abs_sm}

Perform the point abs sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_bub_ms -->
#### `ccb.services.coords.point_bub_ms(x, y)` {#ccbcoordsapi-point_bub_ms}

Perform the point bub ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_bub_sm -->
#### `ccb.services.coords.point_bub_sm(x, y)` {#ccbcoordsapi-point_bub_sm}

Perform the point bub sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_om_ms -->
#### `ccb.services.coords.point_om_ms(x, y)` {#ccbcoordsapi-point_om_ms}

Perform the point om ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_om_omt -->
#### `ccb.services.coords.point_om_omt(x, y)` {#ccbcoordsapi-point_om_omt}

Perform the point om omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_om_sm -->
#### `ccb.services.coords.point_om_sm(x, y)` {#ccbcoordsapi-point_om_sm}

Perform the point om sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_omt_ms -->
#### `ccb.services.coords.point_omt_ms(x, y)` {#ccbcoordsapi-point_omt_ms}

Perform the point omt ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_omt_sm -->
#### `ccb.services.coords.point_omt_sm(x, y)` {#ccbcoordsapi-point_omt_sm}

Perform the point omt sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_rel_ms -->
#### `ccb.services.coords.point_rel_ms(x, y)` {#ccbcoordsapi-point_rel_ms}

Perform the point rel ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_rel_om -->
#### `ccb.services.coords.point_rel_om(x, y)` {#ccbcoordsapi-point_rel_om}

Perform the point rel om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_rel_omt -->
#### `ccb.services.coords.point_rel_omt(x, y)` {#ccbcoordsapi-point_rel_omt}

Perform the point rel omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_rel_seg -->
#### `ccb.services.coords.point_rel_seg(x, y)` {#ccbcoordsapi-point_rel_seg}

Perform the point rel seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_rel_sm -->
#### `ccb.services.coords.point_rel_sm(x, y)` {#ccbcoordsapi-point_rel_sm}

Perform the point rel sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.point_sm_ms -->
#### `ccb.services.coords.point_sm_ms(x, y)` {#ccbcoordsapi-point_sm_ms}

Perform the point sm ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
- **Returns**
    - [<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)

<!-- ccb-lua-function:CcbCoordsApi.project_combine -->
#### `ccb.services.coords.project_combine(coarse, remainder)` {#ccbcoordsapi-project_combine}

Perform the project combine operation on `CcbCoordsApi`.

- **Parameters**
    - `coarse` (<code>PointCoord|TripointCoord</code>) — Coarse coordinate.
    - `remainder` (<code>PointCoord|TripointCoord</code>) — Fine remainder coordinate matching the coarse scale.
- **Returns**
    - <code>PointCoord|TripointCoord</code> — Combined fine coordinate.

<!-- ccb-lua-function:CcbCoordsApi.project_remain -->
#### `ccb.services.coords.project_remain(value, scale)` {#ccbcoordsapi-project_remain}

Perform the project remain operation on `CcbCoordsApi`.

- **Parameters**
    - `value` (<code>PointCoord|TripointCoord</code>) — Value for value.
    - `scale` (<code>string</code>) — Target coarse coordinate scale.
- **Returns**
    - <code>PointCoord|TripointCoord</code> — Remainder coordinate within the target scale.

<!-- ccb-lua-function:CcbCoordsApi.project_to -->
#### `ccb.services.coords.project_to(value, scale)` {#ccbcoordsapi-project_to}

Perform the project to operation on `CcbCoordsApi`.

- **Parameters**
    - `value` (<code>PointCoord|TripointCoord</code>) — Value for value.
    - `scale` (<code>string</code>) — Target coordinate scale.
- **Returns**
    - <code>PointCoord|TripointCoord</code>

<!-- ccb-lua-function:CcbCoordsApi.rectangle -->
#### `ccb.services.coords.rectangle(from, to, max_points)` {#ccbcoordsapi-rectangle}

Perform the rectangle operation on `CcbCoordsApi`.

- **Parameters**
    - `from` ([<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)) — Inclusive rectangle corner.
    - `to` ([<code>PointCoord</code>](entrypoint-and-core.md#pointcoord)) — Inclusive opposite corner in the same frame.
    - `max_points` (<code>integer</code>) — Positive cap bounded by max_range_points.
- **Returns**
    - <code>PointCoord[]</code>

<!-- ccb-lua-function:CcbCoordsApi.tripoint -->
#### `ccb.services.coords.tripoint(origin, scale, x, y, z)` {#ccbcoordsapi-tripoint}

Perform the tripoint operation on `CcbCoordsApi`.

- **Parameters**
    - `origin` (<code>string</code>) — Coordinate origin tag.
    - `scale` (<code>string</code>) — Coordinate scale tag.
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_ms -->
#### `ccb.services.coords.tripoint_abs_ms(x, y, z)` {#ccbcoordsapi-tripoint_abs_ms}

Perform the tripoint abs ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) — Absolute map-square coordinate.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_om -->
#### `ccb.services.coords.tripoint_abs_om(x, y, z)` {#ccbcoordsapi-tripoint_abs_om}

Perform the tripoint abs om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_omt -->
#### `ccb.services.coords.tripoint_abs_omt(x, y, z)` {#ccbcoordsapi-tripoint_abs_omt}

Perform the tripoint abs omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) — Absolute overmap-terrain coordinate.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_seg -->
#### `ccb.services.coords.tripoint_abs_seg(x, y, z)` {#ccbcoordsapi-tripoint_abs_seg}

Perform the tripoint abs seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_abs_sm -->
#### `ccb.services.coords.tripoint_abs_sm(x, y, z)` {#ccbcoordsapi-tripoint_abs_sm}

Perform the tripoint abs sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_ms -->
#### `ccb.services.coords.tripoint_bub_ms(x, y, z)` {#ccbcoordsapi-tripoint_bub_ms}

Perform the tripoint bub ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_bub_sm -->
#### `ccb.services.coords.tripoint_bub_sm(x, y, z)` {#ccbcoordsapi-tripoint_bub_sm}

Perform the tripoint bub sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_ms -->
#### `ccb.services.coords.tripoint_om_ms(x, y, z)` {#ccbcoordsapi-tripoint_om_ms}

Perform the tripoint om ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_omt -->
#### `ccb.services.coords.tripoint_om_omt(x, y, z)` {#ccbcoordsapi-tripoint_om_omt}

Perform the tripoint om omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_om_sm -->
#### `ccb.services.coords.tripoint_om_sm(x, y, z)` {#ccbcoordsapi-tripoint_om_sm}

Perform the tripoint om sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_ms -->
#### `ccb.services.coords.tripoint_omt_ms(x, y, z)` {#ccbcoordsapi-tripoint_omt_ms}

Perform the tripoint omt ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_omt_sm -->
#### `ccb.services.coords.tripoint_omt_sm(x, y, z)` {#ccbcoordsapi-tripoint_omt_sm}

Perform the tripoint omt sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_ms -->
#### `ccb.services.coords.tripoint_rel_ms(x, y, z)` {#ccbcoordsapi-tripoint_rel_ms}

Perform the tripoint rel ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) — Relative map-square offset.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_om -->
#### `ccb.services.coords.tripoint_rel_om(x, y, z)` {#ccbcoordsapi-tripoint_rel_om}

Perform the tripoint rel om operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_omt -->
#### `ccb.services.coords.tripoint_rel_omt(x, y, z)` {#ccbcoordsapi-tripoint_rel_omt}

Perform the tripoint rel omt operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) — Relative overmap-terrain offset.

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_seg -->
#### `ccb.services.coords.tripoint_rel_seg(x, y, z)` {#ccbcoordsapi-tripoint_rel_seg}

Perform the tripoint rel seg operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_rel_sm -->
#### `ccb.services.coords.tripoint_rel_sm(x, y, z)` {#ccbcoordsapi-tripoint_rel_sm}

Perform the tripoint rel sm operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

<!-- ccb-lua-function:CcbCoordsApi.tripoint_sm_ms -->
#### `ccb.services.coords.tripoint_sm_ms(x, y, z)` {#ccbcoordsapi-tripoint_sm_ms}

Perform the tripoint sm ms operation on `CcbCoordsApi`.

- **Parameters**
    - `x` (<code>integer</code>) — Value for x.
    - `y` (<code>integer</code>) — Value for y.
    - `z` (<code>integer</code>) — Value for z.
- **Returns**
    - [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)

## Option & Snapshot Tables (109)

#### `CcbAvatarTeleportOptions` {#ccbavatarteleportoptions}

<!-- ccb-lua-class:CcbAvatarTeleportOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15347)

Data structure for ccb avatar teleport options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Native `force` policy: select a nearby passable tile for solid destinations and allow telefrag damage. |
| <code>force_safe?</code> | <code>boolean</code> | Native `force_safe` policy: select nearby passable/unoccupied destinations instead of telefragging. |

#### `CcbAvatarTeleportResult` {#ccbavatarteleportresult}

<!-- ccb-lua-class:CcbAvatarTeleportResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15359) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb avatar teleport result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbAvatarTeleportValue</code>](#ccbavatarteleportvalue) | Present when the request was well-formed and the exact Avatar handle resolved. |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | Present for unsupported/invalid handles; malformed options or non-absolute coordinates raise a Lua error. |

#### `CcbAvatarTeleportValue` {#ccbavatarteleportvalue}

<!-- ccb-lua-class:CcbAvatarTeleportValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15351</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15351)

Data structure for ccb avatar teleport value.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native `teleport_to_point` return value; false means the teleport was not accepted, though native prechecks can still unboard the Avatar. |
| <code>changed</code> | <code>boolean</code> | True when native accepted the operation or the Avatar position/vehicle-boarded state changed; force fallback can end at the source square. |
| <code>scope</code> | <code>&#x27;avatar&#x27;</code> | Configuration field for scope. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Current exact Avatar handle after the attempt. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute map-square position after the attempt. |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain position derived from the current map-square position. |

#### `CcbColorGradingMask` {#ccbcolorgradingmask}

<!-- ccb-lua-class:CcbColorGradingMask -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17402)

Data structure for ccb color grading mask.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | Opaque hex/named RGB color or dense three-channel RGB array (0..255); random selectors and console color names are rejected. Reads return hex. |
| <code>intensity?</code> | <code>number</code> | Finite 0..1 blend with the vehicle-paint recoloring result; defaults to 1. |
| <code>opacity?</code> | <code>number</code> | Finite 0..1 multiplier of the source sprite alpha; defaults to 1. |

#### `CcbEnvironmentModelVector` {#ccbenvironmentmodelvector}

<!-- ccb-lua-class:CcbEnvironmentModelVector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22201)

Data structure for ccb environment model vector.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | X component. |
| <code>y</code> | <code>number</code> | Y component. |
| <code>z</code> | <code>number</code> | Z component. |

#### `CcbIonosphereSample` {#ccbionospheresample}

<!-- ccb-lua-class:CcbIonosphereSample -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22175)

Data structure for ccb ionosphere sample.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>d_electrons_m3</code> | <code>number</code> | D-region electron density in electrons per cubic meter. |
| <code>e_electrons_m3</code> | <code>number</code> | E-region electron density in electrons per cubic meter. |
| <code>f_electrons_m3</code> | <code>number</code> | F-region electron density in electrons per cubic meter. |
| <code>total_electrons_m3</code> | <code>number</code> | Sum of all three regions. |
| <code>plasma_frequency_hz</code> | <code>number</code> | Local electron plasma frequency in Hz, not a link prediction. |

#### `CcbMapColorGradingMask` {#ccbmapcolorgradingmask}

<!-- ccb-lua-class:CcbMapColorGradingMask -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4618)

Data structure for ccb map color grading mask.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>color?</code> | <code>string&#124;integer[]</code> | Opaque hex/named RGB color or dense three-channel RGB array (0..255); random selectors and console color names are rejected. |
| <code>intensity?</code> | <code>number</code> | Finite 0..1 recoloring strength; defaults to 1. Terrain and furniture do not support sprite opacity changes. |

#### `CcbMapSnapshotOptions` {#ccbmapsnapshotoptions}

<!-- ccb-lua-class:CcbMapSnapshotOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:557</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L557)

Data structure for ccb map snapshot options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>field_limit?</code> | <code>integer</code> | Maximum detached fields returned, from 0 through 128. |
| <code>signage_limit?</code> | <code>integer</code> | Maximum signage bytes returned, from 0 through 4096. |

#### `CcbMapTileChanges` {#ccbmaptilechanges}

<!-- ccb-lua-class:CcbMapTileChanges -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L547)

Data structure for ccb map tile changes.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;terrain&gt; replacement. |
| <code>furniture?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | Replacement or `{ clear = true }`. |
| <code>furniture_clear?</code> | <code>boolean</code> | Clear furniture when true. |
| <code>trap?</code> | <code>GameId&#124;table&lt;string, boolean&#124;GameId&gt;</code> | Replacement or `{ clear = true }`. |
| <code>trap_clear?</code> | <code>boolean</code> | Clear trap when true. |
| <code>field?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | One field change or a dense array. |
| <code>fields?</code> | <code>CcbMapTileFieldChange&#124;CcbMapTileFieldChange[]</code> | Dense field changes. |
| <code>remove_field?</code> | <code>GameId&#124;GameId[]</code> | One field id or a dense array of field ids. |

#### `CcbMapTileFieldChange` {#ccbmaptilefieldchange}

<!-- ccb-lua-class:CcbMapTileFieldChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:540</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L540)

Data structure for ccb map tile field change.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;field&gt;. |
| <code>intensity?</code> | <code>integer</code> | Bounded native field intensity. |
| <code>age?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Bounded field age. |
| <code>hit_player?</code> | <code>boolean</code> | Unsupported by services.map.edit; retained only for explicit rejection diagnostics. |
| <code>remove?</code> | <code>boolean</code> | Remove this field instead of adding/updating it. |

#### `CcbMapTileSnapshot` {#ccbmaptilesnapshot}

<!-- ccb-lua-class:CcbMapTileSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:524</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L524)

Data structure for ccb map tile snapshot.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square position. |
| <code>terrain</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;terrain&gt; at the tile. |
| <code>terrain_name</code> | <code>string</code> | Detached terrain name. |
| <code>furniture?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;furniture&gt;, absent when the tile has no furniture. |
| <code>furniture_name?</code> | <code>string</code> | Detached furniture name. |
| <code>trap?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;trap&gt;, absent when the tile has no trap. |
| <code>trap_name?</code> | <code>string</code> | Detached trap name. |
| <code>trap_benign?</code> | <code>boolean</code> | Whether the detached trap is benign. |
| <code>fields</code> | <code>table&lt;string, any&gt;</code> | Bounded detached field page. |
| <code>signage</code> | <code>string</code> | Bounded detached signage text. |
| <code>signage_truncated</code> | <code>boolean</code> | True when signage exceeded the requested bound. |
| <code>vehicle_part</code> | <code>table&lt;string, any&gt;</code> | Detached vehicle-part snapshot; `present` is false when absent. |
| <code>item_count</code> | <code>integer</code> | Number of items currently on the tile. |
| <code>revision</code> | <code>integer</code> | Platform map mutation revision for compare-and-swap edits. |

#### `CcbMapgenApplyOptions` {#ccbmapgenapplyoptions}

<!-- ccb-lua-class:CcbMapgenApplyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13892)

Data structure for ccb mapgen apply options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cancel_on_collision?</code> | <code>true</code> | Transforms are intentionally unavailable and fail closed until external NPC, zone, and vehicle state can participate in the transaction. Omitted or `{}` uses transactional collision cancellation; when supplied, this must be true. |

#### `CcbMapgenRunOptions` {#ccbmapgenrunoptions}

<!-- ccb-lua-class:CcbMapgenRunOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:14003</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14003)

Data structure for ccb mapgen run options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission?</code> | [<code>MissionToken</code>](services-npcs.md#missiontoken) | Exact active mission used by mission-target mapgen placements. |
| <code>mission_source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Use this Character's current dialogue mission for placements. Mutually exclusive with mission. |
| <code>cancel_on_collision?</code> | <code>boolean</code> | Native collision cancellation, enabled by default. |

#### `CcbMapgenTransactionError` {#ccbmapgentransactionerror}

<!-- ccb-lua-class:CcbMapgenTransactionError -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13880) · **Inherits:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

Data structure for ccb mapgen transaction error.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>state</code> | <code>&#x27;rejected&#x27;&#124;&#x27;rolled_back&#x27;&#124;&#x27;rollback_failed&#x27;</code> | Native terminal transaction failure state. |
| <code>code</code> | <code>string</code> | Stable native transaction failure code. |
| <code>message</code> | <code>string</code> | Native transaction diagnostic for the failed transaction. |
| <code>footprint?</code> | [<code>MapgenTransactionFootprint</code>](content.md#mapgentransactionfootprint) | Exact footprint when native preflight established one; omitted when no valid footprint exists. |
| <code>target</code> | [<code>OvermapTileToken</code>](content.md#overmaptiletoken) | Exact target token supplied to the transaction. |
| <code>update</code> | [<code>MapgenUpdateToken</code>](content.md#mapgenupdatetoken) | Exact update token supplied to the transaction. |

#### `CcbMapgenTransactionResult` {#ccbmapgentransactionresult}

<!-- ccb-lua-class:CcbMapgenTransactionResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13888</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13888) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb mapgen transaction result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>MapgenTransactionResult</code>](content.md#mapgentransactionresult) | Present only when the transaction commits with `state = 'committed'`. |
| <code>error?</code> | [<code>CcbMapgenTransactionError</code>](#ccbmapgentransactionerror) | Present for rejected, rolled-back, or rollback-failed transactions. |

#### `CcbNearEarthOrbitElements` {#ccbnearearthorbitelements}

<!-- ccb-lua-class:CcbNearEarthOrbitElements -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22193)

Data structure for ccb near earth orbit elements.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>perigee_altitude_km</code> | <code>number</code> | Perigee above the 6371 km reference sphere, at least 160 km. |
| <code>apogee_altitude_km</code> | <code>number</code> | Apogee at or above perigee, at most 2000 km. |
| <code>inclination_deg</code> | <code>number</code> | Inclination from 0 to 180 degrees. |
| <code>ascending_node_deg</code> | <code>number</code> | Longitude of ascending node from 0 to 360 degrees. |
| <code>argument_of_perigee_deg</code> | <code>number</code> | Argument of perigee from 0 to 360 degrees. |
| <code>mean_anomaly_deg</code> | <code>number</code> | Mean anomaly at elapsed_s = 0, from 0 to 360 degrees. |

#### `CcbNearEarthOrbitState` {#ccbnearearthorbitstate}

<!-- ccb-lua-class:CcbNearEarthOrbitState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22206)

Data structure for ccb near earth orbit state.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position_km</code> | [<code>CcbEnvironmentModelVector</code>](#ccbenvironmentmodelvector) | Earth-centered inertial position in km. |
| <code>velocity_km_s</code> | [<code>CcbEnvironmentModelVector</code>](#ccbenvironmentmodelvector) | Earth-centered inertial velocity in km/s. |
| <code>altitude_km</code> | <code>number</code> | Radial altitude above the 6371 km reference sphere. |
| <code>period_s</code> | <code>number</code> | Orbital period in seconds. |

#### `CcbOvermapEditResult` {#ccbovermapeditresult}

<!-- ccb-lua-class:CcbOvermapEditResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L903)

Data structure for ccb overmap edit result.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | True when the edit was accepted. |
| <code>changed</code> | <code>boolean</code> | Whether the edit changed native overmap state. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute overmap-terrain (`abs_omt`) position. |
| <code>epoch</code> | <code>integer</code> | Current overmap mutation epoch after the edit. |
| <code>previous_revision</code> | <code>integer</code> | Tile revision before the edit. |
| <code>revision</code> | <code>integer</code> | Tile revision after the edit. |
| <code>snapshot</code> | [<code>CcbOvermapTileSnapshot</code>](#ccbovermaptilesnapshot) | Committed detached tile snapshot. |

#### `CcbOvermapNoteClearChange` {#ccbovermapnoteclearchange}

<!-- ccb-lua-class:CcbOvermapNoteClearChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:887</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L887)

Data structure for ccb overmap note clear change.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>clear</code> | <code>true</code> | Clear the note; `clear` must be exactly true and is mutually exclusive with `value`. |

#### `CcbOvermapNoteDangerChange` {#ccbovermapnotedangerchange}

<!-- ccb-lua-class:CcbOvermapNoteDangerChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:892</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L892)

Data structure for ccb overmap note danger change.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>dangerous</code> | <code>boolean</code> | Whether the note is dangerous. |
| <code>radius</code> | <code>integer</code> | Note-danger radius in the native 0..100 range. |

#### `CcbOvermapNoteValueChange` {#ccbovermapnotevaluechange}

<!-- ccb-lua-class:CcbOvermapNoteValueChange -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:884</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L884)

Data structure for ccb overmap note value change.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value</code> | <code>string</code> | Note value; this shape is mutually exclusive with `clear`. |

#### `CcbOvermapRevealResult` {#ccbovermaprevealresult}

<!-- ccb-lua-class:CcbOvermapRevealResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:1004</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L1004)

Data structure for ccb overmap reveal result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scanned</code> | <code>integer</code> | Number of positions inspected inside the square radius. |
| <code>existing</code> | <code>integer</code> | Number of existing overmap tiles found. |
| <code>changed</code> | <code>integer</code> | Number of tiles whose vision level changed. |
| <code>radius</code> | <code>integer</code> | Accepted radius in the native 0..30 range. |
| <code>vision</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | GameEnum&lt;OmVisionLevel&gt; set on existing tiles. |
| <code>existing_only</code> | <code>boolean</code> | True; missing overmap tiles are not generated. |

#### `CcbOvermapSearchOptions` {#ccbovermapsearchoptions}

<!-- ccb-lua-class:CcbOvermapSearchOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L912)

Data structure for ccb overmap search options.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | Terrain selectors to match. |
| <code>exclude_types?</code> | <code>(CcbOvermapTargetSelector&#124;string&#124;GameId)[]</code> | Terrain selectors to exclude. |
| <code>special?</code> | <code>string</code> | Overmap special id selector. |
| <code>minimum_radius?</code> | <code>integer</code> | Minimum OMT radius from origin. |
| <code>radius?</code> | <code>integer</code> | Maximum OMT radius from origin. |
| <code>radius_z?</code> | <code>integer</code> | Maximum vertical z-level radius. |
| <code>seen?</code> | <code>boolean</code> | Filter by overmap seen state. |
| <code>explored?</code> | <code>boolean</code> | Filter by overmap explored state. |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page limit. |

#### `CcbOvermapTargetOptions` {#ccbovermaptargetoptions}

<!-- ccb-lua-class:CcbOvermapTargetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:987</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L987)

Data structure for ccb overmap target options.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>special?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Restrict matches to a registered GameId&lt;overmap_special&gt;; an already placed globally unique special uses the native global lookup. |
| <code>create_special?</code> | <code>boolean</code> | Attempt native special placement when a search misses; defaults to false and requires special. Each attempt requires an active writable runtime callback; successful placement is followed by a closest-match search. |
| <code>random?</code> | <code>boolean</code> | Use native random selection instead of closest selection; defaults to false. |
| <code>unseen_only?</code> | <code>boolean</code> | Exclude locations already seen on the overmap. Defaults to false. |
| <code>fallback_to_origin?</code> | <code>boolean</code> | Use the search origin on a miss. When false, a miss returns nil before applying an offset. Defaults to true. |
| <code>search_range?</code> | <code>number</code> | Raw native search range; defaults to three OMAPX. Values truncate toward zero. Zero uses the native mode-specific default. |
| <code>min_distance?</code> | <code>number</code> | Native minimum distance; defaults to zero. Values truncate toward zero. |
| <code>z?</code> | <code>number</code> | Replace the search origin z before searching; native matching still considers every legal overmap z level. Values truncate toward zero. |
| <code>offset?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Relative overmap-terrain offset applied after selection, including when no match returns the origin. |

#### `CcbOvermapTargetSelector` {#ccbovermaptargetselector}

<!-- ccb-lua-class:CcbOvermapTargetSelector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:983</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L983)

Data structure for ccb overmap target selector.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain</code> | <code>string&#124;GameId</code> | Static overmap terrain text or GameId&lt;overmap_terrain&gt;; the empty string skips searching. |
| <code>match?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | GameEnum&lt;OtMatchType&gt;; defaults to the native mission target match type, `type`. |

#### `CcbOvermapTileChanges` {#ccbovermaptilechanges}

<!-- ccb-lua-class:CcbOvermapTileChanges -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L896)

Data structure for ccb overmap tile changes.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>set_terrain?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;overmap_terrain&gt; replacement. |
| <code>set_seen?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | GameEnum&lt;OmVisionLevel&gt; replacement. |
| <code>set_explored?</code> | <code>boolean</code> | Replacement explored state. |
| <code>set_note?</code> | <code>CcbOvermapNoteChange</code> | Exactly `{ value = string }` or `{ clear = true }`. |
| <code>set_note_danger?</code> | [<code>CcbOvermapNoteDangerChange</code>](#ccbovermapnotedangerchange) | Exactly `{ dangerous = boolean, radius = integer }`. |

#### `CcbOvermapTileSnapshot` {#ccbovermaptilesnapshot}

<!-- ccb-lua-class:CcbOvermapTileSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L858)

Data structure for ccb overmap tile snapshot.

**Fields (24):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute overmap-terrain (`abs_omt`) position. |
| <code>exists</code> | <code>boolean</code> | Whether the overmap tile currently exists in the loaded buffer. |
| <code>epoch</code> | <code>integer</code> | Current overmap mutation epoch. |
| <code>revision</code> | <code>integer</code> | Compare-and-swap revision for this overmap tile. |
| <code>terrain?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;overmap_terrain&gt; at the tile; present when exists is true. |
| <code>terrain_type?</code> | <code>string</code> | Native overmap-terrain type id; present when exists is true. |
| <code>name?</code> | <code>string</code> | Full native terrain name; present when exists is true. |
| <code>visible_name?</code> | <code>string</code> | Terrain name at the tile's current vision level; present when exists is true. |
| <code>mapgen_id?</code> | <code>string</code> | Native mapgen id; present when exists is true. |
| <code>rotation?</code> | <code>integer</code> | Native terrain rotation; present when exists is true. |
| <code>linear?</code> | <code>boolean</code> | Whether the terrain is linear; present when exists is true. |
| <code>rotatable?</code> | <code>boolean</code> | Whether the terrain is rotatable; present when exists is true. |
| <code>vision?</code> | [<code>GameEnum</code>](entrypoint-and-core.md#gameenum) | GameEnum&lt;OmVisionLevel&gt;; present when exists is true. |
| <code>seen?</code> | <code>boolean</code> | Whether the tile has been seen; present when exists is true. |
| <code>explored?</code> | <code>boolean</code> | Whether the tile has been explored; present when exists is true. |
| <code>note?</code> | <code>string</code> | Bounded note text, or nil when no note exists. |
| <code>note_truncated?</code> | <code>boolean</code> | Whether the returned note exceeded the native bound. |
| <code>note_dangerous?</code> | <code>boolean</code> | Whether the tile note is marked dangerous. |
| <code>note_danger_radius?</code> | <code>integer</code> | Native note-danger radius, or -1 when not dangerous. |
| <code>generated?</code> | <code>boolean</code> | Whether the OMT has been map-generated; present when exists is true. |
| <code>has_extra?</code> | <code>boolean</code> | Whether the tile has an overmap extra; present when exists is true. |
| <code>extra?</code> | <code>string</code> | Overmap extra id, or nil when no extra exists. |
| <code>has_camp?</code> | <code>boolean</code> | Whether a camp exists at this position; present when exists is true. |
| <code>has_vehicle?</code> | <code>boolean</code> | Whether a vehicle exists at this position; present when exists is true. |

#### `CcbPlatformFieldAreaOptions` {#ccbplatformfieldareaoptions}

<!-- ccb-lua-class:CcbPlatformFieldAreaOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20275)

Data structure for ccb platform field area options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>number</code> | Defaults to 1; finite input truncated toward zero to 0..32767 map squares. |
| <code>intensity?</code> | <code>number</code> | Defaults to 1; finite input truncated toward zero to a native int and clamped by the field type. |
| <code>age?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Defaults to one turn; native field lifetime passed to map::add_field. |
| <code>square?</code> | <code>boolean</code> | Defaults to false; false uses native trig_dist < radius + 0.5 circle, true uses a square. |
| <code>outdoor_only?</code> | <code>boolean</code> | Defaults to false; only tiles map::is_outside reports outdoors are visited. |
| <code>indoor_only?</code> | <code>boolean</code> | Defaults to false; only tiles map::is_outside reports indoors are visited. |
| <code>hit_player?</code> | <code>boolean</code> | Defaults to true; preserves map::add_field's player contact behavior. |

#### `CcbPlatformMapgenRegistrationOptions` {#ccbplatformmapgenregistrationoptions}

<!-- ccb-lua-class:CcbPlatformMapgenRegistrationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13851)

Data structure for ccb platform mapgen registration options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>terrain_ids?</code> | <code>string[]</code> | Concrete directional overmap-terrain ids to match. |
| <code>z_min?</code> | <code>integer</code> | Minimum generated z level. |
| <code>z_max?</code> | <code>integer</code> | Maximum generated z level. |

#### `CcbRelocationDimensionTravelOptions` {#ccbrelocationdimensiontraveloptions}

<!-- ccb-lua-class:CcbRelocationDimensionTravelOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15327)

Data structure for ccb relocation dimension travel options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>npc_travel_radius?</code> | <code>integer</code> | Radius from the Avatar for NPC selection, in 0..60; 0 selects none. |
| <code>npc_travel_filter?</code> | <code>&#x27;all&#x27;&#124;&#x27;follower&#x27;&#124;&#x27;enemy&#x27;&#124;&#x27;none&#x27;</code> | NPC selection predicate; default is `all`. |
| <code>item_travel_radius?</code> | <code>integer</code> | Radius from the Avatar for item selection, in -1..60; -1 disables item travel. |
| <code>take_vehicle?</code> | <code>boolean</code> | Include the vehicle at the Avatar's current tile; absence returns `no_vehicle`. |

#### `CcbRelocationDimensionTravelResult` {#ccbrelocationdimensiontravelresult}

<!-- ccb-lua-class:CcbRelocationDimensionTravelResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15343</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15343) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb relocation dimension travel result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbRelocationDimensionTravelValue</code>](#ccbrelocationdimensiontravelvalue) | Present for valid dimensions, including already-there no-ops. |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | Present when the dimension id is invalid or a requested vehicle is missing; malformed options raise a Lua error. |

#### `CcbRelocationDimensionTravelValue` {#ccbrelocationdimensiontravelvalue}

<!-- ccb-lua-class:CcbRelocationDimensionTravelValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15333</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15333)

Data structure for ccb relocation dimension travel value.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Native game transition result. |
| <code>changed</code> | <code>boolean</code> | True when the active dimension changed. |
| <code>before</code> | <code>string</code> | Previous active dimension id. |
| <code>after</code> | <code>string</code> | Current active dimension id. |
| <code>npc_travellers?</code> | <code>integer</code> | Number of NPC handles selected for travel; absent when already in the requested dimension. |
| <code>items?</code> | <code>integer</code> | Number of item handles selected for travel; absent when already in the requested dimension. |
| <code>vehicle?</code> | <code>boolean</code> | Whether a vehicle was selected for travel; absent when already in the requested dimension. |
| <code>reason?</code> | <code>string</code> | Present as `already_there` when the requested dimension is already active. |

#### `CcbRelocationMoveOptions` {#ccbrelocationmoveoptions}

<!-- ccb-lua-class:CcbRelocationMoveOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15313</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15313)

Data structure for ccb relocation move options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strict?</code> | <code>true</code> | Strict mode; when supplied it must be `true`. This is the only accepted option; force and fallback policies are unsupported. |

#### `CcbRelocationMoveResult` {#ccbrelocationmoveresult}

<!-- ccb-lua-class:CcbRelocationMoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15323) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb relocation move result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbRelocationMoveValue</code>](#ccbrelocationmovevalue) | Present only when the typed relocation succeeds. |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | Present when the exact handle, target token, or strict relocation precondition is rejected. |

#### `CcbRelocationMoveValue` {#ccbrelocationmovevalue}

<!-- ccb-lua-class:CcbRelocationMoveValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15316)

Data structure for ccb relocation move value.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | True after a committed move; false for a same-tile no-op. |
| <code>scope</code> | <code>&#x27;monster&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;vehicle&#x27;</code> | Current result scope; only exact Monster, Avatar, NPC, or Vehicle subtypes are supported. |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Current exact Monster, Avatar, NPC, or Vehicle handle after the no-op or committed move. VehiclePart handles and their identity remain valid across this move. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute map-square position. |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain position derived from the current map-square position. |

#### `CcbSpaceLunarTransfer` {#ccbspacelunartransfer}

<!-- ccb-lua-class:CcbSpaceLunarTransfer -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22289</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22289)

Data structure for ccb space lunar transfer.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>earth_leg</code> | [<code>CcbSpaceOrbit</code>](#ccbspaceorbit) | Valid as a transfer trajectory only from departure_s to lunar_entry_s. |
| <code>departure_s</code> | <code>number</code> | Numeric value for departure s. |
| <code>lunar_entry_s</code> | <code>number</code> | Time of entry into the simplified lunar sphere of influence. |
| <code>lunar_encounter_s</code> | <code>number</code> | Nominal Moon center intercept used for targeting; not a flight endpoint. |
| <code>departure_delta_v_km_s</code> | <code>number</code> | From the required circular, coplanar parking state. |
| <code>capture_delta_v_km_s</code> | <code>number</code> | Estimated tangential circularization cost, not a solved lunar approach. |
| <code>total_delta_v_km_s</code> | <code>number</code> | Sum of modeled burns; excludes phasing and plane changes. |
| <code>required_parking_state</code> | [<code>CcbSpaceState</code>](#ccbspacestate) | Configuration field for required parking state. |
| <code>lunar_entry</code> | [<code>CcbSpaceState</code>](#ccbspacestate) | Moon-centered position and velocity at the end of the modeled trajectory. |

#### `CcbSpaceObservation` {#ccbspaceobservation}

<!-- ccb-lua-class:CcbSpaceObservation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22267)

Data structure for ccb space observation.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>azimuth_deg</code> | <code>number</code> | Clockwise from north. Indeterminate at zenith or nadir. |
| <code>elevation_deg</code> | <code>number</code> | Above the local horizontal. |
| <code>distance_km</code> | <code>number</code> | Numeric value for distance km. |
| <code>range_rate_km_s</code> | <code>number</code> | Positive when the distance is increasing. |
| <code>visible</code> | <code>boolean</code> | Above the requested geometric elevation mask; not radio reception. |

#### `CcbSpaceObserver` {#ccbspaceobserver}

<!-- ccb-lua-class:CcbSpaceObserver -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22262)

Data structure for ccb space observer.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>latitude_deg</code> | <code>number</code> | Spherical Earth latitude (-90 through 90). |
| <code>longitude_deg</code> | <code>number</code> | East-positive longitude (-180 through 180). |
| <code>altitude_km?</code> | <code>number</code> | 0 through 100 km above the spherical model. Defaults to zero. |

#### `CcbSpaceOrbit` {#ccbspaceorbit}

<!-- ccb-lua-class:CcbSpaceOrbit -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22240</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22240)

Data structure for ccb space orbit.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | Configuration field for center. |
| <code>periapsis_altitude_km</code> | <code>number</code> | Altitude above the spherical reference body. Must be positive. |
| <code>apoapsis_altitude_km</code> | <code>number</code> | Radius limited to 450000 km from Earth or 66100 km from Moon. |
| <code>inclination_deg?</code> | <code>number</code> | 0 through 180. Defaults to zero. |
| <code>ascending_node_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>argument_of_periapsis_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>mean_anomaly_deg?</code> | <code>number</code> | 0 through 360. Defaults to zero. |
| <code>epoch_s?</code> | <code>number</code> | Shared simulation seconds. Defaults to zero. |

#### `CcbSpaceOrbitalState` {#ccbspaceorbitalstate}

<!-- ccb-lua-class:CcbSpaceOrbitalState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22258</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22258) · **Inherits:** [<code>CcbSpaceState</code>](#ccbspacestate)

Data structure for ccb space orbital state.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>altitude_km</code> | <code>number</code> | Numeric value for altitude km. |
| <code>period_s</code> | <code>number</code> | Numeric value for period s. |

#### `CcbSpacePass` {#ccbspacepass}

<!-- ccb-lua-class:CcbSpacePass -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22274)

Data structure for ccb space pass.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>rise_s</code> | <code>number</code> | Numeric value for rise s. |
| <code>peak_s</code> | <code>number</code> | Numeric value for peak s. |
| <code>set_s</code> | <code>number</code> | Numeric value for set s. |
| <code>peak_elevation_deg</code> | <code>number</code> | Numeric value for peak elevation deg. |
| <code>clipped_at_start</code> | <code>boolean</code> | Pass is already underway at the start of the query. |
| <code>clipped_at_end</code> | <code>boolean</code> | Pass is still underway at the end of the query. |

#### `CcbSpaceRadiationOptions` {#ccbspaceradiationoptions}

<!-- ccb-lua-class:CcbSpaceRadiationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22300)

Data structure for ccb space radiation options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>shield_g_cm2?</code> | <code>number</code> | Effective areal density, 0 through 10000. Defaults to zero. |
| <code>solar_event_strength?</code> | <code>number</code> | Game intensity scale, 0 through 100. Defaults to zero. |
| <code>duration_s?</code> | <code>number</code> | Exposure at the sampled point, 0 through 1e9 seconds. Defaults to zero. |

#### `CcbSpaceRadiationSample` {#ccbspaceradiationsample}

<!-- ccb-lua-class:CcbSpaceRadiationSample -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22305</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22305)

Data structure for ccb space radiation sample.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>galactic_msv_h</code> | <code>number</code> | Numeric value for galactic msv h. |
| <code>trapped_msv_h</code> | <code>number</code> | Numeric value for trapped msv h. |
| <code>solar_msv_h</code> | <code>number</code> | Numeric value for solar msv h. |
| <code>total_msv_h</code> | <code>number</code> | Numeric value for total msv h. |
| <code>dose_msv</code> | <code>number</code> | Sample rate times duration. No along-track integration. |

#### `CcbSpaceSightline` {#ccbspacesightline}

<!-- ccb-lua-class:CcbSpaceSightline -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22282</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22282)

Data structure for ccb space sightline.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>earth_blocked</code> | <code>boolean</code> | Boolean flag for earth blocked. |
| <code>moon_blocked</code> | <code>boolean</code> | Boolean flag for moon blocked. |
| <code>visible</code> | <code>boolean</code> | Neither spherical body blocks the segment. |
| <code>distance_km</code> | <code>number</code> | Numeric value for distance km. |
| <code>light_time_s</code> | <code>number</code> | One-way geometric light time, even if blocked. |

#### `CcbSpaceState` {#ccbspacestate}

<!-- ccb-lua-class:CcbSpaceState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22251</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22251)

Parallel inertial axes for both centers. At simulation t=0 the Earth prime meridian lies on +X and north is +Z. This is not J2000 or UTC.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center</code> | <code>CcbSpaceBody</code> | Configuration field for center. |
| <code>frame</code> | <code>&#x27;simulation_inertial&#x27;</code> | Configuration field for frame. |
| <code>time_s</code> | <code>number</code> | Shared simulation seconds; must be within +/- 1e11. |
| <code>position_km</code> | [<code>CcbSpaceVector</code>](#ccbspacevector) | Configuration field for position km. |
| <code>velocity_km_s</code> | [<code>CcbSpaceVector</code>](#ccbspacevector) | Configuration field for velocity km s. |

#### `CcbSpaceVector` {#ccbspacevector}

<!-- ccb-lua-class:CcbSpaceVector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22235</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22235)

Data structure for ccb space vector.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>x</code> | <code>number</code> | Numeric value for x. |
| <code>y</code> | <code>number</code> | Numeric value for y. |
| <code>z</code> | <code>number</code> | Numeric value for z. |

#### `CcbTroposphereReference` {#ccbtropospherereference}

<!-- ccb-lua-class:CcbTroposphereReference -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22182)

Data structure for ccb troposphere reference.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>altitude_m</code> | <code>number</code> | Reference altitude above mean sea level, from -500 to 11000 m. |
| <code>temperature_k</code> | <code>number</code> | Reference temperature, from 180 to 340 K. |
| <code>pressure_pa</code> | <code>number</code> | Reference pressure, from 10000 to 120000 Pa. |

#### `CcbTroposphereSample` {#ccbtropospheresample}

<!-- ccb-lua-class:CcbTroposphereSample -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22187)

Data structure for ccb troposphere sample.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>temperature_k</code> | <code>number</code> | Temperature in kelvin. |
| <code>pressure_pa</code> | <code>number</code> | Pressure in pascals. |
| <code>density_kg_m3</code> | <code>number</code> | Dry air density in kilograms per cubic meter. |
| <code>speed_of_sound_m_s</code> | <code>number</code> | Speed of sound in meters per second. |

#### `CcbVehicleDefinitionPage` {#ccbvehicledefinitionpage}

<!-- ccb-lua-class:CcbVehicleDefinitionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16676</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16676)

Data structure for ccb vehicle definition page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehicleDefinitionSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbVehicleDefinitionQueryOptions` {#ccbvehicledefinitionqueryoptions}

<!-- ccb-lua-class:CcbVehicleDefinitionQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:436</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L436)

Data structure for ccb vehicle definition query options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

#### `CcbVehicleDefinitionSnapshot` {#ccbvehicledefinitionsnapshot}

<!-- ccb-lua-class:CcbVehicleDefinitionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16671</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16671)

Data structure for ccb vehicle definition snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;vehicle_prototype&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>parts</code> | <code>integer</code> | Integer value for parts. |

#### `CcbVehiclePartMutationResult` {#ccbvehiclepartmutationresult}

<!-- ccb-lua-class:CcbVehiclePartMutationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16695</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16695)

Data structure for ccb vehicle part mutation result.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>before?</code> | [<code>CcbVehiclePartSnapshot</code>](#ccbvehiclepartsnapshot) | Configuration field for before. |
| <code>after?</code> | [<code>CcbVehiclePartSnapshot</code>](#ccbvehiclepartsnapshot) | Configuration field for after. |
| <code>vehicle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact owning Vehicle handle. |
| <code>part?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | New/current exact VehiclePart handle when still live. |
| <code>part_stale</code> | <code>boolean</code> | True when the operation removed/replaced the part. |
| <code>part_error?</code> | <code>string</code> | Stable stale diagnostic when no part handle remains. |

#### `CcbVehiclePartPageOptions` {#ccbvehiclepartpageoptions}

<!-- ccb-lua-class:CcbVehiclePartPageOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:441</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L441)

Data structure for ccb vehicle part page options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |

#### `CcbVehiclePartServiceResult` {#ccbvehiclepartserviceresult}

<!-- ccb-lua-class:CcbVehiclePartServiceResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16704</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16704)

Data structure for ccb vehicle part service result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>&quot;cancelled&quot;&#124;&quot;no_vehicle&quot;&#124;&quot;no_value&quot;&#124;&quot;no_output&quot;&#124;&quot;payment_cancelled&quot;&#124;&quot;invalidated&quot;&#124;&quot;repairing&quot;&#124;&quot;removing&quot;&#124;&quot;installing&quot;</code> | Immediate outcome of the service UI; a started activity has not yet completed. |

#### `CcbVehiclePartSnapshot` {#ccbvehiclepartsnapshot}

<!-- ccb-lua-class:CcbVehiclePartSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16618)

Data structure for ccb vehicle part snapshot.

**Fields (24):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact stable VehiclePart handle; absent for removed, fake, or unidentifiable parts. |
| <code>vehicle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact owning Vehicle handle. |
| <code>part_uid?</code> | <code>integer</code> | Stable base-item UID; never a part-index lookup key. |
| <code>index</code> | <code>integer</code> | Current diagnostic ordering only; never an identity. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;vehicle_part&gt; |
| <code>location</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;vehicle_part_location&gt; |
| <code>name</code> | <code>string</code> | Detached bounded part name. |
| <code>mount</code> | <code>table&lt;string, integer&gt;</code> | Stable mount coordinates for diagnostics. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute map-square position. |
| <code>variant</code> | <code>string</code> | String or ID for variant. |
| <code>direction_degrees</code> | <code>number</code> | Part-relative orientation, in degrees. |
| <code>hp</code> | <code>integer</code> | Integer value for hp. |
| <code>durability</code> | <code>integer</code> | Integer value for durability. |
| <code>damage_percent</code> | <code>number</code> | Numeric value for damage percent. |
| <code>broken</code> | <code>boolean</code> | Boolean flag for broken. |
| <code>available</code> | <code>boolean</code> | Boolean flag for available. |
| <code>enabled</code> | <code>boolean</code> | Boolean flag for enabled. |
| <code>removed</code> | <code>boolean</code> | Boolean flag for removed. |
| <code>fake</code> | <code>boolean</code> | Boolean flag for fake. |
| <code>engine?</code> | <code>table&lt;string, any&gt;</code> | Detached engine metadata including rated_shaft_power_watts, current rpm and optional typical_acceleration benchmark. |
| <code>transmission?</code> | [<code>VehiclePartTransmissionOptions</code>](class-index.md#vehicleparttransmissionoptions) | Detached gearbox ratios and type. |
| <code>tire?</code> | [<code>VehiclePartTireOptions</code>](class-index.md#vehicleparttireoptions) | Detached tire data, plus overall_diameter_m. |
| <code>features</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for features. |
| <code>ammo?</code> | <code>table&lt;string, any&gt;</code> | Mapping table for ammo. |

#### `CcbVehiclePartsPage` {#ccbvehiclepartspage}

<!-- ccb-lua-class:CcbVehiclePartsPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16644)

Data structure for ccb vehicle parts page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbVehiclePartSnapshot[]</code> | Dense bounded native-order snapshots. |
| <code>offset</code> | <code>integer</code> | Requested diagnostic offset, not an identity cursor. |
| <code>limit</code> | <code>integer</code> | Bounded page limit. |
| <code>total</code> | <code>integer</code> | Current count of matching parts at query time. |
| <code>returned</code> | <code>integer</code> | Number of returned parts. |
| <code>has_more</code> | <code>boolean</code> | Whether another bounded page existed at query time. |
| <code>include_fake</code> | <code>boolean</code> | Boolean flag for include fake. |
| <code>include_removed</code> | <code>boolean</code> | Boolean flag for include removed. |

#### `CcbVehicleSnapshot` {#ccbvehiclesnapshot}

<!-- ccb-lua-class:CcbVehicleSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16654)

Data structure for ccb vehicle snapshot.

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>display_name</code> | <code>string</code> | String or ID for display name. |
| <code>prototype</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;vehicle_prototype&gt; |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for position. |
| <code>parts</code> | <code>integer</code> | Current part count; part identity is exposed only by `vehicles.parts`. |
| <code>real_parts</code> | <code>integer</code> | Integer value for real parts. |
| <code>power</code> | <code>table&lt;string, any&gt;</code> | Detached battery/power capacity snapshot. |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Owning GameId&lt;faction&gt; when present. |
| <code>old_owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Previous owning GameId&lt;faction&gt; when present. |
| <code>unloaded_mass</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | Unloaded vehicle mass. |
| <code>friendly_passengers</code> | <code>integer</code> | Number of friendly passengers aboard. |
| <code>hostile_passengers</code> | <code>integer</code> | Number of hostile passengers aboard. |
| <code>state</code> | <code>table&lt;string, any&gt;</code> | Detached vehicle state. |
| <code>motion</code> | <code>table&lt;string, any&gt;</code> | Detached motion state including gear/load, drive_layout, shaft_power_watts, wheel_power_watts and combined driveline_efficiency. |
| <code>lift</code> | <code>table&lt;string, any&gt;</code> | Detached lift state. |

#### `CcbVehicleSpawnOptions` {#ccbvehiclespawnoptions}

<!-- ccb-lua-class:CcbVehicleSpawnOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16684)

Data structure for ccb vehicle spawn options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>rotation_degrees?</code> | <code>integer</code> | Integer value for rotation degrees. |
| <code>fuel_percent?</code> | <code>integer</code> | Integer value for fuel percent. |
| <code>status?</code> | <code>integer</code> | Integer value for status. |
| <code>merge_wrecks?</code> | <code>boolean</code> | Boolean flag for merge wrecks. |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; |

#### `CcbVehicleSpawnResult` {#ccbvehiclespawnresult}

<!-- ccb-lua-class:CcbVehicleSpawnResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16691)

Data structure for ccb vehicle spawn result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | New exact Vehicle handle. |
| <code>vehicle</code> | [<code>CcbVehicleSnapshot</code>](#ccbvehiclesnapshot) | Detached vehicle snapshot. |

#### `CcbVehicleStopOptions` {#ccbvehiclestopoptions}

<!-- ccb-lua-class:CcbVehicleStopOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:445</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L445)

Data structure for ccb vehicle stop options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>disable_cruise?</code> | <code>boolean</code> | Boolean flag for disable cruise. |

#### `CcbVehicleTeleportOptions` {#ccbvehicleteleportoptions}

<!-- ccb-lua-class:CcbVehicleTeleportOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16810</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16810)

Data structure for ccb vehicle teleport options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | Skip collision checks when teleporting. |

#### `CcbVehicleValueOptions` {#ccbvehiclevalueoptions}

<!-- ccb-lua-class:CcbVehicleValueOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:448</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L448)

Data structure for ccb vehicle value options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>post_cataclysm?</code> | <code>boolean</code> | Boolean flag for post cataclysm. |

#### `CcbVehiclesLoadedOptions` {#ccbvehiclesloadedoptions}

<!-- ccb-lua-class:CcbVehiclesLoadedOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16804)

Data structure for ccb vehicles loaded options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>center?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square center; defaults to the avatar position. |
| <code>radius?</code> | <code>integer</code> | Non-negative Chebyshev distance radius around center. |
| <code>z_min?</code> | <code>integer</code> | Inclusive minimum z-level. |
| <code>z_max?</code> | <code>integer</code> | Inclusive maximum z-level. |

#### `CcbWeatherCurrentSnapshot` {#ccbweathercurrentsnapshot}

<!-- ccb-lua-class:CcbWeatherCurrentSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15551</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15551)

Data structure for ccb weather current snapshot.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;weather_type&gt; Current weather id. |
| <code>type?</code> | [<code>CcbWeatherTypeSnapshot</code>](#ccbweathertypesnapshot) | Current weather definition, when valid. |
| <code>temperature</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | Current temperature UnitValue&lt;temperature&gt; in kelvins. |
| <code>temperature_c</code> | <code>number</code> | Current temperature in Celsius. |
| <code>wind_speed_mph</code> | <code>integer</code> | Integer value for wind speed mph. |
| <code>wind_direction_degrees</code> | <code>integer</code> | Integer value for wind direction degrees. |
| <code>next_update</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Configuration field for next update. |
| <code>changed</code> | <code>boolean</code> | Boolean flag for changed. |
| <code>lightning_active</code> | <code>boolean</code> | Boolean flag for lightning active. |
| <code>weather_override?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;weather_type&gt; Active weather override, when present. |
| <code>temperature_override?</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | Temperature override UnitValue&lt;temperature&gt;, when present. |
| <code>wind_speed_override_mph?</code> | <code>integer</code> | Wind-speed override, when present. |
| <code>wind_direction_override_degrees?</code> | <code>integer</code> | Wind-direction override, when present. |
| <code>precise</code> | [<code>CcbWeatherPointSnapshot</code>](#ccbweatherpointsnapshot) | Precise current weather sample. |

#### `CcbWeatherForecastOptions` {#ccbweatherforecastoptions}

<!-- ccb-lua-class:CcbWeatherForecastOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15598)

Data structure for ccb weather forecast options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>start?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Forecast start; defaults to the current turn. |
| <code>position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position; defaults to the avatar position. |
| <code>step?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Forecast step, from 1 minute through 24 hours. |
| <code>limit?</code> | <code>integer</code> | Number of samples, bounded to 0..168. |
| <code>respect_override?</code> | <code>boolean</code> | Whether the weather override affects conditions. |

#### `CcbWeatherForecastPage` {#ccbweatherforecastpage}

<!-- ccb-lua-class:CcbWeatherForecastPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15605</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15605)

Data structure for ccb weather forecast page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherPointSnapshot[]</code> | Dense forecast samples. |
| <code>returned</code> | <code>integer</code> | Number of samples returned. |
| <code>limit</code> | <code>integer</code> | Effective sample limit. |
| <code>start</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Effective forecast start. |
| <code>step</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Effective forecast step. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Effective absolute map-square position. |
| <code>respected_override</code> | <code>boolean</code> | Whether an active weather override was applied. |

#### `CcbWeatherGeneratorSnapshot` {#ccbweathergeneratorsnapshot}

<!-- ccb-lua-class:CcbWeatherGeneratorSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15583</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15583)

Data structure for ccb weather generator snapshot.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>climate_station</code> | <code>string</code> | Station id, or an empty string when station-based climate is disabled. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;weather_generator&gt; |
| <code>loaded</code> | <code>boolean</code> | Whether the native generator was loaded. |
| <code>base_temperature_c</code> | <code>number</code> | Numeric value for base temperature c. |
| <code>base_humidity</code> | <code>number</code> | Numeric value for base humidity. |
| <code>base_pressure</code> | <code>number</code> | Numeric value for base pressure. |
| <code>base_wind_mph</code> | <code>number</code> | Numeric value for base wind mph. |
| <code>wind_distribution_peaks</code> | <code>integer</code> | Integer value for wind distribution peaks. |
| <code>wind_season_variation</code> | <code>integer</code> | Integer value for wind season variation. |
| <code>seasonal</code> | [<code>CcbWeatherSeasonalSnapshot</code>](#ccbweatherseasonalsnapshot) | Configuration field for seasonal. |
| <code>blacklist</code> | [<code>CcbWeatherStringPage</code>](#ccbweatherstringpage) | Configuration field for blacklist. |
| <code>whitelist</code> | [<code>CcbWeatherStringPage</code>](#ccbweatherstringpage) | Configuration field for whitelist. |
| <code>sorted_weather</code> | [<code>CcbWeatherTypeIdPage</code>](#ccbweathertypeidpage) | Configuration field for sorted weather. |

#### `CcbWeatherLightOverrideResult` {#ccbweatherlightoverrideresult}

<!-- ccb-lua-class:CcbWeatherLightOverrideResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15660</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15660)

Data structure for ccb weather light override result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>level</code> | <code>integer</code> | Applied custom-light level. |
| <code>duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Requested custom-light duration. |
| <code>expires_at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Custom-light expiration time. |
| <code>key</code> | <code>string</code> | Custom-light coordination key, or an empty string. |
| <code>accepted</code> | <code>boolean</code> | Whether the custom-light override was accepted. |
| <code>replaced</code> | <code>boolean</code> | Whether an existing keyed event was replaced; append_light_event always returns false. |

#### `CcbWeatherLimits` {#ccbweatherlimits}

<!-- ccb-lua-class:CcbWeatherLimits -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15614)

Data structure for ccb weather limits.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>catalog_limit</code> | <code>integer</code> | Maximum weather-type page size. |
| <code>maximum_catalog_offset</code> | <code>integer</code> | Maximum weather-type catalog offset. |
| <code>maximum_nested_values</code> | <code>integer</code> | Maximum nested values returned by the weather API. |
| <code>forecast_limit</code> | <code>integer</code> | Maximum forecast sample count. |
| <code>forecast_minimum_step</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Minimum forecast step. |
| <code>forecast_maximum_step</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Maximum forecast step. |
| <code>forecast_maximum_horizon</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Maximum forecast horizon. |
| <code>maximum_wind_speed_mph</code> | <code>integer</code> | Maximum wind-speed override. |
| <code>maximum_wind_direction_degrees</code> | <code>integer</code> | Maximum wind-direction override. |
| <code>maximum_temperature_kelvin</code> | <code>number</code> | Maximum temperature override in kelvins. |
| <code>maximum_custom_light_level</code> | <code>integer</code> | Maximum level accepted by override_light; append_light_event accepts the native signed integer range. |
| <code>maximum_custom_light_duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Maximum duration accepted by override_light; append_light_event accepts signed engine durations. |
| <code>maximum_custom_light_key_bytes</code> | <code>integer</code> | Maximum key length accepted by override_light; append_light_event preserves native keys without this limit. |
| <code>maximum_pending_custom_light_events</code> | <code>integer</code> | Maximum pending events accepted by override_light; append_light_event appends without this limit. |

#### `CcbWeatherListOptions` {#ccbweatherlistoptions}

<!-- ccb-lua-class:CcbWeatherListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15518</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15518)

Data structure for ccb weather list options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative offset, bounded to 0..1000000. |
| <code>limit?</code> | <code>integer</code> | Requested page size, bounded to 0..256. |
| <code>query?</code> | <code>string</code> | Case-insensitive id/name query, at most 128 bytes. |
| <code>dangerous?</code> | <code>boolean</code> | Filter by the dangerous flag. |
| <code>rains?</code> | <code>boolean</code> | Filter by the rains flag. |

#### `CcbWeatherListPage` {#ccbweatherlistpage}

<!-- ccb-lua-class:CcbWeatherListPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15525)

Data structure for ccb weather list page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherTypeSnapshot[]</code> | Bounded weather-type snapshots ordered by id. |
| <code>total</code> | <code>integer</code> | Total matching weather types. |
| <code>returned</code> | <code>integer</code> | Number of snapshots returned. |
| <code>offset</code> | <code>integer</code> | Effective page offset. |
| <code>limit</code> | <code>integer</code> | Effective page limit. |
| <code>truncated</code> | <code>boolean</code> | True when the page limit capped the result. |

#### `CcbWeatherPointSnapshot` {#ccbweatherpointsnapshot}

<!-- ccb-lua-class:CcbWeatherPointSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15533)

Data structure for ccb weather point snapshot.

**Fields (16):**

| Field | Type | Description |
| --- | --- | --- |
| <code>at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Sample time. |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;weather_type&gt; Weather condition at the sample. |
| <code>temperature</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | Temperature UnitValue&lt;temperature&gt; in kelvins. |
| <code>temperature_c</code> | <code>number</code> | Temperature in Celsius. |
| <code>humidity</code> | <code>number</code> | Numeric value for humidity. |
| <code>pressure</code> | <code>number</code> | Numeric value for pressure. |
| <code>wind_speed_mph</code> | <code>number</code> | Numeric value for wind speed mph. |
| <code>wind_direction_degrees</code> | <code>integer</code> | Integer value for wind direction degrees. |
| <code>wind_description</code> | <code>string</code> | String or ID for wind description. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square sample position. |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | Numeric value for precipitation mm per hour. |
| <code>sunlight</code> | <code>number</code> | Numeric value for sunlight. |
| <code>sun_irradiance</code> | <code>number</code> | Numeric value for sun irradiance. |
| <code>moonlight</code> | <code>number</code> | Numeric value for moonlight. |
| <code>is_day</code> | <code>boolean</code> | Boolean flag for is day. |
| <code>is_night</code> | <code>boolean</code> | Boolean flag for is night. |

#### `CcbWeatherSeasonModifiers` {#ccbweatherseasonmodifiers}

<!-- ccb-lua-class:CcbWeatherSeasonModifiers -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15573</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15573)

Data structure for ccb weather season modifiers.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>temperature_modifier</code> | <code>integer</code> | Integer value for temperature modifier. |
| <code>humidity_modifier</code> | <code>integer</code> | Integer value for humidity modifier. |

#### `CcbWeatherSeasonalSnapshot` {#ccbweatherseasonalsnapshot}

<!-- ccb-lua-class:CcbWeatherSeasonalSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15577</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15577)

Data structure for ccb weather seasonal snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>spring</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | Configuration field for spring. |
| <code>summer</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | Configuration field for summer. |
| <code>autumn</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | Configuration field for autumn. |
| <code>winter</code> | [<code>CcbWeatherSeasonModifiers</code>](#ccbweatherseasonmodifiers) | Configuration field for winter. |

#### `CcbWeatherSnapshot` {#ccbweathersnapshot}

<!-- ccb-lua-class:CcbWeatherSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20643</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20643)

Data structure for ccb weather snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>temperature_c</code> | <code>number</code> | Numeric value for temperature c. |
| <code>wind_speed</code> | <code>number</code> | Numeric value for wind speed. |
| <code>wind_direction</code> | <code>number</code> | Numeric value for wind direction. |

#### `CcbWeatherSourcePage` {#ccbweathersourcepage}

<!-- ccb-lua-class:CcbWeatherSourcePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15487)

Data structure for ccb weather source page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWeatherSourceSnapshot[]</code> | Bounded weather-type sources. |
| <code>total</code> | <code>integer</code> | Total sources. |
| <code>returned</code> | <code>integer</code> | Number of sources returned in the bounded page. |
| <code>truncated</code> | <code>boolean</code> | True when the native source list exceeded the nested bound. |

#### `CcbWeatherSourceSnapshot` {#ccbweathersourcesnapshot}

<!-- ccb-lua-class:CcbWeatherSourceSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15483)

Data structure for ccb weather source snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;weather_type&gt; Source weather type. |
| <code>mod</code> | <code>string</code> | Mod id that supplied the source. |

#### `CcbWeatherStringPage` {#ccbweatherstringpage}

<!-- ccb-lua-class:CcbWeatherStringPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15567</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15567)

Data structure for ccb weather string page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Bounded native strings. |
| <code>total</code> | <code>integer</code> | Total native strings. |
| <code>returned</code> | <code>integer</code> | Number of strings returned. |
| <code>truncated</code> | <code>boolean</code> | True when the native list exceeded the nested bound. |

#### `CcbWeatherTypeIdPage` {#ccbweathertypeidpage}

<!-- ccb-lua-class:CcbWeatherTypeIdPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15477)

Data structure for ccb weather type id page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | Bounded weather-type ids. |
| <code>total</code> | <code>integer</code> | Total nested weather-type ids. |
| <code>returned</code> | <code>integer</code> | Number of ids returned in the bounded page. |
| <code>truncated</code> | <code>boolean</code> | True when the native list exceeded the nested bound. |

#### `CcbWeatherTypeSnapshot` {#ccbweathertypesnapshot}

<!-- ccb-lua-class:CcbWeatherTypeSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15493)

Data structure for ccb weather type snapshot.

**Fields (23):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;weather_type&gt; |
| <code>name</code> | <code>string</code> | Detached translated weather name. |
| <code>loaded</code> | <code>boolean</code> | Whether the native definition was loaded. |
| <code>symbol</code> | <code>string</code> | Weather display symbol. |
| <code>sun_symbol</code> | <code>string</code> | Sun display symbol. |
| <code>ranged_penalty</code> | <code>integer</code> | Integer value for ranged penalty. |
| <code>sight_penalty</code> | <code>number</code> | Numeric value for sight penalty. |
| <code>light_modifier</code> | <code>integer</code> | Integer value for light modifier. |
| <code>light_multiplier</code> | <code>number</code> | Numeric value for light multiplier. |
| <code>sun_multiplier</code> | <code>number</code> | Numeric value for sun multiplier. |
| <code>sound_attenuation</code> | <code>integer</code> | Integer value for sound attenuation. |
| <code>dangerous</code> | <code>boolean</code> | Boolean flag for dangerous. |
| <code>precipitation</code> | <code>&#x27;none&#x27;&#124;&#x27;very_light&#x27;&#124;&#x27;light&#x27;&#124;&#x27;heavy&#x27;</code> | Configuration field for precipitation. |
| <code>precipitation_mm_per_hour</code> | <code>number</code> | Numeric value for precipitation mm per hour. |
| <code>rains</code> | <code>boolean</code> | Boolean flag for rains. |
| <code>temperature_modifier_c</code> | <code>number</code> | Numeric value for temperature modifier c. |
| <code>priority</code> | <code>integer</code> | Integer value for priority. |
| <code>tiles_animation</code> | <code>string</code> | String or ID for tiles animation. |
| <code>sound_category</code> | <code>&#x27;silent&#x27;&#124;&#x27;drizzle&#x27;&#124;&#x27;rainy&#x27;&#124;&#x27;rainstorm&#x27;&#124;&#x27;thunder&#x27;&#124;&#x27;flurries&#x27;&#124;&#x27;snowstorm&#x27;&#124;&#x27;snow&#x27;&#124;&#x27;portal_storm&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;sunny&#x27;&#124;&#x27;cloudy&#x27;</code> | Configuration field for sound category. |
| <code>duration_min</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Configuration field for duration min. |
| <code>duration_max</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Configuration field for duration max. |
| <code>required_weathers</code> | [<code>CcbWeatherTypeIdPage</code>](#ccbweathertypeidpage) | Configuration field for required weathers. |
| <code>sources</code> | [<code>CcbWeatherSourcePage</code>](#ccbweathersourcepage) | Configuration field for sources. |

#### `CcbWeatherWindOptions` {#ccbweatherwindoptions}

<!-- ccb-lua-class:CcbWeatherWindOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15654</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15654)

Data structure for ccb weather wind options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speed_mph?</code> | <code>integer</code> | Wind-speed override in mph. |
| <code>direction_degrees?</code> | <code>integer</code> | Wind-direction override in degrees. |
| <code>clear_speed?</code> | <code>boolean</code> | Clear the wind-speed override. |
| <code>clear_direction?</code> | <code>boolean</code> | Clear the wind-direction override. |

#### `CcbWorldFindLocationOptions` {#ccbworldfindlocationoptions}

<!-- ccb-lua-class:CcbWorldFindLocationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L766)

Data structure for ccb world find location options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Nonnegative random-placement radius; native maximum is 1000. |
| <code>max_radius?</code> | <code>integer</code> | Nonnegative random-placement radius; native maximum is 1000. |
| <code>target_min_radius?</code> | <code>integer</code> | Nonnegative minimum selector distance; native maximum is 1000. |
| <code>target_max_radius?</code> | <code>integer</code> | Nonnegative maximum selector distance; native maximum is 1000. |
| <code>distance_origin?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position used for the selector's minimum-distance exclusion; defaults to origin. Does not move the search area or random-placement anchor. |
| <code>outdoor_only?</code> | <code>boolean</code> | Require an outdoor random-placement result. |
| <code>passable_only?</code> | <code>boolean</code> | Require a passable random-placement result. |
| <code>allow_unloaded_candidates?</code> | <code>boolean</code> | Allow random positions beyond the selected map's bounds. Defaults to false. |

#### `CcbWorldFindLocationResult` {#ccbworldfindlocationresult}

<!-- ccb-lua-class:CcbWorldFindLocationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:776</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L776)

Data structure for ccb world find location result.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | Whether a location was found. |
| <code>selector</code> | <code>string</code> | Effective selector kind. |
| <code>distant_map</code> | <code>boolean</code> | Whether the lookup loaded a detached map. |
| <code>origin</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Requested absolute map-square origin. |
| <code>reason?</code> | <code>string</code> | Failure reason when found is false. |
| <code>anchor?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Selected selector anchor before random placement. |
| <code>position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Final absolute map-square position; present when found is true. |
| <code>distance_from_origin?</code> | <code>integer</code> | Chebyshev distance from the requested origin. |

#### `CcbWorldLocationCopyResult` {#ccbworldlocationcopyresult}

<!-- ccb-lua-class:CcbWorldLocationCopyResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:614</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L614)

Data structure for ccb world location copy result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain snapshot source. |
| <code>destination</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain copy destination. |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Scheduled event time. |
| <code>key?</code> | <code>string</code> | Constant event key; omitted when a provider is supplied. |
| <code>keys</code> | <code>string[]</code> | Four event keys in submap x-then-y order. |
| <code>events</code> | <code>integer</code> | Number of scheduled submap events; currently four. |

#### `CcbWorldLocationRevertResult` {#ccbworldlocationrevertresult}

<!-- ccb-lua-class:CcbWorldLocationRevertResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:607</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L607)

Data structure for ccb world location revert result.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute overmap-terrain position whose four submaps were snapshotted. |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Scheduled event time. |
| <code>key?</code> | <code>string</code> | Constant event key; omitted when a provider is supplied. |
| <code>keys</code> | <code>string[]</code> | Four event keys in submap x-then-y order. |
| <code>events</code> | <code>integer</code> | Number of scheduled submap events; currently four. |

#### `CcbWorldLocationSelector` {#ccbworldlocationselector}

<!-- ccb-lua-class:CcbWorldLocationSelector -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:762</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L762)

Data structure for ccb world location selector.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | Native selector kind: terrain, furniture, field, trap, monster, species, npc, or zone. |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Optional id whose kind must match `kind`. |

#### `CcbWorldNearbyOptions` {#ccbworldnearbyoptions}

<!-- ccb-lua-class:CcbWorldNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L631)

Data structure for ccb world nearby options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Minimum map-square distance. |
| <code>max_radius?</code> | <code>integer</code> | Maximum map-square distance. |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page size. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional item filter predicates. |

#### `CcbWorldNearbyPoint` {#ccbworldnearbypoint}

<!-- ccb-lua-class:CcbWorldNearbyPoint -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:592</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L592)

Data structure for ccb world nearby point.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position. |
| <code>distance</code> | <code>integer</code> | Chebyshev distance from the requested origin. |

#### `CcbWorldNearbyPointsPage` {#ccbworldnearbypointspage}

<!-- ccb-lua-class:CcbWorldNearbyPointsPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:596</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L596)

Data structure for ccb world nearby points page.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbWorldNearbyPoint[]</code> | Dense one-based page of points. |
| <code>origin</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square origin. |
| <code>min_radius</code> | <code>integer</code> | Effective minimum radius. |
| <code>max_radius</code> | <code>integer</code> | Effective maximum radius. |
| <code>offset</code> | <code>integer</code> | Effective page offset. |
| <code>limit</code> | <code>integer</code> | Effective page size. |
| <code>total</code> | <code>integer</code> | Total matching points before paging. |
| <code>returned</code> | <code>integer</code> | Number of points in this page. |
| <code>has_more</code> | <code>boolean</code> | Whether another page is available. |

#### `CcbWorldPlaceNameOverrideResult` {#ccbworldplacenameoverrideresult}

<!-- ccb-lua-class:CcbWorldPlaceNameOverrideResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:834</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L834)

Data structure for ccb world place name override result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Queued display name, preserving all source bytes. |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Native due time for the queued override. |
| <code>key</code> | <code>string</code> | Native event key. |

#### `CcbWorldPointsNearbyOptions` {#ccbworldpointsnearbyoptions}

<!-- ccb-lua-class:CcbWorldPointsNearbyOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:586</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L586)

Data structure for ccb world points nearby options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | Nonnegative map-square radius; native maximum is 1000. |
| <code>max_radius?</code> | <code>integer</code> | Nonnegative map-square radius; native maximum is 1000. |
| <code>offset?</code> | <code>integer</code> | Nonnegative page offset; native maximum is 1,000,000. |
| <code>limit?</code> | <code>integer</code> | Nonnegative page size; native maximum is 1024. |

#### `CcbWorldRegionOptions` {#ccbworldregionoptions}

<!-- ccb-lua-class:CcbWorldRegionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:622</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L622)

Data structure for ccb world region options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Horizontal map-square radius. |
| <code>radius_z?</code> | <code>integer</code> | Vertical z-level radius. |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded tile page size. |
| <code>item_limit?</code> | <code>integer</code> | Per-tile item cap. |
| <code>field_limit?</code> | <code>integer</code> | Per-tile field cap. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional region filter predicates. |

#### `CcbWorldRescheduleEventsResult` {#ccbworldrescheduleeventsresult}

<!-- ccb-lua-class:CcbWorldRescheduleEventsResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:847</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L847)

Data structure for ccb world reschedule events result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>string</code> | Native event key that was matched. |
| <code>matched</code> | <code>integer</code> | Number of queued timed events with this exact key. |
| <code>when</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Due time assigned to matching events, also returned when none matched. |

#### `CcbWorldSpawnItemResult` {#ccbworldspawnitemresult}

<!-- ccb-lua-class:CcbWorldSpawnItemResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:739</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L739)

Data structure for ccb world spawn item result.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; requested for spawning. |
| <code>requested</code> | <code>integer</code> | Requested charge count or instance count. |
| <code>added</code> | <code>integer</code> | Charges or item instances added to the map. |
| <code>rejected</code> | <code>integer</code> | Requested quantity not added. |
| <code>count_by_charges</code> | <code>boolean</code> | Whether the item is counted by charges. |
| <code>instances</code> | <code>integer</code> | Number of item handles returned. |
| <code>items</code> | <code>CcbWorldSpawnedItem[]</code> | Dense one-based handles for added map items. |

#### `CcbWorldSpawnedItem` {#ccbworldspawneditem}

<!-- ccb-lua-class:CcbWorldSpawnedItem -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:732</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L732)

Data structure for ccb world spawned item.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-bound handle for the spawned map item. |
| <code>uid</code> | <code>integer</code> | Native item instance uid. |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;item&gt; for the spawned item. |
| <code>name</code> | <code>string</code> | Localized native item name. |
| <code>charges</code> | <code>integer</code> | Native charge count reported for the spawned instance. |

#### `CcbWorldTransformRadiusOptions` {#ccbworldtransformradiusoptions}

<!-- ccb-lua-class:CcbWorldTransformRadiusOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:792</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L792)

Data structure for ccb world transform radius options.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>delay?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | Non-negative delay up to 10000 days; zero applies immediately. |
| <code>key?</code> | <code>string</code> | Optional timed-event key, at most 256 UTF-8 bytes. |

#### `CcbWorldTransformRadiusResult` {#ccbworldtransformradiusresult}

<!-- ccb-lua-class:CcbWorldTransformRadiusResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L796)

Data structure for ccb world transform radius result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Explicit absolute map-square center supplied to the operation. |
| <code>radius</code> | <code>integer</code> | Integer trig-distance radius from 0 through 60. |
| <code>transform</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;terrain_furniture_transform&gt; used by the native transform. |
| <code>scheduled</code> | <code>boolean</code> | Whether the operation was queued as a timed event. |
| <code>when?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | Scheduled time when `scheduled` is true. |
| <code>key?</code> | <code>string</code> | Timed-event key when `scheduled` is true. |

#### `CcbWorldVehicleQueryOptions` {#ccbworldvehiclequeryoptions}

<!-- ccb-lua-class:CcbWorldVehicleQueryOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:638</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L638)

Data structure for ccb world vehicle query options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Non-negative page offset. |
| <code>limit?</code> | <code>integer</code> | Bounded page size. |
| <code>uses_energy?</code> | <code>boolean</code> | Filter to vehicles using energy. |
| <code>filters?</code> | <code>table&lt;string, any&gt;</code> | Optional vehicle filter predicates. |

#### `CcbZoneCreateOptions` {#ccbzonecreateoptions}

<!-- ccb-lua-class:CcbZoneCreateOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15812)

Data structure for ccb zone create options.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | Bounded zone name. |
| <code>type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;zone&gt; Zone type identity. |
| <code>faction?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; Faction owning the zone; defaults to the native default faction. |
| <code>start</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Zone start position; personal zones require relative coordinates, other kinds require absolute coordinates. |
| <code>end</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Zone end position; personal zones require relative coordinates, other kinds require absolute coordinates. |
| <code>invert?</code> | <code>boolean</code> | Whether the zone's inclusion rule is inverted. |
| <code>enabled?</code> | <code>boolean</code> | Whether the zone is enabled. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;</code> | Zone storage and position kind; required. |

#### `CcbZoneListOptions` {#ccbzonelistoptions}

<!-- ccb-lua-class:CcbZoneListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15761</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15761)

Data structure for ccb zone list options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |
| <code>faction?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; |
| <code>type?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;zone&gt; |
| <code>kind?</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Filter by zone storage and position kind. |

#### `CcbZoneListPage` {#ccbzonelistpage}

<!-- ccb-lua-class:CcbZoneListPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15802)

Data structure for ccb zone list page.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneSnapshot[]</code> | Array list for items. |
| <code>faction</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; |
| <code>position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for position. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbZoneMutationResult` {#ccbzonemutationresult}

<!-- ccb-lua-class:CcbZoneMutationResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15822)

Data structure for ccb zone mutation result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | Whether the requested mutation changed the zone. |
| <code>zone</code> | [<code>CcbZoneSnapshot</code>](#ccbzonesnapshot) | Resulting detached zone snapshot. |

#### `CcbZoneOptionDescription` {#ccbzoneoptiondescription}

<!-- ccb-lua-class:CcbZoneOptionDescription -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15769)

Data structure for ccb zone option description.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>label</code> | <code>string</code> | Human-readable option label. |
| <code>value</code> | <code>string</code> | Current option value. |

#### `CcbZoneOptionPage` {#ccbzoneoptionpage}

<!-- ccb-lua-class:CcbZoneOptionPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15773</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15773)

Data structure for ccb zone option page.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneOptionDescription[]</code> | Bounded option descriptions. |
| <code>total</code> | <code>integer</code> | Total native option descriptions. |
| <code>returned</code> | <code>integer</code> | Number of option descriptions returned. |
| <code>truncated</code> | <code>boolean</code> | True when the nested option bound capped the page. |

#### `CcbZoneRemoveResult` {#ccbzoneremoveresult}

<!-- ccb-lua-class:CcbZoneRemoveResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15826</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15826)

Data structure for ccb zone remove result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>removed</code> | <code>boolean</code> | Whether the zone was removed. |
| <code>zone</code> | [<code>CcbZoneSnapshot</code>](#ccbzonesnapshot) | Detached snapshot of the removed zone. |

#### `CcbZoneSnapshot` {#ccbzonesnapshot}

<!-- ccb-lua-class:CcbZoneSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15782</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15782)

Personal-zone position round-trips through `set_position` use the optional relative coordinates; absolute `start`/`end` are the current view. Vehicle-bound zone views are read-only and describe the loaded map only.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>token</code> | [<code>ZoneToken</code>](content.md#zonetoken) | Configuration field for token. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;zone&gt; |
| <code>type_name</code> | <code>string</code> | Player-facing zone type name. |
| <code>faction</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;faction&gt; |
| <code>start</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for start. |
| <code>end</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for end. |
| <code>relative_start?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Relative map-square start for personal zones. |
| <code>relative_end?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Relative map-square end for personal zones. |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square center. |
| <code>invert</code> | <code>boolean</code> | Whether the zone's inclusion rule is inverted. |
| <code>temporarily_disabled</code> | <code>boolean</code> | Whether the zone is temporarily disabled. |
| <code>displayed</code> | <code>boolean</code> | Whether the zone is currently displayed. |
| <code>vehicle</code> | <code>boolean</code> | Whether the zone is vehicle-bound; vehicle zones are read-only views limited to the loaded map. |
| <code>kind</code> | <code>&#x27;global&#x27;&#124;&#x27;personal&#x27;&#124;&#x27;vehicle&#x27;</code> | Zone storage and position kind. |
| <code>enabled</code> | <code>boolean</code> | Boolean flag for enabled. |
| <code>has_options</code> | <code>boolean</code> | Whether the zone has configurable options. |
| <code>options</code> | [<code>CcbZoneOptionPage</code>](#ccbzoneoptionpage) | Basic bounded option-description page. |

#### `CcbZoneTypeListOptions` {#ccbzonetypelistoptions}

<!-- ccb-lua-class:CcbZoneTypeListOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15748)

Data structure for ccb zone type list options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |

#### `CcbZoneTypePage` {#ccbzonetypepage}

<!-- ccb-lua-class:CcbZoneTypePage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15753)

Data structure for ccb zone type page.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbZoneTypeSnapshot[]</code> | Array list for items. |
| <code>offset</code> | <code>integer</code> | Integer value for offset. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>has_more</code> | <code>boolean</code> | Boolean flag for has more. |

#### `CcbZoneTypeSnapshot` {#ccbzonetypesnapshot}

<!-- ccb-lua-class:CcbZoneTypeSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:15744</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15744)

Data structure for ccb zone type snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;zone&gt; |
| <code>name</code> | <code>string</code> | String or ID for name. |
