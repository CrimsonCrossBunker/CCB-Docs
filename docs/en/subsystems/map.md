---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.map
title: Map and Mapgen Manual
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
source_fingerprint: 9523486e2141f9bc62060cfd90acbea1ad9be3d3a20a7545ab5a06ebcad4c548
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c12b937cf2966b54eb2f5880dfc3a829e0a8a119c7c1a6aa6afb535b4706aa32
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map.h
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/overmap.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.map%29%3A+&body=Document+ID%3A+subsystems.map%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map and Mapgen Manual

This manual covers **Cataclysm: Cleanwater Bomb (CCB)**'s 3D coordinate grid, sliding-window local map caches (`map` / `current_map` / `SimulationRegion`), terrain/furniture rules, and **Lua Platform v1 (`ccb.content.define_mapgen` / `ccb.services.map`)** map authoring and runtime access.

---

## 1. 3D Grid and Two-Level Map Caches (L1 `src/domains/map/` & `src/domains/worldgen/`)

L1 simulation code never calls the retired global `get_map()` accessor:

1. **Explicit 3D coordinates**: Horizontal $(x, y)$ plus vertical $z$-level (`0` surface, negative underground, positive roofs) tracked via distinct types (`tripoint_abs_ms`, `tripoint_bub_ms`) and explicit coordinate spaces in script APIs.
2. **Submaps (`12 x 12 x 1` tiles)**: Atomic storage and serialization units.
3. **Sliding local bubble `map` (`11 x 11` submaps)**: Owned explicitly by `WorldRuntime` (`primary_map` / `active_map`) or per-player multiplayer `resident_region` (`SimulationRegion`).
4. **Overmap (`180 x 180` OMTs)**: Each overmap terrain tile maps to `2 x 2` submaps (`24 x 24` local tiles), forming the standard mapgen footprint.

---

## 2. Terrain and Furniture Rules

* **Terrain**: Structural ground and wall definitions (`t_concrete_floor`, `t_reinforced_wall`, `t_window`) governing passability, water containment, and line-of-sight blocking.
* **Furniture**: Placed atop terrain (`f_bed`, `f_rack_metal`, `f_generator`) for storage, crafting fixtures, and destructible props.

---

## 3. Lua Platform v1 Mapgen & Runtime Tile Edits

Register static `24 x 24` overmap blueprints during ordered data loading with `ccb.content.define_mapgen`:

```lua
local ccb = require("ccb")

ccb.content.define_mapgen({
    kind = "overmap",
    id = "ccb_outpost_bunker",
    weight = 100,
    layout = {
        rows = {
            "########################",
            "#........|.............#",
            "#..B.....|.............#",
            "#--------+-------------#",
            "#......................#",
            "#..r........GG.........#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "#......................#",
            "########################",
        },
        terrain = {
            ["#"] = "t_reinforced_wall",
            ["."] = "t_concrete_floor",
            ["+"] = "t_door_c",
            ["-"] = "t_wall_glass",
            ["|"] = "t_wall_glass",
            ["B"] = "t_concrete_floor",
            ["r"] = "t_concrete_floor",
            ["G"] = "t_concrete_floor",
        },
        furniture = {
            ["B"] = "f_bed",
            ["r"] = "f_rack_metal",
            ["G"] = "f_generator",
        },
    },
})
```

At runtime, query and perform revision-checked edits through `ccb.services.map`:

```lua
local ccb = require("ccb")

local function inspect_or_edit_tile(pos)
    local tile_res = ccb.services.map.tile(pos)
    if not tile_res.ok then
        return nil
    end
    local snap = ccb.services.map.snapshot(tile_res.value)
    return snap
end
```

See [C++ Map Subsystem](../cpp/map.md), [C++ Overmap Subsystem](../cpp/overmap.md), [C++ Mapgen Subsystem](../cpp/mapgen.md), and [Monsters & Mapgen Cookbook](../api/lua/v1/cookbook/monsters-and-mapgen.md).

---

## 4. Crop Climate Moisture, Soil Sources & Weather Exposure

* **`crop_climate` & `soil_source`**: Seeds with `crop_climate` scale water demand via the planter's multiplier, receive rain directly into soil reserves, integrate moisture and growth on clock-aligned hourly steps (retaining partial progress on reads and settling before mutations), and resolve soil hydraulics from `terrain`, `substrate`, or `inherit` via `soil_source`.
* **Outdoor monster exposure**: Weather visibility (`sight_penalty`) and `sound_attn` follow outdoor transparency; rain and strong outdoor wind weaken monster hearing and raise scent thresholds while freezing/torpor rules stay governed per creature class (see [C++ Monsters Subsystem](../cpp/monsters.md)).
