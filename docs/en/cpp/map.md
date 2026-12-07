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
source_symbols:
- class map
- water_source_kind
source_queries: []
source_fingerprint: 03bf8a6ded1e5d855929034a340a3f399754b4444c425090139d0b7f2103f68f
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: eacaafb718c77c5f8febae62176b7436095abc5cfd678d6db4f227a546670b9a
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/map/map.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map.h
- path: src/domains/map/map.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map.cpp
- path: src/domains/map/map_iterator.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/map_iterator.h
- path: src/domains/map/finite_water.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/map/finite_water.h
- path: tests/map_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/map_test.cpp
- path: tests/finite_water_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/finite_water_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.map%29%3A+&body=Document+ID%3A+cpp.map%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map subsystem

## Responsibilities

`map` (`src/domains/map/map.h`) coordinates the loaded `11 x 11` `submap` simulation bubble—managing terrain, furniture, fields, traps, ground items, vehicle occupancy indices, pathfinding, lighting/sightlines, cache invalidation, and load/save boundaries, alongside CCB's **finite water hydrodynamics (`finite_water`)**.

## Entry points

- Core class & iterators: `src/domains/map/map.h`, `src/domains/map/map.cpp`, `src/domains/map/current_map.h`, `src/domains/map/current_map.cpp`, `src/domains/map/map_iterator.h`
- Focused map ops: `src/domains/map/map_items_*.{h,cpp}`, `map_fields_scent_ops.h`, `map_vision_ops.h`, `map_destruction_ops.h`, `map_vehicle_ops.h`
- Finite water & submaps: `src/domains/map/finite_water.{h,cpp}`, `src/domains/map/submap.h`, `src/domains/map/mapbuffer.h`, `src/domains/savegame/savegame_submap.cpp`

## Data ownership

Loaded `submap`s (managed by `mapbuffer`) own tile contents and `vehicle` instances; `map` and multiplayer `SimulationRegion` / `resident_region` hold sliding bubble views and derived caches. Retired global `get_map()` is forbidden in L1.

## Dependencies

Depends on `submap`, typed coordinates (`tripoint_abs_ms`, `tripoint_bub_ms`), terrain/furniture registries, `field`, `trap`, `item`, `vehicle`, `creature_tracker`, `overmap`, lighting, and `WorldRuntime&`—with zero L3 renderer headers (`cata_tiles.h`, etc.).

## Lifecycle

Loads `submap`s around an explicit coordinate or active `SimulationRegion`, lazily computes transparency/reachability caches, dirties caches on mutation, shifts windows incrementally, and flushes dirty `submap`s on unload/save.

## Invariants

- Coordinate types match API space (absolute vs bubble-relative).
- Every ground item and vehicle belongs to exactly one `submap`.
- Tile and vehicle mutations go through `map` mutators so transparency, floor, pathfinding, and vehicle caches invalidate cleanly.
- `finite_water` preserves volume conservation and `water_source_kind` rules.

## Extension points

Express tile edits via static terrain/furniture definitions or `ccb.services.map`; keep native C++ logic in focused `src/domains/map/` helpers taking explicit `map&` / `WorldRuntime&`.

## Serialization

`map::load` / `save` delegate persistence to `submap` and `src/domains/savegame/savegame_submap.cpp`. Bubble-relative coordinates and derived caches are rebuilt on load.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_world_act|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[map],[finite_water]" --rng-seed 20261207
```

## Performance

`lightmap`, line-of-sight, and `finite_water` updates dominate map frame time; prefer narrow dirty regions over full-bubble rebuilds.

## CCB differences

CCB removed global `get_map()` from L1, introduced `SimulationRegion` for isolated co-op windows, integrated `finite_water`, and quarantined renderer-side caches in L3 `src/legacy_frontends/sdl/`.
