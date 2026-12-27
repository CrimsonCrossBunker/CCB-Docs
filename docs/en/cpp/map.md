---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.map
title: Map subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/map/map.h
- src/domains/map/map.cpp
- src/domains/map/map_iterator.h
- src/domains/map/finite_water.h
- tests/map_test.cpp
- tests/finite_water_test.cpp
- src/domains/map/map_scale_constants.h
source_symbols:
- class map
- water_source_kind
source_queries: []
source_fingerprint: 39a20699e83c7ecffadf9c4085f46e068b6c78d61eed3d30f4250d66acab2cb7
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 527110cf881ca1c60a05c84ac4f7062ac6a4ad2240a9f24df56803f0cd9bedcf
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-map
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map.h
- path: src/domains/map/map.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map.cpp
- path: src/domains/map/map_iterator.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map_iterator.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/finite_water.h
- path: tests/map_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/map_test.cpp
- path: tests/finite_water_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/finite_water_test.cpp
- path: src/domains/map/map_scale_constants.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/map/map_scale_constants.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.map%29%3A+&body=Document+ID%3A+cpp.map%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map Subsystem

## What it does (in 3 sentences)

`map` is the local 3D simulation window centered around active gameplay: using the default constants (`MAPSIZE = 11`, `SEEX = SEEY = 12`), it keeps **`11 × 11` submaps** loaded at once (`12 × 12` tiles each, giving roughly a 60-tile radius). It coordinates terrain, furniture, fields, traps, ground items, vehicle occupancy, vision/lighting, and `finite_water` fluid behavior. For a gameplay and Lua overview, see the [Map Subsystem Guide](../subsystems/map.md); this page covers the C++ classes, coordinates, and tests.

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Window class, scale constants, and iterators | `src/domains/map/map.{h,cpp}`, `src/domains/map/map_scale_constants.h`, `map_iterator.h` |
| Split operations (items, fields/scent, vision, vehicles) | `src/domains/map/map_items_*.{h,cpp}`, `map_fields_scent_ops.h`, `map_vision_ops.h`, `map_destruction_ops.h`, `map_vehicle_ops.h` |
| Finite water bodies and transfer conservation | `src/domains/map/finite_water.{h,cpp}` |
| Submap ownership and persistence | `src/domains/map/submap.h`, `src/domains/map/mapbuffer.h`, `src/domains/savegame/savegame_submap.cpp` |

## Core rules and pitfalls

- **Match coordinate spaces**: strong types separate absolute world coordinates (`tripoint_abs_ms`) from window-local coordinates (`tripoint_bub_ms`).
- **Always mutate through `map` methods**: direct edits skip cache invalidation for transparency, outdoors checks, pathfinding, and vehicle occupancy.
- **No implicit `get_map()` in simulation code**: `mapbuffer` owns loaded `submap` data; `map` (and co-op `SimulationRegion` / `resident_region`) are views that take explicit `map&` / `WorldRuntime&`.
- **Keep finite water conserved**: `water_source_kind` distinguishes `none`, `fresh_infinite`, `salt_infinite`, `fresh_finite`, `salt_finite`, and `conflict`. Querying a finite liquid returns a temporary item without draining the map until withdrawal succeeds.
- **One owning `submap` per item or vehicle**: shifting the window preserves overlapping submaps and saves dirty ones back to `mapbuffer`.

## Full engineering details (persistence / performance / verification)

- **Persistence**: persistent tile state saves through `submap` and `src/domains/savegame/savegame_submap.cpp`; local coordinates, lightmaps, and pathing caches are never saved.
- **Boundaries**: keep tile rules in static data or Lua `ccb.services.map`; never include L3 rendering headers (such as `cata_tiles.h`) inside `src/domains/map/`.
- **Performance**: lightmaps, vision, and `finite_water` dominate cost; keep dirty flags local rather than rebuilding the whole window on single-tile edits.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_world_act|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[map],[finite_water]" --rng-seed 20261207
```
