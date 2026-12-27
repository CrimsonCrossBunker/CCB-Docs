---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.map
title: Map & Generation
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
- src/domains/map/map.h
- src/domains/worldgen/mapgen.h
- src/domains/worldgen/overmap.h
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- class map
- CcbPlatformContent.define_mapgen
- CcbMapApi.tile
source_queries: []
source_fingerprint: 7a7b0ee223364ef5e0a897fc99cfe397fbb3d7c781414460558f7e0bd47cc17f
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 456a9644cc3777c0fcf3899af5593237354a73bed3f32002f898529495ce2ead
prerequisites:
- architecture.overview
depends_on:
- cpp.map
- cpp.mapgen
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map.h
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/overmap.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.map%29%3A+&body=Document+ID%3A+subsystems.map%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map and Mapgen Manual

Picture a tabletop game: the whole world atlas is the **`overmap`**, each `24 x 24` room blueprint sits on `4` **`12 x 12` storage tiles (`submap`)**, and the engine only keeps an **`11 x 11` submap spotlight (`map`)** active around you.

Keeping only the spotlight live lets CCB simulate a huge world without loading every distant city into memory.

## 1. Coordinate Layers and C++ Locations

L1 simulation code never touches the retired global `get_map()`; it passes explicit maps and typed coordinates (`tripoint_abs_ms` for absolute squares, `tripoint_bub_ms` for local bubble squares; `z = 0` is ground level, negative is underground, positive is upper floors).

| Layer | Everyday analogy | Size | C++ location |
| --- | --- | --- | --- |
| `submap` | Saved floor tile | `12 x 12 x 1` squares | `src/domains/map/map.h` |
| `map` / `SimulationRegion` | Moving spotlight around active actors | `11 x 11` submaps | `src/domains/map/` (owned by `WorldRuntime`) |
| `overmap` | World atlas sheet | `180 x 180` tiles (`24 x 24` squares each) | `src/domains/worldgen/overmap.h` |
| Mapgen | Blueprint builder from ASCII layouts | `overmap` / `nested` / `update` | `src/domains/worldgen/mapgen.h` |

## 2. Terrain vs Furniture

- **Terrain**: Structural ground or walls (`t_concrete`, `t_concrete_wall`, `t_door_c`) that govern walking, water sealing, and sightlines.
- **Furniture**: Interactive or destructible props placed on top of terrain (`f_bed`, `f_rack`).

## 3. Lua Example: Register a `6 x 6` Nested Cabin in Two Steps

During `*.data.lua` loading, it is clearest to **sketch the layout first, then register it with `define_mapgen`.**

```lua
local cabin_layout = {
    -- Nested chunk dimensions in map squares (6 x 6 tiles)
    size = { width = 6, height = 6 },
    -- Six north-to-south ASCII rows, each exactly 6 glyphs wide
    rows = {
        "######", "#..B.#", "#....#",
        "#..r.#", "#....#", "##+###",
    },
    -- Map every glyph to base terrain, including floor tiles under furniture ("B" and "r")
    terrain = { ["#"] = "t_concrete_wall", ["."] = "t_concrete",
        ["+"] = "t_door_c", ["B"] = "t_concrete", ["r"] = "t_concrete" },
    furniture = { ["B"] = "f_bed", ["r"] = "f_rack" },
}
```

- `size`: Dimensions (in tiles) for a `nested` layout.
- `rows`: North-to-south ASCII rows; row length must equal `width` and row count must equal `height`.
- `terrain` / `furniture`: Maps each glyph to terrain and optional furniture (remember to assign floor terrain under every furniture glyph).

```lua
local ccb = require("ccb")
-- Register a nested mapgen chunk during data load; selection weight is 100 (defaults to 1000)
ccb.content.define_mapgen({
    kind = "nested",
    id = "ccb_mini_shelter",
    weight = 100,
    layout = cabin_layout,
})
```

- `kind` (required): `"overmap"` (full `24 x 24` tile), `"nested"` (insertable piece), or `"update"` (patch).
- `id` (required): Blueprint ID; `weight` (optional, defaults to `1000`): selection weight among matching variants.

## 4. Lua Example: Read a Live Tile Safely

```lua
local ccb = require("ccb")
local function inspect_tile(pos)
    -- Resolve an absolute map-square TripointCoord into a loaded MapTileToken
    local tile_res = ccb.services.map.tile(pos)
    -- Check tile_res.ok first; unloaded tiles or non-absolute coords fail cleanly
    if not tile_res.ok then return nil end
    -- Read a detached tile snapshot (includes terrain, furniture, and CAS revision)
    local snap_res = ccb.services.map.snapshot(tile_res.value)
    if not snap_res.ok then return nil end
    return snap_res.value
end
```

- `pos` (`TripointCoord`, required): Must be an **explicit absolute map-square coordinate**; local coordinates and raw tables are rejected.
- `snapshot` returns a result table whose `value` includes terrain, furniture, trap, item count, and `revision` (used for compare-and-swap edits).

## 5. Crop Climate Moisture and Weather Exposure

- **`crop_climate` & `soil_source`**: Seeds with `crop_climate` scale water demand by planter multipliers, absorb rain directly, and step on clock-aligned hourly ticks. `soil_source` selects `"terrain"`, `"substrate"`, or `"inherit"`.
- **Outdoor weather exposure**: Rain and high winds dampen monster hearing and raise scent thresholds; freezing/torpor rules stay in [C++ Monsters Subsystem](../cpp/monsters.md).

Further reading: [C++ Map Subsystem](../cpp/map.md), [C++ Overmap Subsystem](../cpp/overmap.md), [C++ Mapgen Subsystem](../cpp/mapgen.md), and [Monsters & Mapgen Cookbook](../api/lua/v1/cookbook/monsters-and-mapgen.md).
