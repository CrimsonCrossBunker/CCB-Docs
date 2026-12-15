---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.overmap
title: Overmap subsystem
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
- src/domains/worldgen/overmap.h
- src/domains/worldgen/overmap.cpp
- src/domains/systems/overmapbuffer.cpp
- tests/overmap_test.cpp
source_symbols:
- class overmap
source_queries: []
source_fingerprint: c6fa80968587514a3c97eb6d7d8d4ca80a9dfe31d918623c843030fb3d3ca87a
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7685214c499901c1cd4474d08ee32d15b567817f121468f004aff259f2d18d7b
prerequisites:
- architecture.overview
depends_on:
- cpp.map
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-overmap
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/overmap/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/overmap/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/overmap.h
- path: src/domains/worldgen/overmap.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/overmap.cpp
- path: src/domains/systems/overmapbuffer.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/overmapbuffer.cpp
- path: tests/overmap_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/overmap_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.overmap%29%3A+&body=Document+ID%3A+cpp.overmap%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Overmap subsystem

## Responsibilities

`overmap` (`src/domains/worldgen/overmap.h`) stores a macro-scale world sector (`180 x 180` OMTs): overmap terrain (`oter`), cities, road/river connections, specials, deferred monster groups (`mongroup`), NPC/camp references, notes, and regional generation state. Multi-sector access routes through `overmapbuffer` (`src/domains/systems/overmapbuffer.cpp`) bound to `WorldRuntime` rather than a process-global singleton.

## Entry points

- Core class & generators: `src/domains/worldgen/overmap.h`, `src/domains/worldgen/overmap.cpp`, `src/domains/worldgen/overmap_*.cpp`
- Sector buffer: `src/domains/systems/overmapbuffer.h`, `src/domains/systems/overmapbuffer.cpp`
- Persistence: `src/domains/savegame/savegame.cpp`

## Data ownership

`overmap` owns macro terrain layers, special placements, and deferred population groups; `overmapbuffer` (attached via `WorldRuntimeServices::overmaps`) caches loaded sectors. Active bubble monsters live in `creature_tracker` and must never duplicate deferred `overmap` entries.

## Dependencies

Depends on absolute overmap coordinates (`tripoint_abs_omt`), `oter`/`overmap_special` registries, `regional_settings`, `mapgen`, city layout, weather, camps, and savegame storage—zero L3 UI dependencies.

## Lifecycle

Generated or loaded on demand, linked across adjacent sectors for roads/waterways, queried during travel/exploration, and serialized/evicted per buffer lifetime.

## Invariants

- Absolute OMT coordinates resolve deterministically to sector and local cell indices with continuous border connections.
- Unique specials respect global placement tracking.
- Loading/unloading entities between overmap groups and local bubbles never duplicates or drops actors.

## Extension points

Use **Lua Platform v1** (`ccb.content.define_fixed_overmap_special`, `define_mutable_overmap_special`, `ccb.services.overmap`) or passive static definitions; place native algorithms in `src/domains/worldgen/` with seeded placement tests.

## Serialization

Terrain layers, monster groups, NPC/camp refs, and notes serialize in `src/domains/savegame/savegame.cpp`; derived summaries and lookup caches rebuild on load.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[overmap]" --rng-seed 20261207
```

## Performance

Long-range overmap searches can trigger synchronous sector generation; bound search radii and generation budgets carefully.

## CCB differences

CCB moved `overmap` to `src/domains/worldgen/`, moved `overmapbuffer` to `src/domains/systems/` bound onto `WorldRuntime`, and eliminated the global `overmap_buffer` singleton (`G1 = 0`).

## Atlas highway service ramps & foundation references

- **Atlas highway service sites & slip ramps**: Controlled-access Atlas highways place a pair of slip ramps on each served side connected through acceleration/deceleration tapers to the facility's circulation mouths. Deterministic service selection (`Gas Station`, `Rural Gas Station`, `Rest_Area`, `s_lot`) reserves the plot ahead of terrain stamping, suppresses redundant existing-road stubs, avoids water/urban interiors/grade crossings, and checks neighboring planning buckets. Rural interchanges search up to 64 land OMTs before emitting ramp pairs.
- **Building foundation references**: Foundation tracing only traverses adjacent `structure` OMTs when the current terrain is a `structure`; farm fields share special-instance argument slots with farmhouses without pulling the farmhouse foundation reference across fields.
